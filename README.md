# Mathematical Structures Explorer

The **Mathematical Structures Explorer** is an interactive visualization tool for exploring abstract mathematical structures in 3D. This project leverages Python's visualization libraries to generate and manipulate stunning visualizations of complex geometries such as chaotic attractors, toroidal surfaces, and Möbius strips.

## Project Overview

This application allows users to:

- **Interactively explore mathematical structures:** Users can select a structure, adjust its scale, rotate it, and toggle between visualization modes.
- **Visualize abstract concepts:** The tool demonstrates advanced mathematical geometries in a visually intuitive way, making it accessible to educators, students, and enthusiasts.
- **Experience interactive data visualization:** A responsive interface provides real-time updates to reflect user inputs, making the exploration process engaging and informative.

### Key Features

1. **Select Mathematical Structures**: Explore various structures like:
   - Chaotic Attractor
   - Torus
   - Möbius Strip
2. **Adjustable Parameters**:
   - **Scale**: Zoom in or out on the visualization to observe details or get a broader view.
   - **Rotation**: Rotate the structure in 3D space to view it from different angles.
3. **Visualization Modes**: Toggle between different modes to see variations in the graphical representation of the mathematical structures.

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd mathematical-structures-explorer
   ```

2. **Set up a virtual environment** (optional but recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Python application**:
   ```bash
   python app.py
   ```

This will launch the application and allow you to explore the mathematical structures in a separate window.

## Web Preview (JavaScript Demonstration)

A simple **web-based demonstration** is available directly via the `index.html` file located in the root of the project. To view it:

1. Open the `index.html` file in your favorite web browser.
2. Use the dropdown menu to select different structures.
3. Adjust the scale and rotation using the provided sliders.
4. Toggle between visualization modes using the button.

No additional setup is required for the web interface.

## How It Works

### Architecture
The project is built using a modular architecture with the following components:

- **`app.py`**: Manages application logic, processes user inputs, and generates visualizations based on the selected parameters.
- **`data_loader.py`**: Handles data generation and preprocessing for different mathematical structures.
- **`visualization.py`**: Contains the visualization logic for rendering the mathematical structures using Matplotlib.
- **`utils.py`**: Provides utility functions for data normalization, rotation, and color gradient generation.
- **`index.html`**: A web-based interface for instant visualization and interaction.

### Key Algorithms

1. **Chaotic Attractor**: Visualizes complex trajectories using sinusoidal equations.
2. **Torus Generation**: Computes 3D points on a toroidal surface using parametric equations.
3. **Möbius Strip**: Dynamically generates a 3D Möbius strip with adjustable width.

### Data Flow

1. Data is generated or loaded in `data_loader.py`.
2. The data is preprocessed (scaled, rotated, etc.) using utility functions.
3. Visualizations are rendered using functions in `visualization.py`.
4. User input is handled either via the **Python CLI application** (`app.py`) or the **web-based interface** (`index.html`).

## Application Controls

### Python Application

1. Run the application via `python app.py`.
2. Select a structure and parameters using the CLI or modify the defaults in the code.
3. The visualization will be displayed in a separate window.

### Web Interface

- **Dropdown Menu**: Select a mathematical structure to visualize.
- **Scale Slider**: Adjust the scale of the visualization.
- **Rotation Slider**: Rotate the structure in 3D space.
- **Toggle Button**: Switch between different visualization modes.

Controls are responsive, and changes are reflected immediately in the web canvas.

## What It Demonstrates

- **Interactive Data Visualization**: Real-time updates to user inputs.
- **Exploration of Mathematical Structures**: Displays complex geometries in an intuitive visual format.
- **Cross-Domain Visualizations**: Combines mathematics and programming to create unique, informative visuals.
- **Educational Tool**: Ideal for teaching and learning abstract mathematical concepts.

## Acknowledgements

- **Matplotlib**: Used for rendering 3D visualizations.
- **NumPy**: Used for mathematical computations and data manipulation.
- **Altair & Plotly**: Libraries employed for data processing and visualization.

This project was built with the intention of making advanced mathematical concepts accessible and engaging for learners and researchers.

## License

This project is licensed under the [MIT License](LICENSE).

---

For any questions or contributions, feel free to reach out or open an issue in the repository.