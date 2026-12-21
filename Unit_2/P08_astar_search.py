import heapq
graph={'A':{'B':1,'C':4},'B':{'D':2,'E':5},'C':{'E':1},'D':{'G':3},'E':{'G':2},'G':{}}
h={'A':6,'B':4,'C':3,'D':3,'E':1,'G':0}
def astar(start,goal):
    pq=[(h[start],0,start,[start])]; best={start:0}
    while pq:
        f,g,node,path=heapq.heappop(pq)
        if node==goal: return path,g
        if g!=best[node]: continue
        for nxt,cost in graph[node].items():
            ng=g+cost
            if ng<best.get(nxt,float('inf')):
                best[nxt]=ng; heapq.heappush(pq,(ng+h[nxt],ng,nxt,path+[nxt]))
    return None,float('inf')
if __name__=="__main__":
    path,cost=astar('A','G'); print("Optimal path:",path); print("Total cost:",cost)
