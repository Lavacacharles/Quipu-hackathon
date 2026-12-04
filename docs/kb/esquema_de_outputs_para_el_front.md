# Update the similarity algorithm in the React 3D viewer

Inside the repo `hackaton-quipu-2026/` alll the next paths are contained.

The deployed viewer lives in `visualization/react-viewer/`. The Python server in `visualization/serve_3d.py` reads
the analysis outputs and serves the JSON API and 3D models. This workflow uses the React app bundled by the root Dockerfile.

## Files to deliver

| File | When to generate it |
| --- | --- |
| `dataset/processed/group-patterns.json` | Deliver this file when changing group similarity rankings. Start from the version already in the clone and replace the neighbor packs your algorithm computes. |
| `dataset/processed/visual-search.json` | Keep the version already in the clone for ranking-only work. Regenerate it when changing the underlying analysis records, cord values, or group evidence, and then regenerate the compatible group report. |

The current clone already includes both reports. The historical command `python analysis/group_patterns.py` refers to a
generator missing from this checkout. Run your own generator to produce the replacement. If you need to rebuild the
base report, use `python analysis/run.py --permutations 999 --seed 1549` from the repository root.

## Ranking contract

- Preserve the existing schema and report fields you are not updating. Set `input_sha256` to the SHA-256 of the **exact
  bytes** of `visual-search.json` and `corpus_revision` to that file's `parameters.revision`.
- The source group key is `<record_key>:G<number>`, where `number` comes from the matching entry in
  `visual-search.json`, for example `QU0107:1:G2`. Preserve the source group and its ordered cord IDs.
- In the group entry, write `combined_neighbors`, `knot_neighbors`, `branch_neighbors`, `shape_neighbors` or
  `color_neighbors`, according to the metrics you compute. Each pack contains `searched_objects` and an ordered
  `neighbors` array. The server reads the first six entries in the order supplied.
- Each hit contains `group_uid` and a numeric `distance`. Resolve its UID through the same report's `groups`.
  Target metadata includes `record_key` and the zero-based `group_index` into the corresponding record's `groups`
  array. Keep optional evidence fields such as `shape_distance`, `knot_distance`, and `branch_distance` only when
  available. Use ascending distances and preserve the scale expected by each current React metric.
- Preserve missing values. The server resolves display values, record links and preview models from the target group.

Start by checking the two reports from PowerShell:

```powershell
python -c "import json,hashlib,pathlib; d=pathlib.Path('dataset/processed'); raw=(d/'visual-search.json').read_bytes(); g=json.loads((d/'group-patterns.json').read_bytes()); assert g['input_sha256']==hashlib.sha256(raw).hexdigest(); assert g['corpus_revision']==json.loads(raw)['parameters']['revision']; print('Reports match')"
```

## Verify locally and update Render

1. From the root, run `python -B -X utf8 visualization/serve_3d.py --port 8766`.
2. In a second terminal, run `npm.cmd --prefix visualization/react-viewer ci` and
   `npm.cmd --prefix visualization/react-viewer run dev`.
3. Open [KH0127 in React](http://127.0.0.1:5173/#/QU0124_KH0127). Select a group changed by your algorithm. Verify
   the first results in `GET /api/QU0124_KH0127.json` under `groups[].metrics` and on the visual comparison panel.
   Check the exact QU/KH and group IDs you intended to rank.
4. Restart the Python server after replacing reports. It keeps the reports and responses in memory.
5. After approval to publish the generated output, commit the updated report files. The Render image copies them at
   build time. For the service connected as a public Git repository, use **Manual Deploy → Deploy latest commit**.

The Huánuco page has a separate path. `/api/huanuco.json` computes the reference ranking in
`visualization/quipu_renderer/huanuco.py`. Replacing neighbor packs updates catalog comparisons. Changing the
Huánuco ranking itself requires updating that server calculation or wiring a documented new output into that endpoint.