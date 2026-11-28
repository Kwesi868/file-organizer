# file organizer
from pathlib import Path
import shutil

'''input path'''
path_=input("copy and paste target path here: ").strip('"')
target =Path(path_)

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".csv"],
    "Videos": [".mp4", ".mov", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"],
    "Presentations":[".pptx"]
}

def get_category(extension):
    for category,extensions in CATEGORIES.items():
        if extension.lower() in extensions:
            return category
    return "OTHER"
def get_suffix(file):
    return file.suffix.lstrip(".").upper() or "NO_EXT"
        
    


for item in target.iterdir():
    
    if item.is_file():
        category=get_category(item.suffix)
        #refactored if statement
        '''create folder name from extensions
           create folder from dictionary as parents'''
        ext_foldername=get_suffix(item)
        folders=target / category /ext_foldername
        folders.mkdir(parents=True,exist_ok=True)
        shutil.move(str(item),str(folders/item.name))
        print(f"Moved {item.name} to {category}/{ext_foldername}")
   

