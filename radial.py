# Class for a radial object
# https://www.movable-type.co.uk/scripts/latlong-vectors.html
# "these formulations take x pointing to 0°N,0°E, y pointing to 0°N,90°E, 
#  and z pointing to 90°N (making a right-handed vector coordinate system)"

import numpy as np

class Radial:

    def __init__(self, lat: float, lon: float, mag_radial: float, 
                 mag_var: float):
        """Initializes the Radial object

        Args:
            lat: Latitude of radial origin in decimal
            lon: Longitude of radial origin in decimal
            mag_radial: Radial relative to magnetic north
            mag_var: Magnetic variation at the radial point of origin
                     East - positive
                     West - negative
        """
        self.lat = lat 
        self.lon = lon 
        self.mag_radial = mag_radial 
        self.mag_var = mag_var
        self.true_radial = mag_radial + mag_var
        
        # Convert lat/long and radial to radians
        lat = np.radians(self.lat)
        lon = np.radians(self.lon)
        rad = np.radians(self.true_radial)
        
        # Create cartesian vector for radial origin
        x = np.cos(lat) * np.cos(lon)
        y = np.cos(lat) * np.sin(lon)
        z = np.sin(lat)
        self.cart = np.array([x, y, z])

        # Compute great-circle based on location and radial
        x = np.sin(lon) * np.cos(rad) - np.sin(lat) * np.cos(lon) * np.sin(rad)
        y = -np.cos(lon) * np.cos(rad) - np.sin(lat) * np.sin(lon) * np.sin(rad)
        z = np.cos(lat) * np.sin(rad)
        self.gc = np.array([x, y, z]) # Normal vector of great-circle

def main() -> None:
    """Entry point for running this module as a script."""
    r1 = Radial(0, 90, 90, 0)
    print('cartesian:', r1.cart)
    print('gc', r1.gc)


# This block ensures that `main()` runs only when the file is executed
# directly (e.g. `python my_class.py`) and not when the module is imported.
if __name__ == "__main__":
    main()