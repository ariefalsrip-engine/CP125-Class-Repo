# Lab 03 Exercise 3: Cinema Seat Finder
def has_adjacent_steps(list_seats):
    for i in range(list_seats):
        if list_seats[i] and list_seats[i + 1]:
            