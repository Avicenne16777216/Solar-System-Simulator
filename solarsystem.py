import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import random

# 1. Setup Environment
fig, ax = plt.subplots(figsize=(8, 8))
fig.set_facecolor("#0B0D11")
ax.set_facecolor("#0B0D11")
ax.set_xlim(-45, 45)
ax.set_ylim(-45, 45)
ax.set_aspect('equal')
ax.axis('off')

centerx, centery = 0, 0

# 2. Data Structure
planets_config = {
    "Mercury": {"dist": 5,  "period": 0.24, "color": "#A5A5A5", "size": 4},
    "Venus":   {"dist": 8,  "period": 0.62, "color": "#E3BB76", "size": 7},
    "Earth":   {"dist": 12, "period": 1.0,  "color": "#2271B3", "size": 8},
    "Mars":    {"dist": 16, "period": 1.88, "color": "#E27B58", "size": 6},
    "Jupiter": {"dist": 22,  "period": 11.86, "color": "#D39C7E", "size": 12},
    "Saturn":   {"dist": 28,  "period": 29.45, "color": "#C5AB6E", "size": 10},
    "Uranus":   {"dist": 34, "period": 84.02,  "color": "#BBE1E4", "size": 8},
    "Neptune":    {"dist": 40, "period": 164.8, "color": "#6081FF", "size": 8},
}

# 3. Create Planet Objects (The dots)
# We store names in a list so the order is guaranteed
planet_names = list(planets_config.keys())
planet_plots = []

for name in planet_names:
    data = planets_config[name]

    data["start_angle"] = random.uniform(0, 2 * np.pi) # Random starting angle for each planet. 

    # Draw the orbit line first for excellence
    orbit = plt.Circle((centerx, centery), data["dist"], color='white', fill=False, alpha=0.1)
    ax.add_artist(orbit)
    
    # Create the planet dot
    obj, = ax.plot([], [], marker="o", color=data["color"], markersize=data["size"])
    planet_plots.append(obj)

# Draw the Sun
ax.plot(0, 0, marker="o", color="yellow", markersize=15, zorder=5)

# Planet Labels
planet_labels = []
for name in planet_names:
    # Create an empty text object
    txt = ax.text(0, 0, name, color="white", fontsize=8)
    planet_labels.append(txt)

# Year-Counting
year_text = ax.text(-40, 40, '', color='white', fontsize=12, fontweight='bold')

# 4. The Animation Logic
def animate(frame):
    # 'frame' acts as our time variable (t)
    for i, name in enumerate(planet_names):
        data = planets_config[name]
        
        # Calculate Angular Velocity: 2*pi / Period
        # We multiply by a 'time_step' to control global speed
        time_step = 0.05
        # orbital_progress = angle 
        # This math help us determine how many laps around the sun each planet will do, using earth's period as a reference. 
        """ Si time_step = 1, la terre fait 1 tour complet en 1s (la formule devient simplement = frame(0,1,2,3...)/1 = 0,1,2,3...).
            A frame = 50, la terre aura donc fait 50 tours parce que la time_step = 1. Lorsque la time_step = 0.05, la terre demeure la référence
            mais a besoin de 20 fois plus de temps pour faire un tour complet. Ainsi donc, le temps que prendront les autres planètes sera proportionnel 
            à leur Période. En définitive, orbital_progress (pour la terre) = la terre prendra combien de temps pour faire un tour complet, 
            ayant obtenu ce temps, cette valeur, on détermine la distance parcouru après chaque time_step = 0.05, comprenant que pour que la
            terre fasse un tour complet le numérateur doit être = 1, soit 20 frames * 0.05. 
        """
        orbital_progress = ((frame * time_step) / data["period"]) + data["start_angle"] # This is to give the correct angle at which each frame will increase to complete a 360° tour according to the period of each planet. updt: Now, it'll give a random starting angle to each planet
        
        # Polar to Cartesian, Using our angle to update the position for both axis: 
        x = (centerx) + data["dist"] * np.cos(orbital_progress)
        y = (centery) + data["dist"] * np.sin(orbital_progress)
        
        # Update the specific planet plot, for each planet dot
        planet_plots[i].set_data([x], [y])

        # Labels
        planet_labels[i].set_position((x + 1, y + 1)) # Offset slightly so it's not on top of the planet

        # Updating the Year-Counting
        # Better math: frames * time_step / (2 * pi)
        # earth_years = (frame * time_step) / (2 * np.pi) 
        earth_years = frame * time_step / planets_config["Earth"]["period"] # Twist! 
        year_text.set_text(f'Earth Years: {earth_years:.2f}')
                
    return planet_plots + planet_labels + [year_text] # Combining the two list to a single one as required by the blit=True below. updt: + year-text

# 5. |> Run 
anim = animation.FuncAnimation(fig, animate, interval=30, blit=True, cache_frame_data=False) # This last parameter will hel^p remove the warning due to the absence of frame=value. 
plt.show()