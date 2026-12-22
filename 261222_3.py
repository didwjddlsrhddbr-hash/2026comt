a = float(input())
b = float(input())
c = float(input())
square = a**2
rectangle = a*b
triangle = a*b/2
parallelogram = a*b
trapezoid = (a+b)*c/2
rectangular_box = 2*(a*b + b*c + a*c)
cube = 6*a**2
circular_ring = 3.14*(a**2-b**2)
print("Square의 한 변의 길이는 {}이고 넓이는 {}.".format(a, square))
print("rectangle의 한 변의 길이는 {}이고 다른 한 변의 길이는 {}, 넓이는 {}.".format(a, b, rectangle))
print("triangle의 한 변의 길이는 {}이고 높이는 {}, 넓이는 {}.".format(a, b, triangle))
print("parallelogram의 한 변의 길이는 {}이고 높이는 {}, 넓이는 {}.".format(a, b, parallelogram))
print("Trapezoid의 윗변은 {}, 아랫변은 {}, 높이는 {}, 넓이는 {}.".format(a, b, c, trapezoid))
print("Rectangular Box의 가로는 {}, 세로는 {}, 높이는 {}, 겉넓이는 {}.".format(a, b, c, rectangular_box))
print("cube의 한 변의 길이는 {}이고 넓이는 {}.".format(a, cube))
print("circular_ring의 한 변의 길이는 {}이고 높이는 {}, 넓이는 {}.".format(a, b, circular_ring))
