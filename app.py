# -*- coding: utf-8 -*-
"""
Application logic for the Mathematical Structures Explorer.
This script processes data, generates visualizations, and handles user input.
"""

import numpy as np
import matplotlib.pyplot as plt
from visualization import draw_chaotic_attractor, draw_torus, draw_mobius_strip

# State management for the application
class VisualizationApp:
    def __init__(self):
        self.state = {
            'structure': 'chaotic-attractor',  # Default visualization structure
            'scale': 1.0,                     # Default scale
            'rotation': 0,                    # Default rotation in degrees
            'mode': 'default'                 # Default visualization mode
        }

    def process_user_input(self, structure, scale, rotation, mode):
        """
        Update the state based on user input.

        :param structure: The name of the selected structure.
        :param scale: The scale value for the visualization.
        :param rotation: The rotation angle in degrees.
        :param mode: The visualization mode.
        """
        self.state['structure'] = structure
        self.state['scale'] = float(scale)
        self.state['rotation'] = float(rotation)
        self.state['mode'] = mode

    def generate_visualization(self):
        """
        Generate the visualization based on the current state.
        
        :return: A matplotlib figure.
        """
        structure = self.state['structure']

        if structure == 'chaotic-attractor':
            return draw_chaotic_attractor(self.state['scale'], self.state['rotation'])

        elif structure == 'torus':
            return draw_torus(self.state['scale'], self.state['rotation'])

        elif structure == 'mobius-strip':
            return draw_mobius_strip(self.state['scale'], self.state['rotation'])

        else:
            raise ValueError(f"Unknown structure: {structure}")

# Main entry point for testing
if __name__ == "__main__":
    app = VisualizationApp()

    # Simulate user input for testing
    print("Testing VisualizationApp...")
    app.process_user_input('torus', 2.0, 45, 'default')

    print("State after processing input:", app.state)

    # Generate and display visualization
    fig = app.generate_visualization()
    plt.show()