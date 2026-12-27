class TrieNode:
    def __init__(self):
        self.children = {} # Maps char to a TrieNode
        self.end = False # Denotes whether a word ends here or not

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.end = True

    def search(self, word: str) -> bool:
        def dfs(i, root):
            cur = root
                

            for j in range(i, len(word)):
                ch = word[j]
                if ch == ".":
                    for child in cur.children.values():
                        if dfs(j + 1, child):
                            return True
                    return False
                
                else:
                    if ch not in cur.children:
                        return False
                    cur = cur.children[ch]
            return cur.end
        return dfs(0, self.root)
