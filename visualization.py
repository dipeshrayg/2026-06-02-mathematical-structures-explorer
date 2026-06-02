# -*- coding: utf-8 -*-
"""
Data visualization module for the Mathematical Structures Explorer.
This module provides functions to generate visualizations of different
mathematical structures and handle user interactions.
"""

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from data_loader import load_chaotic_attractor_data, load_torus_data, load_mobius_strip_data, preprocess_data

def draw_chaotic_attractor(scale=1.0, rotation=0):
    """
    Generate a 3D visualization of a chaotic attractor.

    :param scale: Scaling factor.
    :param rotation: Rotation angle in degrees.
    :return: A matplotlib figure object.
    """
    # Load and preprocess data
    data = load_chaotic_attractor_data()
    data = preprocess_data(data, scale, rotation)

    # Create a 3D plot
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    ax.plot(data[:, 0], data[:, 1], data[:, 2], lw=0.5, color='blue')

    # Axes labels
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_title("Chaotic Attractor")

    return fig

def draw_torus(scale=1.0, rotation=0):
    """
    Generate a 3D visualization of a torus.

    :param scale: Scaling factor.
    :param rotation: Rotation angle in degrees.
    :return: A matplotlib figure object.
    """
    # Load and preprocess data
    data = load_torus_data()
    data = preprocess_data(data, scale, rotation)

    # Create a 3D plot
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    ax.scatter(data[:, 0], data[:, 1], data[:, 2], s=1, color='green')

    # Axes labels
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_title("Torus")

    return fig

def draw_mobius_strip(scale=1.0, rotation=0):
    """
    Generate a 3D visualization of a Mobius strip.

    :param scale: Scaling factor.
    :param rotation: Rotation angle in degrees.
    :return: A matplotlib figure object.
    """
    # Load and preprocess data
    data = load_mobius_strip_data()
    data = preprocess_data(data, scale, rotation)

    # Create a 3D plot
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    ax.plot_surface(data[:, 0].reshape(-1, 50),
                    data[:, 1].reshape(-1, 50),
                    data[:, 2].reshape(-1, 50),
                    cmap='viridis', edgecolor='none')
    
    # Axes labels
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_title("Mobius Strip")

    return fig

# Debugging Entry Point
if __name__ == "__main__":
    print("Generating example visualizations...")

    # Example usage for Chaotic Attractor
    fig1 = draw_chaotic_attractor(scale=1.5, rotation=45)
    fig1.show()

    # Example usage for Torus
    fig2 = draw_torus(scale=1.2, rotation=90)
    fig2.show()

    # Example usage for Mobius Strip
    fig3 = draw_mobius_strip(scale=0.8, rotation=30)
    fig3.show()
