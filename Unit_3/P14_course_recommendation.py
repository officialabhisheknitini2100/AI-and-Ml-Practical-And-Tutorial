courses={'AI':['python','math','logic'],'Data Science':['python','statistics','math'],
         'Cyber Security':['networking','linux','programming'],'Web Development':['html','css','javascript']}
def recommend(interests,skills):
    profile=set(x.lower() for x in interests+skills)
    scores={c:len(profile & set(tags)) for c,tags in courses.items()}
    return sorted(scores.items(),key=lambda x:x[1],reverse=True)
if __name__=="__main__":
    interest=['data','statistics']; skills=['python','math']
    for course,score in recommend(interest,skills): print(f"{course}: match score {score}")
