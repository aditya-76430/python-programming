print("..........Company Employee Work List............")

employees = {
    "aditya":["Analyse company data"],
    "abhishek":["Check staff problem"],
    "rohan":["Create a team for new project"],
    "rahul":["Check security of company data"],
    "sohan":["Lead all managers"]
}

employees_names = input("Enter your Name:").strip().lower()
if (employees_names in employees):
    print("yes! you are selected in company\nyour name in list:", employees_names)