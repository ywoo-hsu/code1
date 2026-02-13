G = nx.Graph()

for face in body.GetFaces():
    G.add_node(face.Tag)

for edge in body.GetEdges():
    faces = edge.GetFaces()
    if len(faces) == 2:
        if edge.GetConvexity() == NXOpen.Edge.ConvexityType.Convex:
            G.add_edge(faces[0].Tag, faces[1].Tag)

clusters = list(nx.connected_components(G))
