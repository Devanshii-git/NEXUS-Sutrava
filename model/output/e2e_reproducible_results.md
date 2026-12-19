# Software Requirements Specification (SRS)

**Generated:** 2026-12-13 15:09:42
**Total Requirements:** 6
**Requirement Groups:** 6

---

## Table of Contents

- **REQ-004: Critical Legal Compliance Issue** [HIGH] (1 req)
- **REQ-005: Cluster 5** [MEDIUM] (1 req)
- **REQ-001: Login Page** [MEDIUM] (1 req)
- **REQ-002: Blocking Us Revenue** [MEDIUM] (1 req)
- **REQ-003: Encrypt User Data** [LOW] (1 req)
- **REQ-006: Add Dark Mode** [LOW] (1 req)

---

## REQ-004: Critical Legal Compliance Issue

**Priority:** 🔴 HIGH
**Summary:** This is a critical legal compliance issue.
**Analysis:** Cluster 'Critical Legal Compliance Issue' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: HIGH.

### Requirements

**REQ-004.1:** This is a critical legal compliance issue.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | critical legal compliance issue |

> **Canonical:** The system shall critical legal compliance issue.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5333
  - Elevated priority due to urgency keyword: 'critical' (+3)
  - High business value detected: 'legal' (+3)
  - User pain point identified showing negative sentiment: 'issue' (+4)

---

## REQ-005: Cluster 5

**Priority:** 🟡 MEDIUM
**Summary:** it is unresponsive during peak hours and customers are complaining.
**Analysis:** Cluster 'Cluster 5' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-005.1:** it is unresponsive during peak hours and customers are complaining.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | and |
| **Constraint** | during peak hours |

> **Canonical:** and shall during peak hours.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5579
  - User pain point identified showing negative sentiment: 'complaining, unresponsive' (+4)
  - High risk impact word detected: 'unresponsive' (+4)
  - Demoted to MEDIUM by post-arbitration batch distribution guard (cap 30% HIGH)

---

## REQ-001: Login Page

**Priority:** 🟡 MEDIUM
**Summary:** As an admin, I urgently need the login page to load under 2 seconds.
**Analysis:** Cluster 'Login Page' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-001.1:** As an admin, I urgently need the login page to load under 2 seconds.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | login page |
| **Constraint** | under 2 seconds |

> **Canonical:** The system shall login page under 2 seconds.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5560
  - Contains critical time constraints: 'under 2 seconds' (+2)
  - High importance due to mandatory requirement ('need') (+1)
  - Arbitration override to HIGH: Business-critical feature: login; Moderate mandatory language: 'need'
  - Demoted to MEDIUM by post-arbitration batch distribution guard (cap 30% HIGH)

---

## REQ-002: Blocking Us Revenue

**Priority:** 🟡 MEDIUM
**Summary:** This is blocking the release and will cost us revenue.
**Analysis:** Cluster 'Blocking Us Revenue' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-002.1:** This is blocking the release and will cost us revenue.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | release |
| **Action** | blocking |
| **Feature** | us revenue |

> **Canonical:** release shall blocking us revenue.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5553
  - High business value detected: 'revenue' (+3)
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-003: Encrypt User Data

**Priority:** 🟢 LOW
**Summary:** The system must encrypt user data at rest.
**Analysis:** Cluster 'Encrypt User Data' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-003.1:** The system must encrypt user data at rest.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | system |
| **Action** | encrypt |
| **Feature** | user data |

> **Canonical:** system shall encrypt user data.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6973
  - High importance due to mandatory requirement ('must') (+1)

---

## REQ-006: Add Dark Mode

**Priority:** 🟢 LOW
**Summary:** Add dark mode to the settings panel.
**Analysis:** Cluster 'Add Dark Mode' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-006.1:** Add dark mode to the settings panel.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Add |
| **Feature** | dark mode |

> **Canonical:** The system shall Add dark mode.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5419
  - Cosmetic/trivial change: 'dark mode'

---

## Limitations & Operational Scope

While SUTRAVA outputs structured, clustered, and prioritised drafts, the following operational boundaries apply:

- **Clustering Behaviour:** Uses Sentence-BERT embeddings with UMAP dimensionality reduction and HDBSCAN density clustering (noise points `-1` are promoted to singleton groups). Dense groups may exhibit mixed topical purity when shared technical terms co-occur.
- **NER Domain Shift:** Model performance is strong on in-distribution templates but degrades on out-of-distribution issue-tracker jargon, package paths, and stack traces; empty canonical stubs (`The system shall.`) require analyst review.
- **Ingestion Scope:** Architectural OAuth2 REST connectors exist for Jira, Slack, and JSON payloads via MongoDB persistence, while empirical validation covers annotated conversational corpora and public Apache Karaf Jira issues.
- **Prioritisation Governance:** Deterministic 3-layer cascade (10-signal heuristic scoring, unified semantic arbitration, and post-arbitration 30% HIGH batch guard with optional uninvoked LLM audit hook). Priority labels are triage drafts and not substitutes for practitioner judgement.

---
