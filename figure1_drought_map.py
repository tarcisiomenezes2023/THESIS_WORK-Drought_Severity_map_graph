import xarray as xr
import geopandas as gpd
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import rioxarray

# === 1. Load SPEI ===
ds = xr.open_dataset("spei12.nc")

# Ensure correct dimension names for Rioxarray
if "lon" in ds.dims and "lat" in ds.dims:
    ds = ds.rename({"lon": "x", "lat": "y"})

spei = ds["spei"].rio.write_crs("EPSG:4326")

# === 2. Select drought period 2013–2017 and compute mean ===
spei_period = spei.sel(time=slice("2013-01", "2017-12"))
spei_mean = spei_period.mean(dim="time")

# === 3. Load São Francisco Basin ===
basin = gpd.read_file("sao_francisco_basin.shp").to_crs("EPSG:4326")

# Clip SPEI by basin extent
spei_clip = spei_mean.rio.clip(basin.geometry, basin.crs)

# === 4. Plot ===
fig, ax = plt.subplots(figsize=(10, 10), subplot_kw={"projection": ccrs.PlateCarree()})

# Enhanced scientific colormap and limits
im = spei_clip.plot(
    ax=ax,
    cmap="RdYlBu_r",  # Red=dry, Blue=wet
    vmin=-3, vmax=3,
    cbar_kwargs={
        'label': 'Mean SPEI-12 (2013–2017)\nDrought Severity Index'
    }
)

# Plot basin boundary
basin.boundary.plot(ax=ax, color="black", linewidth=1.5)

# Add title
ax.set_title(
    "Mean 12-Month Drought Severity (SPEI-12)\nSão Francisco River Basin (2013–2017 Drought Event)",
    fontsize=14, pad=20
)

# Add a label for the basin
basin_centroid = basin.geometry.centroid.iloc[0]
ax.text(basin_centroid.x, basin_centroid.y, "São Francisco Basin",
        horizontalalignment='center', fontsize=12, fontweight='bold', color='black')

# Coastlines and layout
ax.coastlines(resolution='110m', linewidth=0.8)
plt.tight_layout()
plt.savefig("Figure1_SPEI12_SF_2013_2017.png", dpi=300, bbox_inches="tight")
plt.show()