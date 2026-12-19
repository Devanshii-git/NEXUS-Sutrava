# Software Requirements Specification (SRS)

**Generated:** 2026-09-07 00:26:00
**Total Requirements:** 7
**Requirement Groups:** 7

---

## Table of Contents

- **REQ-001: Load Login Page** [HIGH] (1 req)
- **REQ-002: Blocking Release And** [MEDIUM] (1 req)
- **REQ-006: Unresponsive During** [MEDIUM] (1 req)
- **REQ-003: Cluster 3** [LOW] (1 req)
- **REQ-004: Encrypt The System** [LOW] (1 req)
- **REQ-005: Dashboard** [LOW] (1 req)
- **REQ-007: Add Dark** [LOW] (1 req)

---

## REQ-001: Load Login Page

**Priority:** 🔴 HIGH
**Summary:** As an admin, I urgently need the login page to load under 2 seconds.
**Analysis:** Cluster 'Load Login Page' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: HIGH.

### Requirements

**REQ-001.1:** As an admin, I urgently need the login page to load under 2 seconds.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | admin |
| **Action** | load |
| **Feature** | login page |
| **Constraint** | under 2 seconds |

> **Canonical:** admin shall load login page under 2 seconds.

**Priority: HIGH** | Classifier Confidence: 0.5535
  - Elevated priority due to urgency keyword: 'urgent' (+3)
  - Contains critical time constraints: 'under 2 seconds' (+2)
  - High importance due to mandatory requirement ('need') (+1)
  - Demoted to MEDIUM by distribution guard (target ~30% HIGH)

---

## REQ-002: Blocking Release And

**Priority:** 🟡 MEDIUM
**Summary:** This is blocking the release and will cost us revenue.
**Analysis:** Cluster 'Blocking Release And' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-002.1:** This is blocking the release and will cost us revenue.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | blocking |
| **Feature** | release and |

> **Canonical:** The system shall blocking release and.

**Priority: MEDIUM** | Classifier Confidence: 0.5215
  - High business value detected: 'revenue' (+3)
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-006: Unresponsive During

**Priority:** 🟡 MEDIUM
**Summary:** it is unresponsive during peak hours and customers are complaining.
**Analysis:** Cluster 'Unresponsive During' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-006.1:** it is unresponsive during peak hours and customers are complaining.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | unresponsive during |
| **Constraint** | peak hours |

> **Canonical:** The system shall unresponsive during peak hours.

**Priority: MEDIUM** | Classifier Confidence: 0.5522
  - User pain point identified showing negative sentiment: 'unresponsive' (+4)
  - High risk impact word detected: 'unresponsive' (+4)
  - Demoted to MEDIUM by distribution guard (target ~30% HIGH)

---

## REQ-003: Cluster 3

**Priority:** 🟢 LOW
**Summary:** minor tweak when you have time tbh.
**Analysis:** Cluster 'Cluster 3' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-003.1:** minor tweak when you have time tbh.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | when you |

> **Canonical:** The system shall when you.

**Priority: LOW** | Classifier Confidence: 0.5048
  - Cosmetic/minor classification: 'minor' (-2)

---

## REQ-004: Encrypt The System

**Priority:** 🟢 LOW
**Summary:** The system must encrypt user data at rest.
**Analysis:** Cluster 'Encrypt The System' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-004.1:** The system must encrypt user data at rest.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | encrypt |
| **Feature** | system |

> **Canonical:** The system shall encrypt system.

**Priority: LOW** | Classifier Confidence: 0.6419
  - High importance due to mandatory requirement ('must') (+1)

---

## REQ-005: Dashboard

**Priority:** 🟢 LOW
**Summary:** can we make the dashboard load faster?
**Analysis:** Cluster 'Dashboard' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-005.1:** can we make the dashboard load faster?

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | make |
| **Feature** | dashboard |

> **Canonical:** The system shall make dashboard.

**Priority: LOW** | Classifier Confidence: 0.5028
  - No priority signals detected

---

## REQ-007: Add Dark

**Priority:** 🟢 LOW
**Summary:** Add dark mode to the settings panel.
**Analysis:** Cluster 'Add Dark' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-007.1:** Add dark mode to the settings panel.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Add dark |

> **Canonical:** The system shall Add dark.

**Priority: LOW** | Classifier Confidence: 0.5599
  - No priority signals detected

---

## Limitations & Operational Scope

While SUTRAVA outputs structured, clustered, and prioritised drafts, the following operational boundaries apply:

- **Clustering Behaviour:** Uses Sentence-BERT embeddings with UMAP dimensionality reduction and HDBSCAN density clustering (noise points `-1` are promoted to singleton groups). Dense groups may exhibit mixed topical purity when shared technical terms co-occur.
- **NER Domain Shift:** Model performance is strong on in-distribution templates but degrades on out-of-distribution issue-tracker jargon, package paths, and stack traces; empty canonical stubs (`The system shall.`) require analyst review.
- **Ingestion Scope:** Architectural OAuth2 REST connectors exist for Jira, Slack, and JSON payloads via MongoDB persistence, while empirical validation covers annotated conversational corpora and public Apache Karaf Jira issues.
- **Prioritisation Governance:** Deterministic 3-layer cascade (10-signal heuristic scoring, unified semantic arbitration, and post-arbitration 30% HIGH batch guard with optional uninvoked LLM audit hook). Priority labels are triage drafts and not substitutes for practitioner judgement.

---
