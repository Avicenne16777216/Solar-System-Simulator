![Solar System Animation](solar_system.gif)
🪐 Keplerian Solar System Simulator

A Python-based orbital mechanics simulation that models the relative motion of the eight planets in our solar system using Matplotlib's animation framework.

🚀 Overview
This project goes beyond simple animation by implementing **Orbital Progress Logic. Instead of arbitrary movement, each planet’s velocity is tied to its orbital period, ensuring that the inner planets (like Mercury) complete their "years" significantly faster than the outer giants (like Neptune), maintaining astronomical ratios.

🛠️ Technical Features
- Dynamic Data-Driven Architecture: All planetary constants (distance, period, size) are stored in a central configuration, making the engine scalable.
- Coordinate Transformation: Real-time conversion of polar coordinates (r, theta) to Cartesian (x, y) for plotting.
- Persistent State Tracking: Implements randomized starting positions (phi) for each planet to simulate a non-aligned orbital state.
- Optimized Rendering: Utilizes `Blitting` and disabled frame-caching to ensure high-performance, infinite loop execution without memory leaks.

🧮 The Mathematics

(See the LaTeX file)

📦 How to Run
1. Ensure you have `numpy` and `matplotlib` installed.
2. Run the script: `python solarsystem.py`