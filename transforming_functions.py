#Using reduce(),filter(),map()
# List of songs with their durations (in minutes)
from functools import reduce
playlist = [('What Was I Made For?', 3.42), ('Just Like That', 5.05), ('Song 3', 6.8), 
            ('Leave The Door Open', 4.02), ('I Can\'t Breath', 4.47), ('Bad Guy', 3.14)]
#using filter()
def duration(song):
    return song[1]>5.00

long_songs=filter(duration,playlist)
print(list(long_songs))

#using map
def min_to_sec(x):
    return x[1]*60

duration_in_seconds=map(min_to_sec,playlist)
print(list(duration_in_seconds))

#using reduce
def total_time(total,song):
    return total+song[1]

playtime_of_playlist=reduce(total_time,playlist,0)
print("Playtime of the playlist is:",playtime_of_playlist)