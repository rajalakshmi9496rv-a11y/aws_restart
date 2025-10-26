import os


print("Running command using os.system():")
os.system("is")


import subprocess


print("\nRunning command using subprocess.run():")
result = subprocess.run(["ls","-1"], capture_output=True, text=True)


print("Output:")
print(result.stdout)


if result.stderr:
    print("Errors:")
    print(result.stderr)