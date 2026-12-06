import os
import pygame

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

#def user_input(user_folder):
    #user_folder = input("Enter the folder path to sort: ").strip()
    #sort_files_by_type(user_folder)


def main():
    user_folder = input("Enter the folder path to sort: ").strip()
    sort_files_by_type(user_folder)
    
    pygame.init()
    pygame.display.set_caption("Sort-a-ton")
    clock = pygame.time.Clock()
    dt = 0 
    resolution = (800, 800)
    screen = pygame.display.set_mode(resolution)
    sort = (resolution)
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        white = pygame.Color(255, 255, 255)
        screen.fill(white)
        pygame.display.flip()
        dt = clock.tick(12)
    pygame.quit()

if __name__ == "__main__":
    main()