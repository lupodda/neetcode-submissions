class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # we build an adjacency set ds to build a graph with letter as key and the letters that are lexicographically bigger as values
        # based on this data strucutre then we detect cyles, this is because if there is a cycle then there is a contraddiction in the order of the characters.
        # while building the adj we check also that if the pair of words have the same prefix but the first word is longer then we have a contraddiciton as well and we return ""
        # to explore the graph once it's built we explore it using dfs and we keep track of the visited nodes and of the visited nodes in the current path

        adj = {c:set() for w in words for c in w}
        visited = {}
        res = []

        for i in range(len(words)-1):
            w1, w2 = words[i], words[i+1]
            min_len = min(len(w1),len(w2))

            if w1[:min_len] == w2[:min_len] and len(w1) > len(w2):
                return ""

            for j in range(min_len):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break
            
        def dfs(c): #dfs returns True if there is a cycle in the path of the current node
            if c in visited:
                return visited[c]

            visited[c] = True
            for nei in adj[c]:
                if dfs(nei):
                    return True

            visited[c] = False
            res.append(c)

        for c in adj:
            if dfs(c):
                return ""
        
        res.reverse()
        return "".join(res)



            

            
            

            
