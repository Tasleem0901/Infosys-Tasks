"""Helper functions for loading and summarizing CSV/JSON datasets."""
import io
from pathlib import Path
from typing import Union


import pandas as pd




def load_data(file: Union[str, io.BytesIO, io.TextIOBase]):
	"""Load CSV or JSON from a path or a file-like object (e.g. streamlit uploader)."""
	if isinstance(file, (str, Path)):
		path = Path(file)
		suffix = path.suffix.lower()
		if suffix in (".csv", ".txt"):
			return pd.read_csv(path)
		elif suffix == ".json":
			try:
				return pd.read_json(path, lines=True)
			except ValueError:
				return pd.read_json(path)
		else:
			raise ValueError(f"Unsupported file type: {suffix}")

	if hasattr(file, "read"):
		content = file.read()
		if isinstance(content, bytes):
			content = content.decode("utf-8")
		try:
			return pd.read_csv(io.StringIO(content))
		except Exception:
			pass
		try:
			return pd.read_json(io.StringIO(content), lines=True)
		except Exception:
			return pd.read_json(io.StringIO(content))

	raise ValueError("Unsupported input for load_data")




def get_basic_info(df: pd.DataFrame) -> dict:
	"""Return a compact summary useful for dashboards."""
	n_rows, n_cols = df.shape
	mem_bytes = df.memory_usage(deep=True).sum()
	missing = df.isnull().sum()
	missing_pct = (missing / max(1, n_rows) * 100).round(2)
	dtypes = df.dtypes.astype(str).to_dict()

	return {
		"rows": int(n_rows),
		"cols": int(n_cols),
		"memory_bytes": int(mem_bytes),
		"missing_counts": missing.to_dict(),
		"missing_percent": missing_pct.to_dict(),
		"dtypes": dtypes,
	}
def sample_rows(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
	return df.head(n)  # Data processing functions will go here
