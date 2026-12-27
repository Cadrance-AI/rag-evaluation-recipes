"""Standalone teaching recipe; fictional data; Python 3.10+; standard library only."""
import json
def eligible(rows,trusted_groups):
    if not isinstance(trusted_groups,set): raise ValueError('trusted groups must be a set')
    if any(not isinstance(g,str) or not g for g in trusted_groups): raise ValueError('invalid trusted group')
    for row in rows:
        groups=row.get('groups',[])
        if not isinstance(groups,list) or any(not isinstance(g,str) or not g for g in groups): raise ValueError('invalid document groups')
    return [row for row in rows if row.get('groups') and trusted_groups.intersection(row['groups'])]
def retrieve(rows,trusted_groups,term):
    # Filter first: denied text must not be passed to a model or snippet builder.
    return [row['id'] for row in eligible(rows,trusted_groups) if term.lower() in row['text'].lower()]
def example():
    rows=[{'id':'allowed','groups':['ops'],'text':'fictional policy'},{'id':'denied','groups':['finance'],'text':'fictional policy'},{'id':'unlabelled','text':'fictional policy'}]
    result=retrieve(rows,{'ops'},'policy')
    assert result==['allowed'] and retrieve(rows,set(),'policy')==[]
    return dict(trusted_identity_is_injected_not_taken_from_prompt=True,ids=result)

if __name__ == "__main__":
    print(json.dumps(example(), indent=2, ensure_ascii=False))
