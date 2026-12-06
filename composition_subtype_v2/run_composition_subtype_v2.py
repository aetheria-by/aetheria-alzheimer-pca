#!/usr/bin/env python3
"""One-shot exploratory SEA-AD composition-subtype NRN1 × local MTG pTau analysis, v2.

Inert unless --execute-model is explicitly supplied with a process approval
record bound to the exact v2 protocol and runner hashes. Approval fields and a
Curie PASS message hash are process records, not authentication of authorship.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Iterator

ROOT = Path(__file__).resolve().parent
EXPECTED_ROOT = Path("/workspace/pca_candidate_protocol")
EXPECTED_PYTHON_EXECUTABLE = Path("/workspace/seaad_analysis/.venv/bin/python")
PROTOCOL_PATH = ROOT / "composition_subtype_v2_protocol.md"
INPUT_ROOT = Path("/workspace/sea_ad_complement_synapse_2026/data")
PROVENANCE_PATH = Path("/workspace/sea_ad_complement_synapse_2026/provenance/provenance_table.csv")
OUT_DIR = ROOT / "composition_subtype_v2_results"
OUT_PATH = OUT_DIR / "aggregate_result.json"
LOCK_PATH = ROOT / ".composition_subtype_v2_execution_started"
APPROVAL_PATH = ROOT / "composition_subtype_v2_curie_approval.json"
CURIE_AGENT_ID = "dSqTJzAMkxqXT2ygLJguYJj"

EXPECTED_PYTHON = "3.12.3"
EXPECTED_VERSIONS = {
    "anndata": "0.13.4",
    "numpy": "2.5.3",
    "pandas": "3.0.6",
    "scipy": "1.18.1",
    "openpyxl": "3.1.5",
}
EXPECTED_PROVENANCE_BYTES = 6515
EXPECTED_PROVENANCE_SHA256 = "3d0231233a1ba1d32b282a2ace431707bc5c158f92220929c98716bddb2a6deb"

# Exact frozen entries from the already-verified v4 provenance manifest.
# No download, external lookup, or network operation is performed.
INPUTS = {
    "matrix": {
        "path": INPUT_ROOT / "MTG-10X-log2.h5ad",
        "artifact": "MTG-10X-log2.h5ad",
        "release": "20260630",
        "bytes": 15567624303,
        "sha256": "d17df23b33337b2e47a24bc559c675ae4d201e933a88a00e6f7afceb978622e1",
        "source_url": "https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/expression_matrices/SEA-AD-Multiregion-10X/20260630/MTG-10X-log2.h5ad",
        "license_or_terms": "CC BY-NC 4.0 + Allen Terms; non-commercial",
        "role": "processed expression; L2/3 IT primary molecular analysis; broad glutamatergic secondary",
    },
    "cell_metadata": {
        "path": INPUT_ROOT / "cell_metadata_20260711.csv",
        "artifact": "cell_metadata_20260711.csv",
        "release": "20260711",
        "bytes": 1642181745,
        "sha256": "376a0b28492e2abe31364eb938578d9b8eeca6090a5e209757f7564aae2240a4",
        "source_url": "https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/metadata/SEA-AD-Multiregion-10X/20260711/cell_metadata.csv",
        "license_or_terms": "CC BY-NC 4.0 + Allen Terms; non-commercial",
        "role": "cell→donor/region join",
    },
    "cell_clusters": {
        "path": INPUT_ROOT / "cell_to_cluster_membership_20260711.csv",
        "artifact": "cell_to_cluster_membership_20260711.csv",
        "release": "20260711",
        "bytes": 294684600,
        "sha256": "fb56939d3862e92317eb1b37a417e11c329c401985e944dd56571c0e501c746b",
        "source_url": "https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/metadata/SEA-AD-Multiregion-taxonomy/20260711/cell_to_cluster_membership.csv",
        "license_or_terms": "CC BY-NC 4.0 + Allen Terms; non-commercial",
        "role": "cell→taxonomy join",
    },
    "taxonomy_terms": {
        "path": INPUT_ROOT / "cluster_annotation_term.csv",
        "artifact": "cluster_annotation_term.csv",
        "release": "20260711",
        "bytes": 32259,
        "sha256": "3ccc7c52285eaf64e716e6dc5b71dce1ddfddb4b069f7e48ed036350f0c42c04",
        "source_url": "https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/metadata/SEA-AD-Multiregion-taxonomy/20260711/cluster_annotation_term.csv",
        "license_or_terms": "CC BY-NC 4.0 + Allen Terms; non-commercial",
        "role": "taxonomy labels and hierarchy",
    },
    "cps": {
        "path": INPUT_ROOT / "global_local_CPS_20260501.xlsx",
        "artifact": "global_local_CPS_20260501.xlsx",
        "release": "20260501",
        "bytes": 63538,
        "sha256": "6736b3736c57bfd3e4771c8dd9af21716e2187d5e939acdc46817904bcbc08f3",
        "source_url": "https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a457afa3e9ab7e81cabccb1_sea-ad_global_and_local_cps_050126.xlsx",
        "license_or_terms": "Allen Terms; non-commercial/attribution",
        "role": "continuous local MTG CPS; both models",
    },
}

CSV_SCHEMAS = {
    "cell_metadata": [
        "cell_label", "cell_barcode", "barcoded_cell_sample_label", "library_label",
        "alignment_job_id", "doublet_score", "umi_count", "donor_label",
        "exp_component_name", "feature_matrix_label", "dataset_label",
    ],
    "cell_clusters": ["cell_label", "cluster_alias", "label"],
    "taxonomy_terms": [
        "label", "name", "cluster_annotation_term_set_label",
        "cluster_annotation_term_set_name", "color_hex_triplet", "term_order",
        "term_set_order", "parent_term_label", "parent_term_name",
        "parent_term_set_label", "CCN20230508_label",
    ],
}
CPS_SHEETS = ["README", "Travaglini 2026", "Kana 2026", "Gabitto 2024"]
CPS_SCHEMA = [
    "Donor ID", "Brain Region", "CPS_Global", "CPS_Global_ABeta",
    "CPS_Global_pTau", "CPS_Local", "CPS_Local_ABeta", "CPS_Local_pTau",
]
MIN_CELLS_PER_DONOR = 20
MIN_COMPLETE_DONORS = 30
MAX_OUTCOME_MISSING_FRACTION = 0.20
MIN_MATRIX_METADATA_OVERLAP = 0.95
EXPECTED_MATRIX_SHAPE = (1178694, 36601)
EXPECTED_TAXONOMY_L23IT_SUPERTYPES = 11
BOOTSTRAP_REPLICATES = 5000
# Distinct from v4's 20261003 seed; frozen for this new analysis.
BOOTSTRAP_SEED = 20261004


class StopRun(RuntimeError):
    """A planned fail-closed stop without participant-level details."""


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(8 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise StopRun(message)


def verify_python_executable() -> None:
    """Fail closed unless both strict real paths identify the prescribed Python."""
    try:
        running_executable = Path(sys.executable).resolve(strict=True)
        prescribed_executable = EXPECTED_PYTHON_EXECUTABLE.resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        raise StopRun("não foi possível resolver estritamente o executável Python prescrito") from exc
    require(
        running_executable == prescribed_executable,
        "destino real do executável Python diverge do interpretador prescrito",
    )


def load_dependencies() -> None:
    """Import dependencies after interpreter and approval gates; read no data."""
    global ad, h5py, np, openpyxl, pd, scipy, sparse, stats
    import anndata as ad
    import h5py
    import numpy as np
    import openpyxl
    import pandas as pd
    import scipy
    from scipy import sparse, stats


def verify_versions() -> None:
    import anndata
    import openpyxl as openpyxl_module
    import pandas as pandas_module
    import scipy as scipy_module

    observed = {
        "anndata": anndata.__version__,
        "numpy": np.__version__,
        "pandas": pandas_module.__version__,
        "scipy": scipy_module.__version__,
        "openpyxl": openpyxl_module.__version__,
    }
    require(sys.version.split()[0] == EXPECTED_PYTHON, "versão de Python divergente")
    require(observed == EXPECTED_VERSIONS, "versões de dependências divergentes")


def verify_approval(approval_path: Path) -> dict[str, str]:
    require(ROOT == EXPECTED_ROOT, "script fora do diretório congelado")
    require(PROTOCOL_PATH.is_file(), "protocolo composition subtype v2 ausente")
    require(Path(__file__).resolve().name == "run_composition_subtype_v2.py", "runner composition subtype v2 inesperado")
    require(approval_path.is_file(), "registro de aprovação independente ausente")
    try:
        approval = json.loads(approval_path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise StopRun("registro de aprovação inválido") from exc
    require(isinstance(approval, dict), "registro de aprovação inválido")
    require(approval.get("decision") == "APPROVED", "auditoria independente não aprovada")
    require(approval.get("auditor_agent_id") == CURIE_AGENT_ID, "identidade declarada do auditor não corresponde")
    require(approval.get("curie_pass_status") == "PASS", "registro não declara mensagem PASS da Curie")
    message_hash = approval.get("curie_pass_message_sha256")
    require(
        isinstance(message_hash, str) and re.fullmatch(r"[0-9a-f]{64}", message_hash) is not None,
        "hash processual da mensagem PASS ausente ou inválido",
    )
    protocol_hash = sha256_file(PROTOCOL_PATH)
    script_hash = sha256_file(Path(__file__).resolve())
    require(approval.get("protocol_sha256") == protocol_hash, "hash do protocolo composition subtype v2 não corresponde à aprovação")
    require(approval.get("script_sha256") == script_hash, "hash do runner composition subtype v2 não corresponde à aprovação")
    return {
        "protocol_sha256": protocol_hash,
        "script_sha256": script_hash,
        "curie_pass_message_sha256": message_hash,
    }


def ensure_run_available() -> None:
    require(not OUT_PATH.exists(), "resultado agregado composition subtype v2 já existe; execução repetida bloqueada")
    require(not LOCK_PATH.exists(), "tentativa composition subtype v2 anterior registrada; execução repetida bloqueada")


def read_manifest() -> dict[str, dict[str, str]]:
    require(PROVENANCE_PATH.is_file(), "manifesto local de proveniência ausente")
    require(PROVENANCE_PATH.stat().st_size == EXPECTED_PROVENANCE_BYTES, "tamanho do manifesto de proveniência divergente")
    require(sha256_file(PROVENANCE_PATH) == EXPECTED_PROVENANCE_SHA256, "hash do manifesto de proveniência divergente")
    try:
        with PROVENANCE_PATH.open("r", encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream))
    except Exception as exc:
        raise StopRun("falha ao ler manifesto local de proveniência") from exc
    expected_fields = {
        "artifact", "direct_source_url", "release_or_version", "role",
        "license_or_terms", "access_status", "bytes", "sha256",
    }
    require(rows and set(rows[0]) == expected_fields, "schema do manifesto de proveniência divergente")
    require(not any(not row.get("artifact") for row in rows), "artifact ausente no manifesto")
    require(len({row["artifact"] for row in rows}) == len(rows), "artifact duplicado no manifesto")
    return {row["artifact"]: row for row in rows}


def verify_input_bytes_and_manifest() -> None:
    """Validate exact frozen bytes and manifest; do not parse H5AD X or CPS rows."""
    manifest = read_manifest()
    for expected in INPUTS.values():
        path = expected["path"]
        require(path.is_file(), f"input local ausente: {expected['artifact']}")
        require(path.stat().st_size == expected["bytes"], f"tamanho divergente: {expected['artifact']}")
        require(sha256_file(path) == expected["sha256"], f"SHA-256 divergente: {expected['artifact']}")
        row = manifest.get(expected["artifact"])
        require(row is not None, f"input ausente no manifesto: {expected['artifact']}")
        require(row.get("direct_source_url") == expected["source_url"], f"origem divergente: {expected['artifact']}")
        require(row.get("release_or_version") == expected["release"], f"release divergente: {expected['artifact']}")
        require(row.get("role") == expected["role"], f"papel divergente: {expected['artifact']}")
        require(row.get("license_or_terms") == expected["license_or_terms"], f"licença/termos divergentes: {expected['artifact']}")
        require(row.get("access_status") == "HTTP 200/size verified; downloaded and used", f"status de acesso divergente: {expected['artifact']}")
        require(row.get("bytes") == f"{expected['bytes']:d}", f"tamanho no manifesto divergente: {expected['artifact']}")
        require(row.get("sha256") == expected["sha256"], f"hash no manifesto divergente: {expected['artifact']}")


def verify_count_csv_schemas() -> None:
    """Validate only the three frozen CSV headers needed by count-only selection."""
    for key in ("cell_metadata", "cell_clusters", "taxonomy_terms"):
        path = INPUTS[key]["path"]
        try:
            with path.open("r", encoding="utf-8-sig", newline="") as stream:
                actual = next(csv.reader(stream))
        except Exception as exc:
            raise StopRun(f"não foi possível ler o header de {INPUTS[key]['artifact']}") from exc
        require(actual == CSV_SCHEMAS[key], f"schema CSV divergente: {INPUTS[key]['artifact']}")


def iter_csv_records(
    path: Path,
    expected_header: list[str],
    relevant_columns: list[str],
) -> Iterator[dict[str, str]]:
    """Stream textual CSV fields; never infer, canonicalize, or coerce key types."""
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.reader(stream)
            header = next(reader, None)
            require(header == expected_header, "schema CSV divergente")
            for row in reader:
                require(len(row) == len(expected_header), "linha CSV com número de campos divergente")
                record = dict(zip(expected_header, row))
                for column in relevant_columns:
                    require(isinstance(record[column], str), "chave/label original do CSV não é string")
                yield record
    except StopRun:
        raise
    except Exception as exc:
        raise StopRun("falha ao ler CSV local sem inferência de tipos") from exc


def taxonomy_l23it_labels(path: Path) -> tuple[set[str], set[str]]:
    relevant = [
        "label", "name", "cluster_annotation_term_set_name", "parent_term_label", "parent_term_name",
    ]
    terms = list(iter_csv_records(path, CSV_SCHEMAS["taxonomy_terms"], relevant))
    require(not any(not row["label"] for row in terms), "label taxonômico vazio")
    by_label = {row["label"]: row for row in terms}
    require(len(by_label) == len(terms), "labels taxonômicos duplicados")

    def ancestor_class(label: str) -> str:
        seen: set[str] = set()
        current = label
        while current and current in by_label and current not in seen:
            seen.add(current)
            row = by_label[current]
            if row["cluster_annotation_term_set_name"] == "Class":
                return row["name"]
            current = row["parent_term_label"]
        return ""

    eligible = {
        row["label"]
        for row in terms
        if row["cluster_annotation_term_set_name"] == "Supertype"
        and row["parent_term_name"] == "L2/3 IT"
        and ancestor_class(row["label"]) == "Neuronal: Glutamatergic"
    }
    require(len(eligible) == EXPECTED_TAXONOMY_L23IT_SUPERTYPES, "crosswalk taxonômico L2/3 IT divergente")
    return eligible, set(by_label)


def load_mtg_cell_donors(path: Path) -> dict[str, str]:
    columns = ["cell_label", "donor_label", "feature_matrix_label"]
    cell_to_donor: dict[str, str] = {}
    exact_label_found = False
    for row in iter_csv_records(path, CSV_SCHEMAS["cell_metadata"], columns):
        if row["feature_matrix_label"] == "MTG-10X":
            exact_label_found = True
            cell = row["cell_label"]
            donor = row["donor_label"]
            require(bool(cell) and bool(donor), "chave celular/doador ausente no metadata MTG-10X")
            require(cell not in cell_to_donor, "cell_label duplicado no metadata MTG-10X")
            cell_to_donor[cell] = donor
    require(exact_label_found, "feature_matrix_label literal MTG-10X ausente")
    require(bool(cell_to_donor), "metadata MTG-10X vazia")
    return cell_to_donor


def open_matrix_count_metadata() -> tuple[Any, list[str], set[str]]:
    """Open only allowlisted HDF5 attrs/schema and the obs index values."""
    try:
        h5_file = h5py.File(INPUTS["matrix"]["path"], "r")
    except Exception as exc:
        raise StopRun("não foi possível abrir H5AD em modo HDF5 somente leitura") from exc
    try:
        require(h5_file.attrs.get("encoding-type") == "anndata", "encoding-type do root HDF5 divergente")
        require(h5_file.attrs.get("encoding-version") == "0.1.0", "encoding-version do root HDF5 divergente")

        # Read only the /X group object and its shape/encoding attrs; do not
        # enumerate children or access any /X dataset or expression value.
        x_group = h5_file.get("X")
        require(isinstance(x_group, h5py.Group), "/X não é o grupo CSR congelado")
        require(x_group.attrs.get("encoding-type") == "csr_matrix", "encoding-type de /X divergente")
        require(x_group.attrs.get("encoding-version") == "0.1.0", "encoding-version de /X divergente")
        shape_attr = x_group.attrs.get("shape")
        try:
            matrix_shape = tuple(int(dimension) for dimension in shape_attr)
        except Exception as exc:
            raise StopRun("atributo shape de /X inválido") from exc
        require(matrix_shape == EXPECTED_MATRIX_SHAPE, "shape do H5AD divergente")

        obs_group = h5_file.get("obs")
        require(isinstance(obs_group, h5py.Group), "/obs não é o grupo dataframe congelado")
        require(obs_group.attrs.get("encoding-type") == "dataframe", "encoding-type de /obs divergente")
        require(obs_group.attrs.get("encoding-version") == "0.2.0", "encoding-version de /obs divergente")
        index_name = obs_group.attrs.get("_index")
        require(isinstance(index_name, str) and index_name == "cell_label", "índice obs do H5AD divergente")
        column_order_attr = obs_group.attrs.get("column-order")
        require(column_order_attr is not None, "column-order ausente em /obs")
        obs_columns = list(column_order_attr)
        expected_obs_columns = [
            "cell_barcode", "barcoded_cell_sample_label", "library_label", "alignment_job_id",
        ]
        require(all(isinstance(column, str) for column in obs_columns), "schema de colunas obs não é textual")
        require(obs_columns == expected_obs_columns, "schema obs do H5AD divergente")
        require(set(obs_group.keys()) == set(expected_obs_columns) | {index_name}, "nós de /obs divergem do schema congelado")

        # Validate only categorical schema metadata and dimensions. Never read
        # categories or codes values from the non-index obs columns.
        for column in expected_obs_columns:
            node = obs_group[column]
            require(isinstance(node, h5py.Group), f"coluna obs {column} não tem encoding categórico esperado")
            require(node.attrs.get("encoding-type") == "categorical", f"encoding da coluna obs {column} divergente")
            require(node.attrs.get("encoding-version") == "0.2.0", f"versão da coluna obs {column} divergente")
            require(set(node.keys()) == {"categories", "codes"}, f"schema categórico da coluna obs {column} divergente")
            categories = node["categories"]
            codes = node["codes"]
            require(isinstance(categories, h5py.Dataset) and categories.ndim == 1, f"metadata categories da coluna obs {column} divergente")
            require(isinstance(codes, h5py.Dataset) and codes.shape == (matrix_shape[0],), f"metadata codes da coluna obs {column} divergente")
            category_string_info = h5py.check_string_dtype(categories.dtype)
            require(category_string_info is not None and category_string_info.encoding == "utf-8", f"dtype categories da coluna obs {column} divergente")
            require(np.issubdtype(codes.dtype, np.integer), f"dtype codes da coluna obs {column} divergente")

        index_dataset = obs_group[index_name]
        require(isinstance(index_dataset, h5py.Dataset), "obs_names não é dataset HDF5")
        require(index_dataset.shape == (matrix_shape[0],), "shape obs_names divergente")
        require(index_dataset.attrs.get("encoding-type") == "string-array", "encoding obs_names divergente")
        require(index_dataset.attrs.get("encoding-version") == "0.2.0", "versão obs_names divergente")
        index_string_info = h5py.check_string_dtype(index_dataset.dtype)
        require(index_string_info is not None and index_string_info.encoding == "utf-8", "dtype obs_names não é string UTF-8")
        # This is the only HDF5 value array permitted before selection: obs_names
        # is needed to intersect the frozen cell metadata by literal equality.
        decoded_index = index_dataset.asstr()[...]
        obs_names = decoded_index.tolist()
        require(all(isinstance(value, str) for value in obs_names), "obs_names originais do H5AD não são todos strings")
        require(len(set(obs_names)) == len(obs_names), "obs_names do H5AD não são únicos")
        return h5_file, obs_names, set(obs_names)
    except Exception:
        h5_file.close()
        raise

def build_count_only_cell_map(
    cell_to_donor: dict[str, str],
    matrix_obs: set[str],
    eligible_labels: set[str],
    taxonomy_labels: set[str],
    membership_path: Path,
) -> tuple[dict[str, tuple[str, str]], int, float]:
    matched_cells = set(cell_to_donor).intersection(matrix_obs)
    overlap_fraction = len(matched_cells) / max(1, len(matrix_obs))
    require(overlap_fraction >= MIN_MATRIX_METADATA_OVERLAP, "overlap matriz↔metadata abaixo de 95%")
    require(bool(matched_cells), "crosswalk sem células coincidentes")

    seen: set[str] = set()
    eligible_cell_to_pair: dict[str, tuple[str, str]] = {}
    for row in iter_csv_records(membership_path, CSV_SCHEMAS["cell_clusters"], ["cell_label", "label"]):
        cell = row["cell_label"]
        label = row["label"]
        if cell not in matched_cells:
            continue
        require(cell not in seen, "crosswalk celular possui múltiplos mapeamentos")
        require(bool(label), "crosswalk celular possui label vazio")
        seen.add(cell)
        require(label in taxonomy_labels, "label do crosswalk não existe na taxonomia congelada")
        if label in eligible_labels:
            eligible_cell_to_pair[cell] = (cell_to_donor[cell], label)
    require(seen == matched_cells, "crosswalk celular incompleto para o universo matriz↔metadata")
    require(bool(eligible_cell_to_pair), "nenhuma célula elegível no crosswalk L2/3 IT/MTG")
    return eligible_cell_to_pair, len(matched_cells), float(overlap_fraction)


def select_single_supertype_by_counts(
    eligible_cell_to_pair: dict[str, tuple[str, str]],
    eligible_labels: set[str],
) -> tuple[str, dict[str, str], int, int]:
    """Rank all labels by thresholded donor coverage, then cells, then literal label."""
    cells_by_donor_and_label: dict[str, Counter[str]] = defaultdict(Counter)
    for donor, label in eligible_cell_to_pair.values():
        cells_by_donor_and_label[label][donor] += 1

    ranked: list[tuple[int, int, str]] = []
    for label in eligible_labels:
        per_donor = cells_by_donor_and_label.get(label, Counter())
        qualified = [count for count in per_donor.values() if count >= MIN_CELLS_PER_DONOR]
        ranked.append((len(qualified), sum(qualified), label))
    # Python string order supplies the frozen literal Unicode lexicographic tie-break.
    ranked.sort(key=lambda item: (-item[0], -item[1], item[2]))
    winner_n_donors, winner_cells, winner_label = ranked[0]
    require(winner_n_donors > 0, "nenhum doador atinge 20 células em qualquer supertipo elegível")

    # Retain only the winning cell→donor crosswalk after ranking; never serialize
    # or print the label table or donor-specific counts.
    winner_cell_to_donor = {
        cell: donor
        for cell, (donor, label) in eligible_cell_to_pair.items()
        if label == winner_label
    }
    require(bool(winner_cell_to_donor), "crosswalk do supertipo vencedor vazio")
    return winner_label, winner_cell_to_donor, winner_n_donors, winner_cells


def count_only_selection_stage() -> tuple[str, dict[str, str], int, int, list[str], int, float]:
    """Count, emit/flush the sole winner event, then close the low-level HDF5 handle."""
    h5_file, obs_names, matrix_obs = open_matrix_count_metadata()
    try:
        cell_to_donor = load_mtg_cell_donors(INPUTS["cell_metadata"]["path"])
        eligible_labels, taxonomy_labels = taxonomy_l23it_labels(INPUTS["taxonomy_terms"]["path"])
        eligible_cell_to_pair, overlap_n, overlap_fraction = build_count_only_cell_map(
            cell_to_donor,
            matrix_obs,
            eligible_labels,
            taxonomy_labels,
            INPUTS["cell_clusters"]["path"],
        )
        winner_label, winner_cell_to_donor, winner_n_donors, winner_qualified_cells = select_single_supertype_by_counts(
            eligible_cell_to_pair, eligible_labels,
        )
        # No /var, X dataset, expression value, or workbook row is accessed here.
        emit_count_only_selection(winner_label, winner_n_donors, winner_qualified_cells)
        return (
            winner_label, winner_cell_to_donor, winner_n_donors,
            winner_qualified_cells, obs_names, overlap_n, overlap_fraction,
        )
    finally:
        # Runs immediately after the flushed winner event and before any
        # high-level expression loader is reopened by run_one_model().
        h5_file.close()


def emit_count_only_selection(
    label: str,
    donor_count: int,
    qualified_cell_count: int,
) -> None:
    """Register only the winning literal label and its aggregate selection counts."""
    event = {
        "event": "count_only_composition_subtype_v2_selection",
        "winner_supertype_label": label,
        "donors_with_at_least_20_cells": donor_count,
        "cells_among_those_donors": qualified_cell_count,
        "minimum_cells_per_donor": MIN_CELLS_PER_DONOR,
    }
    print(json.dumps(event, ensure_ascii=True, separators=(",", ":")), flush=True)


def verify_matrix_expression_schema(adata: Any) -> int:
    """After the selection event only, validate NRN1's literal feature position."""
    require(list(adata.var.columns) == ["gene_symbol", "feature_types", "genome"], "schema var do H5AD divergente")
    symbols = list(adata.var["gene_symbol"].array)
    require(all(isinstance(value, str) for value in symbols), "gene_symbol original do H5AD contém valor que não é string")
    positions = [index for index, symbol in enumerate(symbols) if symbol == "NRN1"]
    require(len(positions) == 1, "NRN1 não corresponde a exatamente uma feature gene_symbol literal")
    return int(positions[0])


def verify_cps_schema(path: Path) -> None:
    """Workbook schema check, deliberately called only after count-only selection."""
    try:
        book = openpyxl.load_workbook(path, read_only=True, data_only=True)
        require(list(book.sheetnames) == CPS_SHEETS, "schema de abas do workbook CPS divergente")
        sheet = book["Travaglini 2026"]
        header = list(next(sheet.iter_rows(min_row=1, max_row=1, values_only=True)))
        require(header == CPS_SCHEMA, "schema da aba Travaglini 2026 divergente")
        book.close()
    except StopRun:
        try:
            book.close()
        except Exception:
            pass
        raise
    except Exception as exc:
        try:
            book.close()
        except Exception:
            pass
        raise StopRun("não foi possível validar o schema do workbook CPS") from exc


def read_cps_mtg(path: Path) -> dict[str, Any]:
    """Read frozen MTG outcome rows only after the winning label is registered."""
    book = None
    try:
        book = openpyxl.load_workbook(path, read_only=True, data_only=True)
        require(list(book.sheetnames) == CPS_SHEETS, "schema de abas do workbook CPS divergente")
        sheet = book["Travaglini 2026"]
        header = list(next(sheet.iter_rows(min_row=1, max_row=1, values_only=True)))
        require(header == CPS_SCHEMA, "schema da aba Travaglini 2026 divergente")
        donor_index = CPS_SCHEMA.index("Donor ID")
        region_index = CPS_SCHEMA.index("Brain Region")
        outcome_index = CPS_SCHEMA.index("CPS_Local_pTau")
        donor_ids: list[str] = []
        raw_outcomes: list[Any] = []
        seen_mtg_donors: set[str] = set()
        for row in sheet.iter_rows(min_row=2, values_only=True):
            donor_id = row[donor_index]
            region = row[region_index]
            outcome = row[outcome_index]
            if donor_id is None and region is None and outcome is None:
                continue
            require(isinstance(donor_id, str), "Donor ID original do workbook não é string")
            require(isinstance(region, str), "Brain Region original do workbook não é string")
            if region == "MTG":
                require(bool(donor_id), "Donor ID ausente nas linhas MTG literais do workbook")
                require(donor_id not in seen_mtg_donors, "mais de uma linha MTG por Donor ID literal")
                seen_mtg_donors.add(donor_id)
                donor_ids.append(donor_id)
                raw_outcomes.append(outcome)
        book.close()
    except StopRun:
        try:
            if book is not None:
                book.close()
        except Exception:
            pass
        raise
    except Exception as exc:
        try:
            if book is not None:
                book.close()
        except Exception:
            pass
        raise StopRun("falha ao ler colunas fixadas da aba CPS preservando tipos Excel") from exc

    numeric = pd.to_numeric(pd.Series(raw_outcomes), errors="coerce")
    nonmissing = numeric.notna().to_numpy()
    finite = np.isfinite(numeric[nonmissing].to_numpy(dtype=float))
    require(bool(finite.all()), "CPS_Local_pTau contém valor numérico não finito")
    values = numeric.to_numpy(dtype=float, na_value=np.nan)
    return dict(zip(donor_ids, values))


def acquire_one_shot_lock() -> None:
    """Called only after all gates; immediately precedes initial Spearman call."""
    ensure_run_available()
    try:
        fd = os.open(LOCK_PATH, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise StopRun("tentativa composition subtype v2 anterior registrada; execução bloqueada") from exc
    with os.fdopen(fd, "w", encoding="utf-8") as stream:
        stream.write("single composition subtype v2 execution reserved; no donor-level content\n")
        stream.flush()
        os.fsync(stream.fileno())


def run_one_model(approval_hashes: dict[str, str]) -> dict[str, Any]:
    ensure_run_available()
    verify_versions()
    verify_input_bytes_and_manifest()
    verify_count_csv_schemas()

    # The count-only helper emits/flushed the winner and closes its h5py handle
    # before the frozen AnnData expression loader is called below.
    (
        winner_label, winner_cell_to_donor, winner_n_donors,
        winner_qualified_cells, obs_names, overlap_n, overlap_fraction,
    ) = count_only_selection_stage()

    try:
        adata = ad.read_h5ad(INPUTS["matrix"]["path"], backed="r")
    except Exception as exc:
        raise StopRun("não foi possível reabrir H5AD pelo loader de expressão congelado após seleção") from exc
    try:
        require((adata.n_obs, adata.n_vars) == EXPECTED_MATRIX_SHAPE, "shape do H5AD divergente após seleção")
        require(list(adata.obs.columns) == [
            "cell_barcode", "barcoded_cell_sample_label", "library_label", "alignment_job_id",
        ], "schema obs do H5AD divergente após seleção")
        reopened_obs_names = list(adata.obs_names)
        require(all(isinstance(value, str) for value in reopened_obs_names), "obs_names do loader não são todos strings")
        require(adata.obs_names.is_unique, "obs_names do loader não são únicos")
        require(reopened_obs_names == obs_names, "obs_names divergem entre estágio HDF5 e loader congelado")

        # /var (including gene_symbol) is first accessed here, after the winner
        # event and after the low-level HDF5 handle has closed.
        nrn1_column = verify_matrix_expression_schema(adata)
        verify_cps_schema(INPUTS["cps"]["path"])
        planned_counts = Counter(winner_cell_to_donor.values())
        require(sum(planned_counts.values()) >= winner_qualified_cells, "contagem agregada do supertipo vencedor divergente")

        donor_by_row = [winner_cell_to_donor.get(name) for name in obs_names]
        sums: defaultdict[str, float] = defaultdict(float)
        observed_counts: Counter[str] = Counter()
        expression = adata.X
        block_size = 2000
        for start in range(0, adata.n_obs, block_size):
            end = min(start + block_size, adata.n_obs)
            block = expression[start:end, :]
            if sparse.issparse(block):
                values = np.asarray(block[:, [nrn1_column]].toarray()).reshape(-1)
            else:
                values = np.asarray(block)[:, nrn1_column].reshape(-1)
            for local_index, donor in enumerate(donor_by_row[start:end]):
                if donor is None:
                    continue
                value = float(values[local_index])
                require(np.isfinite(value), "expressão NRN1 não finita")
                sums[donor] += value
                observed_counts[donor] += 1
        require(observed_counts == planned_counts, "contagens celulares divergentes antes/depois da extração")

        donors_cell_qc = {
            donor: sums[donor] / count
            for donor, count in observed_counts.items()
            if count >= MIN_CELLS_PER_DONOR
        }
        require(bool(donors_cell_qc), "nenhum doador passa QC mínimo no supertipo vencedor")
        require(len(donors_cell_qc) == winner_n_donors, "número de doadores QC diverge da seleção count-only")

        cps_by_donor = read_cps_mtg(INPUTS["cps"]["path"])
        donor_keys = list(donors_cell_qc)
        x_all = np.asarray([donors_cell_qc[donor] for donor in donor_keys], dtype=float)
        y_all = np.asarray([cps_by_donor.get(donor, np.nan) for donor in donor_keys], dtype=float)
        require(bool(np.isfinite(x_all).all()), "preditor contém valor não finito")
        missing = ~np.isfinite(y_all)
        missing_fraction = float(missing.mean())
        require(missing_fraction <= MAX_OUTCOME_MISSING_FRACTION, "missingness CPS_Local_pTau excede 20% dos doadores com QC celular")
        complete = ~missing
        x = x_all[complete]
        y = y_all[complete]
        n_complete = int(len(x))
        require(n_complete >= MIN_COMPLETE_DONORS, "menos de 30 doadores completos")
        require(bool(np.isfinite(x).all()) and bool(np.isfinite(y).all()), "vetor complete-case contém valor não finito")
        require(float(np.ptp(x)) > 0.0 and float(np.ptp(y)) > 0.0, "preditor ou desfecho constante")

        # All gates are complete; the unique v2 lock is immediately before the
        # sole pre-specified Spearman call. No model variant is run.
        acquire_one_shot_lock()
        result = stats.spearmanr(x, y, alternative="two-sided")
        rho = float(result.statistic)
        p_value_nominal = float(result.pvalue)
        require(np.isfinite(rho) and np.isfinite(p_value_nominal), "resultado de Spearman bilateral não finito")

        rng = np.random.default_rng(BOOTSTRAP_SEED)
        bootstrap_rho = np.empty(BOOTSTRAP_REPLICATES, dtype=float)
        for replicate in range(BOOTSTRAP_REPLICATES):
            indices = rng.integers(0, n_complete, size=n_complete)
            sample_rho = stats.spearmanr(x[indices], y[indices]).statistic
            bootstrap_rho[replicate] = float(sample_rho)
        require(bool(np.isfinite(bootstrap_rho).all()), "bootstrap contém réplica degenerada/não finita")
        ci_low, ci_high = np.quantile(bootstrap_rho, [0.025, 0.975], method="linear")
        require(np.isfinite(ci_low) and np.isfinite(ci_high), "IC bootstrap bilateral não finito")

        input_record = {
            key: {
                "artifact": value["artifact"],
                "release": value["release"],
                "bytes": value["bytes"],
                "sha256": value["sha256"],
            }
            for key, value in INPUTS.items()
        }
        return {
            "status": "completed",
            "analysis_status": "post-hoc exploratory; non-confirmatory",
            "selection": {
                "method": "count-only; eligible supertype with max donors >=20 cells, then max cells among those donors, then literal label ascending",
                "winner_supertype_label": winner_label,
                "minimum_cells_per_donor": MIN_CELLS_PER_DONOR,
                "n_donors_at_least_20_cells": int(winner_n_donors),
                "n_cells_among_donors_at_least_20": int(winner_qualified_cells),
                "taxonomy_eligible_supertype_count": EXPECTED_TAXONOMY_L23IT_SUPERTYPES,
            },
            "inferential_unit": "donor",
            "cohort": "complete-case; missingness mechanism not evaluated",
            "n_matrix_observations": int(adata.n_obs),
            "n_matrix_metadata_overlap": int(overlap_n),
            "matrix_metadata_overlap_fraction": overlap_fraction,
            "n_donors_meeting_min_20_cells_in_winner": int(len(donors_cell_qc)),
            "n_donors_missing_or_non_numeric_outcome": int(missing.sum()),
            "outcome_missing_fraction_among_winner_cell_qc_donors": missing_fraction,
            "n_complete_donors": n_complete,
            "qc": {
                "min_cells_per_donor_in_selected_supertype": MIN_CELLS_PER_DONOR,
                "max_outcome_missing_fraction": MAX_OUTCOME_MISSING_FRACTION,
                "minimum_complete_donors": MIN_COMPLETE_DONORS,
                "covariates": [],
            },
            "contrast": {
                "formula": "Spearman(mean_NRN1_log2_expression_by_donor_in_selected_supertype, CPS_Local_pTau_by_donor)",
                "selection_status": "supertype selected post hoc by frozen count-only rule; exploratory test",
                "rho": rho,
                "p_value_nominal_asymptotic_two_sided": p_value_nominal,
                "p_value_interpretation": "nominal and non-confirmatory; no multiplicity adjustment does not confer confirmatory status",
                "ci95_percentile_bootstrap_by_donor_bilateral": [float(ci_low), float(ci_high)],
                "bootstrap_replicates": BOOTSTRAP_REPLICATES,
                "bootstrap_seed": BOOTSTRAP_SEED,
                "covariates": [],
            },
            "limitations": [
                "cross-sectional association; no temporal or causal inference",
                "no covariate adjustment; residual confounding may remain",
                "clinical, diagnostic, or therapeutic conclusions are not supported",
                "missingness mechanism was not evaluated",
            ],
            "input_provenance": input_record,
            "execution_artifact_hashes": approval_hashes,
            "software": {"python": EXPECTED_PYTHON, **EXPECTED_VERSIONS, "h5py": h5py.__version__},
        }
    finally:
        adata.file.close()

def persist_aggregate(aggregate: dict[str, Any]) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    temp_path = OUT_DIR / ".aggregate_result.json.tmp"
    try:
        with temp_path.open("x", encoding="utf-8") as stream:
            json.dump(aggregate, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temp_path, OUT_PATH)
        temp_path.unlink()
        directory_fd = os.open(OUT_DIR, os.O_RDONLY)
        try:
            os.fsync(directory_fd)
        finally:
            os.close(directory_fd)
    finally:
        if temp_path.exists():
            temp_path.unlink()


def main() -> int:
    try:
        verify_python_executable()
    except StopRun as exc:
        print(f"STOP: {exc}", file=sys.stderr)
        return 2

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--execute-model", action="store_true",
        help="request the single exploratory test; also requires the bound Curie PASS approval record",
    )
    parser.add_argument(
        "--approval-record", type=Path, default=APPROVAL_PATH,
        help="process JSON bound to this protocol/runner SHA-256 and Curie PASS message hash",
    )
    args = parser.parse_args()
    if not args.execute_model:
        parser.error("execução desabilitada; use --execute-model somente após mensagem PASS da Curie e aprovação dos hashes")
    try:
        approval_hashes = verify_approval(args.approval_record)
        load_dependencies()
        aggregate = run_one_model(approval_hashes)
        persist_aggregate(aggregate)
        print(json.dumps({
            "status": aggregate["status"],
            "analysis_status": aggregate["analysis_status"],
            "aggregate_output": OUT_PATH.as_posix(),
        }, ensure_ascii=False))
        return 0
    except StopRun as exc:
        print(f"STOP: {exc}", file=sys.stderr)
        return 2
    except Exception as exc:
        print(f"STOP: falha interna ({type(exc).__name__}); sem relatório por doador.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
