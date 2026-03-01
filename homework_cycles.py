# 1. Counting the number of days it takes to save up for a phone
# 2. Fibonacci sequence
# 3. Sum of all numbers in a list, as well as the minimum and maximum elements
# 4. Problem of checking unique numbers
# 5. Binary search algorithm
# 6. Binary search algorithm on a shifted list of sorted numbers
# 7. Sum of elements in the side diagonal of a matrix
# 8. Counting vowels and consonants
# 9. Problem of finding perfect numbers up to N
# 10. Checking whether N is an Armstrong number
# 11. Arithmetic operations with an even number and counting steps
import random
is_continue = True
while is_continue:
    print("Our tasks:\n"
          "1 - Counting the number of days it takes to save up for a phone\n"
          "2 - Fibonacci sequence\n"
          "3 - Sum of all numbers in a list, as well as the minimum and maximum elements\n"
          "4 - Problem of checking unique numbers\n"
          "5 - Binary search algorithm\n"
          "6 - Binary search algorithm on a shifted list of sorted numbers\n"
          "7 - Sum of elements in the side diagonal of a matrix\n"
          "8 - Counting vowels and consonants\n"
          "9 - Problem of finding perfect numbers up to N\n"
          "10 - Checking whether N is an Armstrong number\n"
          "11 - Arithmetic operations with an even number and counting steps\n"
          "12 - exit")

    chosen_task = input("Select a number: ")

    if chosen_task == "1":
        cost_of_phone = input("Enter the phone price in rubles: ")
        save_money = input("Enter how much money you will save: ")

        if cost_of_phone.isdigit() or ((cost_of_phone.count('.') == 1)
                                       and cost_of_phone.split('.')[0].isdigit()
                                       and cost_of_phone.split('.')[1].isdigit()):
            cost_of_phone1 = float(cost_of_phone)

            if save_money.isdigit() or ((save_money.count('.') == 1)
                                        and save_money.split('.')[0].isdigit()
                                        and save_money.split('.')[1].isdigit()):
                save_money1 = float(save_money)
                weekday_list = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
                enter_weekday = input("Enter starting day of the week (Monday-Sunday): ")

                if enter_weekday in weekday_list:
                    day_index = weekday_list.index(enter_weekday)
                    total = 0
                    days_passed = 0

                    while total < cost_of_phone1:
                        days_passed += 1
                        if day_index != 6:  # Not Sunday
                            total += save_money1
                        day_index = (day_index + 1) % 7

                    print(f"Masha will save up {cost_of_phone1} rubles in {days_passed} days")
                else:
                    print("Error: Please enter a valid day of the week (Monday-Sunday)")
            else:
                print("Error: Please enter a valid number for savings")
        else:
            print("Error: Please enter a valid number for phone price")

    if chosen_task == "2":
        limit = input("How many Fibonacci numbers should I print? ")
        if limit.isdigit():
            limit = int(limit)
            fib_list = [1, 1]

            while len(fib_list) < limit:
                fib_list.append(fib_list[-1] + fib_list[-2])

            print(f"First {limit} Fibonacci numbers: {fib_list}")
        else:
            print("Please enter a valid number")

    if chosen_task == "3":
        numbers = list(map(int, input("Enter numbers separated by space: ").split()))
        total = 0

        if numbers:
            maximum = numbers[0]
            minimum = numbers[0]

            for i in numbers:
                total += i
                if maximum < i:
                    maximum = i
                if minimum > i:
                    minimum = i

            print(f"Sum: {total}, Maximum: {maximum}, Minimum: {minimum}")
        else:
            print("The list is empty")

    if chosen_task == "4":
        numbers = list(map(int, input("Enter numbers separated by space: ").split()))
        count_dict = {}

        for num in numbers:
            if num in count_dict:
                count_dict[num] += 1
            else:
                count_dict[num] = 1

        unique = True
        duplicates = []

        for num, count in count_dict.items():
            if count > 1:
                unique = False
                duplicates.append((num, count))

        if unique:
            print("All numbers in the list are unique!")
        else:
            print("The list has duplicate numbers:")
            for num, count in duplicates:
                print(f"Number {num} appears {count} time(s)")

    if chosen_task == "5":
        number_list = [2, 5, 8, 12, 16, 23, 38, 45, 56, 72]
        print("List of numbers:", number_list)

        search_num = int(input("Which number to find? "))
        left = 0
        right = len(number_list) - 1
        found = False
        position = 0

        while left <= right and not found:
            middle = (left + right) // 2

            if number_list[middle] == search_num:
                found = True
                position = middle
            elif number_list[middle] < search_num:
                left = middle + 1
            else:
                right = middle - 1

        if found:
            print(f"Number {search_num} is at position {position+1}")
        else:
            print(f"Number {search_num} is not in the list")

    if chosen_task == "6":
        n = int(input("Enter the size of the matrix: "))
        matrix = []
        print("\nGenerated matrix:")

        for i in range(n):
            row = []
            for j in range(n):
                row.append(random.randint(1, 9))
            matrix.append(row)
            print(row)

        diagonal_sum = 0
        for i in range(n):
            diagonal_sum += matrix[i][n - 1 - i]

        print(f"\nSum of elements on the side diagonal: {diagonal_sum}")

    if chosen_task == "7":
        any_str = input("Enter a string: ").lower()
        vowels_count = 0
        consonants_count = 0

        for i in any_str:
            if i in ['a', 'e', 'i', 'o', 'u', 'y']:
                vowels_count += 1
            elif i.isalpha():
                consonants_count += 1

        print(f"Number of vowels: {vowels_count}\nNumber of consonants: {consonants_count}")

    if chosen_task == "8":
        num = int(input("Enter a number: "))

        if num <= 1:
            print("Number is not prime")
        elif num == 2 or num == 3:
            print("Number is prime")
        elif num % 2 == 0 or num % 3 == 0:
            print("Number is not prime")
        else:
            is_prime = True
            i = 5
            while i * i <= num:
                if num % i == 0 or num % (i + 2) == 0:
                    is_prime = False
                    break
                i += 6

            if is_prime:
                print("Number is prime")
            else:
                print("Number is not prime")

    if chosen_task == "9":
        N = int(input("Up to what number to search for perfect numbers? "))
        print(f"\nPerfect numbers up to {N}:")

        for num in range(2, N + 1):
            divisor_sum = 0

            for divisor in range(1, num):
                if num % divisor == 0:
                    divisor_sum += divisor

            if divisor_sum == num:
                print(f"{num} =", end=" ")
                divisors = []
                for d in range(1, num):
                    if num % d == 0:
                        divisors.append(str(d))
                print(" + ".join(divisors))

    if chosen_task == "10":
        num_str = input("Enter a number: ")
        length = len(num_str)
        digit_sum = 0

        for digit in num_str:
            digit_sum += int(digit) ** length

        if int(num_str) == digit_sum:
            print(f"{num_str} is an Armstrong number")
        else:
            print(f"{num_str} is not an Armstrong number")

    if chosen_task == "11":
        num = int(input("Enter a number: "))
        steps = 0

        while num != 1:
            if num % 2 == 0:
                num = num // 2
            else:
                num = num * 3 + 1
            steps += 1

        print(f"Number of steps to reach 1: {steps}")
    elif chosen_task == "12":
        is_continue = False
    else:
        print("No such action")