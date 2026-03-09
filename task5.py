def sort(list):
    max_ = max(list)
    count = [0] * (max_ + 1)

    for num in list:
        count[num] += 1

    i = 0
    for num in range(len(count)):
        for x in range(count[num]):
            list[i] = num
            i += 1

    return list

list = [2, 4 , 6, 1, 8, 9, 10 , 12]

print(sort(list))