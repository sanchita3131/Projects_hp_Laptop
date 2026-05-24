import re

s="My name is Sanchita and I wish to go on a trip to Shimla"
hello=re.search(r"Shimla",s)
if hello:
    print('Keyword:',hello.group())

statement="I am intrested in machine learning.Today,machine learning is at a boom in the tech fields."
replace=re.subn(r"machine learning","Artificial Intelligence",statement)
if replace:
    print("Statement:",replace)
else:
    print("error")

j="There are 345 patients in the hospital and 750 patients in the civil one."
patients=re.findall(r"\d+",j)
print("Number of Patients:",patients)
