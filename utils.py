"""Small utility helpers used by the Streamlit app."""


def human_readable_bytes(num_bytes: int) -> str:
	if num_bytes < 0:
		return "-"
	for unit in ["B", "KB", "MB", "GB", "TB"]:
		if num_bytes < 1024.0:
			return f"{num_bytes:.2f} {unit}"
		num_bytes /= 1024.0
	return f"{num_bytes:.2f} PB"




def truncate_text(s: str, length: int = 80) -> str:
	return s if len(s) <= length else s[: length - 3] + "..."
