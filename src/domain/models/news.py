from datetime import datetime

class News:
    def __init__(self, source, title, url):
        self.source = source
        self.title = title
        self.url = url
        self.collected_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
