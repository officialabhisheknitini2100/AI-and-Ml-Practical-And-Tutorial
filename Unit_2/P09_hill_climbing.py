# Maximize f(x)=-(x-5)^2+25 using neighboring integer states.
def f(x): return -(x-5)**2+25
def hill_climb(start):
    x=start
    while True:
        candidates=[n for n in (x-1,x+1) if 0<=n<=10]
        nxt=max(candidates,key=f,default=x)
        if f(nxt)<=f(x): return x,f(x)
        x=nxt
if __name__=="__main__":
    x,value=hill_climb(0); print("Best state:",x,"Value:",value)
