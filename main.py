
class Room:
    def __init__(self, description, north, south, east, west, stairs):
        self.description = description
        self.north = north
        self.south = south
        self.east = east
        self.west = west
        self.stairs = stairs



def main():

    main_floor_room_list = []
    upper_floor_room_list = []
    lower_floor_room_list = []
    attic_room_list = []
    outdoor_room_list = []

    floor_list = [main_floor_room_list, upper_floor_room_list, lower_floor_room_list, attic_room_list, outdoor_room_list]

# main floor rooms
    porch = Room("da porch", None, 1, None, None, None)

    main_floor_room_list.append(porch)

    entry_way = Room("entryway", 0, 2, None, 7, None )

    main_floor_room_list.append(entry_way)

    living_room = Room("living", 1, 4, 3, 5, 1)

    main_floor_room_list.append(living_room)

    down_stairs = Room("downstairs", 2, None, None, None, 2)

    main_floor_room_list.append(down_stairs)

    half_bath = Room("1/2 bath", 2, None, None, 8, None)

    main_floor_room_list.append(half_bath)

    mud_room = Room("mudroom w out door", 6, 8, 2, None, 1)

    main_floor_room_list.append(mud_room)

    kitchen = Room("kitchen", 7, 5, None, None, None)

    main_floor_room_list.append(kitchen)

    dinning = Room("Dinning", None, 6, 1, None, None)

    main_floor_room_list.append(dinning)

    study = Room("cute study", 5,None, 4, None, None)

    main_floor_room_list.append(study)

#upstairs rooms
    up_landing = Room("upper floor", None, None, None, None, 0)

    upper_floor_room_list.append(up_landing)

#basment rooms
    down_landing = Room("basemnt", None,None,None, None, 0)

    lower_floor_room_list.append(down_landing)

    done = False

    current_floor = 0
    current_room = 0
    while not done:
        floor = floor_list[current_floor]
        room = floor[current_room]

        print("floor", current_floor)

        print(room.description)
        if room.stairs is not None:
            print("stairs")

        action = input("what do?")

        if action.lower() == "n" or action.lower() == "north":
            if room.north is None:
                print('not allowed')
            else:
                current_room = room.north

        if action.lower() == 's' or action.lower() == 'south':
            if room.south is None:
                print('not allowed', room.south)
            else:
                current_room = room.south

        if action.lower() == 'e' or action.lower() =='east':
            if room.east == None:
                print('not allowed')
            else:
                current_room = room.east

        if action.lower() == 'w' or action.lower() == 'west':
            if room.west == None:
                print('not allowed')
            else:
                current_room = room.west

        if action.lower() == 'st' and room.stairs is not None:
            current_room = 0
            current_floor = room.stairs

        if action.lower() == "q" or action.lower() == "quit":
            print("goodbye")
            done = True

main()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
