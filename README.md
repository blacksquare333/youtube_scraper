# YouTube Video Scraper

A scraper that uses the official YouTube Data API to collect video data, merges in view counts from a second API call, stores the results in a Supabase database, and exports them to Excel.

## 🧑‍💻 Tech Stack

- Python
- YouTube Data API v3
- Supabase
- Pandas

## ✨ Features

- Searches YouTube videos by keyword and extracts title, channel name, and video ID
- Makes a second API call to fetch view counts for those videos
- Merges the two datasets using `video_id` as the matching key
- Stores data in a Supabase database
- Exports results to an Excel file

## 🔧 Setup

1. Clone the repository:

git clone https://github.com/yourusername/youtube-scraper.git

cd youtube-scraper

2. Install dependencies:

pip install -r requirements.txt

3. Create a `.env` file in the project root:

SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
YOUTUBE_API_KEY=your_youtube_api_key

4. Create a table named `youtube_scraper` in your Supabase project with columns: `title`, `channel`, `video_id`, `view_count`

5. Run the scraper:

python3 app.py