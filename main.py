def fibonacci_series(nterms):
    n1, n2 = 0, 1
    count = 0

    if nterms <= 0:
        print("Please enter a positive num:")
    elif nterms == 1:
        print("Fibonacci series:")
        print(n1)
    else:
        print("Fibonacci series:")
        while count < nterms:
            print(n1, end=' ')
            nth = n1 + n2     
            n1 = n2
            n2 = nth
            count += 1

num_terms = 10
fibonacci_series(num_terms)
