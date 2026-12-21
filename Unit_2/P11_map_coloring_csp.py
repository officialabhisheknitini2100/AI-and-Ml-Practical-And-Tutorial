colors=['Red','Green','Blue']
neighbors={'A':['B','C'],'B':['A','C','D'],'C':['A','B','D'],'D':['B','C']}
def valid(region,color,assignment):
    return all(assignment.get(n)!=color for n in neighbors[region])
def solve(assignment=None):
    assignment=assignment or {}
    if len(assignment)==len(neighbors): return assignment
    region=next(r for r in neighbors if r not in assignment)
    for color in colors:
        if valid(region,color,assignment):
            assignment[region]=color
            result=solve(assignment)
            if result: return result
            del assignment[region]
    return None
if __name__=="__main__": print("Coloring:",solve())
