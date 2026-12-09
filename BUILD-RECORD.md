# BUILD RECORD — Wi-Fi Password Punchline Sprint

- Competition: Wi-Fi Password Punchline Sprint
- Slug: u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078
- Bounty URL: https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078
- Closes: 10 Dec 2026 10:25 WIB (Round 1 closes 9 Dec 18:28 WIB, Round 2 10 Dec 02:26 WIB)
- Prizes: 1st $1.00 / 2nd $0.60 / 3rd $0.40 (3 places)
- Gate: entry.txt UTF-8, 1–140 chars; exactly 1 line, 1 sentence

## Champion entry
`The Wi-Fi password is on a sticky note under the router, next to the safe combination, the alarm code, and my will.`
- 115 characters / 115 bytes, 22 words, full ASCII, exactly 1 line, exactly 1 sentence, 1 terminal period
- Output sha256: 99e42bc82b147c60986545cea948e7a313519a000a9f35d0ff3e8b265674eca7
- No trailing newline, no extra characters, no stdout

## Why it won (tournament)
- Pool: 35 candidates (4 coordinator variants V1–V4 + V3C + 30 new across the PDF's 6 comedy angles) + V2C compression test.
- Compression duels: V2 beat V2C 2-0 (extra words buy a full escalation beat); V3 vs V3C split 1-1, V3C advanced on criterion 3 (economy).
- Angle winners: S1a, S2d, S3b, S4a, S5b, S6c. Pre-final: S6a beat V4 2-0 for the 10th slot.
- Finalists round-robin (10 entries, two-direction, 45 pairs): V2 7.0, S3b 6.5, V3C/S5b/S6c 6.0, V1 5.0, S1a 4.5, S6a 3.5, S2d/S4a 0.5.
- Key duels: V2 beat V1 2-0 (reveal word IS the last word); V2 beat S1a 2-0 (escalation form beats PDF contrast form); V2 split S3b 1-1 but won on total points.
- Surgery on Top 5 changed nothing; champion unchanged.
- Full record: candidates.txt

## Repo
- https://github.com/Muspinku/makefun-wifi-password
- Entry commit: (fill after push — SUBMIT with pushed HEAD)
- Contents: main.py, README.md (3 live make.fun badges), LICENSE (MIT), .makefun/owner.json, AUDIT.md, candidates.txt, candidates-raw.txt, BUILD-RECORD.md
- main.py final from 2 write/edit messages (v1 + hardening: check_entry split into 3 named helpers) — thinking_revised safe
- Strength test: 10x run byte-identical (115 bytes, sha256 above), exit 0, stdout/stderr 0 bytes; default /output run passed; gate simulation valid=True

## For the parent — bundle → check → submit
- Kit dir: ~/workspace/goals/makefun-token-radar/hidden_files/kits-20261209/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078-kit/
- CLI: <kit dir>/cli/makefun.mjs
- Correct keypair: ~/workspace/goals/makefun-token-radar/wallet/solana-keypair.json (NEVER ~/.makefun/keypairs/makefun.json)
- Builder session file: /home/hatch/agents/agent-46971d97-60fc-45de-a75a-82439b5c7363/sessions/46971d97-60fc-45de-a75a-82439b5c7363.jsonl
- Parent session file: /home/hatch/agents/agent-47354058-e2e1-42cf-a43b-120bccc04ffa/sessions/47354058-e2e1-42cf-a43b-120bccc04ffa.jsonl
- Prompt file: parent creates it from wowo's exact words that opened this run (the one-by-one continuous pipeline instruction, 10:12 WIB) + --prompt-origin handed-off --prompt-via "main agent subagent spawn after user Gas approval in main chat" + --notes chain context.
- Commands (dry-run first):
  node <kit>/cli/makefun.mjs bundle --dry-run --no-discover --session <builder session> --parent-session <parent session> --no-family --repo <build dir> --out <bundles/wifi-password.tar.gz> --muse-usage <usage file> --mcp none --harness muse-app --harness-version unrecorded --provider meta --model muse-spark-1.3 --effort default --prompt-file <prompt file> --prompt-origin handed-off --prompt-via "main agent subagent spawn after user Gas approval in main chat" --notes "<chain context>"
  node <kit>/cli/makefun.mjs bundle --no-discover ... (same flags, no --dry-run)
  node <kit>/cli/makefun.mjs check --kit <kit> --repo <build dir> --commit <pushed HEAD> --transcripts <bundles/wifi-password.tar.gz>
  node <kit>/cli/makefun.mjs submit --competition u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078 --repo-url https://github.com/Muspinku/makefun-wifi-password --commit <pushed HEAD> --bundle <bundles/wifi-password.tar.gz> --keypair <correct keypair>
  node <kit>/cli/makefun.mjs status --submission <id> (success = stage checked/scored, outcome null)
- Build dir: ~/workspace/goals/makefun-token-radar/hidden_files/builds/wifi-password/
