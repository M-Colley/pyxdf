import struct

from pyxdf.cli import print_metadata


def _chunk(tag, content):
    body = struct.pack("<H", tag) + content
    return b"\x04" + struct.pack("<I", len(body)) + body


def test_stream_without_optional_header_elements(tmp_path, capsys):
    header = (
        b"<info><channel_count>1</channel_count><nominal_srate>0</nominal_srate>"
        b"<channel_format>string</channel_format></info>"
    )
    path = tmp_path / "minimal_header.xdf"
    path.write_bytes(b"XDF:" + _chunk(2, struct.pack("<I", 1) + header))

    print_metadata.main(str(path))

    assert "Stream 1: None - type None - uid None" in capsys.readouterr().out
