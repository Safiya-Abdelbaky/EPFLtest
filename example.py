songs=["Rhiannon","Gloria","Mickey","walada"]
songs.sort()
print(songs[0])
print(songs[1])
print(songs[2])
print(songs[3])

songs.append("wendjak")
size=len (songs)
print("There are " +str(size)+ " songs in the array")
songs.pop(2)
print(songs)
print(len(songs))