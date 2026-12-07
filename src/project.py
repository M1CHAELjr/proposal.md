import os
import pygame

def sort_files_by_type(target_folder):
    print_lines = []
    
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
            message = f'Sorting {files} into {destination_folder}...'
            print (message)
            print_lines.append(message)
            os.replace(file_path, destination_path)

    return print_lines


def main():
    user_folder = input("Enter the folder path to sort: ").strip()
    print_lines = sort_files_by_type(user_folder)
    
    pygame.init()
    pygame.display.set_caption("Sort-a-ton")
    clock = pygame.time.Clock()
    dt = 0 
    resolution = (800, 800)
    screen = pygame.display.set_mode(resolution)
    bg_image = pygame.image.load("pixel_fileExplorer_logo.webp").convert()
    bg_image = pygame.transform.scale(bg_image, resolution)
    font = pygame.font.SysFont(None, 28)
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        white = pygame.Color(255, 255, 255)
        black = pygame.Color(0, 0, 0)
        screen.fill(white)

        screen.blit(bg_image, (0, 0))
        
        y = 250
        for line in print_lines:
            text_surface = font.render(line, True, black)
            screen.blit(text_surface, (50, y))
            y += 30
        
        pygame.display.flip()
        dt = clock.tick(12)
    pygame.quit()

if __name__ == "__main__":
    main()
