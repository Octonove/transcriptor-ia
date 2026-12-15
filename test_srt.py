"""Regresiones de edición sin descargar modelos ni abrir ventanas."""

import pytest

from transcriptoria.transcribe import edited_srt, srt_to_text


SRT = ("\ufeff1\r\n00:00:00,000 --> 00:00:01,000\r\n2026\r\n\r\n"
       "2\r\n00:00:01,000 --> 00:00:02,000\r\nA --> B\r\nfin\r\n")


def test_edicion_conserva_tiempos_y_saltos_originales():
    assert srt_to_text(SRT) == "2026\nA --> B fin"
    nuevo = edited_srt(SRT, '«Año», "2026"\nA --> B fin\n')
    assert nuevo == SRT.replace("\r\n", "\n").replace("2026", '«Año», "2026"')


@pytest.mark.parametrize("texto", ["uno", "uno\ndos\ntres", "uno\n  ", "\ndos"])
def test_no_asigna_tiempos_si_faltan_o_sobran_lineas(texto):
    with pytest.raises(ValueError):
        edited_srt(SRT, texto)


def test_flecha_sin_tiempos_no_es_cabecera():
    assert srt_to_text("A --> B") == "A --> B"
    with pytest.raises(ValueError):
        edited_srt("A --> B", "nuevo")
