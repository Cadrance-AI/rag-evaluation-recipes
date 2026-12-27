"""Standalone teaching recipe; fictional data; Python 3.10+; standard library only."""
import json
def fixed(text,size,overlap=0):
    if not isinstance(text,str) or not text or type(size) is not int or type(overlap) is not int or not 0<=overlap<size: raise ValueError('invalid chunk settings')
    result=[]
    for start in range(0,len(text),size-overlap):
        result.append(dict(start=start,end=min(start+size,len(text)),text=text[start:start+size]))
        if start+size>=len(text): break
    return result
def paragraphs(text):
    return [p.strip() for p in text.split('\n\n') if p.strip()]
def example():
    chunks=fixed('abcdefghij',4,1)
    assert [c['text'] for c in chunks]==['abcd','defg','ghij']
    assert paragraphs('First.\n\nSecond.')==['First.','Second.']
    return dict(fixed=chunks,paragraphs=paragraphs('First.\n\nSecond.'))

if __name__ == "__main__":
    print(json.dumps(example(), indent=2, ensure_ascii=False))
