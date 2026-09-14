from shapely import Point, LineString

p1 = Point(0, 0)
p2 = Point(1, 0)

buffer1 = p1.buffer(2)
print(buffer1.contains(p2))
print(buffer1.area)

p3 = Point(0, 0)
p4 = Point(5, 1)

ls1 = LineString([(p3.x, p3.y), (p4.x, p4.y)])
buffer2 = ls1.buffer(5)
print(buffer2.area)

p5 = Point(6, 2)
print(buffer2.contains(p5))
p6 = Point(3, -3)
print(buffer2.contains(p6))
p7 = Point(14, 22)
print(buffer2.contains(p7))

print(buffer2)