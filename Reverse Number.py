
N = int(input("Enter number of test cases: "))
for _ in range(N):
    a, b = input().split()
    rev_a = int(a[::-1])
    rev_b = int(b[::-1]) 
    total = rev_a + rev_b
    print(int(str(total)[::-1]))