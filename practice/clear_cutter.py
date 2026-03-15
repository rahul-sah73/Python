import os 

files = os.listdir("foldername")

for i , file in enumerate(files, start = 1 ):
    if file.endswith(".png"):
        os.rename(f"foldernaem/{file}",f"foldername/{i}.png")
