from functioning import Movie,BookingSystem
m1=Movie("avengers",400,150)
m2=Movie("Krish",250,100)
m3=Movie("Dhurander",350,200)
system=BookingSystem()
system.add_movie(m1)
system.add_movie(m2)
system.add_movie(m3)

print("WELCOME TO THE TICKET BOOKING SYSTEM")
while True:
    option=int(input("1. Show Movie Details\n2. Book tickets\n Choose 1 or 2:"))

    if option==1:
        system.show_details()
    elif option==2:
        system.show_movie_name()
        movie_choice=int(input("Enter 1,2 or 3: "))
        required_seats=int(input("Enter the Required seats: "))
        system.booking_details(movie_choice,required_seats)
    else:
        print("Invalid input!")

        
