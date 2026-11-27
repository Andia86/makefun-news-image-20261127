# FINISH-READY — news-image-20261127

State: image built and visually verified; GitHub repo created and pushed.
The bundle/check/submit step remains, because the building session's usage
rows only land in muse.db after that session reports.

- Repo: https://github.com/Andia86/makefun-news-image-20261127 (public;
  About homepage https://make.fun/c/news-image-20261127, topics incl.
  makefun — verified via API)
- HEAD commit: cecda7fb5a9436c9972f6f44d90f864beef4900e
- Local repo: ~/workspace/makefun/news-image-20261127/
- Entry image: entry.png, 1024x1024, ~240KB, render.py reproduces it
  byte-identically (sha256 6057a7952738d45c5cf552d20fa776cfd041da6708fc3da96c08d6a13cce3e9e)
- Content: 12 lead cards + 40 briefs = 52 items, each verified as Friday
  27 Nov 2026 news at its named source (three regional collectors +
  independent audit pass). Markets from Reuters' 27 Nov wrap; gold omitted
  as unverified.
- Kit: ~/workspace/makefun/news-image-20261127-kit-fresh/news-image-20261127-kit
  (re-download if a level note appears)
- Fee: $0. Deadline 2026-11-29T00:00:00Z.

Finisher steps:
1. Export usage rows for agent_id='4f7c75be-ab0b-45bf-9487-58dc81ac55cf'
   from muse.db agent.agent_message_token_usage (add
   "model":"ipnext/avocado-5.16-v1" per row) to
   ~/.makefun/muse-usage-news-image-20261127.jsonl.
2. Bundle: --session ~/agents/agent-4f7c75be-ab0b-45bf-9487-58dc81ac55cf/sessions/4f7c75be-ab0b-45bf-9487-58dc81ac55cf.jsonl
   --parent-session ~/agents/agent-bcc53966-600f-43e0-bdd4-97dd9b6b2701/sessions/bcc53966-600f-43e0-bdd4-97dd9b6b2701.jsonl
   --no-family --system-prompt ~/workspace/system/system_prompt.md
   (instructions collected; omit --instructions if the bundler collected
   files) --prompt-file with the user's verbatim 「打比赛」
   --prompt-origin handed-off --prompt-via "the user's standing auto-enter
   order in the make.fun side chat, relayed by the coordinator as this
   batch task" --no-discover --harness muse --harness-version 1.0.0
   --provider meta --effort default --mcp none --muse-usage <step 1 file>.
3. Kit check on repo + commit + bundle: ok=true, 0 fail required.
4. Submit: --competition news-image-20261127 --repo-url
   https://github.com/Andia86/makefun-news-image-20261127 --commit
   cecda7fb5a9436c9972f6f44d90f864beef4900e --bundle <bundle> --keypair
   ~/.makefun/keypairs/https_make.fun.json. Poll status; report submission
   id, stage, claim code.
