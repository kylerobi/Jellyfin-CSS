# Creates the demo library's folders and small placeholder videos (black picture, silent audio).
# Usage: python3 make_media.py /path/to/media   -> creates movies/ and shows/ under it. Needs ffmpeg.
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import NEW_MOVIES, SHOWS
OLD = [("Echoes in Blue", 2017), ("Iron Valley", 2018), ("Midnight Express Line", 2022), ("Northern Lights", 2019),
       ("Paper Kingdoms", 2023), ("Summer of Stars", 2020), ("The Quiet Harbor", 2021)]
root = sys.argv[1]; cache = os.path.join(root, '.demo-videos'); os.makedirs(cache, exist_ok=True)
def video(minutes):
    p = os.path.join(cache, f'{minutes}.mkv')
    if not os.path.exists(p):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=black:s=1920x1080:r=1/10:d={minutes * 60}',
                        '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=5.1', '-t', str(minutes * 60), '-c:v', 'libx264', '-preset', 'ultrafast',
                        '-tune', 'stillimage', '-c:a', 'aac', '-b:a', '16k', '-shortest', p], check=True)
    return p
def place(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not os.path.exists(dst): os.link(src, dst) if os.stat(src).st_dev == os.stat(os.path.dirname(dst)).st_dev else open(dst, 'wb').write(open(src, 'rb').read())
movies = OLD + [(m[0], m[1]) for m in NEW_MOVIES]
for i, (t, y) in enumerate(movies): place(video([94, 107, 118, 126, 132][i % 5]), f'{root}/movies/{t} ({y})/{t} ({y}).mkv')
for t, y, o, g, r, oc, s, seasons, eps in SHOWS:
    k = 0
    for si, n in enumerate(seasons):
        for e in range(n): place(video([41, 47, 52][k % 3]), f'{root}/shows/{t} ({y})/Season {si + 1:02d}/{t} S{si + 1:02d}E{e + 1:02d}.mkv'); k += 1
print('done')
