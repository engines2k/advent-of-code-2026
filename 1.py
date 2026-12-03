with open("1a.in", "r") as inf:
    count = {}
    ids = inf.readlines()
    for id in ids:
        id = int(id)
        if id not in count:
            count[id] = 0
        count[id] += 1

    sorted_ids = sorted(count.items(), key=lambda x: x[1], reverse=True)
    top_3_multiple = sorted_ids[0][0] * sorted_ids[1][0] * sorted_ids[2][0]
    bottom_3_multiple = sorted_ids[-1][0] * sorted_ids[-2][0] * sorted_ids[-3][0]

    print(f"The multiple of the 3 most common item IDs is {top_3_multiple}!")
    print(f"The multiple of the 3 least common item IDs is {bottom_3_multiple}!")
