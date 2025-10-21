import os
import random
import shutil

def get_image_files(root_dir):
    image_files = []
    for dirpath, _, filenames in os.walk(root_dir):
        for filename in filenames:
            # Check if the file is an image (you can extend this check as needed)
            if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
                image_files.append(os.path.join(dirpath, filename))
    return image_files

def main():
    # Root directory containing subfolders with images
    root_dir = "/Users/jinayshah/Desktop/AIVID/ATUL_Images/Video7"
    
    # List to store paths of all image files
    all_images = []

    # Traverse the directory structure to find all image files
    for folder in os.listdir(root_dir):
        folder_path = os.path.join(root_dir, folder)
        if os.path.isdir(folder_path):
            image_files = get_image_files(folder_path)
            all_images.extend(image_files)

    # Shuffle the list of image files
    random.shuffle(all_images)

    # Number of images to select
    num_images_to_select = 3000

    # Select 6000 random images, skipping the first 100 images from each folder
    selected_images = []
    for folder in os.listdir(root_dir):
        folder_path = os.path.join(root_dir, folder)
        folder_images = [image for image in all_images if image.startswith(folder_path)]
        selected_images.extend(folder_images[100:])

    random.shuffle(selected_images)
    selected_images = selected_images[:num_images_to_select]

    # Create a new directory to save the selected images
    output_dir = "/Users/jinayshah/Desktop/AIVID/Final_Images/Video7"
    os.makedirs(output_dir, exist_ok=True)

    # Copy or move the selected images to the new directory
    for image_path in selected_images:
        filename = os.path.basename(image_path)
        output_path = os.path.join(output_dir, filename)
        shutil.copy(image_path, output_path)  # Change to shutil.move if you want to move instead of copy

    print(f"{num_images_to_select} random images (avoiding first 100 from each folder) copied to {output_dir}")

if __name__ == "__main__":
    main()
