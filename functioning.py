class Movie:
    def __init__(self,name,price,seats_available):
        self.name=name
        self.price=price
        self.seats_available=seats_available

class BookingSystem:
    def __init__(self):
        self.all_movies=[]
       

    def add_movie(self,movie):
        self.all_movies.append(movie)
        
    def show_details(self):
        for index,movie in enumerate(self.all_movies):
            print(f"{index+1}. Movie: {movie.name} | Price: {movie.price} | Seats: {movie.seats_available}")

    def show_movie_name(self):
        for index,movie in enumerate(self.all_movies):
            print(f"{index+1}. Movie: {movie.name}")

    def booking_details(self,movie_index,seats):
        movie=self.all_movies[movie_index-1]

        if movie.seats_available<seats:
            print("Not Enough Seats Available")
        else:
            print(f"Total Amount to pay: {movie.price*seats}")
            movie.seats_available-=seats