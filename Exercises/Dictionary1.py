movie={
    "title": "vazha",
    "director": "Savin SA",
    "Year":2026,
    "rating":9
}
for key,value in movie.items():
    print(f"{key} : {value}")
movie["rating"]=10
print(list(movie.items()))

