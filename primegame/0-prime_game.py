#!/usr/bin/python3
"""prime game"""


def is_prime(n: int) -> bool:
    """check if is prime number

    Args:
        n (int): num to check

    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6

    return True


def isWinner(x, nums):
    """check is maria or ben wins based of game input

    Args:
        x (_type_): rounds to play
        nums (_type_): what the range of numbers are each round
    """
    Ben = 0
    Maria = 0
    for i in range(x):
        prime_nums = []
        for num in range(nums[i]+1):
            if is_prime(num):
                prime_nums.append(num)
        if len(prime_nums) == 0 or len(prime_nums) % 2 == 0:
            Ben += 1
        else:
            Maria += 1
    if Ben > Maria:
        return "Ben"
    elif Maria > Ben:
        return "Maria"
    else:
        return None


if __name__ == "__main__":
    print("Winner: {}".format(isWinner(10, [5, 5, 5, 5, 5, 2, 2, 2, 2, 2])))
