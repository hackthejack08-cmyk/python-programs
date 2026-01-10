import os

# Path of the directory whose contents you want to list
path = "/path/to/directory"


contents = os.listdir(path)

for item in contents:
    print(item)
#ye mujhe kisi folder ke andar ki files and folder ka name batayega