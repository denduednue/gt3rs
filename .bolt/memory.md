# Project memory

## Product intent & audience

- GTA III web port: runs the classic game in a browser via WebAssembly.
- Audience: players/developers wanting browser-based access to GTA III.

## Brand personality & voice

- Not yet established from context.

## Visual design & UX direction

- UI is primarily the in-game interface rendered via the WASM port; no custom web UI layers inferred yet.
- Served as a static web app; preview-oriented (open in browser to play).

## Decisions, constraints & rationale

- HTTP server used to serve the WASM build and game assets.
- Server runs on port 8000.
- Cross-origin headers are required for the WebAssembly build to function correctly.
- Server runs in the background; logs written to `server.log`.
- A server script exists in the project (started in background by the assistant).

## Open questions & assumptions

- Which server script/technology is used (e.g., Python `http.server`, Node) is assumed but not confirmed.
- Port 8000 may be a default; configurability unknown.
- Specific cross-origin headers needed are not detailed.
- No `.bolt/prompt` present; no explicit global instructions to follow.