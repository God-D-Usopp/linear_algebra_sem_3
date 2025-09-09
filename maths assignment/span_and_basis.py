import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def is_linearly_independent(vectors):
    matrix = np.column_stack(vectors)
    rank = np.linalg.matrix_rank(matrix)
    return rank == len(vectors)

def get_basis(vectors):
    basis = []
    for v in vectors:
        test_basis = basis + [v]
        if is_linearly_independent(test_basis):
            basis.append(v)
    return basis

def format_vector_label(v):
    return "(" + ", ".join(str(int(round(x))) for x in v) + ")"

def get_user_vectors():
    while True:
        try:
            dim = int(input("Enter dimension of vectors (2 or 3): "))
            if dim not in [2, 3]:
                raise ValueError
            break
        except ValueError:
            print("Please enter either 2 or 3.")
    
    while True:
        try:
            n = int(input("Enter number of vectors: "))
            if n <= 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter a positive integer.")

    vectors = []
    for i in range(n):
        while True:
            try:
                entry = input(f"Enter vector {i+1} (space-separated {dim} values): ")
                parts = list(map(float, entry.strip().split()))
                if len(parts) != dim:
                    raise ValueError
                vectors.append(np.array(parts))
                break
            except ValueError:
                print(f"Invalid input. Please enter exactly {dim} numbers separated by spaces.")
    
    return vectors, dim

def plot_2d(vectors, basis):
    colors = ['red', 'blue', 'green', 'orange']
    origin = np.zeros(2)
    plt.figure(figsize=(8, 8))

    all_points = np.array(vectors + [np.zeros(2)])
    max_val = np.max(np.abs(all_points)) + 2

    # Plot vectors with labels
    for i, v in enumerate(vectors):
        label = format_vector_label(v)
        plt.quiver(*origin, *v, angles='xy', scale_units='xy', scale=1,
                   color=colors[i % len(colors)], label=f'v{i+1} = {label}')
        plt.text(v[0], v[1], label, fontsize=12, color=colors[i % len(colors)],
                 ha='right', va='bottom')

    # Draw span as parallelogram if 2 basis vectors
    if len(basis) == 2:
        a, b = basis
        corners = np.array([
            origin,
            a,
            a + b,
            b
        ])
        # Fill parallelogram with light gray
        plt.fill(corners[:, 0], corners[:, 1], color='gray', alpha=0.2)

        # Draw edges dashed
        plt.plot([corners[0][0], corners[1][0]], [corners[0][1], corners[1][1]], 'k--', alpha=0.6)
        plt.plot([corners[1][0], corners[2][0]], [corners[1][1], corners[2][1]], 'k--', alpha=0.6)
        plt.plot([corners[2][0], corners[3][0]], [corners[2][1], corners[3][1]], 'k--', alpha=0.6)
        plt.plot([corners[3][0], corners[0][0]], [corners[3][1], corners[0][1]], 'k--', alpha=0.6)

        # Mark vertices
        plt.scatter(corners[:, 0], corners[:, 1], color='black', s=40, zorder=5)

    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)
    plt.grid(True, linestyle='--', alpha=0.3)
    plt.legend()

    # Set aspect ratio equal and apply limits without warning
    ax = plt.gca()
    ax.set_aspect('equal', adjustable='datalim')
    plt.xlim(-max_val, max_val)
    plt.ylim(-max_val, max_val)

    plt.title('2D Vectors and Their Span')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.show()

def plot_3d(vectors, basis):
    colors = ['red', 'blue', 'green', 'orange']
    origin = np.zeros(3)
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    all_points = np.array(vectors + [origin])
    max_val = np.max(np.abs(all_points)) + 2

    # Plot vectors with labels
    for i, v in enumerate(vectors):
        label = format_vector_label(v)
        ax.quiver(*origin, *v, color=colors[i % len(colors)], arrow_length_ratio=0.1)
        ax.text(v[0], v[1], v[2], label, color=colors[i % len(colors)], fontsize=10)

    if len(basis) == 1:
        # Span is a line in direction of basis vector
        v = basis[0]
        t = np.linspace(-5, 5, 100)
        line = np.outer(t, v)
        ax.plot(line[:, 0], line[:, 1], line[:, 2], color='gray', alpha=0.6, label='Span (Line)')

    elif len(basis) == 2:
        # Span is a parallelogram (plane)
        a, b = basis
        # Corners of parallelogram
        corners = np.array([
            origin,
            a,
            a + b,
            b
        ])
        # Plot edges (dashed)
        for i in range(4):
            start = corners[i]
            end = corners[(i + 1) % 4]
            ax.plot([start[0], end[0]], [start[1], end[1]], [start[2], end[2]], 'k--', alpha=0.6)

        # Fill the parallelogram with a transparent surface
        verts = [list(corners)]
        from mpl_toolkits.mplot3d.art3d import Poly3DCollection
        poly = Poly3DCollection(verts, alpha=0.2, facecolor='gray')
        ax.add_collection3d(poly)

        # Mark vertices
        ax.scatter(corners[:, 0], corners[:, 1], corners[:, 2], color='black', s=40, zorder=5)

    ax.set_xlim([-max_val, max_val])
    ax.set_ylim([-max_val, max_val])
    ax.set_zlim([-max_val, max_val])
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title("3D Vectors and Their Span")
    plt.legend()
    plt.show()

def main():
    vectors, dim = get_user_vectors()
    
    basis = get_basis(vectors)

    print("\nInput Vectors:")
    for i, v in enumerate(vectors):
        print(f"v{i+1} = {format_vector_label(v)}")

    print("\nBasis:")
    for i, b in enumerate(basis):
        print(f"b{i+1} = {format_vector_label(b)}")

    if len(basis) == len(vectors):
        print("\nThe vectors are linearly independent.")
    else:
        print("\nThe vectors are linearly dependent.")

    if dim == 2:
        plot_2d(vectors, basis)
    else:
        plot_3d(vectors, basis)

if __name__ == "__main__":
    main()
