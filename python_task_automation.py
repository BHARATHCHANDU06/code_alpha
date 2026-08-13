import os
import shutil 
base_folder = os.path.dirname(os.path.abspath(__file__))
source_folder=os.path.join(base_folder,"MyPhotos")
destination_folder=os.path.join(base_folder,"JPG_Files")
if not os.path.exists(source_folder):
    print("Source folder does not exists.")
else:
    if not os.path.exists(destination_folder):
     os.makedirs(destination_folder)
    moved_files=0
    for file_name in os.listdir(source_folder):
        source_path=os.path.join(source_folder,file_name)
        if file_name.lower().endswith(".jpg"):
           destination_path=os.path.join(destination_folder, file_name)
           shutil.move(source_path,destination_path)
           print("Moved:",file_name)
           moved_files+=1
           print("\n===========================")
           print("       TASK COMPLETED      ")
           print("=============================")
           print("Total JPG files moved:",moved_files)