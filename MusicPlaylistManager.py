name=input("PLEASE ENTER YOUR NAME: ")
print("HELLO!",name,"\nWelcome to the world of music.")
print("1-Create your own personalized playlist\n2-View your playlist\n3-Search for a song in your playlist\n4-Remove any song from your playlist\n5-Check out your favourite songs playlist\n6-Music only for you\n")
choice=int(input("What would you like to do today(enter option number): "))
if choice==1:
    play_name=input("What would you name your playlist???\n")
    print("="*20)
    print("Playlist ",play_name,"created 😁")
    print("Let's add some songs in the playlist")
    print("="*20)
    item=int(input("How many number of songs would you like to enter?\n"))
    i=0
    while i<item:
        song=input("Enter Name Of The Song: ")
        with open("playlist.txt","a")as f:
         f.write("playlist Name: "+play_name+"\n")
         f.write(song+"\n")
        i+=1
    print("Total number of songs added in your playlist are:",i)
    print("Songs added.......")
elif choice==2:
   with open("playlist.txt","r")as f:
      data=f.read()
      print(data)
elif choice==3:
   n=input("Enter song you want to search for: ")
   search=n
   with open("playlist.txt","r")as f:
      data=f.read()
      if data.find(n)!=-1:
         print("SONG FOUND")
      else:
         print("OOPS",name,"SONG NOT FOUND")
        
elif choice==4:
    remove=input("Enter song name you want to remove: ")
    with open("playlist.txt", "r") as f:
        data=f.read()
    new_data=data.replace(remove + "\n", "")
    with open("playlist.txt", "w") as f:
        f.write(new_data)
    print("Song removed successfully!")     
elif choice==5:
   fav_name=input("What would you name your Favourite playlist???\n")
   print("Let's add some songs in the playlist")
   print("="*20)
   item=int(input("How many number of songs would you like to enter?\n"))
   i=0
   while i<item:
        song=input("Enter Name Of The Song: ")
        with open("playlist.txt","a")as f:
         f.write("playlist Name: "+fav_name+"\n")
         f.write(song+"\n")
        i+=1
   print("Total number of songs added in your playlist are:",i)
   print("Songs added.......")
   
       