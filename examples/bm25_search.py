"""Standalone teaching recipe; fictional data; Python 3.10+; standard library only."""
import json, math, re
from collections import Counter
def rank(query,docs,k1=1.2,b=.75):
    if not docs or not 0<=b<=1 or k1<=0: raise ValueError('invalid collection or settings')
    tokenize=lambda s: re.findall(r'\w+',s.lower())
    tokens={key:tokenize(text) for key,text in docs.items()}
    avg=sum(map(len,tokens.values()))/len(tokens)
    if not avg: return []
    result=[]
    for key,words in tokens.items():
        counts=Counter(words); score=0.0
        for term in set(tokenize(query)):
            df=sum(term in w for w in tokens.values()); tf=counts[term]
            if not tf: continue
            idf=math.log(1+(len(tokens)-df+.5)/(df+.5))
            score+=idf*tf*(k1+1)/(tf+k1*(1-b+b*len(words)/avg))
        result.append(dict(id=key,score=score))
    return sorted(result,key=lambda x:(-x['score'],x['id']))
def example():
    rows=rank('invoice',{'a':'fictional invoice procedure','b':'fictional equipment schedule'})
    assert rows[0]['id']=='a' and rows[0]['score']>0 and rows[1]['score']==0
    assert rank('anything',{'empty':''})==[]
    return rows

if __name__ == "__main__":
    print(json.dumps(example(), indent=2, ensure_ascii=False))
