class MyQueue:

    def __init__(self):
        self.inbox = []
        self.outbox = []

    def push(self, x: int) -> None:
        self.inbox.append(x)

    def pop(self) -> int:
        if not self.outbox:
            for el in self.inbox:
                self.outbox.append(el)
            self.inbox = []
        return self.outbox.pop()

    def peek(self) -> int:
        if not self.outbox:
            for el in self.inbox:
                self.outbox.append(el)
            self.inbox = []
        return self.outbox[0]

    def empty(self) -> bool:
        if not self.outbox and not self.inbox:
            return True
        return False
