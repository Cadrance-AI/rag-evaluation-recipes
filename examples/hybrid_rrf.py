"""Standalone teaching recipe; fictional data; Python 3.10+; standard library only."""
import json
def fuse(rankings,constant=60):
    if constant<=0: raise ValueError('positive fusion constant required')
    scores={}
    for ranking in rankings:
        if len(set(ranking))!=len(ranking): raise ValueError('duplicate ID in one ranking')
        for rank,key in enumerate(ranking,1): scores[key]=scores.get(key,0)+1/(constant+rank)
    return sorted([dict(id=k,score=v) for k,v in scores.items()],key=lambda x:(-x['score'],x['id']))
def example():
    rows=fuse([['a','b'],['b','c']])
    assert rows[0]['id']=='b' and abs(rows[0]['score']-(1/62+1/61))<1e-12
    assert fuse([])==[]
    return rows

if __name__ == "__main__":
    print(json.dumps(example(), indent=2, ensure_ascii=False))
