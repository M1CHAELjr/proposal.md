import os

def sort_files_by_type(target_folder):
    for files in os.listdir(target_folder):
        file_path = os.path.join(target_folder, files)

        if os.path.isfile(file_path):
            _, ext = os.path.splitext(files)
            folder_name = ext.lstrip(".").lower()

            destination_folder = os.path.join(target_folder, folder_name)
            try:
                os.makedirs(destination_folder)
            except FileExistsError:
                pass

            destination_path = os.path.join(destination_folder, files)
            print (f'Sorting {files} into {destination_folder}...')
            os.replace(file_path, destination_path)

def main():
    user_folder = input("Enter the folder path to sort: ").strip()
    sort_files_by_type(user_folder)

if __name__ == "__main__":
    main()