import os
location = "/home/guest/PythonScripts/ExampleCode/Chapter5/fastqc"
fastqc_list = os.listdir(location)

print(f"Files in folder {location}: ")
for file in fastqc_list:
    print(file)