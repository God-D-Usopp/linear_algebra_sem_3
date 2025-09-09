import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def is_linearly_independent(vectors):
    mat = np.column_stack(vectors)
    rank = np.linalg.matrix_rank(mat)
    return rank == len(vectors), rank

def get_vector_input(dim, vec_num):
    while True:
        try:
            raw = input(f"Enter vector {vec_num} in R^{dim} (space-separated): ")
            components = list(map(float, raw.strip().split()))
            if len(components) != dim:
                raise ValueError
            return np.array(components)
        except ValueError:
            print(f"Invalid input. Please enter exactly {dim} space-separated numbers.")

def plot_2d_span(v1, v2, scale=10):
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.set_title("Subspace Spanned by Two Vectors in R²", fontsize=14, pad=15)
    ax.set_xlim(0, scale)
    ax.set_ylim(0, scale)
    ax.set_xlabel("X-axis")
    ax.set_ylabel("Y-axis")
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.set_aspect('equal')

    a_vals = np.linspace(0, scale, 100)
    b_vals = np.linspace(0, scale, 100)
    for a in a_vals:
        for b in b_vals:
            point = a * v1 + b * v2
            if 0 <= point[0] <= scale and 0 <= point[1] <= scale:
                ax.scatter(point[0], point[1], color='gray', s=1, alpha=0.3)

    ax.quiver(0, 0, v1[0], v1[1], angles='xy', scale_units='xy', scale=1, color='red')
    ax.quiver(0, 0, v2[0], v2[1], angles='xy', scale_units='xy', scale=1, color='blue')

    ax.text(v1[0], v1[1], f"v1 = {np.round(v1, 2)}", color='red', fontsize=10, ha='left', va='bottom')
    ax.text(v2[0], v2[1], f"v2 = {np.round(v2, 2)}", color='blue', fontsize=10, ha='left', va='bottom')

    ax.legend(["Span of v1 & v2"])
    plt.show()

def plot_3d_span(v1, v2, scale=10):
    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection='3d')
    ax.set_title("Subspace Spanned by Two Vectors in R³", fontsize=14, pad=15)

    ax.set_xlim(0, scale)
    ax.set_ylim(0, scale)
    ax.set_zlim(0, scale)
    ax.set_xlabel("X-axis")
    ax.set_ylabel("Y-axis")
    ax.set_zlabel("Z-axis")

    a_vals = np.linspace(0, scale, 80)
    b_vals = np.linspace(0, scale, 80)
    for a in a_vals:
        for b in b_vals:
            point = a * v1 + b * v2
            if all(0 <= coord <= scale for coord in point):
                ax.scatter(*point, color='gray', s=1, alpha=0.3)

    ax.quiver(0, 0, 0, *v1, color='red')
    ax.quiver(0, 0, 0, *v2, color='blue')

    ax.text(v1[0], v1[1], v1[2], f"v1 = {np.round(v1, 2)}", color='red', fontsize=10)
    ax.text(v2[0], v2[1], v2[2], f"v2 = {np.round(v2, 2)}", color='blue', fontsize=10)

    ax.legend(["Span of v1 & v2"])
    plt.show()

def main():
    print("Subspace and Basis Visualization in R² or R³")
    while True:
        dim_input = input("Enter dimension (2 for R², 3 for R³): ").strip()
        if dim_input in ['2', '3']:
            dim = int(dim_input)
            break
        print("Invalid input. Please enter either 2 or 3.")

    print(f"\nEnter two vectors in R^{dim}:")
    v1 = get_vector_input(dim, 1)
    v2 = get_vector_input(dim, 2)

    print(f"\nVector v1: {v1}")
    print(f"Vector v2: {v2}")

    lin_indep, rank = is_linearly_independent([v1, v2])
    if lin_indep:
        print("The vectors are linearly independent and form a basis for their span.")
    else:
        print("The vectors are linearly dependent and do not form a basis.")

    if dim == 2:
        plot_2d_span(v1, v2)
    else:
        plot_3d_span(v1, v2)

if __name__ == "__main__":
    main()
