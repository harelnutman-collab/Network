#git link - https://github.com/harelnutman-collab/Network
import os

def check_legal_ip(ip):
    """
    the func check if the ip is legal(any number between 0 - 255)
    :param ip: the ip to check
    :return: True if legal, else False
    """
    one = two = three = four = -1
    valid = True
    if not isinstance(ip, str): # check if ip is str
        valid = False

    if valid:
        parts = ip.split(".") # if there is no "." parts get only ""
        if len(parts) == 4:
            try:
                one = int(parts[0])
                two = int(parts[1])
                three = int(parts[2])
                four = int(parts[3])
            except Exception as e:
                print(f"not valid ip - {str(e)}")
                valid = False
        else:
            valid = False

    if valid:
        if not(0 <= one <= 255 and 0 <= two <= 255 and 0 <= three <= 255 and 0 <= four <= 255):
            valid = False
    return valid

def mask_and_find_interface(ip):
    """
    the func get ip, do & with him and the network mask and try to find the interface if its not the same move to the next raw
    :param ip: the ip to check on
    :return: None
    """
    raw =  len(lines) - 1  # the pointer to the list start every time from the bottom
    parts_ip = ip.split(".")
    one_ip = int(parts_ip[0])
    two_ip = int(parts_ip[1])
    three_ip = int(parts_ip[2])
    four_ip = int(parts_ip[3])
    while raw >= 0:
        if one_ip & int(lines[raw].split()[1].split(".")[0]) == int(
                lines[raw].split()[0].split(".")[0]) and two_ip & int(lines[raw].split()[1].split(".")[1]) == int(
                lines[raw].split()[0].split(".")[1]) and three_ip & int(lines[raw].split()[1].split(".")[2]) == int(
                lines[raw].split()[0].split(".")[2]) and four_ip & int(lines[raw].split()[1].split(".")[3]) == int(
                lines[raw].split()[0].split(".")[3]):
            print(lines[raw].split()[2])  # print the interface
            break
        else:
            raw -= 1  # if the ip didn't match go to the next line (one line up)

if os.path.exists("route_table"):
    #open the txt and read it into list by the lines
    with open("route_table", "r") as f:
        lines = f.read().splitlines()

    while True:
        ip = input("enter ip: ")
        if check_legal_ip(ip):
            mask_and_find_interface(ip)
        else:
            print("not legal ip!!! try again ")






