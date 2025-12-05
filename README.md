This Python script generates a 2D cross-section contour plot illustrating the probability density of the Hydrogen atom's $1s$ orbital. It uses the numpy library for mathematical calculations and matplotlib for the visualization. The plot shows how the probability of finding the electron varies with distance from the nucleus.

🔬 Overview

This Python script generates a 2D cross-section contour plot illustrating the probability density of the Hydrogen atom's $1s$ orbital. It uses the numpy library for mathematical calculations and matplotlib for the visualization. The plot shows how the probability of finding the electron varies with distance from the nucleus.

✨ Features

1s Orbital Visualization: Plots the $|\psi_{1s}(r)|^2$ function, representing the probability density distribution.

2D Contour Map: Uses a contour fill plot (contourf) for clear visualization of density gradients.

Customizable Range: The visualization range is defined in terms of Bohr radii ($a_0$).

Clear Labeling: Includes a color bar, axis labels using $\LaTeX$ style for chemical notation (e.g., $a_0$), and a title.

⚛️ Mathematical Basis

The script uses the formula for the probability density of the $1s$ orbital:

$$|\psi_{1s}(r)|^2 = \frac{1}{\pi a_0^3} e^{-2r/a_0}$$

$r$: The distance from the nucleus.

$a_0$: The Bohr radius (set to 1.0 in the code for scaling).

The visualization is a cross-section (x-y plane) where the color intensity represents the value of $|\psi_{1s}(r)|^2$. The density is highest at the nucleus ($r=0$) and decays exponentially as $r$ increases.