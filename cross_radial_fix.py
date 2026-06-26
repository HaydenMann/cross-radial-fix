import numpy as np
from radial import Radial

# Convert cartesian to lat/long
def cartesian_to_latlon(xyz: np.ndarray):
    x = xyz[0]
    y = xyz[1]
    z = xyz[2]

    lat = np.arctan2(z, np.sqrt(x**2 + y**2))
    lon = np.arctan2(y, x)

    # Convert to degrees
    lat = np.degrees(lat)
    lon = np.degrees(lon)

    return lat, lon

# OGD = Radial(41.2240950, -112.0982408, 105.9, 14)
# TCH = Radial(40.8502592, -111.9819056, 12, 16)

r1 = Radial(42, -114, 180, 0)
r2 = Radial(42, -111, 240.74, 0)

# Compute vector where great-circles intersect (cross product of great-circle normal vectors)
cross1 = np.cross(r1.gc, r2.gc) # first crossing
cross2 = np.cross(r2.gc, r1.gc) # second crossing on opposite side of globe

# Determine crossing closest to first radial origin with dot product
if np.dot(r1.cart, cross1) >= 0:
    nearest_cross = cross1
else:
    nearest_cross = cross2

lat, lon = cartesian_to_latlon(nearest_cross) # Convert Cartesian to lat/lon
print("Nearest cross-radial fix: ", lat, ', ', lon)    

print("cross1 dot product: ", np.dot(r1.cart, cross1))
print("cross2 dot product: ", np.dot(r1.cart, cross2))