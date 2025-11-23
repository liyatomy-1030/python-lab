def is_right_triangle(a, b, c):
    return a*a + b*b == c*c or a*a + c*c == b*b or b*b + c*c == a*a

a, b, c = map(int, input("Enter three side lengths: ").split())
if is_right_triangle(a, b, c):
    print("Right triangle")
else:
    print("Not a right triangle")
