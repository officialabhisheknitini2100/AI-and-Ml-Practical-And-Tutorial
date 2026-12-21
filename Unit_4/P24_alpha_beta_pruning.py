def minimax(values,depth,index,max_turn,alpha,beta,counter):
    if depth==0: counter[0]+=1; return values[index]
    if max_turn:
        best=float('-inf')
        for i in range(2):
            best=max(best,minimax(values,depth-1,index*2+i,False,alpha,beta,counter))
            alpha=max(alpha,best)
            if beta<=alpha: break
        return best
    best=float('inf')
    for i in range(2):
        best=min(best,minimax(values,depth-1,index*2+i,True,alpha,beta,counter))
        beta=min(beta,best)
        if beta<=alpha: break
    return best
if __name__=="__main__":
    leaves=[3,5,6,9,1,2,0,-1]; visited=[0]
    print("Minimax value:",minimax(leaves,3,0,True,float('-inf'),float('inf'),visited))
    print("Leaf nodes evaluated:",visited[0])
