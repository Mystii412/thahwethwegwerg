movies = ['big fish', 'star wars', 'henry']
print(movies)
print(movies[1])
print(movies[1:])
for mov in movies:
    print(mov)

for i in range(len(movies)):
    print(movies[i])
    i+=1

movies[0] = 'back to the future'
print(movies)

movies.append('minecraft movie')

#sets arent indexed /not ordered and dont have dupes