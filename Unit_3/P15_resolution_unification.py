# Small propositional resolution demonstration.
def resolve(c1,c2):
    out=[]
    for lit in c1:
        opposite=lit[1:] if lit.startswith('~') else '~'+lit
        if opposite in c2:
            out.append((set(c1)-{lit}) | (set(c2)-{opposite}))
    return out
if __name__=="__main__":
    # KB: P OR Q; NOT P. Resolution derives Q.
    print("Resolvents:",resolve({'P','Q'},{'~P'}))
    print("Empty clause means contradiction/refutation.")
