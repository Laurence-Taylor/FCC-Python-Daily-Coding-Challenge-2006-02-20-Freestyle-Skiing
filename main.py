def is_valid_trick(trick_name):
    # Declare tuple Misty with valids words
    misty_tuple = ('Ghost', 'Thunder', 'Solar', 'Sky', 'Phantom', 'Frozen', 'Polar')
    # Declare tuple Twister with valids words
    twister_tuple = ('Icequake', 'Avalanche', 'Vortex', 'Snowstorm', 'Frostbite', 'Blizzard', 'Shadow')
    # separate words in trick_name
    trick_name = trick_name.split()
    # verify conditions and return valid answer
    if trick_name[0] in misty_tuple and trick_name[1] in twister_tuple:return True
    else: return False

if __name__ == '__main__':
    print(is_valid_trick("Polar Vortex"))
    print('---------------------')
    print(is_valid_trick("Solar Icequake"))
    print('---------------------')
    print(is_valid_trick("Thunder Blizzard"))
    print('---------------------')
    print(is_valid_trick("Phantom Frostbite"))
    print('---------------------')
    print(is_valid_trick("Ghost Avalanche"))
    print('---------------------')
    print(is_valid_trick("Snowstorm Shadow"))
    print('---------------------')
    print(is_valid_trick("Solar Sky"))