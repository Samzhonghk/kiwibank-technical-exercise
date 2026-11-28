from s3_uploader import build_s3_key

def test_build_s3_key(tmp_path):
    root = tmp_path/"my-data-product"
    file_path = root/"dbt/models/my_model.sql"

    assert build_s3_key(file_path, root) == "my-data-product/dbt/models/my_model.sql"
    