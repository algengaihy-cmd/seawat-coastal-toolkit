"""Salinity-section plotting in a consistent publication style."""
from __future__ import annotations
import numpy as np

def salinity_figure(field, *, title="", model_length=400.0, thickness=30.0,
                    vmax=36.0, contour=18.0):
    """Return a matplotlib figure of a concentration section (blue to red)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list("seawat", [
        (0, "#1f3fe0"), (0.08, "#1f3fe0"), (0.3, "#19a6c4"), (0.5, "#2ec24a"),
        (0.68, "#f2e600"), (0.82, "#f07a1a"), (0.95, "#d8302a"), (1, "#d8302a")])
    fig, ax = plt.subplots(figsize=(10, 2.4))
    ax.imshow(field, extent=(0, model_length, 0, thickness), origin="upper",
              aspect="auto", cmap=cmap, vmin=0, vmax=vmax, interpolation="bilinear")
    nlay, ncol = field.shape
    x = (np.arange(ncol) + 0.5) * model_length / ncol
    z = thickness - (np.arange(nlay) + 0.5) * thickness / nlay
    ax.contour(x, z, field, levels=[contour], colors="k", linewidths=0.6, linestyles="--")
    ax.set_xlabel("Distance from inland boundary (m)")
    ax.set_ylabel("Elevation (m)")
    if title:
        ax.set_title(title)
    fig.tight_layout()
    return fig
