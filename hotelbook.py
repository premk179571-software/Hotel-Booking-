class Room:
    def __init__(self, room_id, room_type, price):
        self.room_id = room_id
        self.room_type = room_type
        self.price = price
        self.is_available = True

    def book_room(self):
        self.is_available = False

    def vacate_room(self):
        self.is_available = True


class Customer:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone


class Booking:
    def __init__(self, customer, room, days):
        self.customer = customer
        self.room = room
        self.days = days
        self.total_amount = room.price * days

    def show_details(self):
        print("\n--- Booking Details ---")
        print(f"Customer Name : {self.customer.name}")
        print(f"Phone         : {self.customer.phone}")
        print(f"Room ID       : {self.room.room_id}")
        print(f"Room Type     : {self.room.room_type}")
        print(f"Days          : {self.days}")
        print(f"Total Amount  : ₹{self.total_amount}")
        print("------------------------\n")


# Create Rooms
rooms = [
    Room(101, "Single", 1000),
    Room(102, "Double", 2000),
    Room(103, "Single", 1200),
    Room(104, "Double", 2500)
]

bookings = []


# Show available rooms
def show_available_rooms():
    print("\nAvailable Rooms:")
    found = False
    for room in rooms:
        if room.is_available:
            print(f"Room {room.room_id} | {room.room_type} | ₹{room.price}")
            found = True
    if not found:
        print("No rooms available.")


# Book a room
def book_room():
    show_available_rooms()
    room_id = int(input("Enter Room ID to book: "))

    for room in rooms:
        if room.room_id == room_id and room.is_available:
            name = input("Enter your name: ")
            phone = input("Enter your phone: ")
            days = int(input("Enter number of days: "))

            customer = Customer(name, phone)
            booking = Booking(customer, room, days)

            room.book_room()
            bookings.append(booking)

            print("\n✅ Room booked successfully!")
            booking.show_details()
            return

    print("\n❌ Room not available!")


# Cancel booking
def cancel_booking():
    room_id = int(input("Enter Room ID to cancel booking: "))

    for booking in bookings:
        if booking.room.room_id == room_id:
            booking.room.vacate_room()
            bookings.remove(booking)
            print("\n✅ Booking cancelled successfully!")
            return

    print("\n❌ Booking not found!")


# Show all bookings
def show_all_bookings():
    if not bookings:
        print("\nNo bookings found.")
        return

    for booking in bookings:
        booking.show_details()


# Main Menu
def main():
    while True:
        print("\n====== HOTEL BOOKING SYSTEM ======")
        print("1. Show Available Rooms")
        print("2. Book Room")
        print("3. Cancel Booking")
        print("4. Show All Bookings")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_available_rooms()
        elif choice == "2":
            book_room()
        elif choice == "3":
            cancel_booking()
        elif choice == "4":
            show_all_bookings()
        elif choice == "5":
            print("Thank you! 👋")
            break
        else:
            print("Invalid choice! Try again.")


# Run program
if __name__ == "__main__":
    main()