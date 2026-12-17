class ListNode:
    def __init__(self, val="null", nextt=None, prev=None):
        self.val = val
        self.prev = prev
        self.next = nextt

class BrowserHistory:

    def __init__(self, homepage: str):
        self.home = ListNode(homepage)
        self.current = self.home

    def visit(self, url: str) -> None:
        self.current.next = ListNode(url, None, self.current)
        self.current = self.current.next

    def back(self, steps: int) -> str:
        for i in range(steps):
            if self.current.prev is not None:
                self.current = self.current.prev
        return self.current.val

    def forward(self, steps: int) -> str:
        for i in range(steps):
            if self.current.next is not None:
                self.current = self.current.next
        return self.current.val


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)