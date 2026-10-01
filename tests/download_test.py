from pathlib import Path
from unittest import mock

import pytest


def test_download_keeps_partial_file_after_failure_for_resume(tmp_path: Path) -> None:
    from mtg_proxies.scryfall import scryfall

    destination = tmp_path / "default-cards.jsonl.gz"
    response = mock.MagicMock()
    response.headers = {}
    response.iter_content.side_effect = OSError("connection interrupted")
    request = mock.MagicMock()
    request.__enter__.return_value = response

    with mock.patch.object(scryfall.requests, "get", return_value=request):
        with pytest.raises(OSError, match="connection interrupted"):
            scryfall.download("https://data.scryfall.io/default-cards/default-cards.jsonl.gz", destination)

    assert not destination.exists()
    assert destination.with_suffix(".gz.partial").exists()
