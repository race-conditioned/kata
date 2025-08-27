# Kata 055: Debugging practice with nvim-dap

def buggy_sum(numbers):
    total = 0
    for n in numbers:
        # BUG: accidentally subtracting instead of adding
        total -= n
    return total

def main():
    nums = [1, 2, 3, 4, 5]
    result = buggy_sum(nums)
    print("Sum of numbers:", result)

if __name__ == "__main__":
    main()
