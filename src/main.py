from constants import UNDER_20, TENS, ABOVE_100

def number_to_word(num: int) -> str:
    """
    Function converts an integer into words.

    :param int num: The number to be converted to words.
    :return: The word representation of the number.
    :rtype: str
    """
    if num < 20:
        return UNDER_20[num]
    
    elif num < 100:
        number = num // 10
        if num % 10 == 0:
            return TENS[number]
        
        return TENS[number] + " " + UNDER_20[num % 10]
    
    pivot = max([key for key in ABOVE_100 if key <= num])

    p1 = number_to_word(num // pivot)
    p2 = ABOVE_100[pivot] 
    if num % pivot == 0:
        return f"{p1} {p2}"
    
    return f"{p1} {p2} {number_to_word(num % pivot)}"


if __name__ == "__main__":
    num = int(input("Enter a Number: "))
    if num >= 0 and num <= 999_999_999_999:
        print(number_to_word(num))
    else:
        print("Number out of range")
