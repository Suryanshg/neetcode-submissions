class TrieNode:
    def __init__(self):
        self.children = {} # char -> TrieNode()
        self.last = False


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.last = True

    def search(self, word: str) -> bool:
        def dfs(node, j):
            cur = node
            for i in range(j, len(word)):
                ch = word[i]
                if ch == ".":
                    for child in cur.children.values():
                        if dfs(child, i + 1):
                            return True
                    return False
                else:
                    
                    if ch not in cur.children:
                        return False
                    cur = cur.children[ch]
            return cur.last
        return dfs(self.root, 0)
