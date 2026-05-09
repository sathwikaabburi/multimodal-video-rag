import ffmpeg

input_video = "videos/video.mp4"
output_audio = "audio/audio.wav"

ffmpeg.input(input_video).output(output_audio).run()

print("Audio Extracted")