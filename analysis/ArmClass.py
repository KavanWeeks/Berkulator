import numpy as np

class link:
    def __init__(self, joint: str, alpha: float, a: float, d: float, theta: float, rangeOfMotion :list):
        self.d = d
        self.alpha = alpha
        self.a = a
        self.d = d
        self.theta = theta
        if joint not in {"revolute", "sliding", "base"}:
            raise ValueError(f"Invalid joint_type: {joint}")
        self.joint = joint
        if len(rangeOfMotion) != 2 or rangeOfMotion[0]<=rangeOfMotion[1]:
            raise ValueError(f"Invalid range length: {rangeOfMotion}")
        self.rangeOfMotion = rangeOfMotion  

class arm:
    def __init__(self, links: list[link]):
        if not links:
            raise ValueError("[Invalid arm input argument: Must be a link]")
        self.links = links