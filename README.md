# HK Breach Tabletop — CISSP War Room

Mitigation war-gaming of **real Hong Kong cybersecurity breaches**, late Nov – early Dec 2026. One incident per session, run through:

1. Triage & classification
2. Threat-vector hypothesis (MITRE ATT&CK / CIS Controls)
3. Detect → Contain → Eradicate → Recover (T+0 → T+72h)
4. HK regulatory obligations (PDPO Cap 486, PCPD, Police, sector regulators, new mandatory-notification proposal)
5. Hardening & lessons learned

## Repository layout

```
hk-breach-tabletop/
├── index.html                     # Static dashboard (GitHub Pages)
├── README.md                      # This file
├── data/
│   └── incidents-2026-12-week.md  # The intel drop — this week's board
└── playbooks/                     # One markdown per completed drill
```

## Getting the page live on GitHub Pages

Enable on GitHub: **Settings → Pages → Source: Deploy from a branch → `main` / `(root)` → Save**. The page will be live at:

```
https://<your-user>.github.io/hk-breach-tabletop/
```

## Updating after each session

```bash
git add .
git commit -m "playbook: <incident name>"
git push
```

## Disclaimer

Training artefact compiled from public reporting (PTS tracker, The Bay, RTHK, PCPD, HKCERT). Not legal, regulatory or security advice. Not affiliated with any named organisation.
