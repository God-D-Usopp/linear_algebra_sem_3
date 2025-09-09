import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def compute_span_dimension(vectors):
    matrix = np.array(vectors).T
    rank = np.linalg.matrix_rank(matrix)
    return rank

def draw_parallelogram(v1, v2):
    origin = np.array([0, 0])
    points = [
        origin,
        v1,
        v1 + v2,
        v2,
        origin
    ]
    points = np.array(points)
    plt.plot(points[:, 0], points[:, 1], 'r--')
    plt.fill(points[:, 0], points[:, 1], color='red', alpha=0.2, label='Span (Parallelogram)')

def visualize_vectors(vectors):
    vectors = np.array(vectors)
    dim = vectors.shape[1]

    if dim == 2:
        origin = np.zeros((2,))
        plt.figure()

        for i, v in enumerate(vectors):
            plt.quiver(*origin, *v, angles='xy', scale_units='xy', scale=1, color='blue', label=f"v{i+1}")

        if len(vectors) == 2:
            draw_parallelogram(vectors[0], vectors[1])

        plt.xlim(-5, 5)
        plt.ylim(-5, 5)
        plt.grid()
        plt.gca().set_aspect('equal')
        plt.title('2D Vector Span')
        plt.xlabel('X')
        plt.ylabel('Y')
        plt.legend()
        plt.show()

    elif dim == 3:
        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')
        origin = np.zeros((3,))

        for i, v in enumerate(vectors):
            ax.quiver(*origin, *v, length=1, normalize=False, color='green', label=f"v{i+1}")

        ax.set_xlim([-5, 5])
        ax.set_ylim([-5, 5])
        ax.set_zlim([-5, 5])
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        ax.set_title('3D Vector Span')
        ax.legend()
        plt.show()

    else:
        print(f"Visualization for {dim}D vectors is not supported (only 2D and 3D).")

def get_user_input():
    while True:
        try:
            num_vectors = int(input("How many vectors do you want to enter? "))
            if num_vectors < 1:
                print("Please enter a number greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid input. Enter an integer.")

    while True:
        try:
            dimension = int(input("Enter the dimension of the vectors (2 or 3 recommended): "))
            if dimension < 1:
                print("Dimension must be at least 1.")
                continue
            break
        except ValueError:
            print("Invalid input. Enter an integer.")

    vectors = []
    for i in range(num_vectors):
        while True:
            try:
                raw = input(f"Enter vector {i+1} as {dimension} space-separated numbers: ")
                vec = list(map(float, raw.strip().split()))
                if len(vec) != dimension:
                    print(f"Vector must have exactly {dimension} components.")
                    continue
                vectors.append(vec)
                break
            except ValueError:
                print("Invalid input. Please enter numbers separated by spaces.")

    return vectors

if __name__ == "__main__":
    vectors = get_user_input()

    if len(vectors) < 1:
        print("No vectors entered.")
    else:
        dim = compute_span_dimension(vectors)
        print(f"\nDimension of the subspace spanned by the vectors: {dim}")
        visualize_vectors(vectors)
