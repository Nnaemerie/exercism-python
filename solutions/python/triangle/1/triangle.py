def equilateral(sides):
    if 0 in sides:
        shape = False
    elif sides[0] == sides[1] == sides[2]:
        shape = True
    else:
        shape = False

    return shape


def isosceles(sides):
    if (
        0 in sides
        or sides[0] + sides[1] < sides[2]
        or sides[0] + sides[2] < sides[1]
        or sides[1] + sides[2] < sides[0]
    ):
        shape = False
    elif (
        sides[0] == sides[1]
        or sides[0] == sides[2]
        or sides[1] == sides[2]
    ):
        shape = True
    else:
        shape = False

    return shape


def scalene(sides):
    if (
        0 in sides
        or sides[0] + sides[1] < sides[2]
        or sides[0] + sides[2] < sides[1]
        or sides[1] + sides[2] < sides[0]
    ):
        shape = False
    elif (
        sides[0] != sides[1] 
        and sides[0] != sides[2]
        and sides[1] != sides[2]
    ):
        shape = True
    else:
        shape = False

    return shape
