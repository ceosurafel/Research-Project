import numpy as np
import pandas as pd
import pytest
from research_pipeline import engineer_features, chronological_split, qlike

def sample(n=120):
    dates=pd.bdate_range("2020-01-01",periods=n)
    close=100*np.exp(np.cumsum(np.random.default_rng(7).normal(0,.01,n)))
    return pd.DataFrame({"ticker":"AAPL","date":dates,"open":close*.999,"high":close*1.01,
      "low":close*.99,"close":close,"volume":np.arange(n)+1000})

def test_target_and_lag_alignment():
    d=engineer_features(sample())
    assert d.loc[10,"volume_target"]==pytest.approx(d.loc[11,"log_volume"])
    assert d.loc[10,"target_date"]==d.loc[11,"date"]
    assert d.loc[10,"log_volume_lag1"]==pytest.approx(d.loc[9,"log_volume"])

def test_rolling_features_use_only_prior_observations():
    d=engineer_features(sample())
    assert d.loc[5,"log_volume_mean5"]==pytest.approx(d.loc[:4,"log_volume"].mean())

def test_split_is_ordered_70_15_15():
    d=engineer_features(sample())
    tr,va,te,b=chronological_split(d)
    assert tr.target_date.max()<va.target_date.min()<te.target_date.min()
    assert d.target_date.notna().sum()==len(tr)+len(va)+len(te)
    assert (b["train_rows"],b["validation_rows"],b["test_rows"])==(83,18,18)

def test_qlike_is_finite_and_protects_zero():
    assert np.isfinite(qlike([0,.02],[0,.01]))
    assert qlike([.01,.02],[.01,.02])==pytest.approx(0.0)
    assert qlike([.01,.02],[.02,.04])>0
