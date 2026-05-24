liked_songs={
    'Night we Met':'Lord Huran',
    'Mast Mast do nain':'Lata Mangeshkar',
    'Stay':'Justin Biber'}

def write_liked_songs_to_file(liked_songs,python):
    with open(python,'w') as file:
        file.write("Liked Songs:\n")
        for song,artist in liked_songs.items():
            file.write(f"{song} by {artist}\n")
    print(f"Successfully Added liked songs to {python}")

write_liked_songs_to_file(liked_songs,"python.txt")


