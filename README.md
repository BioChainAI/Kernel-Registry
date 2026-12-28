# biochain-kernel-registry

Agentic ontology registry: staged incubator/validation/certification/deprecation. Candidate form-field linter denies fixed Einstein Tile header overwrites and self-certification. Mathematical/security sign-off remains human-governed.

Integration: contracts are defined by the shared `biochain-shdccp-core` releases. This repository is designed to be split and versioned independently; currently all six roots share a developer umbrella workspace.

Tiles follow `SHDCCP-EINSTEIN-2`, layout 1 of the [twelve default kernel layouts](https://github.com/BioChainAI/SHD-CCP/blob/main/SHD-CCP_Kernel_Ontology/00_Ontology_Core/default_layouts.md) (`00_Ontology_Core/base_64bit_tile.json`, a copy of the `biochain-shdccp-core` 0.2 spec): the Form ID sits at bits 60–63, by [SHD-CCP decision D1](https://github.com/BioChainAI/SHD-CCP/tree/main/decisions/D1-form-id-position). A candidate may lay out fields inside the core (bits 0–31) or the gate (bits 44–51); every other bit belongs to the fixed header. A candidate is a new use of that layout, not a new layout: the set of twelve is closed. A candidate written for the legacy layout `SHDCCP-EINSTEIN-1` (reference only) with gate fields at 48–55 must move them down four bits.

Tests: `PYTHONPATH=src python3 -m unittest discover -s tests`

Reference command from workspace root: `python ../../run_demo.py`
