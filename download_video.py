from yt_dlp import YoutubeDL

url = input("Enter YouTube URL: ")
ydl_opts = {
    'outtmpl': 'videos/video.%(ext)s',
    'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
    'merge_output_format': 'mp4'
}
with YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

print("Download Complete")