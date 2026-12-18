"""Upload a rendered video + thumbnail + Shorts to one YouTube channel.
usage: python3 youtube/upload.py <video_dir>     (needs <video_dir>/meta.json and the render outputs)
Secrets (env): YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN_<CHANNEL> (CHANNEL upper-case, from meta.json "channel").
Videos from an unaudited API project are forced to PRIVATE by YouTube regardless of the privacy set here."""
import os, sys, json, glob
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

d = sys.argv[1]
meta = json.load(open(os.path.join(d, 'meta.json')))
ch = meta.get('channel', 'denmark').upper()
tok = os.environ.get(f'YT_REFRESH_TOKEN_{ch}')
if not (tok and os.environ.get('YT_CLIENT_ID') and os.environ.get('YT_CLIENT_SECRET')):
    print(f'Upload skipped: missing YouTube secrets for channel {ch}'); sys.exit(0)
cred = Credentials(None, refresh_token=tok, token_uri='https://oauth2.googleapis.com/token',
                   client_id=os.environ['YT_CLIENT_ID'], client_secret=os.environ['YT_CLIENT_SECRET'],
                   scopes=['https://www.googleapis.com/auth/youtube.upload'])
yt = build('youtube', 'v3', credentials=cred)
privacy = meta.get('privacy', 'public')

def up(path, title, desc, tags, thumb=None):
    body = {'snippet': {'title': title[:100], 'description': desc[:4900], 'tags': tags, 'categoryId': meta.get('category', '27')},
            'status': {'privacyStatus': privacy, 'selfDeclaredMadeForKids': False}}
    req = yt.videos().insert(part='snippet,status', body=body, media_body=MediaFileUpload(path, chunksize=8 * 1024 * 1024, resumable=True))
    r = None
    while r is None:
        st, r = req.next_chunk()
        if st: print(f'  {int(st.progress() * 100)}%')
    print('uploaded', r['id'], title)
    if thumb and os.path.exists(thumb):
        try: yt.thumbnails().set(videoId=r['id'], media_body=MediaFileUpload(thumb)).execute()
        except Exception as e: print('thumbnail failed:', e)
    return r['id']

thumbs = glob.glob(os.path.join(d, 'Thumbnail*.jpg'))
up(os.path.join(d, 'video.mp4'), meta['title'], meta['description'], meta.get('tags', []), thumbs[0] if thumbs else None)
shorts = sorted(glob.glob(os.path.join(d, 'shorts', '*.mp4')))
for f, s in zip(shorts, meta.get('shorts', [])):
    up(f, s['title'] if '#Shorts' in s['title'] else s['title'] + ' #Shorts', s.get('description', '') + '\n#Shorts', meta.get('tags', []))
