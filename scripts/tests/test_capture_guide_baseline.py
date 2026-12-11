"""Omfångningen måste gå att rikta.

Våg 2b rör fyra av 22 nycklar. Skriptets docstring säger själv att en
--force-körning efter en ändring är liktydig med att slå av
paritetsvakten; den här filen gör det omöjligt att göra det av misstag.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

from . import pdf_body_text as bt
from . import pdf_fingerprint as fp

_SPEC = importlib.util.spec_from_file_location(
    "capture_guide_baseline",
    Path(__file__).parent / "fixtures" / "capture_guide_baseline.py",
)

# De PDF:er den PÅGÅENDE rundan legitimt lade till eller renderade om och
# därför fick röra facit. Töms och fylls om i varje ny runda — aldrig
# radvis tillägg, för en lista som bara växer slutar vakta något.
# Den här rundans två PDF:er (ChatGPT-guiden och dess quick start)
# lades först till med capture_guide_baseline.py --add och omfångades i
# runda 2 med --only efter den färdiga omrenderingen. De elva från
# språkbytet 2026-12-02 (amerikansk engelska, --force --only) är förra
# rundans och står inte kvar.
RECAPTURED_THIS_ROUND = [
    "_unpublished/assets/pdfs/guides/chatgpt-guide-en.pdf",
    "_unpublished/assets/pdfs/guides/chatgpt-quick-start-en.pdf",
]


def _merge_base() -> str:
    """Grenens avstamp från `main`, som facitjämförelsen mäter mot.

    Jämförelsepunkten måste ligga före rundan. På `HEAD` blir vakten en
    snubbeltråd i arbetsträdet i stället för en grenvakt: är en
    `--force`-omfångning en gång committad är `HEAD` identisk med
    disken, och då passerar varje nyckel för alltid.
    """
    import subprocess
    return subprocess.run(
        ["git", "merge-base", "main", "HEAD"],
        capture_output=True, text=True, check=True, cwd=fp.ROOT).stdout.strip()


def _module():
    mod = importlib.util.module_from_spec(_SPEC)
    mod.__name__ = "capture_guide_baseline"
    _SPEC.loader.exec_module(mod)
    return mod


def test_merge_baseline_replaces_only_named_keys():
    mod = _module()
    existing = {"a.pdf": {"pages": ["x"]}, "b.pdf": {"pages": ["y"]}}
    merged = mod.merge_baseline(existing, {"a.pdf": {"pages": ["NY"]}})
    assert merged["a.pdf"] == {"pages": ["NY"]}
    assert merged["b.pdf"] == {"pages": ["y"]}, "orörd nyckel ändrades"
    assert sorted(merged) == ["a.pdf", "b.pdf"], "nyckeluppsättningen ändrades"


def test_merge_baseline_refuses_an_unknown_key():
    mod = _module()
    with pytest.raises(KeyError):
        mod.merge_baseline({"a.pdf": {}}, {"okänd.pdf": {}})


def test_add_baseline_adds_only_new_keys():
    mod = _module()
    merged = mod.add_baseline({"a.pdf": {"pages": ["x"]}}, {"ny.pdf": {"pages": ["n"]}})
    assert merged == {"a.pdf": {"pages": ["x"]}, "ny.pdf": {"pages": ["n"]}}


def test_add_baseline_refuses_an_existing_key():
    """--add får aldrig bli en --force i förklädnad."""
    mod = _module()
    with pytest.raises(KeyError):
        mod.add_baseline({"a.pdf": {"pages": ["x"]}}, {"a.pdf": {"pages": ["NY"]}})


def test_the_add_flag_refuses_a_path_outside_the_guide_pdfs(capsys):
    mod = _module()
    assert mod.main(["--add", "assets/pdfs/finns-inte.pdf"]) != 0
    assert "--add fick okända" in capsys.readouterr().err


def _temp_baselines(mod, tmp_path, monkeypatch):
    """Pekar modulen på temporära facit med en nyckel som redan finns."""
    rel = fp.GUIDE_PDFS[0]
    page_file, body_file = tmp_path / "page.json", tmp_path / "body.json"
    page_file.write_text('{"%s": {"pages": ["x"]}}\n' % rel, encoding="utf-8")
    body_file.write_text('{"%s": {"pages": ["y"]}}\n' % rel, encoding="utf-8")
    monkeypatch.setattr(mod.fp, "BASELINE", page_file)
    monkeypatch.setattr(mod.bt, "BASELINE", body_file)
    return rel, page_file, body_file


def test_the_add_flag_refuses_a_key_already_in_the_baseline(tmp_path, monkeypatch, capsys):
    """Skyddet mot att --add blir en --force i förklädnad, på CLI-nivå."""
    mod = _module()
    rel, page_file, body_file = _temp_baselines(mod, tmp_path, monkeypatch)
    before = (page_file.read_bytes(), body_file.read_bytes())
    assert mod.main(["--add", rel]) != 0
    assert "redan i facit" in capsys.readouterr().err
    assert (page_file.read_bytes(), body_file.read_bytes()) == before


def test_the_add_flag_cannot_be_combined_with_only(tmp_path, monkeypatch, capsys):
    mod = _module()
    rel, page_file, body_file = _temp_baselines(mod, tmp_path, monkeypatch)
    before = (page_file.read_bytes(), body_file.read_bytes())
    other = fp.GUIDE_PDFS[1]
    assert mod.main(["--add", other, "--only", rel]) != 0
    assert "kan inte kombineras" in capsys.readouterr().err
    assert (page_file.read_bytes(), body_file.read_bytes()) == before


def test_force_cannot_silently_reset_unrelated_entries():
    """Granskningsfokus 1: de PDF:er rundan inte öppnat ska stå still.

    Facit på disk måste fortfarande täcka exakt nycklarna i
    fp.GUIDE_PDFS, och de som inte är rundans egna ska vara
    oförändrade mot läget vid grenens avstamp från `main`
    (`git merge-base main HEAD`). Testet jämför mot bascommiten —
    inte mot `HEAD` och inte mot sig självt.
    Mot `HEAD` skulle en smygomfångning som hunnit committas göra
    jämförelsen sann för varje nyckel och vakten grön för evigt.
    """
    import json, subprocess
    committed = json.loads(subprocess.run(
        ["git", "show", f"{_merge_base()}:{fp.BASELINE.relative_to(fp.ROOT)}"],
        capture_output=True, text=True, check=True, cwd=fp.ROOT).stdout)
    current = json.loads(fp.BASELINE.read_text(encoding="utf-8"))
    assert sorted(current) == sorted(fp.GUIDE_PDFS), "nyckeluppsättningen ändrades"
    for rel in fp.GUIDE_PDFS:
        if rel in RECAPTURED_THIS_ROUND:
            continue
        assert current[rel] == committed[rel], f"{rel} omfångades utan att röras"


def test_force_cannot_silently_reset_unrelated_body_entries():
    """Samma granskningsfokus, men för kroppstextfacit.

    De två faciten skrivs av samma `_write`/`merge_baseline`-väg i dag,
    men inget hindrar en framtida ändring från att grena isär de två
    skrivvägarna — och då fångar sidfingeravtryckets test ovan ingenting
    på kroppstextsidan. Den här kopian finns så att en sådan gren inte
    kan tysta regressionen: `bt.BASELINE` måste täcka exakt nycklarna i
    fp.GUIDE_PDFS, och de som inte är rundans egna ska vara
    oförändrade mot läget vid grenens avstamp från `main`
    (`git merge-base main HEAD`). Testet jämför mot bascommiten —
    inte mot `HEAD`, som en committad
    smygomfångning hade gjort identisk med disken — och inte mot sig
    självt.
    """
    import json, subprocess
    committed = json.loads(subprocess.run(
        ["git", "show", f"{_merge_base()}:{bt.BASELINE.relative_to(fp.ROOT)}"],
        capture_output=True, text=True, check=True, cwd=fp.ROOT).stdout)
    current = json.loads(bt.BASELINE.read_text(encoding="utf-8"))
    assert sorted(current) == sorted(fp.GUIDE_PDFS), "nyckeluppsättningen ändrades"
    for rel in fp.GUIDE_PDFS:
        if rel in RECAPTURED_THIS_ROUND:
            continue
        assert current[rel] == committed[rel], f"{rel} omfångades utan att röras"
