import os
from PIL import Image

def save_even_images(input_folder, output_folder):
    # Ensure the output folder exists
    os.makedirs(output_folder, exist_ok=True)
    
    # List all files in the input folder
    files = os.listdir(input_folder)
    
    # Iterate through each file in the folder
    for index, filename in enumerate(files):
        # Check if the file is an image file
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
            # Check if the file index is even
            if index % 2 != 0:
                # Open the image file
                image_path = os.path.join(input_folder, filename)
                with Image.open(image_path) as img:
                    # Save the image with the same filename to the output folder
                    output_filename = os.path.join(output_folder, filename)
                    img.save(output_filename)
                    print(f"Saved: {output_filename}")

# Define input and output folders
input_folder = "ATUL_Images/Video4/trimmed_3"
output_folder = "Final_Images/Video4"

# Call the function to save even images
save_even_images(input_folder, output_folder)
