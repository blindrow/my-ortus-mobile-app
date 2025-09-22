import os
print("Все файлы в этой папке:")
for file in os.listdir(os.getcwd()):
    print(f"  - {file}")