def check_eligibility(age, salary):
    if age < 21:
        return "Not eligible for loan"
    elif salary >= 25000:
        return "Eligible for loan"
    elif salary < 25000:
        return "Not eligible for loan"

age = int(input("Enter your age: "))
salary = int(input("Enter your salary: "))

result = check_eligibility(age, salary)

print("Eligibility status: ", result)