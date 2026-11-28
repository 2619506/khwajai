import pandas as pd

HORIZON = 20

def signal_history(close):
    """Classify each dated close, then attach the subsequently observed return."""
    close = close.astype(float).sort_index()
    if close.index.has_duplicates or close.isna().any() or (close <= 0).any():
        raise ValueError("Expected one positive adjusted close per trading date.")
    short = close.rolling(50).mean()
    long = close.rolling(200).mean()
    state = pd.Series(pd.NA, index=close.index, dtype="string")
    state.loc[long.notna()] = "Mixed trend"
    state.loc[(close > short) & (short > long)] = "Uptrend"
    state.loc[(close < short) & (short < long)] = "Downtrend"
    starts = state.notna() & state.ne(state.shift()).fillna(True)
    return pd.DataFrame({"close": close, "short": short, "long": long,
                         "signal": state, "episode_start": starts,
                         "forward": close.shift(-HORIZON) / close - 1})

def outcomes(frame):
    eligible = frame.dropna(subset=["signal", "forward"])
    current = frame["signal"].iloc[-1]
    matched = eligible.loc[eligible["signal"].eq(current).fillna(False)]
    return eligible, matched
