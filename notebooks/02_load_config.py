from pathlib import Path
import yaml

CONFIG_PATH = Path(r"D:\OneDrive\Data Projects\Proyectos ecosistemas\Proyecto_clasificacion_reviews_ruido\configs\paths.yml")

with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    cfg = yaml.safe_load(f)

REVIEWS_ALL = Path(cfg["reviews_all_path"])
TRAIN_LABELED = Path(cfg["train_labeled_path"])

print("REVIEWS_ALL:", REVIEWS_ALL)
print("TRAIN_LABELED:", TRAIN_LABELED)
print("exists reviews:", REVIEWS_ALL.exists())
print("exists train:", TRAIN_LABELED.exists())