from telethon import TelegramClient
from config import BOT_TOKEN, API_ID,API_HASH,ADMIN_ID
from yt_dlp import YoutubeDL

client = TelegramClient("userbot",API_ID,API_HASH)


async def upload_movie(url):

    

    ydl_opts= {
        'format': 'best',
        'outtmpl': '%(title)s.%(ext)s',
        'merge_output_format': 'mp4',
        'quiet': False,
        'ignoreerrors': False,
        'cookiefile': 'D:/cooding/test/ytcookie.txt',
        'no_warnings': True,
    }
    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        video_path = ydl.prepare_filename(info)

    message = await client.send_file(ADMIN_ID,video_path,caption="movie uploaded!")

    return message