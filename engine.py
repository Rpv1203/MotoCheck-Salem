WEIGHTS={'Engine':25,'Brakes':20,'Tyres':15,'Chassis':15,'Electrical':10,'Suspension':10,'Body':5}
SCORES={'Good':100,'Fair':70,'Poor':30,'Critical':0}
def assess(conditions, documents):
    critical=[k for k in WEIGHTS if conditions.get(k)=='Critical']
    incomplete=any(conditions.get(k) not in SCORES for k in WEIGHTS)
    score=None if incomplete else sum(w*SCORES[conditions[k]] for k,w in WEIGHTS.items())/100
    if critical: advice='Stop: critical defect reported. Obtain professional assessment before use.'
    elif incomplete: advice='Incomplete inspection: no final assessment.'
    elif any(conditions[k]=='Poor' for k in ['Brakes','Tyres','Chassis','Suspension']): advice='Safety-related concern: professional assessment required.'
    elif any(v!='Checked by operator' for v in documents.values()): advice='Resolve outstanding document checks before purchase.'
    elif score>=85: advice='Good reported condition; independent confirmation advised.'
    elif score>=70: advice='Minor attention required; review findings.'
    elif score>=50: advice='Significant repairs may be required.'
    else: advice='High-risk reported condition.'
    return score, advice, critical
