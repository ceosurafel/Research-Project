"""Reproducible forecasting pipeline. Run: python research_pipeline.py --data-dir data/raw --output-dir outputs"""
from __future__ import annotations
import argparse, hashlib, json, logging, platform
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.stattools import adfuller

TICKERS = ("AAPL", "AMZN", "GOOGL", "MSFT", "NVDA")
REQUIRED = ("date", "open", "high", "low", "close", "volume")
FEATURES = ("lag1", "lag2", "lag5", "mean5", "mean20", "std20")

def sha256_file(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""): h.update(chunk)
    return h.hexdigest()

def load_and_audit(data_dir: Path):
    frames, audit = [], {"files": {}, "issues": []}
    aliases = {"datetime":"date", "timestamp":"date", "vol":"volume"}
    for ticker in TICKERS:
        path = data_dir / f"{ticker}.csv"
        if not path.is_file():
            audit["issues"].append(f"Missing file: {path}")
            continue
        raw = pd.read_csv(path)
        rename = {}
        for c in raw.columns:
            key = str(c).strip().lower().replace("_", " ")
            key = aliases.get(key, key)
            if key in REQUIRED: rename[c] = key
        frame = raw.rename(columns=rename)
        missing = [c for c in REQUIRED if c not in frame.columns]
        if missing:
            audit["issues"].append(f"{ticker}: missing columns {missing}")
            continue
        frame = frame[list(REQUIRED)].copy()
        frame["ticker"] = ticker
        frame["date"] = pd.to_datetime(frame.date, errors="coerce", utc=True).dt.tz_convert(None)
        for c in REQUIRED[1:]: frame[c] = pd.to_numeric(frame[c], errors="coerce")
        audit["files"][ticker] = {
            "rows_read": len(frame), "sha256": sha256_file(path), "bytes": path.stat().st_size,
            "missing_by_column": {c:int(frame[c].isna().sum()) for c in REQUIRED},
            "invalid_dates": int(frame.date.isna().sum()),
            "duplicate_date_rows": int(frame.duplicated(["ticker","date"], keep=False).sum()),
            "nonpositive_prices": {c:int((frame[c] <= 0).sum()) for c in ("open","high","low","close")},
            "nonpositive_volume": int((frame.volume <= 0).sum()),
            "high_below_low": int((frame.high < frame.low).sum()),
            "ohlc_consistency_violations": int(((frame.high < frame[["open","close"]].max(axis=1)) | (frame.low > frame[["open","close"]].min(axis=1))).sum()),
            "fractional_volume_rows": int(((frame.volume % 1) != 0).sum()),
            "out_of_order_rows": int((frame.date.dropna().diff() < pd.Timedelta(0)).sum()),
            "rows_dropped_for_missing_required_fields": int(frame[list(REQUIRED)].isna().any(axis=1).sum()),
            "date_min": str(frame.date.min().date()) if frame.date.notna().any() else None,
            "date_max": str(frame.date.max().date()) if frame.date.notna().any() else None,
        }
        missing_rows = int(frame[list(REQUIRED)].isna().any(axis=1).sum())
        if missing_rows:
            audit["issues"].append(f"{ticker}: {missing_rows} rows with missing/invalid required fields excluded.")
        frames.append(frame.dropna(subset=list(REQUIRED)).sort_values("date"))
    if len(frames) != 5: raise ValueError("All five valid ticker CSVs are required; inspect the audit issues.")
    data = pd.concat(frames, ignore_index=True).sort_values(["ticker","date"])
    if data.duplicated(["ticker","date"]).any():
        raise ValueError("Duplicate ticker-date rows found. Resolve them explicitly; no silent deduplication.")
    invalid = (data[["open","high","low","close"]] <= 0).any(axis=1) | (data.volume <= 0)
    if invalid.any():
        audit["issues"].append(f"{int(invalid.sum())} rows with non-positive prices/volume excluded from modeling.")
        data = data.loc[~invalid].copy()
    audit["combined"] = {"rows":len(data), "date_min":str(data.date.min().date()),
                         "date_max":str(data.date.max().date()), "tickers":sorted(data.ticker.unique())}
    return data.reset_index(drop=True), audit

def engineer_features(data):
    d = data.sort_values(["ticker","date"]).copy()
    g = d.groupby("ticker", group_keys=False)
    d["log_return"] = g.close.transform(lambda s: np.log(s).diff())
    d["squared_return"] = d.log_return ** 2
    d["log_volume"] = np.log1p(d.volume)
    d["rolling_volatility_20"] = g.log_return.transform(lambda s:s.rolling(20).std()*np.sqrt(252))
    for col in ("log_volume","squared_return"):
        for lag in (1,2,5): d[f"{col}_lag{lag}"] = g[col].shift(lag)
        d[f"{col}_mean5"] = g[col].transform(lambda s:s.shift(1).rolling(5).mean())
        d[f"{col}_mean20"] = g[col].transform(lambda s:s.shift(1).rolling(20).mean())
        d[f"{col}_std20"] = g[col].transform(lambda s:s.shift(1).rolling(20).std())
    d["volume_target"] = g.log_volume.shift(-1)
    d["variance_target"] = g.squared_return.shift(-1)
    d["target_date"] = g.date.shift(-1)
    return d

def chronological_split(frame):
    # Split by TARGET date, not forecast-origin date, to prevent boundary leakage.
    d = frame.dropna(subset=["target_date"]).sort_values("target_date").reset_index(drop=True)
    n=len(d); a=int(n*.70); b=int(n*.85)
    if a < 30 or b <= a or b >= n: raise ValueError("Insufficient observations for chronological 70/15/15 split.")
    tr, va, te = d.iloc[:a], d.iloc[a:b], d.iloc[b:]
    info={"rows":n,"train_rows":len(tr),"validation_rows":len(va),"test_rows":len(te),
          "train_target_start":str(tr.target_date.min().date()),"train_target_end":str(tr.target_date.max().date()),
          "validation_target_start":str(va.target_date.min().date()),"validation_target_end":str(va.target_date.max().date()),
          "test_target_start":str(te.target_date.min().date()),"test_target_end":str(te.target_date.max().date())}
    return tr,va,te,info

def qlike(actual, forecast):
    """Patton-style QLIKE: y/f - log(y/f) - 1; lower is better."""
    y=np.maximum(np.asarray(actual,dtype=float),1e-12)
    f=np.maximum(np.asarray(forecast,dtype=float),1e-12)
    ratio=y/f
    return float(np.mean(ratio-np.log(ratio)-1.0))

def _features(frame,target):
    p="log_volume" if target=="volume" else "squared_return"
    return frame[[f"{p}_{x}" for x in FEATURES]].replace([np.inf,-np.inf],np.nan)

def _records(ticker,target,model,rows,actual,pred):
    out=[]
    for i,(_,r) in enumerate(rows.iterrows()):
        out.append({"ticker":ticker,"target":target,"model":model,
          "forecast_origin":str(pd.Timestamp(r.date).date()),"target_date":str(pd.Timestamp(r.target_date).date()),
          "actual":float(actual[i]),"forecast":float(pred[i])})
    return out

def _score(ticker,target,model,y,p):
    row={"ticker":ticker,"target":target,"model":model,
         "mae":float(mean_absolute_error(y,p)),
         "rmse":float(np.sqrt(mean_squared_error(y,p))),
         "r2":float(r2_score(y,p)) if len(y)>1 else None,"qlike":None}
    if target=="variance_proxy": row["qlike"]=qlike(y,p)
    return row

def run_ticker(frame,ticker):
    train,val,test,bounds=chronological_split(frame)
    preds,metrics=[],[]
    for target,target_col in (("volume","volume_target"),("variance_proxy","variance_target")):
        tr=train.dropna(subset=[target_col]); va=val.dropna(subset=[target_col]); te=test.dropna(subset=[target_col])
        y=te[target_col].to_numpy()
        if target=="volume":
            actual=np.expm1(y); persistence=np.maximum(np.expm1(te.log_volume.to_numpy()),0)
        else:
            actual=y; persistence=np.maximum(te.squared_return.to_numpy(),1e-12)
        preds += _records(ticker,target,"persistence",te,actual,persistence)
        metrics.append(_score(ticker,target,"persistence",actual,persistence))
        xt,xv,xe=_features(tr,target),_features(va,target),_features(te,target)
        kt,kv,ke=xt.notna().all(axis=1),xv.notna().all(axis=1),xe.notna().all(axis=1)
        yt,yv,ye=tr[target_col].to_numpy(),va[target_col].to_numpy(),te[target_col].to_numpy()
        if kt.any() and kv.any() and ke.any():
            choices=[]
            for depth in (3,5,8,None):
                m=RandomForestRegressor(n_estimators=250,max_depth=depth,min_samples_leaf=3,random_state=42,n_jobs=-1)
                m.fit(xt.loc[kt],yt[kt.to_numpy()])
                validation_prediction=m.predict(xv.loc[kv])
                validation_actual=yv[kv.to_numpy()]
                if target=="volume":
                    # Select hyperparameters using the same original-volume
                    # scale used for final reporting, not log-volume MAE.
                    validation_prediction=np.maximum(np.expm1(validation_prediction),0)
                    validation_actual=np.expm1(validation_actual)
                choices.append((mean_absolute_error(validation_actual,validation_prediction),depth))
            depth=min(choices,key=lambda z:z[0])[1]
            xx=pd.concat([xt.loc[kt],xv.loc[kv]])
            yy=np.r_[yt[kt.to_numpy()],yv[kv.to_numpy()]]
            m=RandomForestRegressor(n_estimators=250,max_depth=depth,min_samples_leaf=3,random_state=42,n_jobs=-1).fit(xx,yy)
            p=m.predict(xe.loc[ke]); y_rf=ye[ke.to_numpy()]; rows=te.loc[ke]
            if target=="volume": p=np.maximum(np.expm1(p),0); y_rf=np.expm1(y_rf)
            else: p=np.maximum(p,1e-12)
            preds += _records(ticker,target,"random_forest",rows,y_rf,p)
            metrics.append(_score(ticker,target,"random_forest",y_rf,p))
        if target=="volume":
            try:
                series=tr.log_volume.dropna()
                d=0 if adfuller(series,autolag="AIC")[1] < .05 else 1
                rows=te.dropna(subset=[target_col])
                # Rolling one-step forecasts: initialize with observations through
                # the first test forecast origin, then append each newly observed target.
                history=list(frame.loc[frame.date <= rows.iloc[0].date,"log_volume"].dropna())
                forecast=[]; fitted=None; refit_interval=20
                for i,(_,r) in enumerate(rows.iterrows()):
                    # Re-estimate every 20 test sessions using only information
                    # available at the forecast origin.
                    if fitted is None or i % refit_interval == 0:
                        fitted=ARIMA(history,order=(1,d,1)).fit()
                    forecast.append(float(np.asarray(fitted.forecast(1))[0]))
                    observed_target=float(r[target_col])
                    history.append(observed_target)
                    # Advance the ARIMA state with the newly observed target.
                    # Without this update, repeated calls to forecast(1) would
                    # keep forecasting from the same stale model endpoint.
                    fitted=fitted.append([observed_target],refit=False)
                p=np.maximum(np.expm1(forecast),0); y_ar=np.expm1(rows[target_col].to_numpy())
                preds += _records(ticker,target,"arima_1_d_1",rows,y_ar,p)
                metrics.append(_score(ticker,target,"arima_1_d_1",y_ar,p))
            except Exception as e:
                bounds.setdefault("model_failures",[]).append({"model":"arima_1_d_1","error":str(e)})
        else:
            try:
                from arch import arch_model
                rows=te.dropna(subset=[target_col,"log_return"])
                history=(frame.loc[frame.date <= rows.iloc[0].date,"log_return"].dropna()*100).tolist()
                return_by_date=frame.set_index("date").log_return
                forecasts=[]; fit=None; variance_state=None; refit_interval=20
                for i,(_,r) in enumerate(rows.iterrows()):
                    # Refit every 20 sessions; between refits update the GARCH
                    # recursion only after the next return has become observable.
                    if fit is None or i % refit_interval == 0:
                        fit=arch_model(history,mean="Constant",vol="GARCH",p=1,q=1,dist="normal",rescale=False).fit(disp="off")
                        params=fit.params
                        mu=float(params["mu"]); omega=float(params["omega"])
                        alpha=float(params["alpha[1]"]); beta=float(params["beta[1]"])
                        variance_state=float(np.asarray(fit.conditional_volatility)[-1]**2)
                    innovation=float(history[-1])-mu
                    next_variance=max(omega+alpha*innovation**2+beta*variance_state,1e-12)
                    forecasts.append(next_variance/10000)
                    next_return=return_by_date.get(pd.Timestamp(r.target_date),np.nan)
                    if pd.notna(next_return):
                        history.append(float(next_return)*100)
                        variance_state=next_variance
                y_g=rows[target_col].to_numpy(); p=np.asarray(forecasts)
                preds += _records(ticker,target,"garch_1_1",rows,y_g,p)
                metrics.append(_score(ticker,target,"garch_1_1",y_g,p))
            except Exception as e:
                bounds.setdefault("model_failures",[]).append({"model":"garch_1_1","error":str(e)})
    return preds,metrics,bounds

def make_eda(data,out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    folder=out/"eda"; folder.mkdir(parents=True,exist_ok=True)
    f=engineer_features(data)
    f.groupby("ticker").agg(observations=("close","count"),close_mean=("close","mean"),
      close_std=("close","std"),volume_mean=("volume","mean"),return_mean=("log_return","mean"),
      return_std=("log_return","std"),squared_return_mean=("squared_return","mean")).to_csv(folder/"descriptive_statistics.csv")
    f.pivot(index="date",columns="ticker",values="log_return").corr().to_csv(folder/"return_correlation.csv")
    adf=[]
    for ticker,g in f.groupby("ticker"):
        s=g.log_return.dropna(); stat,p,lag,n,crit,_=adfuller(s,autolag="AIC")
        adf.append({"ticker":ticker,"statistic":stat,"p_value":p,"lag":lag,"nobs":n,**{f"critical_{k}":v for k,v in crit.items()}})
    pd.DataFrame(adf).to_csv(folder/"adf_log_return.csv",index=False)
    for ticker,g in f.groupby("ticker"):
        for col,name,label in (("close","close","Close (USD/share)"),("volume","volume","Shares traded"),("rolling_volatility_20","rolling_volatility_20","Annualized volatility")):
            fig,ax=plt.subplots(figsize=(10,4)); ax.plot(g.date,g[col],lw=.8); ax.set(title=f"{ticker}: {label}",xlabel="Date",ylabel=label); fig.tight_layout(); fig.savefig(folder/f"{ticker}_{name}.png",dpi=140); plt.close(fig)
        fig,ax=plt.subplots(figsize=(7,4)); ax.hist(g.log_return.dropna(),bins=60); ax.set(title=f"{ticker}: daily log-return distribution",xlabel="Log return",ylabel="Frequency"); fig.tight_layout(); fig.savefig(folder/f"{ticker}_return_distribution.png",dpi=140); plt.close(fig)

def make_prediction_diagnostics(predictions,out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    if predictions.empty:
        return
    folder=out/"forecast_diagnostics"; folder.mkdir(parents=True,exist_ok=True)
    p=predictions.copy()
    p["error"]=p["actual"]-p["forecast"]
    p["absolute_error"]=p["error"].abs()
    p["squared_error"]=p["error"]**2
    p.groupby(["ticker","target","model"]).agg(
        observations=("error","size"),mean_error=("error","mean"),
        mae=("absolute_error","mean"),
        rmse=("squared_error",lambda x:float(np.sqrt(x.mean()))),
        p95_absolute_error=("absolute_error",lambda x:float(x.quantile(.95))),
        maximum_absolute_error=("absolute_error","max")
    ).reset_index().to_csv(out/"error_analysis.csv",index=False)
    for (ticker,target,model),g in p.groupby(["ticker","target","model"]):
        g=g.sort_values("target_date")
        fig,ax=plt.subplots(figsize=(10,4))
        ax.plot(pd.to_datetime(g.target_date),g.actual,label="Actual",lw=.8)
        ax.plot(pd.to_datetime(g.target_date),g.forecast,label="Forecast",lw=.8)
        ax.set(title=f"{ticker} — {target} — {model}",xlabel="Target date",ylabel=target)
        ax.legend(); fig.tight_layout()
        fig.savefig(folder/f"{ticker}_{target}_{model}.png",dpi=140); plt.close(fig)

def run(data_dir,out):
    out.mkdir(parents=True,exist_ok=True); logging.basicConfig(level=logging.INFO)
    raw,audit=load_and_audit(data_dir)
    (out/"data_quality_report.json").write_text(json.dumps(audit,indent=2),encoding="utf-8")
    raw.to_csv(out/"clean_ohlcv.csv",index=False)
    features=engineer_features(raw); features.to_csv(out/"engineered_features.csv",index=False)
    make_eda(raw,out)
    predictions,metrics,splits=[],[],{}
    for ticker,g in features.groupby("ticker"):
        p,m,b=run_ticker(g,ticker); predictions+=p; metrics+=m; splits[ticker]=b
    prediction_frame=pd.DataFrame(predictions)
    metric_frame=pd.DataFrame(metrics)
    prediction_frame.to_csv(out/"predictions.csv",index=False)
    metric_frame.sort_values(["target","ticker","mae"]).to_csv(out/"metrics.csv",index=False)
    make_prediction_diagnostics(prediction_frame,out)
    manifest={"python":platform.python_version(),"platform":platform.platform(),"tickers":TICKERS,
      "forecast_horizon":"one trading session","split":"chronological 70/15/15","seed":42,
      "rolling_refit_interval_sessions":20,"splits":splits,
      "warning":"Inspect data-quality issues and model_failures; no empirical results are verified until reviewed."}
    (out/"run_manifest.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")
    logging.info("Outputs written to %s",out)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--data-dir",type=Path,default=Path("data/raw"))
    parser.add_argument("--output-dir",type=Path,default=Path("outputs"))
    args=parser.parse_args(); run(args.data_dir,args.output_dir)
