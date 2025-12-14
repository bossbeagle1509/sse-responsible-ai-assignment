# Heat Equation Solver

This Python project solves the 1D heat equation using the explicit finite difference method. The heat equation describes how heat diffuses through a material over time.

## Mathematical Background

The 1D heat equation is:

∂u/∂t = α ∂²u/∂x²

Where:
- u(x,t) is the temperature at position x and time t
- α is the thermal diffusivity

## Features

- Solves the 1D heat equation numerically
- Reads parameters from a JSON configuration file
- Outputs results to a text file
- Includes unit tests for validation

## Installation

1. Ensure you have Python 3.6+ installed.
2. Install required dependencies:
   ```
   pip install numpy
   ```

## Usage

1. Edit `config.json` to set your desired parameters:
   - `length`: Length of the domain
   - `nx`: Number of spatial grid points
   - `nt`: Number of time steps
   - `alpha`: Thermal diffusivity
   - `initial_temp`: Initial temperature throughout the domain
   - `boundary_left`: Temperature at the left boundary (x=0)
   - `boundary_right`: Temperature at the right boundary (x=length)
   - `output_file`: Path to the output file

2. Run the solver:
   ```
   python heat_solver.py
   ```

3. The results will be written to the specified output file in tab-separated format.

## Running Tests

To run the unit tests:
```
python -m unittest test_heat_solver.py
```

## Configuration Example

```json
{
    "length": 1.0,
    "nx": 100,
    "nt": 1000,
    "alpha": 0.01,
    "initial_temp": 0.0,
    "boundary_left": 100.0,
    "boundary_right": 0.0,
    "output_file": "output.txt"
}
```

## Output Format

The output file contains two columns:
- `x`: Spatial coordinate
- `u`: Temperature at that position

## Limitations

- Uses explicit Euler method, which is conditionally stable
- Assumes constant thermal diffusivity
- 1D only (planar geometry)

## Contributing

Feel free to submit issues or pull requests for improvements.