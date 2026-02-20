from pathlib import Path

ROOT = Path(r"D:\OneDrive\Data Projects\Proyectos ecosistemas\Proyecto_clasificacion_reviews_ruido")

paths = {
    "root": ROOT,
    "data_raw": ROOT / "data" / "raw",
    "data_interim": ROOT / "data" / "interim",
    "data_processed": ROOT / "data" / "processed",
    "labels": ROOT / "labels",
    "models": ROOT / "models",
    "reports": ROOT / "reports",
    "figures": ROOT / "reports" / "figures",
    "configs": ROOT / "configs",
    "src": ROOT / "src",
}

for k, p in paths.items():
    print(k, "->", p)