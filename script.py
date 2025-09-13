import os
import yt_dlp

tweet_urls = [
    "https://x.com/i/status/1966548764774330793",
    # "https://x.com/i/status/1966761729062232316",
    # "https://x.com/i/status/1966459440174931968",
    # "https://x.com/i/status/1966395091280605618"
]

output_folder = "/Users/minhaj/Documents/twitter-video-downloader/output"
os.makedirs(output_folder, exist_ok=True)

ydl_opts = {
    "outtmpl": os.path.join(output_folder, "%(id)s.%(ext)s"),
    "merge_output_format": "mp4",
    "quiet": False,
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    for url in tweet_urls:
        fixed_url = url.replace("x.com", "twitter.com")
        print(f"⬇️ Downloading: {fixed_url}")
        try:
            ydl.download([fixed_url])
        except Exception as e:
            print(f"❌ Failed: {fixed_url}\n{e}")
