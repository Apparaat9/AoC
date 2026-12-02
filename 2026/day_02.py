for x in 0, 1:
    route = open('./2026/input/day_02.txt').read()
    p, course = 0, 'oygbvr'
    while route:
        mi = max(course.index(o) for o in (set(route) if x else route[0])) + 1 
        route = route.replace(course[mi - 1], '', 1)
        course = course[mi:] + course[:mi]
        p += mi
    print(p)
