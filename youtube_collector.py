import os
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import json
from datetime import datetime

GOOGLE_API_KEY = "GOOGLE_API_KEY"
CHANNEL_ID = "UCGcA8N5I896cVz6l4q1grmg" # Team Carai Channel

def get_youtube_service(api_key):
    return build('youtube', 'v3', developerKey=api_key)

def get_channel_uploads_playlist_id(youtube, channel_id):
    try:
        request = youtube.channels().list(
            part='contentDetails',
            id=channel_id
        )
        response = request.execute()
        
        if response['items']:
            uploads_playlist_id = response['items'][0]['contentDetails']['relatedPlaylists']['uploads']
            return uploads_playlist_id
        else:
            print(f"Canal não encontrado: {channel_id}")
            return None
    except HttpError as e:
        print(f"Erro ao buscar canal: {e}")
        return None

def get_all_videos_from_playlist(youtube, playlist_id):
    videos = []
    next_page_token = None
    
    while True:
        try:
            request = youtube.playlistItems().list(
                part='snippet,contentDetails',
                playlistId=playlist_id,
                maxResults=50,
                pageToken=next_page_token
            )
            response = request.execute()
            
            for item in response['items']:
                video_data = {
                    'video_id': item['contentDetails']['videoId'],
                    'title': item['snippet']['title'],
                    'description': item['snippet']['description'],
                    'published_at': item['snippet']['publishedAt'],
                    'thumbnail_url': item['snippet']['thumbnails']['default']['url'],
                    'video_url': f"https://www.youtube.com/watch?v={item['contentDetails']['videoId']}"
                }
                videos.append(video_data)
            
            next_page_token = response.get('nextPageToken')
            if not next_page_token:
                break
                
        except HttpError as e:
            print(f"Erro ao buscar vídeos: {e}")
            break
    
    return videos

def get_video_statistics(youtube, video_ids):
    try:
        request = youtube.videos().list(
            part='statistics,contentDetails',
            id=','.join(video_ids)
        )
        response = request.execute()
        
        stats = {}
        for item in response['items']:
            video_id = item['id']
            stats[video_id] = {
                'view_count': item['statistics'].get('viewCount', '0'),
                'like_count': item['statistics'].get('likeCount', '0'),
                'comment_count': item['statistics'].get('commentCount', '0'),
                'duration': item['contentDetails']['duration']
            }
        return stats
    except HttpError as e:
        print(f"Erro ao buscar estatísticas: {e}")
        return {}

def save_videos_to_json(videos, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(videos, f, ensure_ascii=False, indent=2)
    print(f"Dados salvos em: {filename}")

def main():
    if GOOGLE_API_KEY == "YOUR_GOOGLE_API_KEY_HERE":
        print("Por favor, configure sua chave da API do Google na variável GOOGLE_API_KEY")
        return
    
    if CHANNEL_ID == "YOUR_CHANNEL_ID_HERE":
        print("Por favor, configure o ID do canal na variável CHANNEL_ID")
        return
    
    youtube = get_youtube_service(GOOGLE_API_KEY)
    
    print(f"Buscando vídeos do canal: {CHANNEL_ID}")
    
    uploads_playlist_id = get_channel_uploads_playlist_id(youtube, CHANNEL_ID)
    if not uploads_playlist_id:
        return
    
    print("Coletando lista de vídeos...")
    videos = get_all_videos_from_playlist(youtube, uploads_playlist_id)
    
    if not videos:
        print("Nenhum vídeo encontrado.")
        return
    
    print(f"Encontrados {len(videos)} vídeos. Coletando estatísticas...")
    
    video_ids = [video['video_id'] for video in videos]
    batch_size = 50
    
    for i in range(0, len(video_ids), batch_size):
        batch_ids = video_ids[i:i + batch_size]
        stats = get_video_statistics(youtube, batch_ids)
        
        for video in videos:
            if video['video_id'] in stats:
                video.update(stats[video['video_id']])
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"canal_videos_{timestamp}.json"
    save_videos_to_json(videos, filename)
    
    print(f"\nResumo:")
    print(f"Total de vídeos coletados: {len(videos)}")
    print(f"Primeiro vídeo: {videos[-1]['title'] if videos else 'N/A'}")
    print(f"Último vídeo: {videos[0]['title'] if videos else 'N/A'}")

if __name__ == "__main__":
    main()
