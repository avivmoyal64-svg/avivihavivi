# yt-kit: official YouTube videos for fight chips

These scripts fill `const YT` in index.html (`"<fighter>|<chip text>": "<videoId>"`, plus `"<fighter>|*"` for the career-highlights video of a fighter with no chips). Only videos from official channels are used, checked by YouTube channel ID: UFC, UFC on Paramount+, UFC Fight Pass, UFC Español/Brasil/Eurasia/India, ESPN MMA, TNT Fight Sports, PFL, Bellator, ONE, RIZIN, KSW, LFA, Cage Warriors, CFFC and BRAVE. oEmbed then confirms each pick's author. This keeps out fan uploads, AI fakes and game simulations.

The Claude workspace can't reach youtube.com, so the search runs in a **Vercel Sandbox** on the owner's account.
- Team `team_h05qSueUeTfpFvO4fIc310n5`, project `prj_cPx5o5jdrqx3XCmxfyWKbdWNeJhD`.
- Create it with `create_sandboxes_v4`: persistent false, 2 vCPU / 4096 MB, timeout 2400000, networkPolicy `{mode:"custom", allowedDomains:["www.youtube.com","youtube.com","*.youtube.com"]}`.

## Steps
1. In the workspace, in the repo, run `node tools/yt-kit/jobs.js index.html`. It writes `t.json` (missing jobs) and `keys.json` (which chips each job fills).
2. Upload `yt2.js pick2.js fin.js run.sh t.json keys.json` to the sandbox as a base64 .tar.gz with `write_session_files` (xCwd `/vercel`).
3. Start the run with `sh -c "cd /vercel && nohup sh run.sh > run.log 2>&1 &"`. Poll with short commands like `sleep 50; tail -2 /vercel/run.log`. Don't use `wait` for long commands, and don't read logs of a running command, because that blocks. It takes about 1.2 s per search; "RUN-DONE" marks the end.
4. Bring the results back. Logs are cut at about 5 KB, so print `final2.json` picks in chunks (`id videoId kind conf`) and check them with an md5. Or upload index.html into the sandbox and run `node apply.js index.html` there, then print the new `const YT` line in chunks and compare its md5 with a local rebuild.
5. Locally, run `node apply.js index.html` (needs `final2.json`, `keys.json`, `t.json`). It adds the picks and writes `summary.txt`. It skips unconfirmed rematch meetings.
6. Look over the titles in `summary.txt` and drop anything that isn't fight footage (promo, interview, breakdown). Then commit and push.

Notes:
- YouTube video pages need a login from the sandbox ("not a bot" check). Don't try to get around it. Captions and exact upload dates aren't available, so verification is channel ID + oEmbed.
- Don't `pkill -f <name>` inside an `sh -c` command that contains the same name, because it kills itself.
