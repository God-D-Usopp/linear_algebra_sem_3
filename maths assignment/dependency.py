import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm 

# Function to test if the vectors are linearly dependent or independent
def test_linear_dependence(vectors):
    # Convert vectors into a matrix (each vector is a column)
    matrix = np.column_stack(vectors)
    
    # Calculate the rank of the matrix
    rank = np.linalg.matrix_rank(matrix)
    
    # If rank is equal to the number of vectors, the vectors are linearly independent
    if rank == len(vectors):
        return "Linearly Independent"
    else:
        return "Linearly Dependent"

# Function to visualize the vectors in 2D or 3D based on user input
def visualize_vectors(vectors, linear_status, dim):
    fig = plt.figure(figsize=(10, 8))
    
    if dim == 2:
        # 2D Vectors
        ax = fig.add_subplot(111)
        
        # Choose a color map
        colors = cm.plasma(np.linspace(0, 1, len(vectors)))  # A vibrant color palette
        
        for i, vector in enumerate(vectors):
            ax.quiver(0, 0, vector[0], vector[1], angles='xy', scale_units='xy', scale=1, 
                      color=colors[i], lw=3, label=f'v{i+1}', alpha=0.7, headwidth=5)
        
        ax.set_xlim(-10, 10)
        ax.set_ylim(-10, 10)
        ax.axhline(0, color='black', linewidth=2)
        ax.axvline(0, color='black', linewidth=2)
        ax.grid(True, linestyle='--', alpha=0.5)
        ax.set_title("2D Vector Visualization", fontsize=18, fontweight='bold')
        ax.set_xlabel("X-Axis", fontsize=14)
        ax.set_ylabel("Y-Axis", fontsize=14)
        
        # Add vector labels with exact coordinates (with improved label placement)
        for i, vector in enumerate(vectors):
            ax.text(vector[0]*1.1, vector[1]*1.1, f'({int(vector[0])}, {int(vector[1])})', 
                    fontsize=12, ha='center', color=colors[i], fontweight='bold', alpha=0.9)
        
        # Display linear dependence status **below the title** (adjusted position)
        plt.figtext(0.5, 0.85, f'Status: {linear_status}', fontsize=16, ha='center', color='red', fontweight='bold')

        ax.legend()
        plt.show()
        
    elif dim == 3:
        # 3D Vectors
        ax = fig.add_subplot(111, projection='3d')
        
        # Choose a color map for 3D
        colors = cm.plasma(np.linspace(0, 1, len(vectors)))
        
        for i, vector in enumerate(vectors):
            ax.quiver(0, 0, 0, vector[0], vector[1], vector[2], color=colors[i], length=1, linewidth=3, label=f'v{i+1}')
        
        ax.set_xlim([-10, 10])
        ax.set_ylim([-10, 10])
        ax.set_zlim([-10, 10])
        
        ax.set_xlabel('X', fontsize=14)
        ax.set_ylabel('Y', fontsize=14)
        ax.set_zlabel('Z', fontsize=14)
        ax.set_title("3D Vector Visualization", fontsize=18, fontweight='bold')
        
        # Add vector labels with exact coordinates (with improved label placement)
        for i, vector in enumerate(vectors):
            ax.text(vector[0]*1.1, vector[1]*1.1, vector[2]*1.1, 
                    f'({int(vector[0])}, {int(vector[1])}, {int(vector[2])})', 
                    fontsize=12, ha='center', color=colors[i], fontweight='bold', alpha=0.9)

        # Display linear dependence status **below the title** (adjusted position)
        plt.figtext(0.5, 0.85, f'Status: {linear_status}', fontsize=16, ha='center', color='red', fontweight='bold')

        ax.legend()
        plt.show()

# Function to validate user input to ensure it's whole numbers
def get_vector_input(dim):
    while True:
        try:
            if dim == 2:
                vector = list(map(int, input(f"Enter vector components (space separated, whole numbers only, 2D): ").split()))
                if len(vector) == 2 and all(isinstance(x, int) for x in vector):  # Ensure the input consists of whole numbers
                    return vector
                else:
                    print(f"Please enter exactly 2 whole numbers.")
            elif dim == 3:
                vector = list(map(int, input(f"Enter vector components (space separated, whole numbers only, 3D): ").split()))
                if len(vector) == 3 and all(isinstance(x, int) for x in vector):  # Ensure the input consists of whole numbers
                    return vector
                else:
                    print(f"Please enter exactly 3 whole numbers.")
        except ValueError:
            print("Invalid input. Please enter whole numbers.")

# Main function to handle user input and coordinate the process
def main():
    # Ask user for the dimension of the vectors (2D or 3D)
    dim = int(input("Enter the dimension of the vectors (2 for 2D, 3 for 3D): "))
    
    # Ask user for the number of vectors
    n = int(input("Enter the number of vectors: "))
    vectors = []
    
    # Ensure whole number inputs and get the vectors from the user
    for i in range(n):
        print(f"Enter components for vector {i + 1}:")
        vector = get_vector_input(dim)
        vectors.append(np.array(vector))
    
    # Test linear dependence and get the status
    linear_status = test_linear_dependence(vectors)
    print(f"The vectors are: {linear_status}")
    
    # Visualize the vectors with the linear dependence status
    visualize_vectors(vectors, linear_status, dim)

if __name__ == "__main__":
    main()
