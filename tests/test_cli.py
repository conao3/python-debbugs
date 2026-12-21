import subprocess


def test_debbugs_prints_greeting():
    result = subprocess.run(["debbugs"], check=True, capture_output=True, text=True)

    assert result.stdout == "hello\n"
    assert result.stderr == ""
