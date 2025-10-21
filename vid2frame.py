import cv2
import os

videos_folder = r'Trimmed_Videos/Video7'

# Path to the output folder
output_folder = r'ATUL_Images/Video7'

# Iterate over each video file in the folder
for video_file in os.listdir(videos_folder):
    if video_file.endswith('.mp4'):  # assuming all videos are in mp4 format
        video_path = os.path.join(videos_folder, video_file)
        video_name = os.path.splitext(video_file)[0]
        output_video_folder = os.path.join(output_folder, video_name)

        # Create a folder for the current video
        os.makedirs(output_video_folder, exist_ok=True)

        # Read the video file
        cap = cv2.VideoCapture(video_path)
        count = 0

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            # Save frame as an image
            image_name = f"{video_name}_{count}.jpeg"
            image_path = os.path.join(output_video_folder, image_name)
            cv2.imwrite(image_path, frame)

            count += 1

        cap.release()

print("Conversion completed.")