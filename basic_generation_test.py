import libraries.optimized_fractals as of
import libraries.palettes as palettes
from libraries.simple_fractal_parameters import *

of.generate_simple_fractal(
    1024,
    1024,
    4.0/1024,
    0.0,
    0.0,
    500,
    1000,
    of.make_coloring(1, palettes.nebula, 50),
    mandelbrot_parameters,
    "temp_images/basic_generation_test.png"
)