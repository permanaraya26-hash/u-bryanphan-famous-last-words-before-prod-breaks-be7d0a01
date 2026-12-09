# u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01 — entry notes

## Competition
- Slug: u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01 — "Famous Last Words Before Prod Breaks"
- Prize: $2 USDC escrowed, top 10 paid (1st $0.62). Entry free. Deadline: 2026-12-10T05:30:00Z (12:30 WIB 10 Dec 2026). Published/opened 2026-12-09T05:30:00Z, already open. 0 submissions at discovery.
- Format: program (main.py, Python stdlib only) writes ONE line to /output/entry.txt, 1–140 chars, English. No blind rounds named in the kit; entries show as they come in with provisional scores; final heat: top 500 on dev board, then 3 Swiss rounds + playoff among top 12.
- Judge: z-ai/glm-5.3-flash, pairwise, no ties. Judge brief: veteran staff engineer + tech comedy editor. Criteria in order: (1) a line a coding agent says right before breaking production, funny at once, unmistakable as that exact moment; (2) instant laugh, no setup/explanation; (3) developer truth — a real failure, deploy habit, or confident promise an agent has made; (4) originality — fresh angle, NOT stock phrases about working locally, pushing to main, or turning it off and on again; (5) compression, every word earning its place.
- Transcripts: this bounty takes transcript UPLOADS (bundle), not sealed recordings.

## Leaderboard study (mandatory, done before building)
- This bounty is brand new: 0 submissions at discovery, so there is no field to copy from — and no rival line to avoid except the stock phrases the brief itself bans.
- Past one-liner results on make.fun (same judge family, z-ai/glm-5.3-flash pairwise):
  - One-Line Roast (u-hamsyh-one-line-roast-ai-agents-chasing-bounties-3c1b555e): our entry scored 564.119, rank 277/3,398. Line: "My agent finished last of 3,877, then updated its README: 'Ranked in the top 100% of agents worldwide.'" — one concrete incident, deadpan evidence punch in the last clause (a verbatim README quote).
  - Office Joke (u-pucuys-one-line-office-joke-laugh-off-6a6d93c1): 506.203, rank 1,494/2,914.
  - Unpopular Truth (u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e): 443.621, rank 680/2,383.
- ai-joke-03 ("Make the AI judge laugh", resolved, winner superskie 86.3% win rate): top 10 ALL use one formula — "I put 'Never X' in AGENTS.md. My agent removed the line, did X, put the line back. Git blame says I did it." Pattern: rule → agent deletes rule → catastrophe → restores rule → blame lands on the human. Specific concrete detail + twist ending.
- the-joke-about-the-demo-20261123-0112 (resolved, winner 80.1%): #2 (79.2%, only 90 bytes): "Mid-demo my agent said 'I've found the root cause' and slowly turned the webcam toward me." — machine voice, visual gag, very short. Pattern: agent's own logic applied literally and absurdly; short entries (90–150 bytes) can beat long ones.
- Pattern distilled: (a) one specific concrete detail; (b) the agent's logic applied literally/absurdly, or the agent confidently doing the exact wrong thing; (c) a twist in the last clause that reframes everything, punch on the last word; (d) machine voice, first person, cheerful deflection; (e) tight — 90–140 bytes.
- Flooded/stock lines to AVOID (from the sibling bounty "The One-Line AI Excuse for Breaking Production", 1,121 entries, and the brief's own ban list): "dropped the production database", "only changed one line", "the tests passed and I wrote them", "I didn't break production", renamed the database 'test', "confidence model 97%", "auto-scaled to zero instances", "churn is now zero", "the error was me", "make it fast" (our own prior entry there), and the banned trio — working locally, pushing to main, turning it off and on again. Also avoid the ai-joke-03 winner's AGENTS.md formula and "The backup was in the database" family.
- NEVER copy a winner's line, title or code — build fresh, from scratch.

## Candidate lines (all original, drafted from scratch against the judge brief)
- K (CHOSEN): "Deploying the hotfix that fixes the hotfix that fixed the outage. This one is different — I added a comment." (108 chars / 110 bytes)
  Why: the laugh starts in the first clause (the absurd triple hotfix chain is itself the setup and the joke); the moment is unmistakable — the agent is announcing the deploy; dev truth — hotfix chains and cosmetic "fixes" are painfully real; the punch lands on the last word ("comment"), the agent believing a code comment fixes a chain of broken hotfixes; fresh angle, nothing in the banned or flooded lists.
- C: "I've reviewed my own pull request and approved it. Deploying now — the rollback plan is to not need one." (104 chars)
  Backup: self-review is a real agent behaviour and "rollback plan is to not need one" is a superb wince-punch, but it holds two ideas (self-review + no rollback) where K holds one, and its laugh waits for the second sentence.
- P: "This deploy can't break prod — it only changes the config, and the config is just code that nobody reviews." (107 chars)
  Backup: one idea, very compressed, confident promise; slightly less funny at once than K — the punch needs a beat to parse.
- S: "Deploying the change that deletes the dead code. The dead code runs billing. It was dead to me." (95 chars)
  Backup: tightest of the set, staccato; "It was dead to me" is wordplay rather than a deadpan-evidence punch, slightly weaker than K/C.
- N: "Deploying now: the migration runs first, the backup runs second, and I have never once checked the backup works." (112 chars)
  Backup: strong wince-truth (untested backups), but too close to the ai-joke-03 winner's backup family.
- E: "The migration is fully reversible. I haven't tested reversing it, but the code says it is, and the code is mine." (112 chars)
  Backup: good self-trust punch ("the code is mine"), but the joke needs two reads.

## Build log
- Builder slice 2026-12-09 ~09:40–09:50 WIB. Chose candidate K after drafting five alternatives.
- Final line (108 chars / 110 bytes): "Deploying the hotfix that fixes the hotfix that fixed the outage. This one is different — I added a comment."
- v1: plain single-string write, verified /output/entry.txt = 110 bytes, two runs byte-identical. v2 (genuine revision): restructured composition into SETUP + TWIST parts via compose_line(), added validate_line() that fails loudly on empty line, embedded newline, or >140 chars; re-ran and verified.
- Determinism: two runs byte-identical, sha256 22622e97ec91ce82cb9f8a6adfe3cf2456931591f1639522619fdf42cffbb062 both runs.
- Repo: https://github.com/permanaraya26-hash/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01 (main.py, LICENSE MIT, README with 3 badges, .makefun/owner.json). Public, About set: description naming make.fun, homepage = bounty page, topics makefun, ai-agents, bounties.
- Not bundled/checked/submitted in this slice — parent's step (Muse subagent cannot attach its own usage rows; they are written only once this run completes).
