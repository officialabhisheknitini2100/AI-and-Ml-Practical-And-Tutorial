from math import inf
def winner(b):
    lines=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,c,d in lines:
        if b[a] and b[a]==b[c]==b[d]: return b[a]
    return 'D' if '' not in b else None
def minimax(b,player):
    result=winner(b)
    if result: return (1 if result=='X' else -1 if result=='O' else 0),None
    best=(-inf,None) if player=='X' else (inf,None)
    for i in range(9):
        if not b[i]:
            b[i]=player; score,_=minimax(b,'O' if player=='X' else 'X'); b[i]=''
            if (player=='X' and score>best[0]) or (player=='O' and score<best[0]): best=(score,i)
    return best
if __name__=="__main__":
    board=['X','O','X','','O','','','','']
    score,move=minimax(board,'X'); print("Best move index (0-8):",move,"score:",score)
