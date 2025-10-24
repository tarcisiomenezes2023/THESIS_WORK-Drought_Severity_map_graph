import xarray as xr
import matplotlib.pyplot as plt
import os
import warnings
warnings.filterwarnings("ignore")

# Garantir backend correto
plt.switch_backend('Agg')  # backend para salvar imagens mesmo sem interface gráfica

print("🔹 Loading SPEI data...")
ds = xr.open_dataset("spei12.nc")

if "lon" in ds.dims and "lat" in ds.dims:
    ds = ds.rename({"lon": "x", "lat": "y"})
spei = ds["spei"]

# Coordenadas aproximadas do centro da bacia
lon_center = -44
lat_center = -12

print("🔹 Extracting SPEI time series at basin center...")
spei_point = spei.sel(x=lon_center, y=lat_center, method="nearest")
spei_series = spei_point.sel(time=slice("2000-01-01","2020-12-31"))

print("🔹 Plotting and saving the figure...")
plt.figure(figsize=(12,6))
spei_series.plot(color='blue', linewidth=2, label='SPEI-12 no Centro da Bacia')

plt.axvspan("2013-01-01","2017-12-31", color='red', alpha=0.3, label="Seca Extrema (2013–2017)")
plt.axhline(0, color='black', linewidth=1)

plt.title("SPEI-12 no Centro da Bacia do Rio São Francisco (2000–2020)", fontsize=16)
plt.ylabel("Índice SPEI-12")
plt.xlabel("Ano")
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()

# salvar
output_file = "Figure1_SPEI12_SF_time_series_center.png"
plt.savefig(output_file, dpi=300)

# Verificação de salvamento
if os.path.exists(output_file):
    print(f"✅ Figura salva com sucesso: {output_file}")
else:
    print("❌ ERRO: figura NÃO foi salva!")

# Mostrar mesmo com backend Agg
try:
    plt.switch_backend('TkAgg')  # tentar exibir interativamente
    plt.show()
except:
    print("ℹ️ O ambiente não permite exibir janelas gráficas. A figura foi salva no arquivo.")
