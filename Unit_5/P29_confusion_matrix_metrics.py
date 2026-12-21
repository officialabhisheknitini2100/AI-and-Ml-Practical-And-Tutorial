def metrics(tp,tn,fp,fn):
    total=tp+tn+fp+fn
    accuracy=(tp+tn)/total if total else 0
    precision=tp/(tp+fp) if tp+fp else 0
    recall=tp/(tp+fn) if tp+fn else 0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0
    return accuracy,precision,recall,f1
if __name__=="__main__":
    vals=metrics(45,40,5,10)
    for name,value in zip(["Accuracy","Precision","Recall","F1-score"],vals): print(f"{name}: {value:.3f} ({value*100:.1f}%)")
