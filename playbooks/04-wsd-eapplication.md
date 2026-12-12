# Playbook 04 — Water Supplies Department · e-Application System Breach

> **機構名稱 (Entity)：** 水務署（Water Supplies Department）

> **Type:** Tabletop exercise (post-incident war-gaming)
> **Incident:** WSD e-Application System — incident learnt on the evening of 3 Dec 2026, disclosed 5 Dec 2026
> **Scale:** ~1,400 company/organisation system users (no individual users, no identity-document data)
> **Classification:** MEDIUM-HIGH (government system; attacker abused the system's own email account)
> **Authored:** 9 Dec 2026
> **Status:** Exercise material only — not an official account of the incident

---

## 0. Executive summary

The Water Supplies Department (WSD) announced on 5 December 2026 that it had learnt, on the evening of **3 December**, of a cybersecurity incident involving **unauthorised access（未經授權存取）** to its **e-Application System**. Preliminary findings indicated that the system's **email account had been illegally used by hackers**, as a result of which the system may have sent emails containing **verification codes（驗證碼）** to affected users. WSD confirmed that **two users received such emails** and has told them to ignore them.

The system holds particulars of about **1,400 users, all companies or organisations** — company names, contact-person names, telephone and fax numbers, correspondence addresses and email addresses（電郵地址）. WSD stated the incident **does not involve individual users or identity-document data**, and that whether personal data（個人資料） was actually leaked — and the scope of impact — **remains under investigation**.

WSD immediately cut the system's and its related servers' external connections, reported the matter to the Police, and notified the **PCPD** and the **Digital Policy Office (DPO)**.

**The defining complexity:** this is a **supply-of-trust** problem. The attacker didn't merely read data — they **operated from inside the government's own mail infrastructure**. The victim's own domain reputation became the phishing（網絡釣魚） vehicle. That is materially different from a pure data-exposure case, and it is the reason a 1,400-record incident deserves war-room treatment.

---

## 1. Triage & classification

### 1.1 Facts — confirmed vs not confirmed

| # | Fact | Confirmed? | Source |
|---|------|-----------|--------|
| 1 | WSD learnt of the incident on the evening of 3 Dec 2026 | ✅ Confirmed | WSD press release |
| 2 | Public disclosure 5 Dec 2026 | ✅ Confirmed | WSD press release |
| 3 | ~1,400 users, all company/organisation accounts; **no individual users** | ✅ Confirmed | WSD press release |
| 4 | Data: company names, contact-person names, telephone numbers, fax numbers, correspondence addresses, email addresses | ✅ Confirmed | WSD press release |
| 5 | **No identity-document data** involved | ✅ Confirmed | WSD press release |
| 6 | Preliminary: the system's email account was illegally used by hackers | ✅ Confirmed (preliminary wording) | WSD press release |
| 7 | System may have sent verification-code emails; **exactly two** users confirmed to have received them; both told to ignore | ✅ Confirmed | WSD press release |
| 8 | Whether personal data was leaked, and the scope of impact, **still under investigation** | ✅ Confirmed (as an open finding) | WSD press release |
| 9 | System and related servers' external connections immediately cut | ✅ Confirmed | WSD press release |
| 10 | Police report made; PCPD and DPO notified | ✅ Confirmed | WSD press release |
| 11 | "Five online applications suspended" (water efficiency labelling, pipes/fittings approval) | ⚠️ **Not in the WSD release** — media framing | media |
| 12 | Which system the verification codes belonged to | ⚠️ Not published | — |
| 13 | Root cause / entry point | ⚠️ Not published | — |
| 14 | Whether other outbound email exists beyond the two known messages | ⚠️ Not published | — |
| 15 | Whether any downstream account takeover succeeded | ⚠️ Not published | — |

### 1.2 Data classes & sensitivity

| Data class | Scale | Revocable? | Risk |
|---|---|---|---|
| Company names + contact-person names | ~1,400 | No (organisational) | Business-email-compromise (BEC) targeting |
| Email addresses | ~1,400 | Yes | Direct phishing channel — *and* the attacker's pivot point |
| Telephone / fax numbers | ~1,400 | Partially | Vishing, pretexting against company contacts |
| Correspondence addresses | ~1,400 | No | Physical-world fraud, fake billing/correspondence |
| **Verification codes** (system-generated) | 2 users | N/A | Attempted account takeover on *other* systems |

### 1.3 CIA scoring

| Axis | Score | Rationale |
|---|---|---|
| Confidentiality | **MEDIUM** | Business-contact data; no HKIDs, no individual users — but a government system |
| Integrity | **MEDIUM-HIGH** | The attacker wrote into the system's own mail channel — sending capability is an integrity breach, not merely confidentiality |
| Availability | **MEDIUM** | System + related servers disconnected from external networks |

**Overall severity: MEDIUM-HIGH.** Small headcount, business-contact data class — but the *integrity* dimension (weaponised government mail) elevates it well beyond a routine exposure（暴露風險／可能外洩）.

---

## 2. Attack-vector hypothesis

> ⚠️ **WSD has NOT published the entry point.** This section is explicitly *hypothesis*, with confidence levels, for training purposes only. Nothing here asserts what actually happened.

| ID | Hypothesis | Confidence | Basis | Counter-evidence |
|----|-----------|-----------|-------|------------------|
| H1 | **Compromised system email account** (weak/leaked/reused credential on the e-Application mail account) | **MEDIUM-HIGH** | WSD said the system's email account was *illegally used* — the mail account itself is the named vector | Could be a mail-send function abused after a different entry point |
| H2 | **Web-application vulnerability** (broken auth, injection) in the e-Application System | MEDIUM | Public-facing gov application; data + mail-send reachable from one compromise | WSD gave no application-vulnerability detail |
| H3 | **Credential-based access** (stolen/phished admin account) | MEDIUM | Typical for systems with multiple vendor/maintenance accounts | No credential detail published |
| H4 | **Third-party risk** / supplier-vendor compromise (e-Application system maintainer) | MEDIUM | Consistent with the Nov surge's supplier-breach pattern | No supplier named |

**Training takeaway:** H1 and H4 have the sharpest governance consequences. H1 says "your own mail credential was the crown jewel"; H4 says "your vendor was the door." Different owners, different fixes — both plausible until forensics converge.

---

## 3. Incident response: Detect → Contain → Eradicate → Recover

### T+0 — Detection (evening of 3 Dec)
- Incident learnt. Critical early question: **has the system's mail-send capability been abused?**
- **Decisions:** cut external connections on the system and related servers; begin forensic capture.

### T+0 → T+2h — Containment
- Disconnect the system and related servers from external networks (done).
- **Immediate priority: neutralise the mail channel.** Rotate mail credentials, revoke send capability, and review outbound mail logs for sends beyond the two known verification-code emails.
- Identify and contact the two known recipients; instruct them to ignore the messages.
- Report to the Police; notify the PCPD and the DPO.

### T+2h → T+24h — Forensics & scope
- Map every outbound email from the affected mail account — recipients, content, links, attachments.
- Trace the verification-code pivot: which *other* system do those codes belong to, and were any accounts there taken over?
- Establish whether the ~1,400-user dataset was exfiltrated or merely accessible.

### T+24h → T+72h — Public disclosure (5 Dec) & threat containment
- Disclose with clear user guidance: ignore verification-code emails from this system; don't open links.
- Coordinate with the DPO on whole-of-government watch: is the attacker reusing this technique against other departments?
- Monitor for spoofed variants of the WSD domain (SPF/DKIM/DMARC can't help when the real account sent the mail).

### T+72h → T+1 week — Recovery & comms
- Restore connectivity and services only after credential and mail-channel hardening is verified.
- Notify the ~1,400 organisational users with specific guidance — their contacts are now a BEC（商業電郵騙案）/vishing（語音釣魚） target list.
- Publish a post-incident summary through the standard government channel.

---

## 4. HK regulatory obligations

| Obligation | Applies? | Notes |
|---|---|---|
| **PDPO (Cap 486)** DPP1/DPP2/DPP4 | ✅ | Security safeguard duty owed to **data subjects**; the department is the **data user**; contact-person names are personal data. No identity documents, so the harm ceiling is materially lower |
| **PCPD breach notification** | ✅ Confirmed | Notified |
| **Police report** | ✅ Confirmed | Made |
| **Digital Policy Office (DPO)** | ✅ Confirmed | Government ICT security baseline; whole-of-government coordination |
| **Mandatory-notification + fines proposal** | ⚠️ Prospective | Future-state timelines for government data users |

### The supply-of-trust twist: domain reputation as a weapon

Under PDPO, the department is the **data user（資料使用者）** owing duties to the **data subjects（資料當事人）** whose contact details sit in the system — a duty made harder by the attacker abusing the department's own mail channel, so even its warnings need **sender authentication (SPF/DKIM/DMARC)** where possible, while acknowledging those controls cannot stop a genuinely compromised account.
- The attacker sent **from inside WSD's own mail infrastructure**, so SPF/DKIM/DMARC checks *pass*. That's the nightmare those controls cannot solve: it isn't spoofing, it's the genuine account.
- **Obligation beyond PDPO:** a government department owes the public a duty of trust in government communications. Explicit public guidance (which WSD issued) is part of remediation, not optional PR.
- **Prior art, same department:** HKCERT warned in March 2026 about phishing scams *impersonating* WSD via fake water bills. WSD's brand was already a phishing lure before its own mail account was compromised — so the trust deficit predates this incident and the remediation must address it too.
- Comms lesson: the headline isn't "1,400 records exposed," it's "the Water Supplies Department's email told people to enter verification codes."

---

## 5. Hardening & lessons

### 5.1 Email-channel hardening (the core lesson)
- **MFA（多重身份認證） on every mail-capable service account** — application/system mailboxes included, not just human users.
- **Outbound mail anomaly alerting:** a system mailbox emitting verification-code emails outside its normal pattern should trip an alert *before* users receive them.
- **Send-capability separation:** application mailboxes should be send-restricted to intended recipients/domains, never general-purpose.

### 5.2 Application & credential hygiene
- Rotate credentials on system and service accounts; eliminate shared or vendor-default credentials.
- MFA + PAM（特權存取管理） for admin access; break-glass with full audit.
- Secure SDLC review of the mail-send function: who can trigger it, from where, with what content.

### 5.3 Government ICT baseline (DPO alignment)
- Align with the DPO's ICT security baseline: patching, **network segmentation（網絡分隔）**, logging, incident-reporting cadence.
- Whole-of-government threat-intel sharing — the verification-code pivot may target other departments next.

### 5.4 Data retention (DPP2)
- Why does a live, mail-capable system hold 1,400 company contact records? Apply retention schedules; archive/purge stale contacts.
- The smaller the dataset, the smaller the BEC target list.

### 5.5 User communications
- Pre-built templates for "ignore verification-code emails from [system]" — speed matters; WSD got this right within two days.
- Aftermath: proactive warning to the 1,400 organisations that their contact details are now a BEC/vishing target.

### CISSP domain map
| Domain | Primary controls |
|---|---|
| 1 — Security & Risk Mgmt | Government ICT governance, public-trust protection |
| 2 — Asset Security | Classification, retention, BEC target minimisation |
| 3 — Security Architecture | Mail-channel separation, segmentation |
| 4 — Comms & Network | SPF/DKIM/DMARC, outbound mail monitoring |
| 5 — IAM | MFA on service mailboxes, PAM, least privilege |
| 6 — Sec Assessment | Pentests, vendor assurance, DPO baseline compliance |
| 7 — Sec Ops | Mail anomaly detection, SIEM, forensic readiness |
| 8 — SDLC | Mail-send function security, credential management |

---

## 6. Tabletop decision forks (for the next session)

1. **T+0 mail-channel call:** kill the system's email entirely (breaking legitimate notifications) or throttle + monitor while hunting?
2. **The two known verification-code emails:** the release does not say which system the codes were for. What's the fastest path to establish whether those two users' *other* accounts were targeted — and who owns that response?
3. **Whole-of-government escalation:** when do you pull the DPO into "this technique may be reused against other departments" territory, and in what threat-intel format?
4. **Citizen-trust comms:** WSD's message was factual ("ignore these emails"). Is that sufficient to restore trust, or does it need a named official and an explicit "here's what we changed"?
5. **Restoration assurance:** what evidence do you require before a mail-capable system is reconnected to external networks?

---

## Sources
- [WSD — "Water Supplies Department reports information security incident" (5 Dec 2026, English)](https://www.info.gov.hk/gia/general/202612/05/P2026120500705.htm)
- [水務署公布資訊保安事故 (5 Dec 2026, Chinese)](https://sc.isd.gov.hk/TuniS//www.info.gov.hk/gia/general/202612/05/P2026120500613.htm)
- [Ming Pao — 水署系統遭黑客入侵取用電郵 (6 Dec 2026)](https://news.mingpao.com/pns/%e8%a6%81%e8%81%9e/article/20261206/s00001/1796493377457/)
- [HKCERT — phishing alert: scams impersonating WSD via fake bills (Mar 2026)](https://www.hkcert.org/security-bulletin/phishing-alert-hkcert-warns-of-phishing-scams-impersonating-water-supplies-department-via-fake-bills_20260316)
- Digital Policy Office — government ICT security baseline context
- PTS Managed Services — "Hong Kong Data Breaches 2026: The Latest Incidents, Tracked"

*This document is a training artefact compiled from public reporting. Not legal, regulatory or security advice. Not affiliated with the Water Supplies Department.*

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
| phishing | 網絡釣魚 | L4 | 業界通用（HKCERT 亦用） | 偽冒機構發出訊息，誘騙受害人提供資料或開啟惡意連結。 |
| vishing | 語音釣魚 | L3 | 自撰 | 以語音電話方式進行的網絡釣魚。 |
| business email compromise (BEC) | 商業電郵騙案 | L4 | 警方反詐騙宣傳用語 | 冒充公司高層或業務夥伴的商業電郵騙案。 |
| verification code | 驗證碼 | L4 | 業界通用 | — |
| email address | 電郵地址 | L5 | 政府表格用語 | — |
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
| sender authentication (SPF/DKIM/DMARC) | 寄件人認證 | L4 | 業界通用 | 驗證寄件人域名的電郵認證機制；當帳戶本身被盜用時無法阻止濫用。 |

---

完整中英對照及定義見 [glossary.md](../glossary.md)。
