# Kiwibank Cloud Data Platform Technical Exercise

This Python module selects Airflow and dbt files from a data product and uploads them to the `kiwibank-data-platform` S3 bucket. The caller supplies the product root and the S3 client, so the module can be called from a CI/CD application and tested locally.

## Upload rules

- Include files under `airflow/src/` recursively.
- Include files under `dbt/` recursively, excluding everything under `dbt/logs/`.
- Use the product directory name and each file's path relative to that directory to build the S3 key. S3 keys use `/` separators.

For example, when the input root is `examples/my-data-product`, the local file `examples/my-data-product/airflow/src/dags/my_dag.py` maps to:

```text
s3://kiwibank-data-platform/my-data-product/airflow/src/dags/my_dag.py
```

## Design

| Function | Responsibility |
| --- | --- |
| `file_discovery(root)` | Find the local files that match the upload rules. |
| `build_s3_key(file_path, root)` | Convert a local path into an S3 key. |
| `upload_data_product_to_s3(root, s3_client)` | Build a key for each selected file and call `s3_client.upload_file()` with the local path, bucket, and key. |

The product root is a `pathlib.Path`. The discovery and key-building functions can run independently of the S3 client, and tests can pass a mock client into the upload function.

## Run the tests

From the project root, with Python 3.13 available:

```bash
python -m pip install pytest
python -m pytest
```

The tests check file selection, S3 key construction, and the upload flow. The upload test creates seven files from the exercise's example and verifies that the client receives exactly five calls with the expected paths, bucket, and keys. The Airflow test file and dbt log are excluded. The mock records upload calls locally, so the tests require no AWS credentials or S3 access.
