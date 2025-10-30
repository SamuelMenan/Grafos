import networkx as nx
import matplotlib.pyplot as plt
import os

# --- Function to read data from TXT ---
def read_txt_data(path):
    section = None
    movies = {}
    connections = []
    
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("=") or ("|" in line and "Título" in line):
                if "PELÍCULAS" in line:
                    section = "movies"
                elif "CONEXIONES" in line:
                    section = "connections"
                continue

            if section == "movies" and "|" in line:
                parts = [x.strip() for x in line.split("|")]
                if len(parts) >= 5:
                    movie_id, title, genre, director, year = parts
                    movies[movie_id] = {
                        "title": title,
                        "genre": genre,
                        "director": director,
                        "year": year
                    }

            elif section == "connections" and "|" in line:
                if "Peso" in line:  # Ignorar encabezado
                    continue
                parts = [x.strip() for x in line.split("|")]
                if len(parts) >= 4:
                    source, target, connection_type, weight = parts
                    try:
                        connections.append((source, target, float(weight)))
                    except ValueError:
                        continue

                
                return movies, connections

# --- Load data ---
txt_path = "grafo_peliculas.txt"
movies, connections = read_txt_data(txt_path)

# --- Create graph ---
G = nx.Graph()
for movie_id, data in movies.items():
    G.add_node(movie_id, label=data["title"])
for a, b, weight in connections:
    G.add_edge(a, b, weight=weight)

# --- Recommendation function ---
def recommend(movie_id):
    if movie_id not in G:
        print("Esa película no está en la base de datos.")
        return
    similar = sorted(G[movie_id].items(), key=lambda x: x[1]['weight'], reverse=True)
    print(f"\nRecomendaciones similares a '{movies[movie_id]['title']}':")
    for s, data in similar:
        print(f"  - {movies[s]['title']} (similitud: {data['weight']})")

# --- Graph visualization ---
def show_graph():
    pos = nx.spring_layout(G)
    labels = {n: movies[n]["title"] for n in G.nodes}
    nx.draw(G, pos, with_labels=True, labels=labels, node_color="lightblue", node_size=2000, font_size=9)
    plt.title("Red de Películas Similares - Tipo Netflix")
    plt.show()

# --- Console menu ---
def menu():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("======================================")
        print("     SISTEMA DE RECOMENDACIÓN         ")
        print("======================================")
        print("\nPelículas disponibles:\n")
        for movie_id, data in movies.items():
            print(f" {movie_id}: {data['title']} ({data['year']}) - {data['genre']} | Dir: {data['director']}")
        
        print("\n======================================")
        print("1. Mostrar el grafo de similitud")
        print("2. Recomendar películas similares")
        print("3. Salir")
        print("======================================")

        option = input("Seleccione una opción (1-3): ")

        if option == "1":
            show_graph()

        elif option == "2":
            movie_id = input("\nIngrese el ID de la película (por ejemplo: P1, P2, P3...): ").strip().upper()
            recommend(movie_id)
            input("\nPresione Enter para continuar...")

        elif option == "3":
            print("\nGracias por usar el recomendador de películas.")
            break

        else:
            print("\nOpción no válida. Intente de nuevo.")
            input("Presione Enter para continuar...")

# --- Run program ---
if __name__ == "__main__":
    menu()
