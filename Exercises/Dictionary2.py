diary={
    "name":"Devika",
    "age":23,
    "city":"Pathanamthitta",
    "fav food":"Mandhi"
}
for key,value in diary.items():
    print(f"{key} :{value}")
diary["hobby"]="Playing"
diary["age"]=24
del diary["fav food"]
for key,value in diary.items():
    print(f"{key} :{value}")
