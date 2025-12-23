from noise import pnoise2
from PIL import Image

# Your 8 fixed palette colors (blue gradient)
# hex_colors = ['9BF8F4', '95E6F4', '8ED4F5', '88C2F5', '82B1F6', '7C9FF6', '758DF7', '6F7BF7'] # cyan
hex_colors = ['FFB88E', 'FCAA86', 'F99C7D', 'F68E75', 'F3816C', 'F07364', 'ED655B', 'EA5753'] # peach
colors = [tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) for h in hex_colors]

# Define custom thresholds
thresholds = [0.4]  # end of first color range
step = (0.6 - 0.4) / 6
for i in range(1, 7):
    thresholds.append(0.4 + i * step)
thresholds.append(1.0)  # end of last range

# Image settings
width, height = 1000, 1000
scale = 200.0
octaves = 5
persistence = 0.5
lacunarity = 2.3

img = Image.new('RGB', (width, height))
pixels = img.load()

for y in range(height):
    for x in range(width):
        # Perlin noise sample
        nx = x / scale
        ny = y / scale
        noise_val = pnoise2(nx, ny,
                            octaves=octaves,
                            persistence=persistence,
                            lacunarity=lacunarity,
                            repeatx=999999, repeaty=999999,
                            base=0)
        t = (noise_val + 1) / 2  # normalize to [0,1]

        # Choose color based on thresholds
        for i in range(len(thresholds)):
            if t <= thresholds[i]:
                pixels[x, y] = colors[i]
                break

img.save("perlin_custom_thresholds.png", optimize=True, compress_level=9)
print("Saved with custom color threshold mapping ✅")
