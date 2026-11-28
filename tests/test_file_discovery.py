from s3_uploader import file_discovery

def test_discover_files(tmp_path):
    root = tmp_path / "my-data-product"
    dag = root/"airflow/src/dags/my_dag.py"
    airflow_my_task = root/"airflow/src/dags/my_task.py"
    dbt_model = root/"dbt/models/my_model.sql"
    airflow_test = root/"airflow/tests/my_dag.py"
    dbt_yml_file = root/"dbt/dbt_project.yml"
    dbt_logs = root/"dbt/logs/output.txt"


    for file_path in (dag, airflow_my_task, dbt_model, airflow_test, dbt_yml_file, dbt_logs):
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text("test content", encoding="utf-8")

    actual = file_discovery(root)
    assert sorted(actual) == sorted([dag, airflow_my_task, dbt_model, dbt_yml_file])

    