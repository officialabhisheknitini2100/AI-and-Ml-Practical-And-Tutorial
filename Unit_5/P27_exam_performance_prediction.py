def predict(attendance,internal):
    if attendance>=75 and internal>=40: return "Likely to pass"
    if attendance<60 or internal<20: return "At risk"
    return "Needs improvement"
if __name__=="__main__":
    a=float(input("Attendance percentage: "))
    m=float(input("Internal marks (out of 50): "))
    print("Prediction:",predict(a,m))
    print("This is a simple illustrative rule, not a validated predictor.")
