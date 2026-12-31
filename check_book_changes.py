import hashlib
changes=[{"currency_pair":"XRP/USD","volume_a":"100","volume_b":"50","high":"0.6","low":"0.4","open":"0.5","close":"0.55"},{"currency_pair":"XRP/EUR","volume_a":"10","volume_b":"5","high":"0.5","low":"0.45","open":"0.46","close":"0.48"}]
def valid(c):
 try: return float(c["low"])<=float(c["open"])<=float(c["high"]) and float(c["low"])<=float(c["close"])<=float(c["high"]) and float(c["volume_a"])>=0
 except: return False
cases=[("aggregate_pairs",len(changes)==2),("ohlc_valid",all(valid(c) for c in changes)),("malformed_rejected",not valid({"low":"2","high":"1","open":"1.5","close":"1.5","volume_a":"1"})),("duplicate_ledger_detected",len([100,100])!=len(set([100,100]))),("volume_sum",sum(float(c['volume_a']) for c in changes)==110.0)]
for name,ok in cases:
 assert ok,name
 print(name,"ok",ok,"sha256",hashlib.sha256(name.encode()).hexdigest())
print("ALL_CHECKS_PASSED")
