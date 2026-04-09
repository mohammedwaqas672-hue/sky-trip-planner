

import random
 
flights = {
    'flight101': {'from': 'bangalore', 'to': 'mumbai', 'price': 6000, 'seats': 5},
    'flight202': {'from': 'bangalore', 'to': 'goa', 'price': 5555, 'seats': 6},
    'flight303': {'from': 'bangalore', 'to': 'kerala', 'price': 4644, 'seats': 7},
    'flight404': {'from': 'bangalore', 'to': 'kolkata', 'price': 5535, 'seats': 6}
}
 
hotels = {
    'mumbai': [
        {'name': 'city palace', 'rooms': 5, 'price': 6565},
        {'name': 'taj hotel', 'rooms': 6, 'price': 5555},
        {'name': 'sea breeze', 'rooms': 4, 'price': 3000}
    ],
    'goa': [
        {'name': 'beach resort', 'rooms': 5, 'price': 6578},
        {'name': 'taj apartments', 'rooms': 8, 'price': 5567},
        {'name': 'cool towers', 'rooms': 7, 'price': 3067}
    ],
    'kerala': [
        {'name': 'green leaf', 'rooms': 7, 'price': 4657},
        {'name': 'kalyani', 'rooms': 6, 'price': 4555},
        {'name': 'unjipyram', 'rooms': 4, 'price': 2343}
    ],
    'kolkata': [
        {'name': 'city palace', 'rooms': 5, 'price': 3000},
        {'name': 'taj hotel', 'rooms': 6, 'price': 3093},
        {'name': 'sea breeze', 'rooms': 4, 'price': 5000}
    ]
}
 
users = {
    'admin': '76756'
}
 
bookings = []
 
 
def login():
    username = input('Enter your username: ')
    password = input('Enter your password: ')
    if username in users and users[username] == password:
        print('Login successful!')
        return username
    else:
        print('Sorry, incorrect password or username.')
        return None
 
 
def show_flights():
    print('\nAvailable flights:')
    for code, f in flights.items():
        print(f'  {code} | {f["from"]} -> {f["to"]} | Price: {f["price"]} | Seats: {f["seats"]}')
 
 
def book_flight(user):
    show_flights()
    flight_code = input('Enter the flight code: ').strip()
 
    if flight_code in flights and flights[flight_code]['seats'] > 0:
        flights[flight_code]['seats'] -= 1
        booking_id = 'F' + str(random.randint(10000, 999999))
        bookings.append({
            'user': user,
            'type': 'flight',
            'flight': flight_code,
            'to': flights[flight_code]['to'],
            'booking_id': booking_id
        })
        print(f'Flight booked! Your booking ID is: {booking_id}')
    else:
        print('Invalid flight code or no seats available.')
 
 
def show_hotels(city):
    if city in hotels:
        print(f'\nHotels in {city}:')
        for h in hotels[city]:
            print(f'  {h["name"]} | Rooms: {h["rooms"]} | Price: {h["price"]}')
    else:
        print('No hotels found in this city.')
 
 
def book_hotel(user):
    city = input('Enter your city: ').strip().lower()
    if city not in hotels:
        print('City not found.')
        return
 
    show_hotels(city)
    name = input('Enter hotel name: ').strip().lower()
 
    found = False
    for h in hotels[city]:
        if h['name'].lower() == name:
            if h['rooms'] > 0:
                h['rooms'] -= 1
                booking_id = 'H' + str(random.randint(1000000, 9998687))
                bookings.append({
                    'user': user,
                    'type': 'hotel',
                    'name': h['name'],
                    'city': city,
                    'booking_id': booking_id
                })
                print(f'Hotel booked! Your booking ID is: {booking_id}')
            else:
                print('No rooms available at this hotel.')
            found = True
            break
 
    if not found:
        print('Hotel not found.')
 
 
def view_bookings(user):
    print('\nYour bookings:')
    found = False
    for b in bookings:
        if b['user'] == user:
            found = True
            if b['type'] == 'flight':
                print(f'  ID: {b["booking_id"]} | Flight: {b["flight"]} | To: {b["to"]}')
            elif b['type'] == 'hotel':
                print(f'  ID: {b["booking_id"]} | Hotel: {b["name"]} | City: {b["city"]}')
    if not found:
        print('No bookings yet.')
 
 
def main():
    current_user = login()
    if not current_user:
        print('Login failed. Exiting.')
        return
 
    while True:
        print('welcome to sky trip planner')
        print('\n--- MAIN MENU ---')
        print('1. View flights from Bangalore')
        print('2. Book a flight')
        print('3. Book a hotel')
        print('4. View your bookings')
        print('5. Exit')
 
        choice = input('Enter your choice: ').strip()
 
        if not choice.isdigit():
            print('Invalid input! Please enter a number.')
            continue
 
        choice = int(choice)
 
        if choice == 1:
            show_flights()
        elif choice == 2:
            book_flight(current_user)
        elif choice == 3:
            book_hotel(current_user)
        elif choice == 4:
            view_bookings(current_user)
        elif choice == 5:
            print('Thank you for using Dynamic Trip Planner!')
            break
        else:
            print('Invalid choice. Please enter 1-5.')

main()