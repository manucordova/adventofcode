import os
from pathlib import Path

import adventofcode as aoc


class Solution202606(aoc.Solution):
    def __init__(self, date: aoc.Date, input: aoc.Input, root_dir: Path):
        super().__init__(date, input, root_dir)

    def get_graph(self) -> dict[int, set[int]]:
        graph: dict[int, set[int]] = {}
        for line in self._input.lines():
            base, neighbours = line.split("-")
            base = int(base)
            neighbours = {int(n) for n in  neighbours.split(",")}
            if base not in graph:
                graph[base] = set()
            for nei in neighbours:
                graph[base].add(nei)
                if nei not in graph:
                    graph[nei] = set()
                graph[nei].add(base)
        return graph

    @staticmethod
    def get_distances(graph: dict[int, set[int]], start_nodes: set[int]) -> dict[int, int]:
        max_dist = len(graph)
        distances = {n: 0 for n in start_nodes}

        for start in start_nodes:
            visited = {node: False for node in graph}
            todo = [start]
            visited[start] = True
            while todo:
                node = todo.pop(0)
                for neighbour in graph[node]:
                    distances[neighbour] = min(distances.get(neighbour, max_dist), distances[node] + 1)
                    if not visited[neighbour]:
                        todo.append(neighbour)
                        visited[neighbour] = True
        return distances

    def solve_level_1(self) -> str:
        graph = self.get_graph()
        corners = {node for node, neighbours in graph.items() if len(neighbours) == 2}
        distances = self.get_distances(graph, corners)
        sorted_nodes = [k for k, _ in sorted(distances.items(), key=lambda item: item[1])]
        return str(sorted_nodes[-1])

    @staticmethod
    def solve_distance(coordinates: dict[int, tuple[int, int]], distances: dict[int, int]) -> str:
        possible_coords: list[set[tuple[int, int]]] = []
        for node, (x, y) in coordinates.items():
            dist = distances[node]
            coords_at_dist: set[tuple[int, int]] = set()
            for j in range(dist + 1):
                coords_at_dist = coords_at_dist.union({(x + j, y + (dist - j)), (x + j, y - (dist - j)), (x - j, y + (dist - j)), (x - j, y - (dist - j))})
            possible_coords.append(coords_at_dist)
        coords = possible_coords[0].intersection(*possible_coords[1:])
        print(coords)
        x = "TODO"
        y = "TODO"
        return f"{x},{y}"

    @classmethod
    def get_coordinates(cls, graph: dict[int, set[int]]):
        corners = {node for node, neighbours in graph.items() if len(neighbours) == 2}
        distances = {c: cls.get_distances(graph, {c}) for c in corners}

        # Assign initial coordinates to the corners
        # First corner --> 0, 0
        #
        c0 = corners.pop()
        c1 = min(corners, key=lambda c: distances[c0][c])
        n = distances[c0][c1]

        coordinates = {}
        for node in graph:
            d1 = distances[c0][node]
            d2 = distances[c1][node]
            # d1 = x + y
            # d2 = (n - x) + y
            # --> d1 + d2 = n + 2y --> y = (d1 + d2 - n) / 2
            # --> d1 - d2 = 2x - n --> x = (d1 - d2 + n) / 2
            x = (d1 - d2 + n) // 2
            y = (d1 + d2 - n) // 2
            coordinates[node] = (x, y)

        return coordinates

    @staticmethod
    def invert_matrix(m: list[tuple[int, int]]) -> list[tuple[float, float]]:
        det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
        return [(m[1][1] / det, -m[0][1] / det), (-m[1][0] / det, m[0][0] / det)]

    @staticmethod
    def matmul(m1, m2):
        return [
            (m1[0][0] * m2[0][0] + m1[0][1] * m2[1][0], m1[0][0] * m2[0][1] + m1[0][1] * m2[1][1]),
            (m1[1][0] * m2[0][0] + m1[1][1] * m2[1][0], m1[1][0] * m2[0][1] + m1[1][1] * m2[1][1])
        ]

    @classmethod
    def transform(cls, base_coordinates: dict[int, tuple[int, int]], new_coordinates: dict[int, tuple[int, int]], target: int) -> tuple[int, int]:

        offset_node = next(iter(new_coordinates))
        offset_base = base_coordinates[offset_node]
        offset_new = new_coordinates[offset_node]

        matrix_nodes = [node for node in new_coordinates if node != offset_node]

        u = [tuple(c - o for c, o in zip(new_coordinates[node], offset_new)) for node in matrix_nodes]
        v = [tuple(c - o for c, o in zip(base_coordinates[node], offset_base)) for node in matrix_nodes]
        v_inv = cls.invert_matrix(v)
        a = cls.matmul(v_inv, u)

        b = tuple(c - o for c, o in zip(base_coordinates[target], offset_base))
        target_trans = (a[0][0] * b[0] + a[1][0] * b[1], a[0][1] * b[0] + a[1][1] * b[1])
        return tuple(c + o for c, o in zip(target_trans, offset_new))

    def solve_level_2(self) -> str:
        graph = self.get_graph()
        coordinates = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        target_id = 2026

        #DEBUG: run the example with input:
        # 7-8
        # 6-9,8
        # 1-4,6
        # 5-7,6,2
        # 9-2,4
        # 3-1
        # 8-3
        # coordinates = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        # target_id = 7

        base_coords = self.get_coordinates(graph)
        x, y = self.transform(base_coords, coordinates, target_id)
        return f"{int(x)},{int(y)}"

        # distances = self.get_distances(graph, {target_id})
        # return self.solve_distance(coordinates, distances)


if __name__ == "__main__":
    root_dir = Path(os.path.dirname(__file__)).parent
    date = aoc.Date(2026, 6)
    args = aoc.run_arguments()
    input = aoc.Input(path=root_dir / "input.txt") if args.input == "" else aoc.Input(content=args.input)

    solution = Solution202606(date, input, root_dir)

    if args.submit:
        solution.submit(args.level)
    else:
        solution.debug(args.level, args.repeat)
