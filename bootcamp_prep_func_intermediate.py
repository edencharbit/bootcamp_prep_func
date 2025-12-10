##### Exercise 1
def find_largest(lst):
    largest = lst[0]
    for num in lst:
        if num > largest:
            largest = num
    return largest


##### Exercise 2
def check_letter(word, letter):
    if letter in word:
        return True
    else:
        return False


##### Exercise 3
def count_to_number(number):
    for i in range(number):
        print(i + 1)

