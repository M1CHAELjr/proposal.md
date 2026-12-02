import os

#def sort_files_by_type():
def main(target_folder):
    for files in os.listdir(target_folder):
        file_path = os.path.join(target_folder, files)
        print (file_path)

#def main():
    #user_folder = input("Enter the folder path to sort: ")
    #print(user_folder)

if __name__ == "__main__":
    main()