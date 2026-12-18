"""The CHANGELOG and the README must match the engine version in pyproject.toml.

Catches a release left half done: the newest CHANGELOG section, the CHANGELOG link references (one per section, and
[Unreleased] comparing from the current tag) and the README install tag. Between releases these still hold, as
pyproject.toml changes only in a release commit. (The testgames version is checked in tests_testgames.py.)
"""

import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO_URL = 'https://github.com/BioLogIn001/spellweavers-engine'


def _version() -> str:
    version: str = tomllib.loads((ROOT / 'pyproject.toml').read_text(encoding='utf-8'))['project']['version']
    return version


def _changelog() -> str:
    return (ROOT / 'CHANGELOG.md').read_text(encoding='utf-8')


def _released_versions(changelog: str) -> list[str]:
    """The versions of the CHANGELOG's released sections, newest first."""
    return re.findall(r'^## \[(\d+\.\d+\.\d+)\]', changelog, flags=re.MULTILINE)


def test_changelog_newest_section_is_engine_version():
    assert _released_versions(_changelog())[0] == _version()


def test_changelog_links_match_sections():
    changelog = _changelog()
    links = dict(re.findall(r'^\[([^\]]+)\]: (\S+)$', changelog, flags=re.MULTILINE))
    expected = {'Unreleased': f'{REPO_URL}/compare/v{_version()}...HEAD'}
    for version in _released_versions(changelog):
        expected[version] = f'{REPO_URL}/releases/tag/v{version}'
    assert links == expected


def test_readme_install_tag_is_engine_version():
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    assert re.findall(r'spellweavers-engine\.git@(v[0-9.]*[0-9])', readme) == [f'v{_version()}']
