class AIDirector:
    def __init__(self):
        self.exploration = 0.0
        self.difficulty = 0.3

    def observe(self, speed):
        if speed > 4: self.exploration += 0.01
        else: self.exploration -= 0.005
        self.exploration = max(0.0, min(1.0, self.exploration))

    def update(self):
        self.difficulty = 0.3 + self.exploration * 0.7

    def terrain_params(self):
        return {
            "octaves": int(3 + self.difficulty * 4),
            "height_scale": 20 + self.difficulty * 40
        }
