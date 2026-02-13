import os
import sys
import yt_dlp
from pydub import AudioSegment



FFMPEG_FOLDER = r"C:\Users\Saumya Kumari\Downloads\ffmpeg-8.0.1-essentials_build\bin"
FFMPEG_EXE = os.path.join(FFMPEG_FOLDER, "ffmpeg.exe")
FFPROBE_EXE = os.path.join(FFMPEG_FOLDER, "ffprobe.exe")

AudioSegment.converter = FFMPEG_EXE
AudioSegment.ffprobe = FFPROBE_EXE




def download_audio(singer, num_videos):
    os.makedirs("downloads", exist_ok=True)

    ydl_opts = {
        'format': 'bestaudio[ext=m4a]/bestaudio',
        'outtmpl': 'downloads/%(title)s.%(ext)s',
        'ffmpeg_location': FFMPEG_FOLDER,
        'noplaylist': True,
        'match_filter': yt_dlp.utils.match_filter_func(
            "duration < 600"   
        ),
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '128',
        }],
        'quiet': False
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([f"ytsearch{num_videos}:{singer} official song"])


def trim_and_merge(duration, output_filename):
    combined = AudioSegment.empty()

    for file in os.listdir("downloads"):
        if file.endswith(".mp3"):
            file_path = os.path.join("downloads", file)

            try:
                sound = AudioSegment.from_mp3(file_path)
                trimmed = sound[:duration * 1000]
                combined += trimmed
            except Exception as e:
                print(f"Error processing {file}: {e}")

    os.makedirs("output", exist_ok=True)
    final_path = os.path.join("output", output_filename)
    combined.export(final_path, format="mp3")


def main():

    if len(sys.argv) != 5:
        print("\nUsage:")
        print("python 102303161.py <SingerName> <NumberOfVideos> <AudioDuration> <OutputFileName>\n")
        sys.exit(1)

    singer = sys.argv[1]

    try:
        num_videos = int(sys.argv[2])
        duration = int(sys.argv[3])
    except ValueError:
        print("NumberOfVideos and AudioDuration must be integers.")
        sys.exit(1)

    output_filename = sys.argv[4]

    if num_videos <= 10:
        print("Number of videos must be greater than 10.")
        sys.exit(1)

    if duration <= 20:
        print("Audio duration must be greater than 20 seconds.")
        sys.exit(1)

    try:
        print("\nDownloading audio files (short songs only)...")
        download_audio(singer, num_videos)

        print("\nTrimming and merging...")
        trim_and_merge(duration, output_filename)

        print("\nMashup created successfully!")
        print(f"Saved inside: output/{output_filename}")

    except Exception as e:
        print("\nAn error occurred:", e)


if __name__ == "__main__":
    main()
