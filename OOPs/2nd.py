# Movie proj-
class Movie:

  # constructor 
    def __init__(self,movie_name: str , total_seats: int , ticket_price:int )-> None:
        self.movie_name= movie_name
        self.total_seats=total_seats
        self.ticket_price=ticket_price
        self.booked_seats= 0


    def book_ticket(self,num_tickets:int) -> None:
        if num_tickets> (self.total_seats -self.booked_seats):
            print("Sorry!! not enough seats are available")
        else:

            self.booked_seats+=num_tickets
            self.total_seats-=num_tickets
            print("Your ticket is booked!")
            print(f"Total Price = {self.ticket_price * num_tickets}")



    def show_status(self) -> None:

        seats_available= self.total_seats - self.booked_seats 
        print(f"Movie name : {self.movie_name} ")
        print(f"Total seats available : {seats_available}")
        print(f" Total booked = {self.booked_seats}")


movie=Movie("Ishqe",100,299)
movie.show_status()
movie.book_ticket(19)

