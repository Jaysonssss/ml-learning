import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(42)

# Папка для артефактов
out_dir = Path("data")
out_dir.mkdir(parents=True, exist_ok=True)

# Матрица 5x5
A = np.random.randn(5, 5)

# Определитель и обратная
det = float(np.linalg.det(A))
inv = np.linalg.inv(A)

# Сохранение результатов
pd.DataFrame(A).to_csv(out_dir / "matrix.csv", index=False)
pd.DataFrame(inv).to_csv(out_dir / "matrix_inv.csv", index=False)
(out_dir / "matrix_det.txt").write_text(str(det), encoding="utf-8")

print(f"det = {det:.6f}")
print("Файлы сохранены в папке data/")
