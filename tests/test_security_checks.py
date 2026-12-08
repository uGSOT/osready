"""Tests for security checks, including private-key boundary detection."""

import pytest

from osready.checks.security_checks import check_hardcoded_secrets


@pytest.mark.parametrize("variant", ["", "RSA ", "OPENSSH "])
def test_fails_when_private_key_header_present(tmp_path, variant):
    """Ensure standard, RSA, and OpenSSH private key headers fail the secret check."""
    dashes = "-" * 5
    marker = f"{dashes}BEGIN {variant}PRIVATE KEY{dashes}"
    (tmp_path / "id_key").write_text(f"{marker}\nMIIEvQIBADANBgkqhkiG9w0BAQ\n")

    result = check_hardcoded_secrets(str(tmp_path))

    assert result.passed is False
    assert result.severity == "high"
    assert "Private key block" in result.message


def test_passes_when_no_secrets_present(tmp_path):
    """Verify clean source files without secrets or key headers pass."""
    (tmp_path / "app.py").write_text("private_key_path = '/etc/ssl/example'\n")

    result = check_hardcoded_secrets(str(tmp_path))

    assert result.passed is True
    assert result.severity == "high"
