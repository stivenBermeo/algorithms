from mutagen.id3 import ID3, TIT2, TPE1, TALB, APIC
from pathlib import Path 

path = "../music_sample/"

scans = ["A Man Without Love [o0WWaA3oFa4].mp3"]


for i in range (0, len(scans)):
    file_name = scans[i]
    title = "A Man Without Love"
    album = title
    artist = "Engelbert Humperdinck"
    image_path = f"%smanwoluvcover.jpg" % path
    song_path = f"%s%s" % (path, file_name)
    new_file_name = f"%s.mp3" % title
    new_song_path = f"%s%s" % (path, new_file_name)
    audio = ID3(song_path)

    # Replace or add frames
    audio["TIT2"] = TIT2(encoding=3, text=title)
    audio["TPE1"] = TPE1(encoding=3, text=artist)
    audio["TALB"] = TALB(encoding=3, text=album)

    # Add album art
    with open(image_path, "rb") as albumart:
        audio["APIC"] = APIC(
            encoding=3,         # UTF-8
            mime="image/jpeg",  # or "image/png"
            type=3,             # 3 = cover front
            desc="Cover",
            data=albumart.read()
        )
    audio.save()

    file = Path(song_path)
    file.rename(new_song_path)
