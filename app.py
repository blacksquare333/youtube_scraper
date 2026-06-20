from googleapiclient.discovery import build
from dotenv import load_dotenv
from supabase import create_client
import pandas as pd
import os

load_dotenv()
API_KEY = os.getenv("YOUTUBE_API_KEY")
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY= os.getenv("SUPABASE_KEY")
supabase_client = create_client(SUPABASE_URL, SUPABASE_KEY)

youtube = build('youtube','v3',developerKey=API_KEY)

request = youtube.search().list(
    part="snippet",
    q="python tutorail",
    maxResults=10,
    type="video"
)
response = request.execute()

all_videos = []
supabase_buffer = []

for item in response['items']:
    video = {
        "title": item['snippet']['title'],
        "channel": item['snippet']['channelTitle'],
        "video_id": item['id']['videoId']
    }
    all_videos.append(video)
    supabase_buffer.append(video)

video_ids = [v['video_id'] for v in all_videos]
id_string =  ",".join(video_ids)  

stats_request = youtube.videos().list(
    part="statistics",
    id=id_string
)
stats_response = stats_request.execute()

stats_lookup = {}

for item in stats_response['items']:
  
    stats_lookup[item['id']] = int(item['statistics']['viewCount'])
for video in all_videos:
    video['view_count'] = stats_lookup.get(video['video_id'],"")
    print(video)

if supabase_buffer:
    supabase_client.table("youtube_scraper").insert(supabase_buffer).execute()
    print(f"批量导入{len(supabase_buffer)}条数据")

df = pd.DataFrame(all_videos)
df.to_excel('youtube_videos.xlsx',index=False)   