import json
import numpy as np

def solve_heat_equation(length, nx, nt, alpha, initial_temp, boundary_left, boundary_right):
    """
    Solves the 1D heat equation using explicit finite difference method.

    Parameters:
    length (float): Length of the domain.
    nx (int): Number of spatial grid points.
    nt (int): Number of time steps.
    alpha (float): Thermal diffusivity.
    initial_temp (float): Initial temperature throughout the domain.
    boundary_left (float): Temperature at the left boundary.
    boundary_right (float): Temperature at the right boundary.

    Returns:
    tuple: (x, u) where x is the spatial grid and u is the temperature profile at final time.
    """
    dx = length / (nx - 1)
    dt = alpha * dx**2 / 2  # Stability condition for explicit scheme
    x = np.linspace(0, length, nx)
    u = np.full(nx, initial_temp)
    u[0] = boundary_left
    u[-1] = boundary_right

    for n in range(nt):
        u_new = u.copy()
        for i in range(1, nx-1):
            u_new[i] = u[i] + alpha * dt / dx**2 * (u[i+1] - 2*u[i] + u[i-1])
        u = u_new

    return x, u

def main():
    # Load configuration from file
    with open('config.json', 'r') as f:
        config = json.load(f)

    # Extract parameters
    length = config['length']
    nx = config['nx']
    nt = config['nt']
    alpha = config['alpha']
    initial_temp = config['initial_temp']
    boundary_left = config['boundary_left']
    boundary_right = config['boundary_right']
    output_file = config['output_file']

    # Solve the heat equation
    x, u = solve_heat_equation(length, nx, nt, alpha, initial_temp, boundary_left, boundary_right)

    # Write results to output file
    with open(output_file, 'w') as f:
        f.write("x\tu\n")
        for xi, ui in zip(x, u):
            f.write(f"{xi:.6f}\t{ui:.6f}\n")

    print(f"Results written to {output_file}")

if __name__ == "__main__":
    main()