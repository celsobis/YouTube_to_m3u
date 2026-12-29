import re
import urllib.request

CAMERAS = [
    # Schooners (Flórida)
    ("Schooners Beach Cam", "Schooners", "https://schooners.com"),
    ("Schooners Sunset Cam", "Schooners", "https://schooners.com"),
    ("Schooners Hill Bar Cam", "Schooners", "https://schooners.com"),

    # WRAL (Carolina do Norte)
    ("WRAL Azalea Gardens", "Carolina do Norte", "https://wralgardens.com"),
    ("Clinton NC Ao Vivo", "Carolina do Norte", "https://wral.com"),
    ("Centro de Goldsboro NC", "Carolina do Norte", "https://wral.com"),
    ("Centro de Louisburg NC", "Carolina do Norte", "https://wral.com"),

    # Brasil e Montanhas EUA
    ("Campos do Jordao - Vila Jaguaribe", "Brasil", "https://netcampos.com"),
    ("Campos do Jordao - SP 123 KM 33", "Brasil", "https://netcampos.com"),
    ("Mt Princeton Infinity Pool (Colorado)", "EUA", "https://mtprinceton.com"),
    ("Bryson City Train Depot (NC)", "Carolina do Norte", "https://explorebrysoncity.com"),
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def buscar_m3u8(url):
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        html = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", errors="ignore")
        
        links = re.findall(r'https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*', html)
        if links:
            return links[0]
            
        iframes = re.findall(r'<iframe[^>]+src=["\'](https?://[^"\']+)["\']', html, re.IGNORECASE)
        for iframe_url in iframes:
            req_if = urllib.request.Request(iframe_url, headers=HEADERS)
            html_if = urllib.request.urlopen(req_if, timeout=15).read().decode("utf-8", errors="ignore")
            links_if = re.findall(r'https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*', html_if)
            if links_if:
                return links_if[0]
    except Exception as e:
        print(f"Erro ao ler {url}: {e}")
    return None

with open("outras_cameras.m3u", "w", encoding="utf-8") as f:
    f.write("#EXTM3U\n")
    for nome, grupo, page_url in CAMERAS:
        stream_url = buscar_m3u8(page_url)
        if stream_url:
            f.write(f'#EXTINF:-1 group-title="{grupo}", {nome}\n{stream_url}\n')
        else:
            print(f"Nao extraido (protegido/offline): {nome}")
