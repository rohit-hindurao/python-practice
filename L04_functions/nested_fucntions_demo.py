def outer_func():
    count = 0
    def inner_count():
        nonlocal count
        count+=1
    inner_count()
    print(count)

outer_func()