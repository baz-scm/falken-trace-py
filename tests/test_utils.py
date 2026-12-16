import pytest

from falken_trace.common.utils import flatten_dict, normalize_path


def test_flatten_dict() -> None:
    # given
    data = {
        "1": {"2": 3},
        "4": True,
        "5": {
            "6": {
                "7": ["8"],
            }
        },
    }

    # when
    flat = flatten_dict(data)

    # then
    assert flat == {
        "1.2": "3",
        "4": "True",
        "5.6.7": "['8']",
    }


@pytest.mark.parametrize(
    ("path", "path_prefix", "expected"),
    [
        ("/app/src/main.py", "/app", "src/main.py"),
        ("/app/src/main.py", "/app/", "src/main.py"),
        ("/app", "/app", ""),
        ("/app/", "/app", ""),
        ("/app/src/main.py", "/", "app/src/main.py"),
        ("/other/x.py", "/app", "other/x.py"),
        ("/app2/src/main.py", "/app", "app2/src/main.py"),
        ("/app-other/x.py", "/app", "app-other/x.py"),
        ("/app2/src/main.py", "/app/", "app2/src/main.py"),
    ],
)
def test_normalize_path(path: str, path_prefix: str, expected: str) -> None:
    assert normalize_path(path=path, path_prefix=path_prefix) == expected
