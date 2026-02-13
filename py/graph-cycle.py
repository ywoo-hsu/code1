import networkx as nx
import matplotlib.pyplot as plt

# 그래프 생성
G = nx.Graph()
G.add_edges_from([(1,2), (2,3), (3,1), (3,4), (4,1),(5,6),(7,9), (6,3),(5,2)])

cycle = nx.cycle_basis(G)
print(cycle)

# 자동 레이아웃 계산
pos = nx.spring_layout(G)

# 그리기
nx.draw(G, pos, with_labels=True, node_size=1500)

plt.show()
