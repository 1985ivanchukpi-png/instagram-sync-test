import requests
from django.conf import settings

class InstagramClient:
    BASE_URL = "https://graph.facebook.com/v18.0"

    def __init__(self):
        self.access_token = settings.INSTAGRAM_ACCESS_TOKEN

    def get_user_media(self):
        url = f"{self.BASE_URL}/me/media"
        params = {
            'fields': 'id,caption,media_type,media_url,permalink,timestamp',
            'access_token': self.access_token
        }
        all_media = []
        while url:
            resp = requests.get(url, params=params if 'access_token' not in url else {})
            if resp.status_code != 200:
                break
            data = resp.json()
            all_media.extend(data.get('data', []))
            url = data.get('paging', {}).get('next')
            params = {}
        return all_media

    def post_comment(self, media_id, text):
        url = f"{self.BASE_URL}/{media_id}/comments"
        payload = {
            'message': text,
            'access_token': self.access_token
        }
        return requests.post(url, data=payload)
