FREE_HOURS = 2
RATE = 7
DAILY_CAP = RATE *5

MIN_LEN = 9
MAX_LEN = MIN_LEN + 4

# calculat parking fee based on hours - input: int(hours) - output: int(fee) -197
def parking_fee(hours):
    if hours <= FREE_HOURS:
        return 0
    fee = RATE*(hours-FREE_HOURS)
    if fee > DAILY_CAP:
        fee=DAILY_CAP
    return fee

# def for check vaild code copen - input: string(text + " " + digit) - output: (bool)
def is_valid_code(code):
    if len(code) < MIN_LEN:
        return False
    if len(code) > MAX_LEN:
        return False
    if " " in code:
        return True

# for calculat discount with checking view member - input: (int) visit count - output: (int) discount  
def member_discount(visits):
    if visits > 6:
        return 10
    if visits < 6:
        return 0