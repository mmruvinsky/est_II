"""
Análisis de Ventaja de Localía — Liga Profesional Argentina 2023
Fuente: FBref.com
"""

from io import StringIO
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import warnings
warnings.filterwarnings("ignore")

# ─── CONFIGURACIÓN ───────────────────────────────────────────────────────────
HTML_PATH = "/home/mmruvinsky/Documents/Facultad/Estadística Aplicada II/fut_datos/2023 Liga Profesional Argentina Stats _ FBref.com.html"
# Cambiar por la ruta donde tengas el archivo si es necesario
# HTML_PATH = "/ruta/completa/al/archivo.html"


# ─── CARGA DE DATOS ──────────────────────────────────────────────────────────
with open(HTML_PATH, "r", encoding="utf-8") as f:
    html = f.read()

html = html.replace("<!--", "").replace("-->", "")
tables = pd.read_html(StringIO(html))

# Tabla Home vs Away (índice 10)
df = tables[10].copy()
df.columns = ['_'.join(c).strip('_') for c in df.columns]
df.rename(columns={
    'Unnamed: 1_level_0_Squad': 'Squad',
    'Unnamed: 0_level_0_Rk': 'Rk'
}, inplace=True)

# Tabla general (índice 9)
tabla_general = tables[9].copy()


# ─── MÉTRICAS DERIVADAS ──────────────────────────────────────────────────────
df['Delta_PtsPM']   = df['Home_Pts/MP'] - df['Away_Pts/MP']
df['Delta_GD']      = df['Home_GD']     - df['Away_GD']
df['Delta_GF']      = df['Home_GF']     - df['Away_GF']
df['Delta_W']       = df['Home_W']      - df['Away_W']


# ─── ESTADÍSTICAS GLOBALES ───────────────────────────────────────────────────
print("=" * 65)
print("  VENTAJA DE LOCALÍA — LIGA PROFESIONAL ARGENTINA 2023")
print("=" * 65)

H_MP  = df['Home_MP'].sum()
A_MP  = df['Away_MP'].sum()
H_W   = df['Home_W'].sum()
H_D   = df['Home_D'].sum()
H_L   = df['Home_L'].sum()
A_W   = df['Away_W'].sum()
A_D   = df['Away_D'].sum()
A_L   = df['Away_L'].sum()
H_GF  = df['Home_GF'].sum()
H_GA  = df['Home_GA'].sum()
A_GF  = df['Away_GF'].sum()
A_GA  = df['Away_GA'].sum()
H_Pts = df['Home_Pts'].sum()
A_Pts = df['Away_Pts'].sum()

print(f"\n{'':>20} {'LOCAL':>10} {'VISITA':>10}")
print("-" * 42)
print(f"{'Partidos jugados':>20} {H_MP:>10} {A_MP:>10}")
print(f"{'Victorias':>20} {H_W:>10} {A_W:>10}")
print(f"{'Empates':>20} {H_D:>10} {A_D:>10}")
print(f"{'Derrotas':>20} {H_L:>10} {A_L:>10}")
print(f"{'Goles a favor':>20} {H_GF:>10} {A_GF:>10}")
print(f"{'Goles en contra':>20} {H_GA:>10} {A_GA:>10}")
print(f"{'Puntos totales':>20} {H_Pts:>10} {A_Pts:>10}")
print(f"{'Pts/partido':>20} {H_Pts/H_MP:>10.3f} {A_Pts/A_MP:>10.3f}")
print(f"{'Goles/partido':>20} {H_GF/H_MP:>10.3f} {A_GF/A_MP:>10.3f}")
print(f"{'% victorias':>20} {H_W/H_MP*100:>9.1f}% {A_W/A_MP*100:>9.1f}%")
print(f"{'% empates':>20} {H_D/H_MP*100:>9.1f}% {A_D/A_MP*100:>9.1f}%")
print(f"{'% derrotas':>20} {H_L/H_MP*100:>9.1f}% {A_L/A_MP*100:>9.1f}%")


# ─── TESTS ESTADÍSTICOS ──────────────────────────────────────────────────────
print("\n" + "=" * 65)
print("  TESTS ESTADÍSTICOS (Wilcoxon pareado)")
print("=" * 65)

variables = [
    ("Pts/MP",    'Home_Pts/MP',  'Away_Pts/MP'),
    ("Goles GF",  'Home_GF',      'Away_GF'),
    ("Diferencia de gol", 'Home_GD', 'Away_GD'),
    ("Victorias", 'Home_W',       'Away_W'),
]

for nombre, col_h, col_a in variables:
    stat, p = stats.wilcoxon(df[col_h], df[col_a])
    sig = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else "ns"
    media_h = df[col_h].mean()
    media_a = df[col_a].mean()
    print(f"\n{nombre}:")
    print(f"  Media LOCAL={media_h:.3f}  |  Media VISITA={media_a:.3f}")
    print(f"  Wilcoxon W={stat:.1f}, p={p:.6f}  {sig}")

print("\n  Significancia: *** p<0.001 | ** p<0.01 | * p<0.05 | ns no significativo")


# ─── RANKING VENTAJA POR EQUIPO ──────────────────────────────────────────────
print("\n" + "=" * 65)
print("  RANKING DE VENTAJA DE LOCALÍA POR EQUIPO (ΔPts/MP)")
print("=" * 65)
ranking = df[['Squad', 'Home_Pts/MP', 'Away_Pts/MP', 'Delta_PtsPM',
              'Home_GD', 'Away_GD', 'Delta_GD']].sort_values('Delta_PtsPM', ascending=False)
print(ranking.to_string(index=False))


# ─── GRÁFICO 1: Puntos locales vs visitantes ─────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Ventaja de Localía — LPF 2023", fontsize=16, fontweight='bold')

# --- Subplot 1: Scatter Pts/MP local vs visita ---
ax1 = axes[0, 0]
colors = ['#2ecc71' if row['Delta_PtsPM'] > 0 else '#e74c3c'
          for _, row in df.iterrows()]
ax1.scatter(df['Away_Pts/MP'], df['Home_Pts/MP'], c=colors, s=80, alpha=0.8, zorder=3)
lim = max(df['Home_Pts/MP'].max(), df['Away_Pts/MP'].max()) + 0.1
ax1.plot([0, lim], [0, lim], 'k--', alpha=0.4, label='Local = Visita')
ax1.set_xlabel("Pts/MP de Visita")
ax1.set_ylabel("Pts/MP de Local")
ax1.set_title("Rendimiento Local vs Visita por equipo")
ax1.legend(fontsize=8)
ax1.grid(alpha=0.3)
# Etiquetar outliers
for _, row in df.iterrows():
    if abs(row['Delta_PtsPM']) > 0.9 or row['Squad'] == 'Talleres–C':
        ax1.annotate(row['Squad'], (row['Away_Pts/MP'], row['Home_Pts/MP']),
                     fontsize=6.5, ha='left', va='bottom',
                     xytext=(3, 3), textcoords='offset points')

# --- Subplot 2: Delta Pts/MP horizontal bar ---
ax2 = axes[0, 1]
ranking_plot = df.sort_values('Delta_PtsPM')
bar_colors = ['#e74c3c' if v < 0 else '#2ecc71' for v in ranking_plot['Delta_PtsPM']]
ax2.barh(ranking_plot['Squad'], ranking_plot['Delta_PtsPM'], color=bar_colors, edgecolor='white', height=0.7)
ax2.axvline(0, color='black', linewidth=0.8)
ax2.set_xlabel("ΔPts/MP (Local − Visita)")
ax2.set_title("Ventaja de localía por equipo")
ax2.tick_params(axis='y', labelsize=7)
ax2.grid(axis='x', alpha=0.3)

# --- Subplot 3: Distribución de resultados ---
ax3 = axes[1, 0]
categorias = ['Victorias', 'Empates', 'Derrotas']
local_vals  = [H_W/H_MP*100, H_D/H_MP*100, H_L/H_MP*100]
visita_vals = [A_W/A_MP*100, A_D/A_MP*100, A_L/A_MP*100]
x = np.arange(len(categorias))
w = 0.35
ax3.bar(x - w/2, local_vals,  w, label='Local',  color='#3498db', alpha=0.85)
ax3.bar(x + w/2, visita_vals, w, label='Visita', color='#e67e22', alpha=0.85)
ax3.set_xticks(x)
ax3.set_xticklabels(categorias)
ax3.set_ylabel("% de partidos")
ax3.set_title("Distribución de resultados: Local vs Visita")
ax3.legend()
ax3.grid(axis='y', alpha=0.3)
for i, (lv, vv) in enumerate(zip(local_vals, visita_vals)):
    ax3.text(i - w/2, lv + 0.5, f"{lv:.1f}%", ha='center', fontsize=8)
    ax3.text(i + w/2, vv + 0.5, f"{vv:.1f}%", ha='center', fontsize=8)

# --- Subplot 4: Goles promedio por partido ---
ax4 = axes[1, 1]
equipos_ord = df.sort_values('Home_GF', ascending=False)['Squad']
home_gf_norm = (df.set_index('Squad').loc[equipos_ord, 'Home_GF'] / 
                df.set_index('Squad').loc[equipos_ord, 'Home_MP'])
away_gf_norm = (df.set_index('Squad').loc[equipos_ord, 'Away_GF'] / 
                df.set_index('Squad').loc[equipos_ord, 'Away_MP'])
ax4.plot(range(len(equipos_ord)), home_gf_norm.values, 'o-', color='#3498db', label='Local', linewidth=1.5, markersize=5)
ax4.plot(range(len(equipos_ord)), away_gf_norm.values, 's--', color='#e67e22', label='Visita', linewidth=1.5, markersize=5)
ax4.set_xticks(range(len(equipos_ord)))
ax4.set_xticklabels(equipos_ord, rotation=90, fontsize=6)
ax4.set_ylabel("Goles por partido")
ax4.set_title("Goles/partido Local vs Visita (ord. por GF local)")
ax4.legend()
ax4.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("localia_lpf2023.png", dpi=150, bbox_inches='tight')
print("\n✓ Gráfico guardado: localia_lpf2023.png")
plt.show()


# ─── TABLA RESUMEN PARA INFORME ──────────────────────────────────────────────
print("\n" + "=" * 65)
print("  TABLA RESUMEN — LISTO PARA INFORME")
print("=" * 65)
resumen = pd.DataFrame({
    'Condición':    ['Local', 'Visita'],
    'PJ':           [H_MP,  A_MP],
    'G':            [H_W,   A_W],
    'E':            [H_D,   A_D],
    'P':            [H_L,   A_L],
    'GF':           [H_GF,  A_GF],
    'GA':           [H_GA,  A_GA],
    'GD':           [H_GF-H_GA, A_GF-A_GA],
    'Pts':          [H_Pts, A_Pts],
    'Pts/PJ':       [round(H_Pts/H_MP, 3), round(A_Pts/A_MP, 3)],
    'GF/PJ':        [round(H_GF/H_MP, 3),  round(A_GF/A_MP, 3)],
    '% V':          [round(H_W/H_MP*100,1), round(A_W/A_MP*100,1)],
})
print(resumen.to_string(index=False))