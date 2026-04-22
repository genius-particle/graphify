# VB.NET Support Design for Graphify

Date: 2026-04-22
Status: Approved for planning
Owner: AI Agent + User

## 1. Context and Goal

Graphify currently does not support `VB.NET (.vb)` as a first-class code language. VB files are not classified as code in detection and are not dispatched to AST extraction. This creates a blind spot for teams with VB.NET repositories.

Goal: add practical VB.NET support in a phased way, prioritizing fast delivery while preserving compatibility with the current multi-language pipeline.

Scope boundaries:

- In scope: VB.NET (`.vb`) file detection, semantic inclusion, and phased AST support.
- Out of scope: VBA macros and Office script parsing.
- Constraint: avoid regressions for existing supported languages.

## 2. Recommended Approach

### 2.1 Candidate approaches

1. Reuse C# extractor directly for `.vb` (fastest, highest risk)
2. Phased support (fast path + iterative AST hardening)
3. Full VB AST parity in one release (slowest, most robust)

### 2.2 Decision

Adopt **Approach 2 (Phased support)**.

Why:

- Ships value quickly.
- Avoids coupling VB behavior to C# parser assumptions.
- Creates a safe path to improve syntax coverage incrementally.

## 3. Architecture and Component Boundaries

### 3.1 Phase model

- **Phase 1 (Quick Win)**: classify `.vb` as `code` so VB projects are no longer invisible to detection, counting, and pipeline orchestration.
- **Phase 2 (Core AST MVP)**: add dedicated `VB_CONFIG` + `extract_vb()` + dispatch mapping for `.vb`.
- **Phase 3 (Coverage Expansion)**: extend to advanced VB constructs and refine accuracy.

### 3.2 Component responsibilities

- `graphify/detect.py`
  - Add `.vb` to code extension classification.
  - No semantic behavior changes outside classification.
- `graphify/extract.py`
  - Add VB language config and extraction entrypoint.
  - Keep output schema identical (`nodes`, `edges`, `raw_calls`).
  - Add `.vb` to `_DISPATCH`.
- `README.md` and/or relevant docs
  - Document support level as "VB.NET (Beta)" with explicit MVP coverage.
- Existing generic components (`build`, `validate`, `report`, `export`)
  - Reuse as-is; no VB-specific forks.

### 3.3 Compatibility strategy

- VB path is additive and isolated.
- Any VB parser failure must degrade gracefully (skip AST for affected file) and not break full pipeline execution.

## 4. Data Flow and Extraction Rules

### 4.1 Phase 1 flow

1. `detect()` includes `.vb` files as code artifacts.
2. Pipeline proceeds normally; VB files are no longer invisible to corpus accounting and report generation.
3. If VB AST extraction is unavailable in this phase, system still runs without fatal interruption.

### 4.2 Phase 2 flow

1. `extract(paths)` routes `.vb` files to `extract_vb(path)`.
2. `extract_vb()` emits standard graphify extraction output.
3. Existing merge/cache/build/cluster/report pipeline consumes output unchanged.

### 4.3 VB MVP extraction rules

Initial target constructs:

- `Imports` directives -> import relationships
- `Class`, `Module`, `Interface` -> entity nodes
- `Sub`, `Function` -> callable nodes
- Basic invocation expressions -> call edges

Initial non-goals:

- Full fidelity for LINQ query syntax
- XML literals
- Preprocessor directives beyond safe ignore
- Complex event wiring patterns

### 4.4 ID and schema guarantees

- Continue using `_make_id` normalization (`[a-z0-9_]`).
- Preserve `source_file` and `source_location` fields for traceability.
- Keep relation and confidence contracts compatible with existing validators.

### 4.5 Error handling

- Missing/unsupported VB parser dependency: warning + empty result for file.
- Parse error in one file: isolate failure; continue with remaining files.

## 5. Testing and Acceptance Criteria

### 5.1 Test layers

- Unit test: `.vb` classification in `detect`.
- Extractor test: minimal VB fixture for imports/classes/functions/calls.
- Integration test: small VB sample project through `detect -> extract -> build -> report`.
- Regression test: confirm no breakage in existing language fixtures.

### 5.2 Definition of Done

- `.vb` appears in code counts from detection.
- VB sample yields non-empty AST output (`nodes` and `edges`) in Phase 2.
- `graphify-out/graph.json` and `GRAPH_REPORT.md` build successfully with VB input.
- Validation schema errors do not increase due to VB support.
- Failure mode is graceful when parser dependency is unavailable.

## 6. Risks and Mitigations

- **Risk:** third-party VB grammar instability or API drift  
**Mitigation:** pin versions, add smoke tests on CI.
- **Risk:** extraction noise/false edges in MVP  
**Mitigation:** ship as Beta, maintain golden fixtures, iterate node mappings.
- **Risk:** user expectation mismatch (VB.NET vs VBA)  
**Mitigation:** explicitly document VB.NET only in release notes and README.

## 7. Rollout Plan

1. Land Phase 1 with docs update.
2. Land Phase 2 AST MVP behind clear changelog entry.
3. Collect examples from real VB repos and prioritize Phase 3 grammar gaps.

## 8. Planning Handoff

This design is focused enough for a single implementation planning cycle:

- Workstream A: detection and dispatch plumbing.
- Workstream B: VB AST MVP extraction.
- Workstream C: tests/docs/changelog.

Next step after user review: invoke writing-plans workflow to generate the executable implementation plan.