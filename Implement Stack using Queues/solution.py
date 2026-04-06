class MyStack:

    def __init__(self):
        self.outbox = []

    def push(self, x: int) -> None:
        self.outbox.append(x)
        for i in range(len(self.outbox) - 1):
            value = self.outbox[0]
            self.outbox.remove(value)
            self.outbox.append(value)

    def pop(self) -> int:
        value = self.outbox[0]
        self.outbox.remove(value)
        return value


    def top(self) -> int:
        return self.outbox[0]

    def empty(self) -> bool:
        if not self.outbox:
            return True
        return False
