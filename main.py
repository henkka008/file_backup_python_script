#Run this in cron job or windows scheduler

import os
import shutil
import datetime


source_dir = "" #target folder
destination_dir = "" #destination folder

def copy_folder_to_directory(source, dest):
    today = datetime.date.today()
    dest_dir = os.path.join(dest, str(today))

    try:
        shutil.copytree(source, dest_dir)
        print(f"Folder copied to: {dest_dir}")
    except FileExistsError:
        print(f"Folder already exists in: {dest}")


copy_folder_to_directory(source_dir, destination_dir)