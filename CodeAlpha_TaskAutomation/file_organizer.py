
import os
import shutil

# Get the folder where this Python file is located
base_folder = os.path.dirname(os.path.abspath(__file__))

# Source and destination folders
source_folder = os.path.join(base_folder, "images")
destination_folder = os.path.join(base_folder, "JPG_Images")

# Create destination folder if it does not exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Move JPG files
for filename in os.listdir(source_folder):

    if filename.lower().endswith(".png"):
        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)

        shutil.move(source_path, destination_path)

        print(filename, "moved successfully!")

print("File organization completed!")
