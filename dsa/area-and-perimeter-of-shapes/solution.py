import math


class Solution:
    PI = 3.14159

    def area_and_perimeter(self, shape: str, dims: list[float]) -> list[float]:
        shape = shape.lower()
        area, perimeter = 0.0, 0.0

        if shape == "rectangle":
            l, w = dims[0], dims[1]
            area = l * w
            perimeter = 2 * (l + w)
        elif shape == "square":
            s = dims[0]
            area = s * s
            perimeter = 4 * s
        elif shape == "circle":
            r = dims[0]
            area = self.PI * r * r
            perimeter = 2 * self.PI * r
        elif shape == "triangle":
            a, b, c = dims[0], dims[1], dims[2]
            perimeter = a + b + c
            s = perimeter / 2.0
            area = math.sqrt(s * (s - a) * (s - b) * (s - c))

        return [round(area, 2), round(perimeter, 2)]