import sys

def check_eligibility(held, attended):
    percent = (attended / held) * 100
    return "Eligible" if percent >= 75 else "Not Eligible"

if __name__ == "__main__":
    if len(sys.argv) == 3:
        held = int(sys.argv[1])
        attended = int(sys.argv[2])
    else:
        held, attended = 100, 80
    print(check_eligibility(held, attended))