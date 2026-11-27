import sys
import xbmcgui
import xbmcplugin

HANDLE = int(sys.argv[1])

PELICULAS = [
    {
        "titulo": "Big Buck Bunny (Ejemplo)",
        "url": "https://googleapis.com",
        "poster": "https://wikimedia.org"
    },
    {
        "titulo": "Sintel (Ejemplo)",
        "url": "https://googleapis.com",
        "poster": "https://wikimedia.org"
    }
]

def listar_peliculas():
    for peli in PELICULAS:
        item = xbmcgui.ListItem(label=peli["titulo"])
        item.setArt({"poster": peli["poster"], "thumb": peli["poster"]})
        item.setInfo("video", {"title": peli["titulo"], "mediatype": "movie"})
        item.setProperty("IsPlayable", "true")
        xbmcplugin.addDirectoryItem(handle=HANDLE, url=peli["url"], listitem=item, isFolder=False)
    xbmcplugin.endOfDirectory(HANDLE)

if __name__ == "__main__":
    listar_peliculas()
