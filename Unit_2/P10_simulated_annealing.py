import math, random
def f(x): return -(x-5)**2+25
def simulated_annealing(start=0):
    x=start; best=x; temp=10.0
    while temp>0.01:
        candidate=max(0,min(10,x+random.choice([-1,1])))
        delta=f(candidate)-f(x)
        if delta>0 or random.random()<math.exp(delta/temp): x=candidate
        if f(x)>f(best): best=x
        temp*=0.95
    return best,f(best)
if __name__=="__main__":
    random.seed(7); print("Best state/value:",simulated_annealing())
