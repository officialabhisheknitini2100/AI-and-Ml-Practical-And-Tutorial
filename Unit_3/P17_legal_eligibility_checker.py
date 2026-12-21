def eligibility(age):
    return {'vote':age>=18,'drive_car':age>=18,'employment_general':age>=14}
if __name__=="__main__":
    age=int(input("Enter age in years: "))
    for activity,ok in eligibility(age).items():
        print(activity.replace('_',' ').title()+":", "Eligible" if ok else "Not eligible")
    print("Educational example only; actual legal rules vary by jurisdiction and licence/category.")
