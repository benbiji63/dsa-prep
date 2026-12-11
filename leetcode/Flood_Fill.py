from collections import deque
class Solution:
    def inside_image(self, p, q, X, Y):
        return not (X < 0 or X >= p or Y < 0 or Y >= q)

    def floodFill(
        self, image: list[list[int]], sr: int, sc: int, color: int
    ) -> list[list[int]]:
        if image[sr][sc] == color:
            return image
        queue = deque()
        starting_color = image[sr][sc]
        queue.append((sr, sc))
        image[sr][sc] = color
        p, q = len(image), len(image[0])
        adjacents = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        while queue:
            x, y = queue.popleft()
            for xi, yi in adjacents:
                X, Y = x + xi, y + yi
                if self.inside_image(p, q, X, Y) and image[X][Y] == starting_color:
                    queue.append((X, Y))
                    image[X][Y] = color
        return image
