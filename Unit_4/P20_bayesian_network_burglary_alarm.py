# Enumerate joint probabilities for a compact Burglary-Alarm Bayesian network.
P_B=.001; P_E=.002
P_A={(True,True):.95,(True,False):.94,(False,True):.29,(False,False):.001}
P_J={True:.90,False:.05}; P_M={True:.70,False:.01}
def joint(b,e,a,j,m):
    pa=P_A[(b,e)] if a else 1-P_A[(b,e)]
    return (P_B if b else 1-P_B)*(P_E if e else 1-P_E)*pa*(P_J[a] if j else 1-P_J[a])*(P_M[a] if m else 1-P_M[a])
if __name__=="__main__":
    p=sum(joint(b,e,True,True,True) for b in (False,True) for e in (False,True))
    print(f"P(Alarm, JohnCalls, MaryCalls) = {p:.8f}")
