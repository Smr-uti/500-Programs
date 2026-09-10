def calculate_salary(basic_salary,experience):

    if experience >= 5:
        HRA = 20
        Bonus = 10
    elif experience >= 3:
        HRA = 15
        Bonus = 5
    else:
        HRA = 10
        Bonus = 2

    hra = basic_salary * HRA / 100
    bonus = basic_salary * Bonus / 100

    final_salary = basic_salary + hra + bonus

    return final_salary

basic_salary = int(input("Enter the basic salary: "))
experience = int(input("Enter the experience: "))

result = calculate_salary(basic_salary, experience)

print("The final salary: ", result)