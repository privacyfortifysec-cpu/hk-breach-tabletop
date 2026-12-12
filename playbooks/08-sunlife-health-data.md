# Playbook 08 — Sun Life Hong Kong · Health-Data System Access

> **機構名稱 (Entity)：** 香港永明金融（Sun Life Hong Kong）

> **Type:** Tabletop exercise (post-incident war-gaming)
> **Incident:** Sun Life Hong Kong — unauthorised access（未經授權存取） to a life & health system; identified 30 Nov 2026, PCPD notified 1 Dec 2026, publicly reported by 3 Dec 2026
> **Scale:** ~110,000 customers (PCPD preliminary), incl. ~800 with health data（健康資料）
> **Classification:** HIGH (known-category sensitivity — diagnoses + claim amounts（索償金額） on ~800 lives)
> **Authored:** 9 Dec 2026
> **Status:** Exercise material only — not an official account of the incident

---

## 0. Executive summary

Sun Life Hong Kong identified on **30 November 2026** unauthorised access to **personal data（個人資料）** held in one of its systems, and notified the PCPD on **1 December**. The incident is **limited to its life and health business** — MPF accounts and clients are not affected. Per PCPD preliminary information, **~110,000 customers** may be affected, in three distinct tiers:

- **~27,000 customers and insurance advisers:** names, email addresses, telephone numbers.
- **~800 customers:** **health data — diagnosis（診斷資料） details, dates and claim amounts** — plus a small number of customers' home addresses and bank account numbers.
- **The remainder (~82,000 by subtraction):** policy-level records including names, some policy details and insurance-broker details.

No identity-card numbers appear in any published tier. Sun Life said it contained the incident and that services run as usual; the PCPD has opened an investigation and pressed the organisation to notify affected people promptly.

**The defining complexity:** unlike Manulife (open scope, medical forms *possibly* touched), Sun Life is a **known-category** case — the worst tier's sensitivity is precisely stated: ~800 records with diagnoses, dates and claim amounts. That flips the posture from "we don't know what leaked" to "we know exactly how sensitive this is." The question becomes **notification granularity**: one blanket notice to 110k, or tiered messaging where the ~800 get materially different treatment?

---

## 1. Triage & classification

### 1.1 Facts — confirmed vs not confirmed

| # | Fact | Confirmed? | Source |
|---|------|-----------|--------|
| 1 | Unauthorised access to one system, identified 30 Nov 2026 | ✅ Confirmed | Sun Life statement |
| 2 | PCPD notified 1 Dec 2026 | ✅ Confirmed | PCPD |
| 3 | Limited to life & health business; MPF accounts/clients unaffected | ✅ Confirmed (Sun Life assertion) | Sun Life / media |
| 4 | ~110,000 customers may be affected (preliminary) | ✅ Confirmed (prelim) | PCPD |
| 5 | Tier: ~27,000 customers + insurance advisers — names, emails, phones | ✅ Confirmed (prelim) | PCPD / media |
| 6 | Tier: ~800 customers — **diagnosis details, dates, claim amounts** | ✅ Confirmed (prelim) | PCPD / media |
| 7 | Small number: home addresses + bank account numbers | ✅ Confirmed (prelim) | PCPD / media |
| 8 | ~82,000 policy-holder records (names, policy + broker details) | ⚠️ **Derived by subtraction** (~110,000 − 27,000 − 800) — not published as its own figure in the sources reviewed | — |
| 9 | No identity-card numbers in any published tier | ✅ Confirmed **as an absence** — note the other insurers in this surge (Bupa, OneDegree) did list HKIDs, so omission here is informative, not a denial | — |
| 10 | PCPD opened an **investigation** (展開調查) | ✅ Confirmed | PCPD |
| 11 | Incident contained; services running normally | ✅ Confirmed | Sun Life statement |
| 12 | Exact public-notice date | ⚠️ Not pinned — PCPD notified 1 Dec, media reporting by 3 Dec | — |
| 13 | Entry point / root cause | ⚠️ Not published | — |
| 14 | Whether the ~800 health records were **taken** or merely accessible | ⚠️ Not published | — |
| 15 | Insurance Authority / Police notification | ⚠️ Not named in sources reviewed | — |

### 1.2 Data classes & sensitivity (tiered)

| Tier | Scale | Data class | Sensitivity |
|---|---|---|---|
| T2 | ~27,000 | Names + emails + phones (customers & advisers) | Moderate — vishing/BEC, especially against advisers |
| T3 | ~800 | **Health data: diagnoses, dates, claim amounts** | **High** — medical-identity fraud, targeted extortion, discrimination risk |
| T3b | small | Home addresses + bank account numbers | High — physical-world fraud + direct financial exposure |
| T1 | ~82,000 | Names + policy + broker details (derived) | Moderate — phishing, pretexting, fake-policy fraud |

> **Key structural insight:** this isn't one severity — it's **four sub-populations with four risk profiles**. A single-severity classification would be dishonest. The headline HIGH is the *worst tier's* rating, not the average.

### 1.3 CIA scoring

| Axis | Score | Rationale |
|---|---|---|
| Confidentiality | **HIGH** | ~800 health records are the spike; absence of HKIDs lowers systemic risk |
| Integrity | **LOW–MED** | No evidence of tampering; policy details could enable false-claim fraud |
| Availability | **LOW** | Services running normally |

**Overall severity: HIGH** — driven by the ~800 health-data tier, not by the 110k headcount. The headcount is large; the sensitivity is concentrated.

---

## 2. Attack-vector hypothesis

> ⚠️ **Sun Life has NOT published the entry point.** This section is explicitly *hypothesis*, with confidence levels, for training purposes only. Nothing here asserts what actually happened.

| ID | Hypothesis | Confidence | Basis | Counter-evidence |
|----|-----------|-----------|-------|------------------|
| H1 | **Compromised account on a policy-administration system** (stolen/phished credential) | **MEDIUM** | Targeted life/health system; tiered access pattern suggests an authenticated read path | No credential detail published |
| H2 | **Application-layer vulnerability** (IDOR / broken authz on a customer or adviser portal) | MEDIUM | Tiered exposure consistent with object-level access flaws | No application-vulnerability detail published |
| H3 | **Third-party risk** / vendor compromise (policy-admin platform, broker portal, health-claims processor) | MEDIUM | Insurers rely on vendor ecosystems; supplier-breach pattern across the Nov surge | No supplier named |
| H4 | **Misconfigured data store / exposed database** | LOW–MED | Broad read access across tiers | "Contained" + normal services suggests contained access, not open exposure |

**Training takeaway:** the tier structure is the forensic clue. If H1/H2, the attacker's *access path* determines which tier was touched. If H3, the vendor's scope is the blast radius（影響範圍）. The key forensic question is **why the ~800 health records were reachable from the same system** as the policy records at all.

---

## 3. Incident response: Detect → Contain → Eradicate → Recover

### T+0 — Detection (30 Nov)
- Unauthorised access identified on a life/health system. Declare incident; convene war room.
- **Decisions:** contain; scope which systems and tiers are involved; notify PCPD (done 1 Dec).

### T+0 → T+2h — Containment
- Isolate the affected system; rotate credentials on all access paths.
- Preserve forensic evidence; begin mapping the data tiers.
- Verify the MPF-segregation claim internally — Sun Life asserts MPF is unaffected, and that assertion is now public.

### T+2h → T+24h — Scope & forensics
- Establish whether the ~800 health records were **taken** or merely **accessible** — the single most important forensic finding, and it changes the notification language.
- Classify tiered sub-populations and assign risk owners: T1/T2 → phishing/vishing; T3 → health-data risk; T3b → bank/address risk.
- PCPD investigation proceeds.

### T+24h → T+72h — Public reporting & notification planning
- Disclose with tier-aware framing: "some customers' health data may be involved" — without burying the ~800 inside a 110k aggregate.
- Begin tiered notification: the ~800 need materially different messaging (health-data-specific guidance) than the ~27,000.

### T+72h → T+1 week — Recovery & comms
- Restore with hardened controls; verify no persistence.
- Complete tiered notification; dedicated support for the ~800 and the small bank/address subset.
- Regulatory follow-through with the PCPD (and the IA if engaged).

---

## 4. HK regulatory obligations

| Obligation | Applies? | Notes |
|---|---|---|
| **PDPO (Cap 486)** DPP1/DPP2/DPP4 | ✅ | Security safeguard duty owed to **data subjects**; Sun Life is the **data user**; health data is high-sensitivity |
| **PCPD breach notification + investigation** | ✅ Confirmed | Notified 1 Dec; investigation opened |
| **Insurance Authority (IA)** | ⚠️ **Expected, not named** | Sun Life is an authorised insurer; GL20 cybersecurity expectations apply, but IA notification is not named in the sources reviewed |
| **Police report** | ⚠️ **Not confirmed** | Not named in the sources reviewed |
| **Mandatory-notification + fines proposal** | ⚠️ Prospective | Future-state timelines |

### The tiered-notification twist: granularity under PDPO

Under PDPO, Sun Life is the **data user（資料使用者）** owing notification duties to the **data subjects（資料當事人）** whose policy and health data was involved — a duty that varies by tier, which is the core of the notification-granularity problem.
- PDPO does not prescribe *how granular* notification must be — but data-subject expectations differ sharply by tier.
- The ~800 health-record holders deserve **specific** guidance: what a health-data breach means (medical-identity fraud, insurance-claims abuse), not a generic "monitor your accounts" email.
- The small bank/address subset (T3b) may need **financial-fraud-specific** guidance and credit-monitoring coordination.
- **Lesson:** notification granularity is a risk-management decision, not a compliance checkbox. One blanket notice is cheaper; four tailored notices are defensible.

---

## 5. Hardening & lessons

### 5.1 Health-data handling (the core lesson)
- Diagnoses + claim amounts are the most sensitive non-identity data an insurer holds. Treat them as crown jewels, not "administrative records."
- **Segment health-claims data from policy-administration data.** The ~800 records should not be reachable by the same access path as the ~82,000.

### 5.2 Data-tier architecture
- The tier structure *is* the blast-radius map. Design so a single compromise cannot span all tiers:
  - Policy records (T1) → one store.
  - Contact data (T2) → another.
  - Health/claims data (T3) → a third, strictly gated store.

### 5.3 IAM & access
- MFA（多重身份認證） + PAM（特權存取管理） for admin and service accounts; no standing broad-read credentials.
- **Least privilege（最小權限）** and role-based access: an adviser should not read claims data; a claims processor should not read marketing and policy data.

### 5.4 Supplier & vendor governance
- Health-claims processors, broker portals, policy-admin platforms are all third-party surfaces. Extend supplier assurance with contractual security clauses and audit rights.

### 5.5 Detect & respond
- Anomaly alerting on health-record reads: even a few hundred reads of diagnosis data is loud *and* high-signal.
- Pre-build tiered-notification templates — don't design four notification tracks at T+24h.

### CISSP domain map
| Domain | Primary controls |
|---|---|
| 1 — Security & Risk Mgmt | Tiered risk ownership, insurer governance |
| 2 — Asset Security | Health-data classification, tier segmentation |
| 3 — Security Architecture | Store separation, blast-radius reduction |
| 4 — Comms & Network | Access controls, anomaly detection |
| 5 — IAM | MFA, PAM, role-based access |
| 6 — Sec Assessment | Pentests, supplier assurance |
| 7 — Sec Ops | Health-record read alerting, forensic readiness |
| 8 — SDLC | Portal security, data-store hardening |

---

## 6. Tabletop decision forks (for the next session)

1. **Tiered vs blanket notification:** four tailored notices (defensible, costly) or one aggregate (cheap, risks under-warning the ~800)? What trigger forces tiering?
2. **Taken or merely accessible?** If forensics cannot confirm exfiltration（資料竊取）, do you notify the ~800 as "potentially exposed" or "confirmed compromised"? What changes legally and reputationally?
3. **Health-data comms:** what do you actually tell the ~800? "Your diagnosis details may have been accessed" changes a person's week. Who signs it, in what tone?
4. **The bank/address subset:** highest direct financial exposure（暴露風險／可能外洩）, smallest number. Do they get escalated protection (fraud flags, credit monitoring)?
5. **MPF segregation:** Sun Life asserted MPF is unaffected. What internal proof would you demand before making that claim publicly?
6. **The insurers arc:** with Manulife, Sun Life, Prudential and FWD all hit in the same window, is there a sector-wide pattern worth IA coordination — or are these independent?

---

## Sources
- [文匯報 — 八達通上周遭網絡攻擊 60萬項「轉數快」收款人資料外洩 (3 Dec 2026)](https://www.wenweipo.com/a/202612/03/AP6b10aebbe4b028ec01968ec1.html)
- [大公報 — 陸續有來/八達通遭網攻 60萬項資料被存取 (3 Dec 2026)](https://hk.takungpao.cn/news/2026/12/01M8WAMKGDN26MVN7Y3B2CS9WF.html)
- Sun Life Hong Kong — incident notice (sunlife.com.hk newsroom, 2026)
- PCPD — preliminary figures + investigation (notified 1 Dec 2026)
- Insurance Authority — GL20 cybersecurity guidance context
- PTS Managed Services — "Hong Kong Data Breaches 2026: The Latest Incidents, Tracked"

*This document is a training artefact compiled from public reporting. Not legal, regulatory or security advice. Not affiliated with Sun Life Hong Kong.*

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
| health data | 健康資料 | L5 | PCPD 用語 | — |
| diagnosis | 診斷資料 | L4 | PCPD 用語 | — |
| claim amount | 索償金額 | L4 | PCPD 用語 | — |
| HKID | 香港身份證 | L5 | 官方用語 | 香港身份證明文件。 |
| multi-factor authentication (MFA) | 多重身份認證 | L5 | 數字政策辦公室（「智方便」） | 要求兩種或以上驗證因素的認證機制。 |
| privileged access management (PAM) | 特權存取管理 | L4 | 業界通用 | 管理及監控特權帳戶存取的機制。 |
| least privilege | 最小權限 | L4 | 業界通用 | 僅授予完成職務所需的最小權限。 |
| third-party risk | 第三方風險 | L3 | 自撰 | 因外判商或合作夥伴而產生的安全風險。 |
| incident response | 事故應變 | L3 | 自撰 | 對安全事故的準備、偵測、應對與復原流程。 |
| containment | 遏制／封鎖 | L3 | 自撰 | 隔離事故，阻止其進一步擴散。 |
| eradication | 根除 | L3 | 自撰 | 移除事故成因及殘留。 |
| recovery | 復原 | L3 | 自撰 | 恢復受影響系統並驗證其完整性。 |
| threat vector / attack vector | 威脅途徑／攻擊途徑 | L3 | 自撰 | 攻擊者用以入侵系統的路徑或方法。 |
| blast radius | 影響範圍 | L3 | 自撰 | 單一事故所能波及的系統與資料範圍。 |

---

完整中英對照及定義見 [glossary.md](../glossary.md)。
