import numpy as np
import matplotlib.pyplot as plt

def hydrogen_1s_probability_density(r, a0=1.0):

    return (1 / (np.pi * a0**3)) * np.exp(-2 * r / a0)

def plot_1s_orbital_2d():

    print("Generating 2D plot for Hydrogen 1s orbital...")

    max_range = 6  
    n_points = 200
    
    # Create x and y coordinate arrays
    x = np.linspace(-max_range, max_range, n_points)
    y = np.linspace(-max_range, max_range, n_points)
    X, Y = np.meshgrid(x, y)

    R = np.sqrt(X**2 + Y**2)
    

    Z = hydrogen_1s_probability_density(R)
    
    
    fig, ax = plt.subplots(figsize=(8, 8))

    contour = ax.contourf(X, Y, Z, 
                          levels=20, 
                          cmap='viridis',
                          alpha=0.8)

    cbar = fig.colorbar(contour, ax=ax, shrink=0.7, aspect=15)
    cbar.set_label(r'$|\psi_{1s}(r)|^2$ (Probability Density)')

    ax.plot(0, 0, 'o', color='red', markersize=8, label='Nucleus')

    ax.set_title('Probability Density of Hydrogen 1s Orbital (2D Cross-section)', 
                 fontsize=14)
    ax.set_xlabel('x (Bohr Radii $a_0$)', fontsize=12)
    ax.set_ylabel('y (Bohr Radii $a_0$)', fontsize=12)
    
    ax.set_aspect('equal', adjustable='box')
    
    plt.grid(False)
    plt.legend()
    plt.show()

if __name__ == "__main__":
    try:
        plot_1s_orbital_2d()
    except ImportError:
        print("\n--- Error ---")
        print("This script requires the 'numpy' and 'matplotlib' libraries.")
        print("Please install them using pip:")
        print("pip install numpy matplotlib")
        print("-------------")