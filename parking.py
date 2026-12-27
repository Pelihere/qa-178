FREE_HOURS = 2
RATE = 8
DAILY_CAP = RATE * 5 #40
MIN_LEN = 9
MAX_LEN = MIN_LEN + 4 #13

def parking_fee(hours):
    """calculate the amount of fee base on the spended time on the parking spot [178]
       input is hours that driver spent on the parking lot
       output is the fee
    """
    if hours <= FREE_HOURS :
        return 0
    fee = RATE * (hours - FREE_HOURS)
    if fee > DAILY_CAP:
        fee = DAILY_CAP
    return fee

def is_valid_code(code):
    """
        check if the driver code is valid or not base on the rules
        input is drive code
        output is True or False
    """
    if len(code) < MIN_LEN:
        return False
    if len(code) > MAX_LEN:
        return False
    return True


def member_discount(visits) :
    """
        check for discount 
        input is times that driver visited the parking lot
    """
    if visits >= 6 :
        return 10
    else : return 0