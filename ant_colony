import numpy as np
import random


class AntColony:

    def __init__(self, distances, n_best, n_iterations, decay, alpha=1, beta=2):

        self.distances = distances.astype(float)

        # evitar división entre cero
        self.distances[self.distances == 0] = 1e-10

        # número de hormigas aleatorio entre 5 y 20
        self.n_ants = random.randint(5, 20)

        self.n_best = n_best
        self.n_iterations = n_iterations
        self.decay = decay

        self.alpha = alpha
        self.beta = beta

        self.pheromone = np.ones(self.distances.shape) / len(distances)
        self.all_inds = range(len(distances))


    def run(self):

        all_time_shortest = (None, np.inf)

        for i in range(self.n_iterations):

            all_paths = self.gen_all_paths()

            self.spread_pheromone(all_paths, self.n_best)

            shortest_path = min(all_paths, key=lambda x: x[1])

            if shortest_path[1] < all_time_shortest[1]:
                all_time_shortest = shortest_path

            # evaporación de feromonas
            self.pheromone *= self.decay

        return all_time_shortest


    def spread_pheromone(self, all_paths, n_best):

        sorted_paths = sorted(all_paths, key=lambda x: x[1])

        for path, dist in sorted_paths[:n_best]:

            for move in path:
                self.pheromone[move] += 1.0 / dist


    def gen_path_dist(self, path):

        total_dist = 0

        for move in path:
            total_dist += self.distances[move]

        return total_dist


    def gen_all_paths(self):

        all_paths = []

        for i in range(self.n_ants):

            path = self.gen_path(0)

            all_paths.append((path, self.gen_path_dist(path)))

        return all_paths


    def gen_path(self, start):

        path = []

        visited = set()
        visited.add(start)

        prev = start

        for _ in range(len(self.distances) - 1):

            move = self.pick_move(self.pheromone[prev], self.distances[prev], visited)

            path.append((prev, move))

            prev = move
            visited.add(move)

        path.append((prev, start))

        return path


    def pick_move(self, pheromone, dist, visited):

        pheromone = np.copy(pheromone)

        pheromone[list(visited)] = 0

        safe_dist = np.where(dist == 0, 1e-10, dist)

        row = pheromone ** self.alpha * ((1.0 / safe_dist) ** self.beta)

        row_sum = row.sum()

        if row_sum == 0:
            norm_row = np.ones(len(row)) / len(row)
        else:
            norm_row = row / row_sum

        move = np.random.choice(list(self.all_inds), 1, p=norm_row)[0]

        return move


# MATRIZ DE DISTANCIAS
distances = np.array([
    [0, 2, 2, 5, 7],
    [2, 0, 4, 8, 2],
    [2, 4, 0, 1, 3],
    [5, 8, 1, 0, 2],
    [7, 2, 3, 2, 0]
])


colony = AntColony(
    distances,
    n_best=3,
    n_iterations=100,
    decay=0.95,
    alpha=1,
    beta=2
)

print("Number of ants:", colony.n_ants)

shortest_path = colony.run()

print("Shortest path:", shortest_path[0])
print("Distance:", shortest_path[1])
