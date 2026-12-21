facts={('is_a','robin','bird'),('has_property','bird','wings')}
rules=[(('is_a','X','bird'),('has_property','X','wings'))]
def infer(facts):
    facts=set(facts); changed=True
    while changed:
        changed=False
        for premise,conclusion in rules:
            _,x,kind=premise
            if ('is_a',x,kind) in facts:
                new=(conclusion[0],x,conclusion[2])
                if new not in facts: facts.add(new); changed=True
    return facts
if __name__=="__main__":
    for fact in sorted(infer(facts)): print(fact)
