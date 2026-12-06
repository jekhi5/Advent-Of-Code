class Graph:
    def __init__(self, prev=None, val=None, next=None):
        self.prev = prev
        self.val = val
        self.next = next


class Tree:
    def __init__(
        self, node, left=None, left_amt=0, right=None, right_amt=0, children=set()
    ):
        self.node = node
        self.left = left
        self.left_amt = left_amt
        self.right = right
        self.right_amt = right_amt
        self.children = children

    def add_left(self, new_left: Tree, amt):
        self.left = new_left
        self.left_amt = amt
        self.children.add(new_left.node)
        self.children.add(new_left.children)

    def find(self, other):
        if self.node == other:
            return self
        if self.left is not None:
            in_left = self.left.find(other)
            if in_left is not None:
                return in_left
        if self.right is not None:
            in_right = self.right.find(other)
            if in_right is not None:
                return in_right

        return None

    def __str__(self, level=0):
        return f"""\
{"\t" * level}{self.node}:
{"\t" * level}  left ({self.left_amt if self.left_amt is not None else 0}):
{"\t" * level}    {self.left.__str__(level + 1) if self.left is not None else "<leaf>"}
{"\t" * level}  right ({self.right_amt if self.right_amt is not None else 0}):
{"\t" * level}    {self.right.__str__(level + 1) if self.right is not None else "<leaf>"}"""
