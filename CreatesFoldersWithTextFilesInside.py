import os

print("App creates folders with text files inside.")

# Define the base directory and folder prefix
base_dir = "D:\\"
folder_prefix = "ThisFolderCreatedByPythonApp_"

# Change to the target drive and base directory
os.chdir(base_dir)

# Create folders and files
for i in range(20):
    folder_name = f"{folder_prefix}{i}"
    folder_path = os.path.join(base_dir, folder_name)

    # Create folder
    os.makedirs(folder_path, exist_ok=True)

    # Create a text file inside the folder
    file_path = os.path.join(folder_path, "superFile.txt")
    with open(file_path, "w") as file:
        file.write("This Text was created by a Python app!")

print("Folders and files created successfully!")
