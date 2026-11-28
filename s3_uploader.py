from pathlib import Path
from unittest.mock import Mock

def file_discovery(root: Path) -> list[Path]:
    airflow_src = root / "airflow/src"
    dbt_root = root / "dbt"
    dbt_logs = root / "dbt/logs"
    files:list[Path] = []

    for path in airflow_src.rglob("*"):
        if path.is_file():
            files.append(path)
        pass

    for path in dbt_root.rglob("*"):
        if path.is_file() and not path.is_relative_to(dbt_logs):
            files.append(path)
        pass

    return files

def build_s3_key(file_path: Path, root: Path) -> str:
    relative_path = file_path.relative_to(root)
    key_path = Path(root.name)/relative_path
    return key_path.as_posix()

def upload_data_product_to_s3(root: Path, s3_client: Mock)-> None:
    bucket = "kiwibank-data-platform"

    for file_path in file_discovery(root):
        s3_key = build_s3_key(file_path, root)
        s3_client.upload_file(str(file_path), bucket, s3_key)