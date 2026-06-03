class DisjointSetForest:
    def __init__(self, elements):
        self._core = _DisjointSetForestCore()
        self.element_to_id = {}
        self.id_to_element = {}
        for element in elements:
            eid = self._core.make_set()
            self.element_to_id[element] = eid
            self.id_to_element[eid] = element

    def find_set(self, element):
        return self.id_to_element[self._core.find_set(self.element_to_id[element])]

    def union(self, x, y):
        self._core.union(self.element_to_id[x], self.element_to_id[y])

    def in_same_set(self, x, y):
        return self.find_set(x) == self.find_set(y)


class _DisjointSetForestCore:
    def __init__(self):
        self._parent = []
        self._rank = []

    def make_set(self):
        x = len(self._parent)
        self._parent.append(None)
        self._rank.append(0)
        return x

    def find_set(self, x):
        if self._parent[x] is None:
            return x
        root = self.find_set(self._parent[x])
        self._parent[x] = root
        return root

    def union(self, x, y):
        xr = self.find_set(x)
        yr = self.find_set(y)
        if xr == yr:
            return
        if self._rank[xr] > self._rank[yr]:
            self._parent[yr] = xr
        else:
            self._parent[xr] = yr
            if self._rank[xr] == self._rank[yr]:
                self._rank[yr] += 1


def slc(graph, d, k):
    nodes = list(graph.nodes)
    edges = list(graph.edges)

    sorted_edges = sorted(edges, key=d)

    dsf = DisjointSetForest(nodes)

    for edge in sorted_edges:
        u, v = edge
        if not dsf.in_same_set(u, v):
            clusters = set(dsf.find_set(n) for n in nodes)
            if len(clusters) <= k:
                break
            dsf.union(u, v)

    clusters = {}
    for node in nodes:
        rep = dsf.find_set(node)
        if rep not in clusters:
            clusters[rep] = set()
        clusters[rep].add(node)

    return frozenset(frozenset(c) for c in clusters.values())
