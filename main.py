import os
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=os.getenv("SPOTIPY_CLIENT_ID"),
    client_secret=os.getenv("SPOTIPY_CLIENT_SECRET"),
    redirect_uri = os.getenv("SPOTIPY_REDIRECT_URI"),
    scope="user-library-read"
))

user = sp.current_user()
print(f"Hejka! Połączyłam się ze Spotify jako: {user['display_name']}")

def get_track_vibe(track_link):
    # Wyciągamy ID utworu z linku
    track_id = track_link.split('/')[-1].split('?')[0]

    # Pobieramy cechy audio
    features = sp.audio_features(track_id)

    if features:
        f = features[0]
        print(f"\n--- Vibe Twojego utworu ---")
        print(f"Taneczność (Danceability): {f['danceability']}")
        print(f"Energia (Energy): {f['energy']}")
        print(f"Pozytywność (Valence): {f['valence']}")
        print(f"Tempo: {f['tempo']} BPM")
    else:
        print("Coś poszło nie tak przy pobieraniu danych.")


# Wklej tutaj link do piosenki ze Spotify:
link = "TUTAJ_WKLEJ_LINK"
get_track_vibe(link)
