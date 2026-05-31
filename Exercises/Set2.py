#Create a set of your favourite movies.
#Ask the user to enter a movie name.
#Check if it's in your favourites or not.

movies = {"Ohmshanthioshana", "Sarvammaya", "Vazha2", "Drishyam1", "Drishyam2"}
m = input("ENTER A MOVIE NAME: ")

if m.lower() in {movie.lower() for movie in movies}:#Everything converted to lowercase just for comparison — the original set stays unchanged.
    print("Yes! It's in your favourites! 🎬")
else:
    print("Not in your favourites!")
