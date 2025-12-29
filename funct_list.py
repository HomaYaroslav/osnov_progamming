# def sum(a, b):
#     return a + b

# def calc_lists(a, b, op_fn):
#     r = []
#     l = min(len(a), len(b))
#     for i in range(l):
#         r.append(op_fn(a[i], b[i]))
#     return r


# print(calc_lists([1], [2], sum))




# def add(x):
#     def add_fn(y):
#         return x + y
#     return add_fn

# add_two = add(2)  
# result = add_two(3) 

# print(result)  




def create_counter(init=0):
    rampampam = init

    def inc():
        nonlocal rampampam
        rampampam += 5
        return rampampam

    def dec():
        nonlocal rampampam
        rampampam -= 10
        return rampampam

    return inc, dec


inc, dec = create_counter(42)

print(inc())   
print(dec())   

