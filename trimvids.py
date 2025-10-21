from moviepy.video.io.VideoFileClip import VideoFileClip
import os

def trim_video(input_video, output_video, start_time, end_time):
    # Load the video clip
    clip = VideoFileClip(input_video)
    
    # Set the start and end times
    start_time = convert_to_seconds(start_time)
    end_time = convert_to_seconds(end_time)
    
    # Trim the video
    trimmed_clip = clip.subclip(start_time, end_time)
    
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(output_video), exist_ok=True)
    
    # Save the trimmed video
    trimmed_clip.write_videofile(output_video, codec="libx264")
    
    # Close the clips
    clip.close()
    trimmed_clip.close()

def convert_to_seconds(timestamp):
    # Split the timestamp into parts based on whitespace
    parts = timestamp.split()
    
    # Get the part that contains minutes and seconds
    time_part = parts[0]  # Assuming the time part is always the first part
    
    # Split the time part into minutes and seconds
    time_parts = time_part.split(':')
    
    # Convert minutes and seconds to seconds
    minutes = int(time_parts[0])
    seconds = int(time_parts[1])
    
    return minutes * 60 + seconds


def main():
    # Input file paths
    video_file = "/Users/jinayshah/Desktop/AIVID/D01_20240521094202.mp4"
    timestamp_file = "data7.txt"
    
    # Output directory
    output_directory = "Trimmed_videos/Video7"
    
    # Read timestamps from the file
    with open(timestamp_file, 'r') as file:
        lines = file.readlines()
    
    # Iterate through each line in the timestamp file
    for i in range(0, len(lines), 2):
        start_time, end_time = lines[i].strip(), lines[i + 1].strip()
        
        # Generate output video file name
        output_video = os.path.join(output_directory, f"trimmed_{i//2}.mp4")
        
        # Trim the video
        trim_video(video_file, output_video, start_time, end_time)
    
    print("Trimmed videos saved in the 'Trimmed_videos' directory.")

if __name__ == "__main__":
    main()
