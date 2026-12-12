# Playbook 01 — Octopus Cards Limited · FPS Payee Records Breach

> **機構名稱 (Entity)：** 八達通卡有限公司（Octopus Cards Limited）

> **Type:** Tabletop exercise (post-incident war-gaming)
> **Incident:** Octopus Cards Limited cyberattack — detected 27 Nov 2026, expanded disclosure 2 Dec 2026
> **Scale:** ~600,000 FPS payee records · ~7,500 customers · ~22,000 merchants · ~700 identity-document copies
> **Classification:** HIGH (personal data（個人資料） + payment-rail metadata + identity-document copies)
> **Authored:** 7 Dec 2026
> **Status:** Exercise material only — not an official account of the incident

---

## 0. Executive summary

Octopus Cards Limited detected a cyberattack on the morning of 27 November 2026. The initial disclosure covered ~7,500 customers (names, photographs, some Automatic Add Value Service details) and ~22,000 merchants (contact persons' names, titles, emails, phone numbers). On 2 December the scope widened materially: attackers had unlawfully obtained — a confirmed **exfiltration（資料竊取）**, not merely exposed data — ~600,000 **payee records** through Octopus's connection to the Faster Payment System (FPS), plus ~700 copies of identity documents submitted with Personalised Octopus applications.

Octopus stated no bank account numbers, credit card information, login details, passwords, or fund transfers were involved, and no customer financial loss had been identified. Wallet-to-bank transfers by mobile number may be temporarily affected for some customers.

**The defining complexity:** payee records are *not* customer records. A person who received an FPS payment into their bank/SVF account may appear in Octopus's payee dataset without ever holding an Octopus Wallet. This inflates the affected population beyond the customer base and reshapes notification strategy under the PDPO.

---

## 1. Triage & classification

### 1.1 Confirmed facts (as publicly disclosed)

| # | Fact | Source |
|---|------|--------|
| 1 | Cyberattack detected morning 27 Nov 2026 | Octopus statement |
| 2 | ~7,500 customers: names + photographs; some AAVS details (bank code, top-up amount) | Octopus, 27 Nov |
| 3 | ~22,000 merchants: contact person names, titles, emails, phones | Octopus, 27 Nov |
| 4 | ~600,000 FPS payee records: names, mobile numbers, bank/SVF operator names | Octopus, 2 Dec |
| 5 | ~700 identity-document copies from Personalised Octopus applications | Octopus, 2 Dec |
| 6 | ~100 partial Public Transport Fare Subsidy Scheme records (no personal data) | Octopus, 2 Dec |
| 7 | No bank account numbers, card data, logins, passwords, or fund transfers involved | Octopus, 2 Dec |
| 8 | No customer financial loss identified | Octopus, 2 Dec |
| 9 | Wallet-to-bank transfers by mobile number may be temporarily affected | Octopus, 2 Dec |

### 1.2 Data classes & sensitivity

| Data class | Scale | Revocable? | Risk |
|---|---|---|---|
| Identity-document copies | ~700 | **No** | Highest — permanent impersonation/fraud exposure |
| Payee records (name, mobile, bank/SVF) | ~600,000 | Partially (mobile no.) | Phishing, social engineering, payment-redirect scams |
| Customer names + photographs | ~7,500 | No (biometric-adjacent) | Impersonation, vishing with photo credibility |
| Merchant contact data | ~22,000 | Yes (contacts) | BEC-style targeting of merchants |
| AAVS details (bank code, top-up amount) | subset | Partially | Account enumeration, scam pretexting |

### 1.3 CIA scoring

| Axis | Score | Rationale |
|---|---|---|
| Confidentiality | **HIGH** | 600k+ records incl. identity-doc copies exposed to an unauthorised actor |
| Integrity | **MEDIUM** | No evidence of tampering or fraudulent transfers, but payment-rail metadata could enable downstream fraud |
| Availability | **LOW–MED** | Core services running; wallet-to-bank transfer feature temporarily affected |

**Overall severity: HIGH.** Driven by confidentiality impact + non-revocable identifiers, not by direct financial loss.

---

## 2. Attack-vector hypothesis

> ⚠️ **Octopus has NOT published the entry point.** This section is explicitly *hypothesis*, with confidence levels, for training purposes only. Nothing here asserts what actually happened.

| ID | Hypothesis | Confidence | Basis | Counter-evidence |
|----|-----------|-----------|-------|------------------|
| H1 | Unauthorised access via the **FPS integration** (API/endpoint abuse or misconfigured access on the payee-record store) | **MEDIUM** | Octopus said payee records were obtained "through its connection to FPS"; that's the only entry point the company itself named | "Connection to FPS" could describe *which data*, not *how access happened* |
| H2 | **Compromise of a third-party/supplier system** (payment processor, app vendor, integrator) | MEDIUM | Pattern seen across the same HK surge (EGL Tours was a supplier breach); Octopus has a large partner ecosystem | No supplier named by Octopus |
| H3 | **Credential-based access** (stolen/phished admin or service account, or credential stuffing on a portal) | MEDIUM | High-volume payee extraction suggests authenticated API access rather than a single page scrape | No password reset / account lockdown mentioned |
| H4 | **Application-layer vulnerability** (IDOR, SQLi, exposed object store) in a customer/merchant-facing system | LOW–MED | Consistent with data-at-scale extraction | Would typically show in web-facing system, not the FPS rail |

**Training takeaway:** model all four. H1 and H3 produce very different detection and hardening responses — which is exactly why the war-room exercise runs them in parallel until evidence converges.

---

## 3. Incident response: Detect → Contain → Eradicate → Recover

### T+0 — Detection (27 Nov, morning)
- Anomaly detected (source undisclosed). Declare incident, convene war room.
- Initial scope assumption: customer + merchant data only.
- **Decisions:** notify HKMA (SVF licensee) + PCPD + Police; begin forensic capture.

### T+0 → T+2h — Containment
- Isolate affected systems; revoke/rotate credentials on suspected access（存取／查閱） paths.
- Assess FPS connection — *decision fork:* full isolation vs. rate-limited continuation (systemic payment-rail impact vs. exposure（暴露風險／可能外洩）).
- Suspend or throttle the affected functions; preserve logs (hashes + chain of custody).
- Publish first customer-facing statement (27 Nov).

### T+2h → T+24h — Scope & forensics
- Forensic imaging of affected hosts, DBs, API logs.
- Map blast radius（影響範圍）: which stores did the attacker touch? FPS payee dataset?
- Identify the ~700 identity-doc records as a distinct high-risk sub-population.

### T+24h → T+72h — Expanded scope (leading to 2 Dec disclosure)
- Forensics confirm the FPS payee-record extraction (~600k) — materially larger than day-one assumptions.
- **Decision fork:** when to widen public disclosure (Octopus widened 5 days after initial). Reassess PDPO notification scope in light of *payees ≠ customers*.
- Containment（遏制／封鎖） continues on the wallet-to-bank transfer path.

### T+72h → T+1 week — Recovery & comms
- Restore services with hardened controls; verify no persistence.
- Notify affected sub-populations (see §4).
- Public FAQ, PCPD/HKMA engagement, media line.

---

## 4. HK regulatory obligations

| Obligation | Applies? | Notes |
|---|---|---|
| **PDPO (Cap 486)** DPP1 (purpose/collection), DPP2 (retention), DPP4 (security) | ✅ | Security safeguard duty owed to **data subjects**; Octopus is the **data user**; retention of 600k payee records and 700 ID copies becomes a live question under DPP2 |
| **PCPD breach notification** | ✅ (voluntary, current law) | Notified; PCPD may open compliance check |
| **Police report** | ✅ | Cybercrime reporting |
| **HKMA — Stored Value Facility supervision** (Cap 584) | ✅ | Octopus is an SVF licensee; HKMA engagement on incident, resilience, and customer protection |
| **FPS / HKICL coordination** | ✅ | Payment-rail data obtained via FPS connection; inter-institution coordination required |
| **Mandatory-notification + fines proposal** (announced 30 Nov 2026) | ⚠️ Prospective | If enacted, changes breach timelines + penalties; relevant to future-state planning |

### The notification twist: payees ≠ customers

Under PDPO, Octopus remains the **data user（資料使用者）** owing duties to the **data subjects（資料當事人）** — including payees who never held an Octopus Wallet, a population that exceeds its customer base.
- The ~600,000 payee records may include people with **no Octopus Wallet** — i.e., non-customers.
- Under PDPO, the "data user" (Octopus) still owes notification/response duties, but it may lack direct contact consent for many payees.
- Practical response: layered notification — direct contact where possible, public notice + media + regulator-brokered coordination where not.

---

## 5. Hardening & lessons

### 5.1 Data retention (DPP2)
- **Question the dataset:** why were 600,000 payee records retained in a form that allowed bulk extraction? Align retention to HKMA SVF record-keeping rules + PDPO.
- Purge or archive-obsolete payee records; apply retention schedules and auto-deletion.

### 5.2 Identity-document vaulting
- The ~700 ID copies are the single highest-risk item. Controls that *should* exist:
  - Encrypt at rest with per-record keys; separate vault; strict access logging.
  - Auto-purge after identity verification (never retain "for convenience").
  - Access only via break-glass + MFA（多重身份認證） + full audit trail.

### 5.3 Payment-rail integration security
- Tokenize/mask payee metadata wherever the FPS rail doesn't require the raw value.
- mTLS + scoped, short-lived API tokens on the FPS connection.
- Rate limiting + volume anomaly alerting on bulk read paths.

### 5.4 IAM & segmentation
- MFA + PAM（特權存取管理） for admin/service accounts; no standing broad-read credentials.
- Network segmentation（網絡分隔）: isolate the FPS integration from customer/merchant systems.
- Least-privilege（最小權限） on data-access roles; block cross-store lateral movement.

### 5.5 Detect & respond
- SIEM（安全資訊及事件管理）/UEBA（用戶及實體行為分析） baselines for API read volumes (bulk extraction is loud — 600k rows).
- Runbook rehearsals including the "scope expands on day 5" scenario.
- Third-party risk（第三方風險） assessment across the payment partner ecosystem.

### CISSP domain map
| Domain | Primary controls |
|---|---|
| 1 — Security & Risk Mgmt | Governance, breach-notification policy, risk acceptance on FPS continuity |
| 2 — Asset Security | Data classification, retention, ID-doc vaulting |
| 3 — Security Architecture | Segmentation, tokenization, API design |
| 4 — Comms & Network | FPS connection isolation, mTLS |
| 5 — IAM | MFA, PAM, least privilege |
| 6 — Sec Assessment | Pentests, supplier assurance |
| 7 — Sec Ops | SIEM/UEBA, forensic readiness, runbooks |
| 8 — SDLC | Secure API development, secret management |

---

## 6. Tabletop decision forks (for the next session)

1. **T+0 FPS call:** isolate the rail (systemic impact) or throttle while hunting?
2. **Disclosure timing:** was the 27 Nov → 2 Dec expansion the right cadence, or too slow for a 600k-record finding?
3. **Non-customer notification:** what mechanism satisfies PDPO spirit when you lack consent-based contact for payees?
4. **The 700 ID-doc holders:** what proactive protections do you offer (HKID-misuse guidance, Police reference, fraud flags)?
5. **Wallet-to-bank transfer suspension:** how long is acceptable, and what's the customer-communications cost?

---

## Sources
- Octopus Cards Limited — [27 November 2026 statement](https://www.octopus.com.hk/en/corporate/media/press-releases/2026/20261127.html)
- Octopus Cards Limited — [2 December 2026 update](https://www.octopus.com.hk/en/corporate/media/press-releases/2026/20261202.html)
- PCPD statements / RTHK reporting
- HKMA SVF register (Octopus Cards Limited, Cap 584 licensee)
- PTS Managed Services — "Hong Kong Data Breaches 2026: The Latest Incidents, Tracked"

*This document is a training artefact compiled from public reporting. Not legal, regulatory or security advice. Not affiliated with Octopus Cards Limited.*

---

## 詞彙對照及釋義

| 英文術語 | 中文 | 信心分 | 來源 | 定義 |
|---|---|---|---|---|
| personal data | 個人資料 | L5 | 《個人資料（私隱）條例》第2條 | 可直接或間接辨識在世人士身分的資料。 |
| data subject | 資料當事人 | L5 | 《個人資料（私隱）條例》 | 個人資料所關乎的當事人。 |
| data user | 資料使用者 | L5 | 《個人資料（私隱）條例》 | 控制個人資料收集、持有、處理或使用的人。 |
| unauthorised access | 未經授權存取 | L4 | 政府新聞公報用語 | 未獲授權而進入或查閱系統或資料。 |
| access | 存取／查閱 | L4 | 業界通用 | 進入並讀取資料，但不必然取走資料。 |
| exposure | 暴露風險／可能外洩 | L4 | PCPD 用語（「可能外洩」） | 資料處於可能被未獲授權者接觸的狀態。 |
| exfiltration | 資料竊取 | L4 | 業界通用 | 資料被未獲授權者實際取走。 |
| HKID | 香港身份證 | L5 | 官方用語 | 香港身份證明文件。 |
| encryption | 加密 | L4 | 業界通用 | 以密碼演算法將資料轉換為不可讀形式。 |
| tokenization | 代碼化 | L4 | 支付業界通用 | 以無意義代碼取代敏感資料，使原值不可還原。 |
| multi-factor authentication (MFA) | 多重身份認證 | L5 | 數字政策辦公室（「智方便」） | 要求兩種或以上驗證因素的認證機制。 |
| privileged access management (PAM) | 特權存取管理 | L4 | 業界通用 | 管理及監控特權帳戶存取的機制。 |
| least privilege | 最小權限 | L4 | 業界通用 | 僅授予完成職務所需的最小權限。 |
| network segmentation | 網絡分隔 | L4 | 業界通用 | 將網絡劃分為多個區段以限制橫向移動。 |
| third-party risk | 第三方風險 | L3 | 自撰 | 因外判商或合作夥伴而產生的安全風險。 |
| incident response | 事故應變 | L3 | 自撰 | 對安全事故的準備、偵測、應對與復原流程。 |
| containment | 遏制／封鎖 | L3 | 自撰 | 隔離事故，阻止其進一步擴散。 |
| eradication | 根除 | L3 | 自撰 | 移除事故成因及殘留。 |
| recovery | 復原 | L3 | 自撰 | 恢復受影響系統並驗證其完整性。 |
| threat vector / attack vector | 威脅途徑／攻擊途徑 | L3 | 自撰 | 攻擊者用以入侵系統的路徑或方法。 |
| blast radius | 影響範圍 | L3 | 自撰 | 單一事故所能波及的系統與資料範圍。 |
| SIEM | 安全資訊及事件管理 | L4 | 業界通用 | 集中收集及分析安全事件資訊的系統。 |
| UEBA | 用戶及實體行為分析 | L3 | 自撰 | 以行為分析偵測異常用戶及實體活動。 |

---

完整中英對照及定義見 [glossary.md](../glossary.md)。
