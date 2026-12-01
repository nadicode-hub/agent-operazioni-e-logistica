#!/usr/bin/env python3
"""Confronto deterministico tra righe ordine di acquisto e righe DDT.

Supporta file CSV o JSON con campi:
  - codice (obbligatorio, stringa)
  - quantita (obbligatorio, numero decimale)
  - descrizione (opzionale)
  - unita (opzionale)

Codici di uscita:
  0 = tutte le righe sono conformi
  2 = rilevate difformita (mancanti, eccedenze, non richiesti o conflitti unita)
  1 = errore di input o lettura file
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any


FIELD_ALIASES = {
    "codice": ("codice", "code", "sku", "articolo", "codice_articolo", "item_code"),
    "quantita": ("quantita", "quantità", "qty", "quantity", "qta", "q.ta"),
    "descrizione": ("descrizione", "description", "nome", "prodotto", "item"),
    "unita": ("unita", "unità", "uom", "unit", "um"),
}


def normalize_code(raw: Any) -> str:
    return " ".join(str(raw or "").strip().upper().split())


def normalize_unit(raw: Any) -> str:
    return " ".join(str(raw or "").strip().lower().split())


def parse_decimal(raw: Any, source: str, row_idx: int) -> Decimal:
    text = str(raw if raw is not None else "").strip()
    if not text:
        raise ValueError(f"{source}: riga {row_idx} ha quantita vuota")
    if "," in text and "." in text:
        if text.rfind(",") > text.rfind("."):
            text = text.replace(".", "").replace(",", ".")
        else:
            text = text.replace(",", "")
    elif "," in text:
        text = text.replace(",", ".")
    try:
        value = Decimal(text)
    except InvalidOperation as exc:
        raise ValueError(f"{source}: riga {row_idx} ha quantita non numerica '{raw}'") from exc
    if value < 0:
        raise ValueError(f"{source}: riga {row_idx} ha quantita negativa ({value})")
    return value


def resolve_field(row: dict[str, Any], canonical: str) -> Any:
    lowered = {str(k).strip().lower(): v for k, v in row.items() if k is not None}
    for alias in FIELD_ALIASES[canonical]:
        if alias in lowered:
            return lowered[alias]
    return None


def load_rows(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        raise FileNotFoundError(f"File non trovato: {path}")
    suffix = path.suffix.lower()
    if suffix == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            for key in ("righe", "items", "lines", "rows"):
                if isinstance(data.get(key), list):
                    data = data[key]
                    break
        if not isinstance(data, list):
            raise ValueError(f"{path}: il JSON deve contenere una lista di righe")
        return [dict(item) for item in data]
    if suffix == ".csv":
        raw_text = path.read_text(encoding="utf-8-sig")
        sample = raw_text[:4096]
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
        except csv.Error:
            dialect = csv.excel
        reader = csv.DictReader(raw_text.splitlines(), dialect=dialect)
        return [dict(row) for row in reader if any(str(v or "").strip() for v in row.values())]
    raise ValueError(f"{path}: formato non supportato (usa .csv o .json)")


def aggregate_lines(rows: list[dict[str, Any]], source: str) -> dict[str, dict[str, Any]]:
    grouped: dict[str, dict[str, Any]] = {}
    for idx, row in enumerate(rows, start=1):
        code = normalize_code(resolve_field(row, "codice"))
        if not code:
            raise ValueError(f"{source}: riga {idx} priva di codice articolo")
        qty = parse_decimal(resolve_field(row, "quantita"), source, idx)
        desc = str(resolve_field(row, "descrizione") or "").strip()
        unit = normalize_unit(resolve_field(row, "unita"))
        entry = grouped.get(code)
        if entry is None:
            grouped[code] = {
                "codice": code,
                "descrizione": desc,
                "unita": {unit} if unit else set(),
                "quantita": qty,
            }
        else:
            entry["quantita"] += qty
            if not entry["descrizione"] and desc:
                entry["descrizione"] = desc
            if unit:
                entry["unita"].add(unit)
    return grouped


def fmt_dec(value: Decimal) -> str:
    normalized = value.normalize()
    text = format(normalized, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text or "0"


def compare_order_and_ddt(
    order_map: dict[str, dict[str, Any]],
    ddt_map: dict[str, dict[str, Any]],
    tolerance: Decimal,
) -> dict[str, Any]:
    conformi: list[dict[str, Any]] = []
    mancanti: list[dict[str, Any]] = []
    eccedenze: list[dict[str, Any]] = []
    non_richiesti: list[dict[str, Any]] = []
    conflitti_unita: list[dict[str, Any]] = []

    all_codes = sorted(set(order_map) | set(ddt_map))
    for code in all_codes:
        o = order_map.get(code)
        d = ddt_map.get(code)
        if o is None and d is not None:
            non_richiesti.append(
                {
                    "codice": code,
                    "descrizione": d["descrizione"],
                    "unita_ddt": sorted(d["unita"]),
                    "quantita_ordinata": "0",
                    "quantita_ddt": fmt_dec(d["quantita"]),
                    "differenza": fmt_dec(d["quantita"]),
                }
            )
            continue

        assert o is not None
        qty_ord = o["quantita"]
        qty_ddt = d["quantita"] if d is not None else Decimal("0")
        diff = qty_ddt - qty_ord
        desc = o["descrizione"] or (d["descrizione"] if d is not None else "")
        units_o = sorted(o["unita"])
        units_d = sorted(d["unita"]) if d is not None else []

        item = {
            "codice": code,
            "descrizione": desc,
            "unita_ordine": units_o,
            "unita_ddt": units_d,
            "quantita_ordinata": fmt_dec(qty_ord),
            "quantita_ddt": fmt_dec(qty_ddt),
            "differenza": fmt_dec(diff),
        }

        if d is not None and units_o and units_d and units_o != units_d:
            conflitti_unita.append(item)
            continue

        if abs(diff) <= tolerance:
            conformi.append(item)
        elif diff < 0:
            mancanti.append(item)
        else:
            eccedenze.append(item)

    ha_difformita = bool(mancanti or eccedenze or non_richiesti or conflitti_unita)
    return {
        "esito": "difforme" if ha_difformita else "conforme",
        "riepilogo": {
            "codici_ordine": len(order_map),
            "codici_ddt": len(ddt_map),
            "conformi": len(conformi),
            "mancanti": len(mancanti),
            "eccedenze": len(eccedenze),
            "non_richiesti": len(non_richiesti),
            "conflitti_unita": len(conflitti_unita),
        },
        "mancanti": mancanti,
        "eccedenze": eccedenze,
        "non_richiesti": non_richiesti,
        "conflitti_unita": conflitti_unita,
        "conformi": conformi,
    }


def render_text(result: dict[str, Any]) -> str:
    s = result["riepilogo"]
    lines = [
        f"ESITO: {result['esito'].upper()}",
        (
            f"Codici ordine: {s['codici_ordine']} | Codici DDT: {s['codici_ddt']} | "
            f"Conformi: {s['conformi']} | Mancanti: {s['mancanti']} | "
            f"Eccedenze: {s['eccedenze']} | Non richiesti: {s['non_richiesti']} | "
            f"Conflitti unita: {s['conflitti_unita']}"
        ),
    ]

    def section(title: str, items: list[dict[str, Any]]) -> None:
        if not items:
            return
        lines.append("")
        lines.append(f"## {title}")
        for item in items:
            desc = f" ({item['descrizione']})" if item["descrizione"] else ""
            lines.append(
                f"- {item['codice']}{desc}: ordinato {item['quantita_ordinata']}, "
                f"DDT {item['quantita_ddt']}, diff {item['differenza']}"
            )
            if item.get("unita_ordine") or item.get("unita_ddt"):
                if item.get("unita_ordine") != item.get("unita_ddt"):
                    lines.append(
                        f"  unita ordine={item.get('unita_ordine', [])} "
                        f"vs unita DDT={item.get('unita_ddt', [])}"
                    )

    section("MANCANTI (AMMANCHI O CONSEGNE PARZIALI)", result["mancanti"])
    section("ECCEDENZE", result["eccedenze"])
    section("ARTICOLI NON RICHIESTI", result["non_richiesti"])
    section("CONFLITTI UNITA DI MISURA", result["conflitti_unita"])
    section("CONFORMI", result["conformi"])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Confronta le righe di un ordine di acquisto con quelle di un DDT."
    )
    parser.add_argument("--ordine", required=True, type=Path, help="File CSV o JSON dell'ordine")
    parser.add_argument("--ddt", required=True, type=Path, help="File CSV o JSON del DDT")
    parser.add_argument(
        "--tolleranza",
        default="0",
        help="Tolleranza numerica assoluta ammessa sulle quantita (default: 0)",
    )
    parser.add_argument("--json", action="store_true", help="Stampa il risultato in formato JSON")
    args = parser.parse_args(argv)

    try:
        tolerance = parse_decimal(args.tolleranza, "tolleranza", 0)
        order_map = aggregate_lines(load_rows(args.ordine), str(args.ordine))
        ddt_map = aggregate_lines(load_rows(args.ddt), str(args.ddt))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Errore: {exc}", file=sys.stderr)
        return 1

    result = compare_order_and_ddt(order_map, ddt_map, tolerance)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render_text(result))

    return 0 if result["esito"] == "conforme" else 2


if __name__ == "__main__":
    raise SystemExit(main())
