from dataclasses import dataclass, field
from random import Random


Point = tuple[int, int]
STEP = 20
EDGE = 280
DIRECTIONS = {
    "Up": (0, STEP),
    "Down": (0, -STEP),
    "Left": (-STEP, 0),
    "Right": (STEP, 0),
}


@dataclass
class Game:
    rng: Random = field(default_factory=Random)
    body: list[Point] = field(default_factory=lambda: [(0, 0)])
    direction: Point = (0, 0)
    pending: Point = (0, 0)
    food: Point | None = (0, 100)
    score: int = 0
    high_score: int = 0

    def steer(self, key: str) -> None:
        move = DIRECTIONS[key]
        if move != (-self.direction[0], -self.direction[1]):
            self.pending = move

    def tick(self) -> str:
        self.direction = self.pending
        if self.direction == (0, 0) or self.food is None:
            return "idle"
        x, y = self.body[0]
        dx, dy = self.direction
        head = (x + dx, y + dy)
        eating = head == self.food
        occupied = self.body if eating else self.body[:-1]
        if max(abs(head[0]), abs(head[1])) > EDGE or head in occupied:
            self.body[:] = [(0, 0)]
            self.direction = self.pending = (0, 0)
            self.food = (0, 100)
            self.score = 0
            return "collision"
        self.body.insert(0, head)
        if not eating:
            self.body.pop()
            return "move"
        self.score += 10
        self.high_score = max(self.high_score, self.score)
        occupied_cells = set(self.body)
        free = [(col, row)
                for col in range(-EDGE, EDGE + 1, STEP)
                for row in range(-EDGE, EDGE + 1, STEP)
                if (col, row) not in occupied_cells]
        self.food = self.rng.choice(free) if free else None
        return "eat" if free else "win"
