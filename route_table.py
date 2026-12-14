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


with open("route_table", "r") as f:
    lines = f.read().splitlines()


while True:
    ip = input("enter ip: ")
    if check_legal_ip(ip):









