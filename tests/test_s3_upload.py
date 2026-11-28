
from unittest.mock import Mock, call
from s3_uploader import upload_data_product_to_s3


def test_upload_to_expected_s3_location(tmp_path):
    root = tmp_path/"my-data-product"
    dag = root / "airflow/src/dags/my_dag.py"
    my_task = root / "airflow/src/tasks/my_task.py"
    my_model = root / "dbt/models/my_model.sql"
    dbt_project_yml = root / "dbt/dbt_project.yml"
    dbt_package_yml = root / "dbt/packages.yml"

    log = root / "dbt/logs/output.txt"
    test_dag = root / "airflow/tests/test_my_dag.py"

    for path in (dag, my_task, my_model, dbt_project_yml, dbt_package_yml, log, test_dag):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("test content", encoding="utf-8")

    s3_client = Mock()
    upload_data_product_to_s3(root, s3_client)

    # s3_client.upload_file.assert_called_once_with(
    #     str(dag),
    #     "kiwibank-data-platform",
    #     "my-data-product/airflow/src/dags/my_dag.py"
    # )

    bucket = "kiwibank-data-platform"
    expected_calls = [
        call(str(dag), bucket, "my-data-product/airflow/src/dags/my_dag.py"),
        call(str(my_task), bucket, "my-data-product/airflow/src/tasks/my_task.py"),
        call(str(my_model), bucket, "my-data-product/dbt/models/my_model.sql"),
        call(str(dbt_project_yml), bucket, "my-data-product/dbt/dbt_project.yml"),
        call(str(dbt_package_yml), bucket, "my-data-product/dbt/packages.yml"),
    ]

    s3_client.upload_file.assert_has_calls(expected_calls, any_order=True)

    assert s3_client.upload_file.call_count == 5
