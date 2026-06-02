# -*- coding: utf-8 -*-
"""
Data loading and processing module for the Mathematical Structures Explorer.
This module provides utilities to load and preprocess data needed for visualizations.
"""

import numpy as np

# Example: Placeholder to simulate an external data source for chaotic attractors
def load_chaotic_attractor_data():
    """
    Simulates the loading of data for a chaotic attractor.

    :return: A NumPy array representing the data of the chaotic attractor.
    """
    t = np.linspace(0, 100, 10000)
    x = np.sin(t) * np.cos(t * 0.1)
    y = np.cos(t) * np.sin(t * 0.1)
    z = np.sin(t * 0.2)
    return np.column_stack((x, y, z))

# Example: Generates data for a torus
def load_torus_data(num_points=10000, major_radius=1.0, minor_radius=0.4):
    """
    Generate 3D coordinates for a torus.

    :param num_points: Number of data points to generate.
    :param major_radius: Radius from the center of the hole to the center of the tube.
    :param minor_radius: Radius of the tube.
    :return: A NumPy array of shape (num_points, 3) representing the torus.
    """
    theta = np.linspace(0, 2 * np.pi, int(np.sqrt(num_points)))
    phi = np.linspace(0, 2 * np.pi, int(np.sqrt(num_points)))
    theta, phi = np.meshgrid(theta, phi)

    x = (major_radius + minor_radius * np.cos(phi)) * np.cos(theta)
    y = (major_radius + minor_radius * np.cos(phi)) * np.sin(theta)
    z = minor_radius * np.sin(phi)

    return np.column_stack((x.ravel(), y.ravel(), z.ravel()))

# Example: Generates data for a Mobius strip
def load_mobius_strip_data(num_points=10000, width=0.2):
    """
    Generate 3D coordinates for a Mobius strip.

    :param num_points: Number of data points to generate.
    :param width: The width of the Mobius strip.
    :return: A NumPy array of shape (num_points, 3) representing the Mobius strip.
    """
    t = np.linspace(0, 2 * np.pi, num_points)
    u = np.linspace(-width, width, num_points // 20)
    t, u = np.meshgrid(t, u)

    x = (1 + u * np.cos(t / 2)) * np.cos(t)
    y = (1 + u * np.cos(t / 2)) * np.sin(t)
    z = u * np.sin(t / 2)

    return np.column_stack((x.ravel(), y.ravel(), z.ravel()))

# Example: Generic preprocessing function
def preprocess_data(data, scale=1.0, rotation=0):
    """
    Preprocess the data by applying scaling and rotation.

    :param data: A NumPy array of shape (n, 3) representing the 3D coordinates.
    :param scale: Scaling factor.
    :param rotation: Rotation angle in degrees (around the z-axis).
    :return: A NumPy array of preprocessed data.
    """
    # Apply scaling
    scaled_data = data * scale

    # Convert rotation to radians
    rotation_rad = np.radians(rotation)

    # Define rotation matrix for z-axis
    rotation_matrix = np.array([
        [np.cos(rotation_rad), -np.sin(rotation_rad), 0],
        [np.sin(rotation_rad), np.cos(rotation_rad), 0],
        [0, 0, 1]
    ])

    # Apply rotation
    rotated_data = scaled_data @ rotation_matrix.T

    return rotated_data

# Example: Unit test
if __name__ == "__main__":
    print("Testing data loader...")

    # Test chaotic attractor data loading
    attractor_data = load_chaotic_attractor_data()
    print(f"Chaotic Attractor Data Shape: {attractor_data.shape}")

    # Test torus data loading
    torus_data = load_torus_data()
    print(f"Torus Data Shape: {torus_data.shape}")

    # Test Mobius strip data loading
    mobius_data = load_mobius_strip_data()
    print(f"Mobius Strip Data Shape: {mobius_data.shape}")

    # Test preprocessing
    preprocessed_data = preprocess_data(torus_data, scale=2.0, rotation=45)
    print(f"Preprocessed Torus Data Shape: {preprocessed_data.shape}")