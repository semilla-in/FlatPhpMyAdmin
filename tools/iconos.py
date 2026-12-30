"""Genera extension/icons.css: cambia los íconos de mapa de bits de phpMyAdmin por vectores.

Uso: python -I -X utf8 tools/iconos.py <carpeta de bootstrap-icons con el .css y fonts/>
Los trazos salen de Bootstrap Icons 1.13 (licencia MIT). Requiere fontTools.
"""
import re
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

# ícono de Bootstrap: clases de phpMyAdmin (sin el prefijo ic_)
MAPA = {
    "table": "b_browse bd_browse b_sbrowse bd_sbrowse s_tbl b_newtbl b_snewtbl b_table_add",
    "database": "s_db database b_sdb b_dbstatistics", "database-add": "b_newdb", "database-x": "db_drop",
    "trash3": "b_drop bd_drop b_deltbl bd_deltbl col_drop centralColumns_delete b_usrdrop",
    "eraser": "b_empty bd_empty", "pencil": "b_edit bd_edit b_inline_edit b_usredit", "input-cursor-text": "b_rename",
    "layout-three-columns": "b_props b_column_add centralColumns centralColumns_add", "search": "b_search b_select bd_select",
    "plus-square": "b_insrow bd_insrow", "code-slash": "b_sql b_docsql", "filetype-php": "php_sym",
    "box-arrow-up": "b_export b_tblexport bd_export", "box-arrow-in-down": "b_import b_tblimport",
    "wrench-adjustable": "b_tblops b_engine", "speedometer2": "b_tbloptimize s_status", "journal-text": "b_tblanalyse", "clipboard-data": "b_report",
    "people": "b_usrlist s_rights b_group", "person-plus": "b_usradd", "person-check": "b_usrcheck",
    "gear": "s_cog s_process b_routines b_routine_add bd_routine_add", "calendar-event": "b_events b_event_add b_calendar",
    "lightning-charge": "b_triggers b_trigger_add", "diagram-3": "b_relations", "eye": "eye show b_views b_view b_view_add s_views", "eye-slash": "eye_grey hide",
    "key-fill": "b_primary", "key": "bd_primary s_passwd", "bookmark-check": "b_unique bd_unique", "bookmarks": "b_index bd_index b_index_add",
    "geo-alt": "b_spatial bd_spatial b_globe", "file-text": "b_ftext bd_ftext", "house": "b_home", "box-arrow-right": "s_loggoff",
    "arrow-clockwise": "s_reload", "arrow-repeat": "s_sync", "question-circle": "b_help b_docs", "file-earmark-text": "b_sqlhelp b_sqldoc",
    "info-circle": "s_info b_tipp", "exclamation-triangle": "s_notice s_attention s_really", "check-circle": "s_success s_okay", "x-circle": "s_error s_cancel s_cancel2",
    "x-lg": "b_close", "star": "b_no_favorite", "star-fill": "b_favorite", "bookmark": "b_bookmark", "bar-chart": "b_chart", "chat-left-text": "b_comment",
    "printer": "b_print", "save": "b_save", "image": "b_saveimage", "file-earmark-pdf": "b_pdfdoc", "plug": "b_plugin", "clock-history": "b_versions",
    "arrow-counterclockwise": "b_undo", "arrows-move": "b_move", "arrow-left-right": "b_find_replace", "magic": "normalize", "chevron-right": "b_plus b_nextpage bd_nextpage b_right",
    "chevron-down": "b_minus b_more more", "chevron-left": "b_prevpage bd_prevpage b_left", "chevron-bar-left": "b_firstpage bd_firstpage", "chevron-bar-right": "b_lastpage bd_lastpage",
    "arrows-collapse": "s_collapseall", "link-45deg": "s_link", "sign-turn-slight-right": "s_unlink", "hdd-stack": "s_host", "translate": "s_lang", "fonts": "s_asci",
    "lock": "s_lock", "unlock": "s_unlock", "copy": "s_replication", "sliders": "s_vars", "palette": "s_theme", "chevron-bar-up": "s_top", "caret-up-fill": "s_asc asc_order", "caret-down-fill": "s_desc",
    "chevron-expand": "s_sortable", "terminal": "console", "lightbulb": "lightbulb", "lightbulb-off": "lightbulb_off", "pause-fill": "pause", "play-fill": "play", "window-plus": "window-new", "dot": "item",
}


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    origen = Path(sys.argv[1])
    css = (origen / "bootstrap-icons.min.css").read_text(encoding="utf-8")
    codigos = {n: int(c, 16) for n, c in re.findall(r"\.bi-([\w-]+)::?before\{content:\"\\([0-9a-f]+)\"", css)}
    fuente = TTFont(origen / "fonts" / "bootstrap-icons.woff")
    glifos, mapa = fuente.getGlyphSet(), fuente.getBestCmap()
    escala, techo = 16 / fuente["head"].unitsPerEm, fuente["hhea"].ascent
    reglas, clases = [], []
    for icono, nombres in MAPA.items():
        pluma = SVGPathPen(glifos, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        glifos[mapa[codigos[icono]]].draw(TransformPen(pluma, (escala, 0, 0, -escala, 0, techo * escala)))
        propias = [f".ic_{n}" for n in nombres.split()]
        clases += propias
        reglas.append(f"  {', '.join(propias)} {{ --icon: url(\"data:image/svg+xml,%3csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3e%3cpath d='{pluma.getCommands()}'/%3e%3c/svg%3e\"); }}")
    repetidas = {c for c in clases if clases.count(c) > 1}
    if repetidas:
        sys.exit(f"Clases repetidas: {repetidas}")
    salida = Path(__file__).resolve().parent.parent / "extension" / "icons.css"
    salida.write_text(
        "/* Archivo generado por tools/iconos.py: no lo edites a mano.\n"
        " * Trazos de Bootstrap Icons 1.13, Copyright (c) 2019-2024 The Bootstrap Authors, licencia MIT\n"
        " * (ver icons-LICENSE.txt). */\n@media screen {\nhtml[data-flatpma] {\n" + "\n".join(reglas)
        + "\n\n  :is(" + ", ".join(clases) + ") {\n    background: currentColor;\n    mask: var(--icon) center / contain no-repeat;\n  }\n}\n}\n",
        encoding="utf-8", newline="\n")
    print(f"{len(MAPA)} trazos para {len(clases)} clases, {salida.stat().st_size // 1024} KB")


main()
