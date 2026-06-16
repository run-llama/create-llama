from llama_index.server.utils.llamacloud import (
    get_local_file_name,
    is_llamacloud_file,
)


def test_get_local_file_name_single_extension() -> None:
    assert (
        get_local_file_name(llamacloud_file_name="report.pdf", pipeline_id="123")
        == "report_123.pdf"
    )


def test_get_local_file_name_keeps_repeated_extension_in_stem() -> None:
    # The stem also ends with the extension string. Only the trailing
    # extension must be stripped, otherwise the stem is corrupted.
    assert (
        get_local_file_name(llamacloud_file_name="report.pdf.pdf", pipeline_id="123")
        == "report_pdf_123.pdf"
    )


def test_get_local_file_name_extension_substring_in_stem() -> None:
    assert (
        get_local_file_name(llamacloud_file_name="backup.tar.tar", pipeline_id="abc")
        == "backup_tar_abc.tar"
    )


def test_get_local_file_name_from_metadata() -> None:
    metadata = {"file_name": "my.report.pdf.pdf", "pipeline_id": "p1"}
    assert get_local_file_name(node_metadata=metadata) == "my_report_pdf_p1.pdf"


def test_is_llamacloud_file() -> None:
    assert is_llamacloud_file({"pipeline_id": "p1"}) is True
    assert is_llamacloud_file({"file_name": "a.pdf"}) is False
