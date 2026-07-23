class Edge:

    def __init__(self, source, target, label):
        self.source = source
        self.target = target
        self.label = label

    def __repr__(self):
        return f"{self.source} --{self.label}--> {self.target}"