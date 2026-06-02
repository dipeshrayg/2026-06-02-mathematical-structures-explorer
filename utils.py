# -*- coding: utf-8 -*-
"""
Utility functions for the Mathematical Structures Explorer.
This module provides helper functions for data processing and visualization.
"""

import numpy as np

def normalize_data(data):
    """
    Normalize data points to fit within the range [-1, 1].

    :param data: A NumPy array of shape (n, 3) representing the 3D coordinates.
    :return: A NumPy array of normalized data.
    """
    # Calculate min and max for each axis
    min_vals = np.min(data, axis=0)
    max_vals = np.max(data, axis=0)

    # Prevent division by zero
    range_vals = max_vals - min_vals
    range_vals[range_vals == 0] = 1

    # Normalize to [-1, 1]
    normalized_data = 2 * ((data - min_vals) / range_vals) - 1

    return normalized_data

def calculate_center_of_mass(data):
    """
    Calculate the center of mass for a set of 3D points.

    :param data: A NumPy array of shape (n, 3) representing the 3D coordinates.
    :return: A 1D NumPy array of size 3 representing the center of mass.
    """
    return np.mean(data, axis=0)

def rotate_data(data, axis, angle):
    """
    Rotate 3D data points around a specified axis by a given angle.

    :param data: A NumPy array of shape (n, 3) representing the 3D coordinates.
    :param axis: A string indicating the axis of rotation ('x', 'y', or 'z').
    :param angle: Rotation angle in degrees.
    :return: A NumPy array of rotated data points.
    """
    angle_rad = np.radians(angle)

    if axis == 'x':
        rotation_matrix = np.array([
            [1, 0, 0],
            [0, np.cos(angle_rad), -np.sin(angle_rad)],
            [0, np.sin(angle_rad), np.cos(angle_rad)]
        ])
    elif axis == 'y':
        rotation_matrix = np.array([
            [np.cos(angle_rad), 0, np.sin(angle_rad)],
            [0, 1, 0],
            [-np.sin(angle_rad), 0, np.cos(angle_rad)]
        ])
    elif axis == 'z':
        rotation_matrix = np.array([
            [np.cos(angle_rad), -np.sin(angle_rad), 0],
            [np.sin(angle_rad), np.cos(angle_rad), 0],
            [0, 0, 1]
        ])
    else:
        raise ValueError("Invalid rotation axis. Use 'x', 'y', or 'z'.")

    return data @ rotation_matrix.T

def generate_color_gradient(data, colormap='viridis'):
    """
    Generate a color gradient for 3D points based on their z-values.

    :param data: A NumPy array of shape (n, 3) representing the 3D coordinates.
    :param colormap: The name of the colormap to use (default: 'viridis').
    :return: An array of RGBA color values.
    """
    from matplotlib import cm

    # Normalize z-values to [0, 1]
    z_vals = data[:, 2]
    z_normalized = (z_vals - np.min(z_vals)) / (np.max(z_vals) - np.min(z_vals))

    # Get the colormap
    cmap = cm.get_cmap(colormap)

    # Map normalized z-values to colors
    colors = cmap(z_normalized)

    return colors

# Example usage for debugging
if __name__ == "__main__":
    # Generate sample data
    data = np.random.rand(100, 3) * 10 - 5  # Random points in range [-5, 5]

    # Normalize data
    normalized_data = normalize_data(data)
    print("Normalized Data:", normalized_data)

    # Calculate center of mass
    center_of_mass = calculate_center_of_mass(data)
    print("Center of Mass:", center_of_mass)

    # Rotate data around z-axis
    rotated_data = rotate_data(data, axis='z', angle=45)
    print("Rotated Data (Z-axis, 45°):", rotated_data)

    # Generate color gradient
    colors = generate_color_gradient(data)
    print("Color Gradient:", colors)