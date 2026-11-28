from signals import *
def sample(n,reverse=False,flat=False):
    v=[100]*n if flat else list(range(1,n+1))
    return pd.Series(v[::-1] if reverse else v,index=pd.bdate_range('2020-01-01',periods=n))
for kw,state in [({},'Uptrend'),({'reverse':True},'Downtrend'),({'flat':True},'Mixed trend')]:
    f=signal_history(sample(260,**kw))
    b,m=outcomes(f)
    assert len(b)==len(m)==41 and m.episode_start.sum()==1 and f.signal.iloc[-1]==state
    assert abs(b.forward.iloc[0]-(f.close.iloc[219]/f.close.iloc[199]-1))<1e-12
    assert f.forward.tail(20).isna().all()
assert signal_history(sample(199)).signal.isna().all()
assert outcomes(signal_history(sample(200)))[0].empty
f=signal_history(sample(260));p=signal_history(sample(230))
assert f.signal.head(230).equals(p.signal)
print('Trend, equality, warm-up, forward return, baseline and prefix tests passed')
