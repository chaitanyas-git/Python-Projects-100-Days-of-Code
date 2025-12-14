#Reading from files

'''employee_file = open("employee", "r")
print(employee_file.read())
employee_file.close()'''

#Writing to file

employee_file = open("employee", "a") #a ---> append
employee_file.write("\nWayne - HR")
employee_file.close()

