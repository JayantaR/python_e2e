employee = {
    'name': 'Jhon',
    'age': 24,
    'role': 'SDET'
}
print(employee['name'])
print(employee.get('age'))
employee['experience']=8
for key,value in employee.items():
    print(key,value)