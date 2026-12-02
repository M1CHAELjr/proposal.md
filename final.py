import os

def sort_files_by_type():
    target_folder = os.listdir(input("Input"))
    print(target_folder)

def main():
    user_folder = input("Enter the folder path to sort: ")
    print (user_folder)

if __name__ == "__main__":
    main()