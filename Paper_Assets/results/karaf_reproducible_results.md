# Software Requirements Specification (SRS)

**Generated:** 2026-12-13 15:14:28
**Total Requirements:** 646
**Requirement Groups:** 156

---

## Table of Contents

- **REQ-006: Provide Upgrade** [HIGH] (12 req)
- **REQ-020: Upgrade Available** [HIGH] (12 req)
- **REQ-023: Fail On Kubernetes** [HIGH] (5 req)
- **REQ-024: When We Are Adding The Management Feature Available** [HIGH] (5 req)
- **REQ-026: Upgrade Surprising** [HIGH] (27 req)
- **REQ-029: Update 3Pp So** [HIGH] (26 req)
- **REQ-035: Jdk 20 Available** [HIGH] (37 req)
- **REQ-041: Reproduced By** [HIGH] (7 req)
- **REQ-043: Project Available** [HIGH] (12 req)
- **REQ-044: Additional Dependencies Clear** [HIGH] (30 req)
- **REQ-083: Json Configuration** [HIGH] (1 req)
- **REQ-110: Apacheds** [HIGH] (1 req)
- **REQ-144: Cluster 144** [HIGH] (1 req)
- **REQ-002: Upgrade Upgrade** [HIGH] (35 req)
- **REQ-005: Correct Steps Availble** [HIGH] (12 req)
- **REQ-013: Clearing Cache Pool** [HIGH] (4 req)
- **REQ-015: Upgrade Karaf Version** [HIGH] (7 req)
- **REQ-019: Using Upgrade** [HIGH] (36 req)
- **REQ-021: If I Run Unit Test Available** [HIGH] (23 req)
- **REQ-032: Add Ssh Terminal Client** [HIGH] (8 req)
- **REQ-034: Fix Warnings** [HIGH] (11 req)
- **REQ-036: Execute Use Of It** [HIGH] (8 req)
- **REQ-042: Exception** [HIGH] (4 req)
- **REQ-007: Start Login Operations** [HIGH] (5 req)
- **REQ-014: Thread Pile Up** [HIGH] (10 req)
- **REQ-092: Cluster 92** [HIGH] (1 req)
- **REQ-093: Cluster 93** [HIGH] (1 req)
- **REQ-111: Cluster 111** [HIGH] (1 req)
- **REQ-155: Cluster 155** [HIGH] (1 req)
- **REQ-001: Upgrade** [MEDIUM] (6 req)
- **REQ-003: Upgrade** [MEDIUM] (6 req)
- **REQ-004: Provide Upgrade** [MEDIUM] (18 req)
- **REQ-008: Upgrade** [MEDIUM] (14 req)
- **REQ-009: Provide Upgrade** [MEDIUM] (7 req)
- **REQ-010: Prepared Add Websocket Proxy** [MEDIUM] (14 req)
- **REQ-012: Deal Array Service** [MEDIUM] (9 req)
- **REQ-016: Upgrade** [MEDIUM] (10 req)
- **REQ-017: Recognize Hawtio Version** [MEDIUM] (8 req)
- **REQ-018: Update Upgrade** [MEDIUM] (7 req)
- **REQ-027: Remove Reproducible Timestamp** [MEDIUM] (12 req)
- **REQ-028: Create Docker Image** [MEDIUM] (10 req)
- **REQ-030: Limit Dependency** [MEDIUM] (8 req)
- **REQ-031: Prototype Probably** [MEDIUM] (7 req)
- **REQ-038: Config Json File Extension Available** [MEDIUM] (10 req)
- **REQ-039: Include Upgrade** [MEDIUM] (12 req)
- **REQ-040: Run Karaf Shell** [MEDIUM] (7 req)
- **REQ-046: Cluster 46** [MEDIUM] (1 req)
- **REQ-047: Cluster 47** [MEDIUM] (1 req)
- **REQ-049: Cluster 49** [MEDIUM] (1 req)
- **REQ-078: Upgrade** [MEDIUM] (1 req)
- **REQ-082: Upgrade** [MEDIUM] (1 req)
- **REQ-100: Cluster 100** [MEDIUM] (1 req)
- **REQ-106: Cluster 106** [MEDIUM] (1 req)
- **REQ-107: Cluster 107** [MEDIUM] (1 req)
- **REQ-108: Cluster 108** [MEDIUM] (1 req)
- **REQ-140: Cluster 140** [MEDIUM] (1 req)
- **REQ-150: Cluster 150** [MEDIUM] (1 req)
- **REQ-152: Available** [MEDIUM] (1 req)
- **REQ-055: Support Jdk Jaas Api Migration** [MEDIUM] (1 req)
- **REQ-062: Static Config** [MEDIUM] (1 req)
- **REQ-080: Fix A** [MEDIUM] (1 req)
- **REQ-094: Cluster 94** [MEDIUM] (1 req)
- **REQ-112: Cluster 112** [MEDIUM] (1 req)
- **REQ-132: Cluster 132** [MEDIUM] (1 req)
- **REQ-133: Removing The** [MEDIUM] (1 req)
- **REQ-011: Cause Inclusion Of History** [LOW] (7 req)
- **REQ-022: Preventing Kar File** [LOW] (7 req)
- **REQ-025: Update Spi-Fly Metadata** [LOW] (5 req)
- **REQ-033: Global Root Context Path Available** [LOW] (4 req)
- **REQ-037: Before Invoking** [LOW] (10 req)
- **REQ-045: Cluster 45** [LOW] (1 req)
- **REQ-048: Jackson Features** [LOW] (1 req)
- **REQ-050: Cluster 50** [LOW] (1 req)
- **REQ-051: Cluster 51** [LOW] (1 req)
- **REQ-052: Cluster 52** [LOW] (1 req)
- **REQ-053: Create Dedicated Jira For Equinox** [LOW] (1 req)
- **REQ-054: Cluster 54** [LOW] (1 req)
- **REQ-056: Support End-State Jaas Apis** [LOW] (1 req)
- **REQ-057: Cluster 57** [LOW] (1 req)
- **REQ-058: Cluster 58** [LOW] (1 req)
- **REQ-059: Cluster 59** [LOW] (1 req)
- **REQ-060: Cluster 60** [LOW] (1 req)
- **REQ-061: When I Have Debugged The Code** [LOW] (1 req)
- **REQ-063: Cluster 63** [LOW] (1 req)
- **REQ-064: Static Configuration** [LOW] (1 req)
- **REQ-065: Cluster 65** [LOW] (1 req)
- **REQ-066: Cluster 66** [LOW] (1 req)
- **REQ-067: Remove Our Patching Of Javax.Xml .Ws** [LOW] (1 req)
- **REQ-068: Cluster 68** [LOW] (1 req)
- **REQ-069: Cluster 69** [LOW] (1 req)
- **REQ-070: Cluster 70** [LOW] (1 req)
- **REQ-071: Cluster 71** [LOW] (1 req)
- **REQ-072: Say All Karaf Installations** [LOW] (1 req)
- **REQ-073: Cluster 73** [LOW] (1 req)
- **REQ-074: Cluster 74** [LOW] (1 req)
- **REQ-075: Cluster 75** [LOW] (1 req)
- **REQ-076: Update Pax Transx** [LOW] (1 req)
- **REQ-077: Cluster 77** [LOW] (1 req)
- **REQ-079: Fix Integration Tests** [LOW] (1 req)
- **REQ-081: Cluster 81** [LOW] (1 req)
- **REQ-084: Data Types** [LOW] (1 req)
- **REQ-085: Cluster 85** [LOW] (1 req)
- **REQ-086: Cluster 86** [LOW] (1 req)
- **REQ-087: Cluster 87** [LOW] (1 req)
- **REQ-088: Cluster 88** [LOW] (1 req)
- **REQ-089: Slf4J Provider** [LOW] (1 req)
- **REQ-090: Upgrade Extension** [LOW] (1 req)
- **REQ-091: Cluster 91** [LOW] (1 req)
- **REQ-095: Installation** [LOW] (1 req)
- **REQ-096: Cluster 96** [LOW] (1 req)
- **REQ-097: Cluster 97** [LOW] (1 req)
- **REQ-098: Cluster 98** [LOW] (1 req)
- **REQ-099: Update Bouncycastle To** [LOW] (1 req)
- **REQ-101: Deploy Several Spring Boot Apps** [LOW] (1 req)
- **REQ-102: Cluster 102** [LOW] (1 req)
- **REQ-103: Cluster 103** [LOW] (1 req)
- **REQ-104: Cluster 104** [LOW] (1 req)
- **REQ-105: Cluster 105** [LOW] (1 req)
- **REQ-109: Cluster 109** [LOW] (1 req)
- **REQ-113: Cluster 113** [LOW] (1 req)
- **REQ-114: Add Config** [LOW] (1 req)
- **REQ-115: Cluster 115** [LOW] (1 req)
- **REQ-116: Disable Access** [LOW] (1 req)
- **REQ-117: Provide Karaf Specs** [LOW] (1 req)
- **REQ-118: Cluster 118** [LOW] (1 req)
- **REQ-119: Pr** [LOW] (1 req)
- **REQ-120: Timed Out** [LOW] (1 req)
- **REQ-121: Cluster 121** [LOW] (1 req)
- **REQ-122: Cluster 122** [LOW] (1 req)
- **REQ-123: Cluster 123** [LOW] (1 req)
- **REQ-124: Manual Merge** [LOW] (1 req)
- **REQ-125: Module** [LOW] (1 req)
- **REQ-126: Cluster 126** [LOW] (1 req)
- **REQ-127: Cluster 127** [LOW] (1 req)
- **REQ-128: Set Compiler Target Version** [LOW] (1 req)
- **REQ-129: Change Lot Of Files** [LOW] (1 req)
- **REQ-130: Cluster 130** [LOW] (1 req)
- **REQ-131: Cluster 131** [LOW] (1 req)
- **REQ-134: Cluster 134** [LOW] (1 req)
- **REQ-135: Cluster 135** [LOW] (1 req)
- **REQ-136: Build On Services** [LOW] (1 req)
- **REQ-137: Cluster 137** [LOW] (1 req)
- **REQ-138: Cluster 138** [LOW] (1 req)
- **REQ-139: Init Jmxconnectorserver** [LOW] (1 req)
- **REQ-141: Cluster 141** [LOW] (1 req)
- **REQ-142: Race Condition** [LOW] (1 req)
- **REQ-143: Cluster 143** [LOW] (1 req)
- **REQ-145: Cluster 145** [LOW] (1 req)
- **REQ-146: Cluster 146** [LOW] (1 req)
- **REQ-147: Add Way** [LOW] (1 req)
- **REQ-148: Cluster 148** [LOW] (1 req)
- **REQ-149: Nice** [LOW] (1 req)
- **REQ-151: Provide Karaf-Integration Distribution** [LOW] (1 req)
- **REQ-153: Available** [LOW] (1 req)
- **REQ-154: Cluster 154** [LOW] (1 req)
- **REQ-156: Way** [LOW] (1 req)

---

## REQ-006: Provide Upgrade

**Priority:** 🔴 HIGH
**Summary:** Karaf doesn't directly provide or use CXF in the core, so no security impact . KARAF-7940 Upgrade to cXF 3.5.5 .
**Analysis:** Cluster 'Provide Upgrade' contains 12 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-006.1:** CXF and http.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5185
  - No strong signals; deferring to upstream priority

**REQ-006.2:** Upgrade to CXF 3.6.5.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5130
  - No strong signals; deferring to upstream priority

**REQ-006.3:** URL: CXF Upgrade to fix security issue ->.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5637
  - User pain point identified showing negative sentiment: 'issue' (+4)
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-006.4:** To be clear: Karaf doesn't provide CXF directly in the distribution, so no security impact.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | Karaf does |
| **Action** | provide |
| **Feature** | CXF directly |

> **Canonical:** Karaf does shall provide CXF directly.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5607
  - No strong signals; deferring to upstream priority

**REQ-006.5:** CXF version is used in Karaf examples, the users can easily update.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | easily |

> **Canonical:** The system shall easily.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5805
  - No strong signals; deferring to upstream priority

**REQ-006.6:** KARAF-7940 Upgrade to CXF 3.6.5.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5058
  - No strong signals; deferring to upstream priority

**REQ-006.7:** Upgrade to CXF 3.5.5.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5126
  - No strong signals; deferring to upstream priority

**REQ-006.8:** In CXF are two new security vulnerabilities reportet ( So CXF should be updated to Version 3.5.5.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5846
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-006.9:** NB: Karaf doesn't directly provide or use CXF in the core (only for examples).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5778
  - No strong signals; deferring to upstream priority

**REQ-006.10:** So, users can always decide the CXF version they want to use.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | users |
| **Action** | decide |
| **Feature** | CXF version |

> **Canonical:** users shall decide CXF version.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5912
  - Medium importance due to expected requirement ('want') (+0.5)

**REQ-006.11:** [KARAF-7625] Upgrade to CXF 3.5.5.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5020
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-006.12:** See my WIP branch: About CXF, I'm evaluating using CXF as private package.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5133
  - No strong signals; deferring to upstream priority

---

## REQ-020: Upgrade Available

**Priority:** 🔴 HIGH
**Summary:** KARAF-7727: Fix org.osgi.util.promise version and use properties . only version 1.4.0 is available .
**Analysis:** Cluster 'Upgrade Available' contains 12 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-020.1:** Upgrade to OSGi R8.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | R8 |

> **Canonical:** The system shall R8.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5025
  - No strong signals; deferring to upstream priority

**REQ-020.2:** [KARAF-7646] Upgrade to OSGi R8 and use atomic service artifacts.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5404
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-020.3:** In OSGi world that's properly done with adding the appropriate metadata and therefore this magic should not be used.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5796
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-020.4:** Upgrade to org.osgi.util.promise 1.3.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5343
  - No strong signals; deferring to upstream priority

**REQ-020.5:** KARAF-7727 - Upgrade to org.osgi.util.promise 1.3.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5313
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-020.6:** discussed in channel: in there still is (hard-coded, not using the properties, for org.osgi.util.promise and org.osgi.util.functions) 1.2.0 Similar for the "specs" and "standard" assemblies next to "framework" Seems that is intentional for some features but not all-.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5493
  - No strong signals; deferring to upstream priority

**REQ-020.7:** KARAF-7727: Fix org.osgi.util.promise version and use properties.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5484
  - No strong signals; deferring to upstream priority

**REQ-020.8:** Upgrade to org.osgi.service.event 1.4.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5279
  - No strong signals; deferring to upstream priority

**REQ-020.9:** [KARAF-7384] Upgrade to org.osgi.service.event 1.4.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5199
  - No strong signals; deferring to upstream priority

**REQ-020.10:** commons-io 2.10.0 will be released soon fixing OSGi headers issue.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5644
  - User pain point identified showing negative sentiment: 'issue' (+4)
  - High importance due to mandatory requirement ('will') (+1)

**REQ-020.11:** Karaf BoM causes import of org.osgi.service.log to have lower bound 1.5.0 but only version 1.4.0 is available.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Quality** | available |

> **Canonical:** The system shall with available requirements.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5650
  - Specifies essential quality attributes: 'available' (+1)

**REQ-020.12:** Using the karaf BoM for dependencies, maven-bundle-plugin will create an import-package of org.osgi.service.log with lower bound 1.5.0, while the only version of org.osgi.service.log provided by karaf is 1.4.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | create |
| **Feature** | import-package of org.osgi.service.log |

> **Canonical:** The system shall create import-package of org.osgi.service.log.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5948
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-023: Fail On Kubernetes

**Priority:** 🔴 HIGH
**Summary:** resolverParallelism can be "bad" depending on the number of vCPU and features dependencies . if the features are not really sequential, the resolution will fail with 1 . it's better to use resolver with default parallelism .
**Analysis:** Cluster 'Fail On Kubernetes' contains 5 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-023.1:** Resolver parallelism can fail on kubernetes as the resolverParallelism is not accurate.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | fail |
| **Feature** | on kubernetes |

> **Canonical:** The system shall fail on kubernetes.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5747
  - User pain point identified showing negative sentiment: 'fail' (+4)

**REQ-023.2:** When building Karaf on kubernetes (on a pod), the resolverParallelism can be "bad" depending of the number of vCPU and the features dependencies.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5992
  - User pain point identified showing negative sentiment: 'bad' (+4)

**REQ-023.3:** The resolverParallelism is computed like this: Actually, if the features are not really sequential (features dependencies), the resolution will fail with 1 (if we have a single vCPU).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | if the features are not really sequential (features dependencies) |
| **Constraint** | if we have a single vCPU) |

> **Canonical:** The system shall if the features are not really sequential (features dependencies), if we have a single vCPU).

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5896
  - User pain point identified showing negative sentiment: 'fail' (+4)
  - High importance due to mandatory requirement ('will') (+1)

**REQ-023.4:** It's better to use -1 by default and then using resolver with default parallelism, and let the user defines the resolverParallelism by parameter.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5904
  - Cluster consistency: 3/4 siblings have higher priority — consider alignment

**REQ-023.5:** A workaround on kubernetes is to use:.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5613
  - Cluster consistency: 3/4 siblings have higher priority — consider alignment

---

## REQ-024: When We Are Adding The Management Feature Available

**Priority:** 🔴 HIGH
**Summary:** custom infoProvider missing with system:info command output . logs have entry persistence.xml appears like this .
**Analysis:** Cluster 'When We Are Adding The Management Feature Available' contains 5 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-024.1:** Custom InfoProvider missing with system:info command output.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5437
  - User pain point identified showing negative sentiment: 'missing' (+4)

**REQ-024.2:** Past versions of system:info command produced extra output at the bottom of list with information about custom info providers and their properties.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5924
  - Cluster consistency: 3/4 siblings have higher priority — consider alignment

**REQ-024.3:** This information is gone since quite a while as shell action handling been refactored.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5415
  - Cluster consistency: 3/4 siblings have higher priority — consider alignment

**REQ-024.4:** I believe when we are adding the management feature as bootFeatures this error log comes.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | when we are adding the management feature |

> **Canonical:** The system shall when we are adding the management feature.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5651
  - User pain point identified showing negative sentiment: 'error' (+4)

**REQ-024.5:** and further logs has entry persistence.xml appears like this: I believe dataSource is not available and hence this error is coming.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Quality** | available |

> **Canonical:** The system shall with available requirements.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5619
  - User pain point identified showing negative sentiment: 'error' (+4)
  - Specifies essential quality attributes: 'available' (+1)

---

## REQ-026: Upgrade Surprising

**Priority:** 🔴 HIGH
**Summary:** file collector should support base folder + regex to find all related files . upgrade to Felix SCR 2.2.12 . config:edit is marked with a vulnerability .
**Analysis:** Cluster 'Upgrade Surprising' contains 27 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-026.1:** Add recursive folder / regex scanning in file collector.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Add |
| **Feature** | recursive folder / regex scanning |

> **Canonical:** The system shall Add recursive folder / regex scanning.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5798
  - No strong signals; deferring to upstream priority

**REQ-026.2:** Instead of having a single line via path property, the file collector should support base folder + regex to find all related files.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | support |
| **Feature** | base folder + regex |

> **Canonical:** The system shall support base folder + regex.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6735
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-026.3:** assemblies/features/framework/src/main/feature/feature.xml: <bundle start-level="12">mvn:org.apache.felix/org.apache.felix.fileinstall/${felix.fileinstall.version}</bundle> <!

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5462
  - No strong signals; deferring to upstream priority

**REQ-026.4:** Upgrade to Felix SCR 2.2.12.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5102
  - No strong signals; deferring to upstream priority

**REQ-026.5:** Upgrade to Felix WebConsole 4.7.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5259
  - No strong signals; deferring to upstream priority

**REQ-026.6:** [KARAF-7253] Upgrade to Felix WebConsole 4.7.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5296
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-026.7:** [karaf-4.2.x][KARAF-7253] Upgrade to Felix WebConsole 4.7.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5309
  - No strong signals; deferring to upstream priority

**REQ-026.8:** Upgrade to Felix WebConsole 4.8.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5242
  - No strong signals; deferring to upstream priority

**REQ-026.9:** [KARAF-7442] Upgrade to Felix WebConsole 4.8.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5228
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-026.10:** Upgrade to Felix ConfigAdmin plugin interpolation 1.2.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5430
  - No strong signals; deferring to upstream priority

**REQ-026.11:** [KARAF-7373] Upgrade to Felix ConfigAdmin plugin interpolation 1.2.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5343
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-026.12:** This way we don't have to store the factory/pid in the map, just read the felix.fileinstall.filename from the properties and remove it.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | store |
| **Feature** | factory/pid |

> **Canonical:** The system shall store factory/pid.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5474
  - No strong signals; deferring to upstream priority

**REQ-026.13:** Those wouldn't have the felix file install property I think.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | felix file install property |

> **Canonical:** The system shall felix file install property.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5015
  - No strong signals; deferring to upstream priority

**REQ-026.14:** OK, without felix.fileinstall.filename property, we might have an issue, but it's surprising.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Quality** | surprising |

> **Canonical:** The system shall with surprising requirements.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5033
  - User pain point identified showing negative sentiment: 'issue' (+4)
  - Specifies essential quality attributes: 'surprising' (+1)

**REQ-026.15:** Let me try again using webconsole and config:edit command.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | webconsole and config |

> **Canonical:** The system shall webconsole and config.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5094
  - No strong signals; deferring to upstream priority

**REQ-026.16:** Karaf: Upgrade org.apache.felix.cm.json due to vulnerability.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade org.apache.felix.cm.json |

> **Canonical:** The system shall Upgrade org.apache.felix.cm.json.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5333
  - High risk impact word detected: 'vulnerability' (+4)
  - Arbitration override to HIGH: Business-critical feature: vulnerability; Failure/blocking scenario: 'vulnerability'

**REQ-026.17:** Karaf: Upgrade org.apache.felix.cm.json due to vulnerability Version org.apache.felix.cm.json-1.0.6.jar is marked with a vulnerability The vulnerability looks like a red-herring, but still users complain, and it will be easier if we could use a slightly newer version.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Quality** | easier |
| **Constraint** | if we could use |

> **Canonical:** The system shall with easier requirements if we could use.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5729
  - High risk impact word detected: 'vulnerability' (+4)
  - Specifies essential quality attributes: 'easier' (+1)
  - High importance due to mandatory requirement ('will') (+1)

**REQ-026.18:** Upgrade to Felix Http Jetty 5.1.34.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5135
  - No strong signals; deferring to upstream priority

**REQ-026.19:** Modify contextPath.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Modify |

> **Canonical:** The system shall Modify.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5619
  - No strong signals; deferring to upstream priority

**REQ-026.20:** Is there any way to change the context path for the webconsole feature from the default /system/console to eg: /foo/console?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5595
  - No strong signals; deferring to upstream priority

**REQ-026.21:** The context path of the webconsole is defined in the Felix webconsole embedded in Karaf webconsole.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5792
  - No strong signals; deferring to upstream priority

**REQ-026.22:** To change the context root of the webconsole, you have to edit the configuration with PID org.apache.felix.webconsole.internal.servlet.OsgiManager and define the manager.root property (default is /system/console ).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | edit |
| **Feature** | configuration |

> **Canonical:** The system shall edit configuration.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6157
  - Repeatedly requested feature ('configuration' mentioned in 28/646 items) (+1)

**REQ-026.23:** Upgrade to Felix eventadmin 1.6.4.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5255
  - No strong signals; deferring to upstream priority

**REQ-026.24:** [KARAF-7539] Upgrade to Felix eventadmin 1.6.4.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5159
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-026.25:** This is due to an issue in Felix FileInstall 3.7.0/3.7.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5535
  - User pain point identified showing negative sentiment: 'issue' (+4)

**REQ-026.26:** Upgrade to Felix Framework 7.0.4.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5285
  - No strong signals; deferring to upstream priority

**REQ-026.27:** [KARAF-7441] Upgrade to Felix Framework 7.0.4.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5366
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

---

## REQ-029: Update 3Pp So

**Priority:** 🔴 HIGH
**Summary:** there's also a 3.17.200 release now if you want to upgrade to latest available version . it's on the target for the next release as soon as I reproduce the issue .
**Analysis:** Cluster 'Update 3Pp So' contains 26 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-029.1:** :+1: There's also a 3.17.200 release now if you want to upgrade to latest available version.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | if you want to upgrade to latest available version |

> **Canonical:** The system shall if you want to upgrade to latest available version.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5360
  - Medium importance due to expected requirement ('want') (+0.5)

**REQ-029.2:** Issue(s): 1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5192
  - User pain point identified showing negative sentiment: 'issue' (+4)

**REQ-029.3:** So please plan to update the 3pp so as to not miss the recent software and security updates.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | update |
| **Feature** | 3pp so |

> **Canonical:** The system shall update 3pp so.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5560
  - No strong signals; deferring to upstream priority

**REQ-029.4:** [catshout] I'm on it, but not able to fully reproduce it for now (it works fine with volume and default one).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | fully reproduce it for now (it works fine with volume and default one) |

> **Canonical:** The system shall fully reproduce it for now (it works fine with volume and default one).

**Priority: LOW** | Uncalibrated Classifier Score: 0.5068
  - No strong signals; deferring to upstream priority

**REQ-029.5:** It's on the target for the next release as soon as I reproduced the issue.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5096
  - User pain point identified showing negative sentiment: 'issue' (+4)

**REQ-029.6:** I saw it on 4.4.8 release notes, but code is not present in branch.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5306
  - No strong signals; deferring to upstream priority

**REQ-029.7:** @jbonofre this change wasn't merged into v4.4.8.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5096
  - No strong signals; deferring to upstream priority

**REQ-029.8:** I will include in a 4.4.9.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | include |

> **Canonical:** The system shall include.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5393
  - High importance due to mandatory requirement ('will') (+1)

**REQ-029.9:** Probably the corresponding jira was not targeted to 4.4.8.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5355
  - No strong signals; deferring to upstream priority

**REQ-029.10:** We have to set the target versions to be sure to include it.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | set |
| **Feature** | target versions |

> **Canonical:** The system shall set target versions.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5616
  - No strong signals; deferring to upstream priority

**REQ-029.11:** We should update target to v4.4.9.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | update |
| **Feature** | target |

> **Canonical:** The system shall update target.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5845
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-029.12:** PR merge + cherry-pick to 4.4.x was missed.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | cherry- |

> **Canonical:** The system shall cherry-.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5411
  - No strong signals; deferring to upstream priority

**REQ-029.13:** I'm leaning to keep this change to be "fix" what is broken and then discuss a refactor/improvement as a follow-on activity.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5327
  - User pain point identified showing negative sentiment: 'broken' (+4)
  - High risk impact word detected: 'broken' (+4)

**REQ-029.14:** 4.2.10, 4.2.11 and 4.3.0 AFAIR.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5276
  - No strong signals; deferring to upstream priority

**REQ-029.15:** We also cannot find any related issues or releases?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | find |
| **Feature** | any related issues or releases |

> **Canonical:** The system shall find any related issues or releases.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5176
  - No strong signals; deferring to upstream priority

**REQ-029.16:** This issue is set to Done but there is no "fix version"?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5146
  - User pain point identified showing negative sentiment: 'issue' (+4)

**REQ-029.17:** It's already fixed (see commit b697689e0e9e608035e310a168af465bd67cb6e4).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5253
  - No strong signals; deferring to upstream priority

**REQ-029.18:** It will be include in next releases (currently in preparation).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | include |

> **Canonical:** The system shall include.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5665
  - High importance due to mandatory requirement ('will') (+1)

**REQ-029.19:** Hope you intended to say fixed version as 4.3.10 and 4.4.4 instead of 4.4.3.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | say |
| **Feature** | fixed version |

> **Canonical:** The system shall say fixed version.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5496
  - No strong signals; deferring to upstream priority

**REQ-029.20:** Not tested any other 4.3 versions.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5231
  - No strong signals; deferring to upstream priority

**REQ-029.21:** Until 11.0.12 it was working fine.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5191
  - No strong signals; deferring to upstream priority

**REQ-029.22:** I pushed fixed images.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | fixed images |

> **Canonical:** The system shall fixed images.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5044
  - No strong signals; deferring to upstream priority

**REQ-029.23:** yes, it is working with 4.2.9 and also with 4.3.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5283
  - No strong signals; deferring to upstream priority

**REQ-029.24:** I have attached one bug URL which was raised for the same issue and was fixed in 4.3.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | attached one bug URL |

> **Canonical:** The system shall attached one bug URL.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5651
  - User pain point identified showing negative sentiment: 'bug, issue' (+4)

**REQ-029.25:** There are newer versions released: There is a 6.3.0 version, which seems to require spifly and may not be appropriate for 4.3.x because of that increased runtime impact.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5614
  - High importance due to mandatory requirement ('require') (+1)

**REQ-029.26:** The default should be at least 2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | at least 2 |

> **Canonical:** The system shall at least 2.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6586
  - Medium importance due to expected requirement ('should') (+0.5)

---

## REQ-035: Jdk 20 Available

**Priority:** 🔴 HIGH
**Summary:** the JDK JAAS API is undergoing transition to better support Virtual Threads . a new PR will be reopened if needed . the jdk.net package is not exposed .
**Analysis:** Cluster 'Jdk 20 Available' contains 37 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-035.1:** This PR is "out to date": - Jackson feature changed a little - Other version (CXF) also changed The REST example should work "smoothly" as it's part of the itest (executed by CI): I'm closing this PR, please feel free to reopen a new one if needed.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | work |
| **Feature** | "smoothly |
| **Constraint** | if needed |

> **Canonical:** The system shall work "smoothly if needed.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5468
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-035.2:** The JDK JAAS API is undergoing transition to better support Virtual Threads by removing APIs that utilize ThreadLocal in favor of StoredValue.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5944
  - No strong signals; deferring to upstream priority

**REQ-035.3:** API combinations: doAs() + AccessController <-- deprecated for removal callAs() + Subject.current() <-- first available in JDK 18 (or JDK 21 LTS) There is not a current solution to provide: 1.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5686
  - No strong signals; deferring to upstream priority

**REQ-035.4:** So as it turns out this entire mechanism does not work with Java 9+ runtimes, as we deploy it via lib/endorsed only, which was removed in Java 9.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5441
  - Failure/blocking scenario: 'does not work'
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-035.5:** Add support for JDK 20.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Add |
| **Feature** | JDK 20 |

> **Canonical:** The system shall Add JDK 20.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5383
  - No strong signals; deferring to upstream priority

**REQ-035.6:** Add bootstrapping support for JDK 20.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Add |
| **Feature** | JDK 20 |

> **Canonical:** The system shall Add JDK 20.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5559
  - No strong signals; deferring to upstream priority

**REQ-035.7:** [#7696] Add JDK 19/20/21 support.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Add |
| **Feature** | JDK 19/20/21 |

> **Canonical:** The system shall Add JDK 19/20/21.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5383
  - No strong signals; deferring to upstream priority

**REQ-035.8:** Add JDK20 packages in etc/jre.properties.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Add |
| **Feature** | JDK20 packages |

> **Canonical:** The system shall Add JDK20 packages.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5682
  - No strong signals; deferring to upstream priority

**REQ-035.9:** jdk.net package is not exposed.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5467
  - No strong signals; deferring to upstream priority

**REQ-035.10:** This is especially pronounced with Java 11+, which usually provides TCPKEEPIDLE, TCPKEEPCOUNT and TCPKEEPINTERVAL -- which are typically widely available.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Quality** | available |

> **Canonical:** The system shall with available requirements.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5767
  - Specifies essential quality attributes: 'available' (+1)

**REQ-035.11:** KARAF-7690: add jdk.net to the exported packages.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | add |

> **Canonical:** The system shall add.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5664
  - No strong signals; deferring to upstream priority

**REQ-035.12:** [KARAF-7764] Enforce Java 11 build runtime Signed-off-by: Robert Varga.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | Java 11 |
| **Action** | Enforce |

> **Canonical:** Java 11 shall Enforce.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5153
  - No strong signals; deferring to upstream priority

**REQ-035.13:** [KARAF-7764] Inline JDK-activated profiles Signed-off-by: Robert Varga.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5097
  - No strong signals; deferring to upstream priority

**REQ-035.14:** [KARAF-7764] Enforce Java 11 build runtime.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | Java 11 |
| **Action** | Enforce |

> **Canonical:** Java 11 shall Enforce.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5496
  - No strong signals; deferring to upstream priority

**REQ-035.15:** I'll submit a PR to update to 1.75, which also involves changing the maven groupid from jdk15on to jdk18on.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | submit |
| **Feature** | PR |

> **Canonical:** The system shall submit PR.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5863
  - No strong signals; deferring to upstream priority

**REQ-035.16:** Maybe we could put an instance to javax.security.auth.login.AppConfigurationEntry.options and fetch it from there, instead of static methods?

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | put |
| **Feature** | instance |

> **Canonical:** The system shall put instance.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5189
  - Business-critical feature: login
  - Weak/optional language: 'could'
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-035.17:** bin/client script shows a warning from bin/inc.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5830
  - No strong signals; deferring to upstream priority

**REQ-035.18:** With the support of JDK23 in bin/inc , a "warning" is displayed when launch bin/client :.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | when launch bin/client |

> **Canonical:** The system shall when launch bin/client.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5842
  - No strong signals; deferring to upstream priority

**REQ-035.19:** JDK deprecation (for removal) of SecurityManager is going take AcccessController and AccessControlContext classes with it.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6045
  - No strong signals; deferring to upstream priority

**REQ-035.20:** The JDK is deprecating for removal the AccessController and AccessControlContext classes and newer JDK builds are starting to have those classes unavailable.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5978
  - User pain point identified showing negative sentiment: 'unavailable' (+4)
  - High risk impact word detected: 'unavailable' (+4)

**REQ-035.21:** The JDK is deprecating for removal the SecurityManager, AccessController, and AccessControlContext classes and newer JDK builds are starting to have those classes unavailable.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.6068
  - User pain point identified showing negative sentiment: 'unavailable' (+4)
  - High risk impact word detected: 'unavailable' (+4)

**REQ-035.22:** Missing package exports for java.net.http and others.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5493
  - User pain point identified showing negative sentiment: 'missing' (+4)

**REQ-035.23:** PR: Does not deal with JDK8-and-lower.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | deal with JDK8-and-lower |

> **Canonical:** The system shall deal with JDK8-and-lower.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5487
  - No strong signals; deferring to upstream priority

**REQ-035.24:** [KARAF-7431] Fix jre.properties.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5062
  - No strong signals; deferring to upstream priority

**REQ-035.25:** [KARAF-7431] Fix export packages globally for jre.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Fix |
| **Feature** | export packages |

> **Canonical:** The system shall Fix export packages.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5622
  - High user impact: 'global'

**REQ-035.26:** This error log is observed especially in java 11.0.13.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5604
  - User pain point identified showing negative sentiment: 'error' (+4)

**REQ-035.27:** I believe OpenJDK removed the sun.rmi.registry package from JDK.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5287
  - No strong signals; deferring to upstream priority

**REQ-035.28:** Missing java.nio.file.spi from etc/jre.properties.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5275
  - User pain point identified showing negative sentiment: 'missing' (+4)

**REQ-035.29:** Update etc/jre.properties to include.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Update |

> **Canonical:** The system shall Update.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5742
  - No strong signals; deferring to upstream priority

**REQ-035.30:** [KARAF-7927] Add missing java.nio.file.spi to etc/jre.properties.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5517
  - User pain point identified showing negative sentiment: 'missing' (+4)

**REQ-035.31:** Java 17 is not supported is minimum javase version.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5580
  - No strong signals; deferring to upstream priority

**REQ-035.32:** [KARAF-7401] Recognize Java versions up to 18 javase versions larger than 11 are not recognized, but can be encountered when the classese require them.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Java versions |
| **Constraint** | when the classese require them |

> **Canonical:** The system shall Java versions when the classese require them.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5911
  - High importance due to mandatory requirement ('require') (+1)

**REQ-035.33:** Add constants for up to Java 18.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Add |
| **Feature** | constants |

> **Canonical:** The system shall Add constants.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5794
  - No strong signals; deferring to upstream priority

**REQ-035.34:** AuthConfigFactory error: java.lang.ClassNotFoundException: org.apache.geronimo.components.jaspi.AuthConfigFactoryImpl not found by org.apache.geronimo.specs.geronimo-jaspic1.0spec [167] java.lang.SecurityException: AuthConfigFactory error: java.lang.ClassNotFoundException: org.apache.geronimo.components.jaspi.AuthConfigFactoryImpl not found by org.apache.geronimo.specs.geronimo-jaspic1.0spec [167] at javax.security.auth.message.config.AuthConfigFactory.getFactory(AuthConfigFactory.java:77) [?:?] at org.eclipse.jetty.security.jaspi.JaspiAuthenticatorFactory.getAuthenticator(JaspiAuthenticatorFactory.java:90) [?:?] at org.eclipse.jetty.security.SecurityHandler.doStart(SecurityHandler.java:388) [?:?] at org.eclipse.jetty.security.ConstraintSecurityHandler.doStart(ConstraintSecurityHandler.java:417) [?:?] at org.eclipse.jetty.util.component.AbstractLifeCycle.start(AbstractLifeCycle.java:73) [?:?] at org.eclipse.jetty.util.component.ContainerLifeCycle.start(ContainerLifeCycle.java:169) [?:?] at org.eclipse.jetty.util.component.ContainerLifeCycle.doStart(ContainerLifeCycle.java:110) [?:?] at org.eclipse.jetty.server.handler.AbstractHandler.doStart(AbstractHandler.java:97) [?:?] at org.eclipse.jetty.server.handler.ScopedHandler.doStart(ScopedHandler.java:120) [?:?] at org.eclipse.jetty.server.session.SessionHandler.doStart(SessionHandler.java:505) [?:?] at org.eclipse.jetty.util.component.AbstractLifeCycle.start(AbstractLifeCycle.java:73) [?:?] at org.eclipse.jetty.util.component.ContainerLifeCycle.start(ContainerLifeCycle.java:169) [?:?] at org.eclipse.jetty.util.component.ContainerLifeCycle.doStart(ContainerLifeCycle.java:110) [?:?] at org.eclipse.jetty.server.handler.AbstractHandler.doStart(AbstractHandler.java:97) [?:?] at org.eclipse.jetty.server.handler.ScopedHandler.doStart(ScopedHandler.java:120) [?:?] at org.eclipse.jetty.server.handler.ContextHandler.startContext(ContextHandler.java:975) [?:?] at org.eclipse.jetty.servlet.ServletContextHandler.startContext(ServletContextHandler.java:375) [?:?] at org.ops4j.pax.web.service.jetty.internal.PaxWebServletContextHandler.startContext(PaxWebServletContextHandler.java:279) [?:?] at org.eclipse.jetty.server.handler.ContextHandler.doStart(ContextHandler.java:916) [?:?] at org.eclipse.jetty.servlet.ServletContextHandler.doStart(ServletContextHandler.java:288) [?:?] at org.ops4j.pax.web.service.jetty.internal.PaxWebServletContextHandler.doStart(PaxWebServletContextHandler.java:307) [?:?] at org.eclipse.jetty.util.component.AbstractLifeCycle.start(AbstractLifeCycle.java:73) [?:?] at org.ops4j.pax.web.service.jetty.internal.JettyServerWrapper.ensureServletContextStarted(JettyServerWrapper.java:2380) [?:?] at org.ops4j.pax.web.service.jetty.internal.JettyServerWrapper.lambda$visitServletModelChange$7(JettyServerWrapper.java:1231) [?:?] at java.util.ArrayList.forEach(ArrayList.java:1541) [?:?] at java.util.Collections$UnmodifiableCollection.forEach(Collections.java:1085) [?:?] at org.ops4j.pax.web.service.jetty.internal.JettyServerWrapper.visitServletModelChange(JettyServerWrapper.java:1140) [?:?] at org.ops4j.pax.web.service.spi.task.ServletModelChange.accept(ServletModelChange.java:101) [?:?] at org.ops4j.pax.web.service.spi.task.Batch.accept(Batch.java:430) [?:?] at org.ops4j.pax.web.service.jetty.internal.JettyServerController.sendBatch(JettyServerController.java:168) [?:?] at org.ops4j.pax.web.service.internal.HttpServiceEnabled.lambda$doRegisterServlet$1(HttpServiceEnabled.java:522) [?:?] at org.ops4j.pax.web.service.spi.model.ServerModel.lambda$run$2(ServerModel.java:541) [?:?] at java.util.concurrent.CompletableFuture$AsyncSupply.run(CompletableFuture.java:1700) [?:?] at java.util.concurrent.Executors$RunnableAdapter.call(Executors.java:515) [?:?] at java.util.concurrent.FutureTask.run(FutureTask.java:264) [?:?] at java.util.concurrent.ScheduledThreadPoolExecutor$ScheduledFutureTask.run(ScheduledThreadPoolExecutor.java:304) [?:?] at java.util.concurrent.ThreadPoolExecutor.runWorker(ThreadPoolExecutor.java:1128) [?:?] at java.util.concurrent.ThreadPoolExecutor$Worker.run(ThreadPoolExecutor.java:628) [?:?] at java.lang.Thread.run(Thread.java:829) [?:?] Caused by: java.lang.ClassNotFoundException: org.apache.geronimo.components.jaspi.AuthConfigFactoryImpl not found by org.apache.geronimo.specs.geronimo-jaspic1.0spec [167] at org.apache.felix.framework.BundleWiringImpl.findClassOrResourceByDelegation(BundleWiringImpl.java:1591) [?:?] at org.apache.felix.framework.BundleWiringImpl.access$300(BundleWiringImpl.java:79) [?:?] at org.apache.felix.framework.BundleWiringImpl$BundleClassLoader.loadClass(BundleWiringImpl.java:1976) [?:?] at java.lang.ClassLoader.loadClass(ClassLoader.java:527) [?:?] at java.lang.Class.forName0(Native Method) [?:?] at java.lang.Class.forName(Class.java:398) [?:?] at org.apache.geronimo.osgi.locator.ProviderLocator.loadClass(ProviderLocator.java:195) [?:?] at javax.security.auth.message.config.AuthConfigFactory$3.run(AuthConfigFactory.java:68) [?:?] at java.security.AccessController.doPrivileged(Native Method) [?:?] at javax.security.auth.message.config.AuthConfigFactory.getFactory(AuthConfigFactory.java:64) [?:?] ...

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5364
  - User pain point identified showing negative sentiment: 'error' (+4)

**REQ-035.35:** JDK 1.8.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5168
  - No strong signals; deferring to upstream priority

**REQ-035.36:** JDK1.8/11 versions all have the same problem.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5594
  - User pain point identified showing negative sentiment: 'problem' (+4)

**REQ-035.37:** I use Oracle JDK 11.0.13.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | Oracle JDK |
| **Action** | use |

> **Canonical:** Oracle JDK shall use.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5595
  - No strong signals; deferring to upstream priority

---

## REQ-041: Reproduced By

**Priority:** 🔴 HIGH
**Summary:** Karaf client idleTimeout doesn't work if longer than 60s (default for heart beat) this can be reproduced by # Changing idle timeout in "org.apache.karaf.shell.cfg"
**Analysis:** Cluster 'Reproduced By' contains 7 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-041.1:** Karaf client ssh idleTimeout not working.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | client |

> **Canonical:** client shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5346
  - Failure/blocking scenario: 'not working'
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-041.2:** Karaf client idle timeout doesn't work if longer than 60s (default for heart beat).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | if longer than 60s (default for heart beat |

> **Canonical:** The system shall if longer than 60s (default for heart beat.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5860
  - User pain point identified showing negative sentiment: 'timeout' (+4)
  - High risk impact word detected: 'timeout' (+4)

**REQ-041.3:** This can be reproduced by: # Downloading vanilla karaf # Changing idle timeout in "org.apache.karaf.shell.cfg" to "sshIdleTimeout = 90000" # Start karaf with ./bin/karaf # Start client in separate terminal with ./bin/client Suspicion is that the bug was introduced here: Last tested and working version for me was 4.3.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | reproduced |

> **Canonical:** The system shall reproduced.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5491
  - User pain point identified showing negative sentiment: 'bug, timeout' (+4)
  - High risk impact word detected: 'timeout' (+4)

**REQ-041.4:** I changed the configuration in etc/org.apache.karaf.shell.cfg with: Launching bin/client, after 10 seconds, the client is disconnected as exptected.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | configuration |
| **Constraint** | after 10 seconds |

> **Canonical:** The system shall configuration after 10 seconds.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5718
  - Repeatedly requested feature ('configuration' mentioned in 28/646 items) (+1)

**REQ-041.5:** Karaf server SSH connection not happing via ssh.net dll.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5463
  - No strong signals; deferring to upstream priority

**REQ-041.6:** However sshconnection to Karaf server-4.3.1 is working fine via above library.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5589
  - No strong signals; deferring to upstream priority

**REQ-041.7:** All required parameters are passed through configuration (like username, password, schema etc..) IMPORTANT: As I am upgrading from Apache Karaf 4.2.9 to 4.2.14 (and to 4.2.15 tomorrow), I have observed that in 4.2.9 JdbcEnvironmentInitiator > initiateService() was getting called twice, where connection was getting established in 2nd iteration.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5874
  - Business-critical feature: password
  - Strong mandatory language: 'required'
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'HIGH'

---

## REQ-043: Project Available

**Priority:** 🔴 HIGH
**Summary:** security scans on our software that uses Apache Karaf 4.3.6 showed CVE-2016-0956 related to Apache Sling commons johnzon . latest version of Karaf uses 1.2.6 version of sling while the latest available is 1.2.14 .
**Analysis:** Cluster 'Project Available' contains 12 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-043.1:** I have deployed the project in Apache Karaf 4.4.5.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | deployed |
| **Feature** | project |

> **Canonical:** The system shall deployed project.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5386
  - No strong signals; deferring to upstream priority

**REQ-043.2:** Security scans on our software that uses Apache Karaf 4.3.6 showed CVE-2016-0956 related to Apache Sling commons johnzon This latest version of Karaf uses 1.2.6 version of sling while the latest available is 1.2.14.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | while the |

> **Canonical:** The system shall while the.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5540
  - Business-critical feature: CVE-2016-0956
  - Failure/blocking scenario: 'CVE-2016-0956'
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Sanity check: urgent + business-critical combination should be HIGH priority
  - Semantic layer said 'LOW' but final arbitration overrides to 'HIGH'

**REQ-043.3:** Karaf 4.4.3 uses BouncyCastle 1.70 which is vulnerable to CVE-2023-33201.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5681
  - User pain point identified showing negative sentiment: 'vulnerable' (+4)
  - Arbitration override to HIGH: Business-critical feature: vulnerable, CVE-2023-33201; Failure/blocking scenario: 'CVE-2023-33201'

**REQ-043.4:** Apache Karaf 4.4.3 is currently reported by the dependency-check-maven for this CVE.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5569
  - Cluster consistency: 7/11 siblings have higher priority — consider alignment

**REQ-043.5:** We are using Apache Karaf 4.3.2 in our project and our security scans report CVE-2021-26291 ( on our package because Karaf by default packs maven 3.6.x.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | Apache |
| **Action** | using |

> **Canonical:** Apache shall using.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5495
  - Business-critical feature: CVE-2021-26291
  - Failure/blocking scenario: 'CVE-2021-26291'
  - Cluster consistency: 7/11 siblings have higher priority — consider alignment
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Sanity check: urgent + business-critical combination should be HIGH priority
  - Semantic layer said 'LOW' but final arbitration overrides to 'HIGH'

**REQ-043.6:** Apache Karaf should update to use later versions of Maven resolver etc so that this vulnerability is mitigated.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | update |
| **Feature** | use later versions of Maven resolver |

> **Canonical:** The system shall update use later versions of Maven resolver.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.6678
  - High risk impact word detected: 'vulnerability' (+4)
  - Medium importance due to expected requirement ('should') (+0.5)
  - Arbitration override to HIGH: Business-critical feature: vulnerability; Failure/blocking scenario: 'vulnerability'

**REQ-043.7:** Hi, I have installed Apache karaf 4.4.6 .

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | installed |
| **Feature** | Apache |

> **Canonical:** The system shall installed Apache.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5345
  - Highly requested feature ('Apache' mentioned in 41/646 items) (+3)

**REQ-043.8:** We use latest Apache Karaf runtime 4.4.3.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | use |
| **Feature** | latest Apache |

> **Canonical:** The system shall use latest Apache.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5569
  - Cluster consistency: 8/11 siblings have higher priority — consider alignment

**REQ-043.9:** Our security scanners flag CVE-2023-24988 on this because the karaf.webconsole uses vulnerable commons-fileupload 1.4 There is new version of this fileupload which is clear from the CVE.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5608
  - User pain point identified showing negative sentiment: 'vulnerable' (+4)
  - Arbitration override to HIGH: Business-critical feature: vulnerable, CVE-2023-24988; Failure/blocking scenario: 'CVE-2023-24988'

**REQ-043.10:** I have installed apache karaf 4.4.3 and I am getting the following error: Please let me know how to fix it.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | installed |

> **Canonical:** The system shall installed.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5281
  - User pain point identified showing negative sentiment: 'error' (+4)

**REQ-043.11:** This issue is easy to reproduce with the karaf-rest-example and karaf-war-example features provided by the karaf stock distribution and a customized etc/org.apache.cxf.osgi.cfg configuration file : Test with karaf-4.3.9 : The REST services list page is available at and the booking services examples are available too.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Quality** | available |

> **Canonical:** The system shall with available requirements.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5832
  - User pain point identified showing negative sentiment: 'issue' (+4)
  - Specifies essential quality attributes: 'available, available' (+1)

**REQ-043.12:** Apache Karaf 4.2.14 is bundled with hibernate-core 5.4.32.Final version.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5516
  - Cluster consistency: 8/11 siblings have higher priority — consider alignment

---

## REQ-044: Additional Dependencies Clear

**Priority:** 🔴 HIGH
**Summary:** I have an issue with ecdsa on Karaf 4.4.4 but not with the same trace . please stepup to the newer version in the upcoming Karaf release . I am facing a strange problem while upgrading to Karaf 4.2.15 .
**Analysis:** Cluster 'Additional Dependencies Clear' contains 30 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-044.1:** Remove karaf.specs.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Remove |

> **Canonical:** The system shall Remove.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5354
  - No strong signals; deferring to upstream priority

**REQ-044.2:** Add additional dependencies to karaf-bom.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Add |
| **Feature** | additional dependencies |

> **Canonical:** The system shall Add additional dependencies.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5356
  - No strong signals; deferring to upstream priority

**REQ-044.3:** [#7553] Add additional dependencies to karaf bom for managing downstr….

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Add |
| **Feature** | additional dependencies |

> **Canonical:** The system shall Add additional dependencies.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5573
  - No strong signals; deferring to upstream priority

**REQ-044.4:** With Karaf 4.4.3 we had no problems.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5073
  - No strong signals; deferring to upstream priority

**REQ-044.5:** I have an issue with ecdsa on Karaf 4.4.4 but not with the same trace.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | issue |

> **Canonical:** The system shall issue.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5347
  - User pain point identified showing negative sentiment: 'issue' (+4)
  - Repeatedly requested feature ('issue' mentioned in 26/646 items) (+1)

**REQ-044.6:** I'm closing this Jira as it works for me on Karaf 4.4.5-SNAPSHOT.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | closing |

> **Canonical:** The system shall closing.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5029
  - No strong signals; deferring to upstream priority

**REQ-044.7:** Please reopen if you have the same issue on Karaf 4.4.5 (when the release will be available).

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | reopen |
| **Constraint** | if you have the same issue on Karaf 4.4.5 |
| **Constraint** | when the release will be available) |

> **Canonical:** The system shall reopen if you have the same issue on Karaf 4.4.5, when the release will be available).

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5610
  - User pain point identified showing negative sentiment: 'issue' (+4)
  - High importance due to mandatory requirement ('will') (+1)

**REQ-044.8:** The interesting fact is, that the steps above with a custom image creation worked with Karaf 4.2.9.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5222
  - No strong signals; deferring to upstream priority

**REQ-044.9:** I hope to be able to close the vote before Karaf 4.3.1 release.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | close |
| **Feature** | vote |
| **Constraint** | before Karaf 4.3.1 release |

> **Canonical:** The system shall close vote before Karaf 4.3.1 release.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5215
  - No strong signals; deferring to upstream priority

**REQ-044.10:** I was trying to google some future Karaf plans etc, can't see anything clear.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | google |
| **Feature** | future Karaf plans etc |
| **Quality** | clear |

> **Canonical:** The system shall google future Karaf plans etc with clear requirements.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5118
  - Specifies essential quality attributes: 'clear' (+1)

**REQ-044.11:** So please stepup to the newer version in the upcoming Karaf release.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | stepup |

> **Canonical:** stepup shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5163
  - No strong signals; deferring to upstream priority

**REQ-044.12:** I just tried with Karaf 4.5.0-SNAPSHOT (built on main ).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5228
  - No strong signals; deferring to upstream priority

**REQ-044.13:** See: Question: When the upgrade is available in Karaf?

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | When the upgrade is available in Karaf |

> **Canonical:** The system shall When the upgrade is available in Karaf.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5157
  - No strong signals; deferring to upstream priority

**REQ-044.14:** [highstreetherbert], according to these discussions this is targetted for Karaf 4.5.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5390
  - No strong signals; deferring to upstream priority

**REQ-044.15:** I tried to use a json configuration with Karaf 4.4.3.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | use |
| **Feature** | json configuration |

> **Canonical:** The system shall use json configuration.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5440
  - No strong signals; deferring to upstream priority

**REQ-044.16:** I am facing a strange problem while upgrading karaf from 4.2.9 to 4.2.14.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | strange problem |

> **Canonical:** The system shall strange problem.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5136
  - User pain point identified showing negative sentiment: 'problem' (+4)

**REQ-044.17:** I suggest to upgrade to Karaf 4.2.15 (that will be available tomorrow).

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | upgrade |
| **Quality** | available |

> **Canonical:** The system shall upgrade with available requirements.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5604
  - Specifies essential quality attributes: 'available' (+1)
  - High importance due to mandatory requirement ('will') (+1)
  - Highly requested feature ('upgrade' mentioned in 172/646 items) (+3)

**REQ-044.18:** This is one of less known features which been present in early versions of Karaf, but got forgotten/lost over time.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5239
  - No strong signals; deferring to upstream priority

**REQ-044.19:** From the karaf end, you might need to add the package or handle the class differently.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | add |
| **Feature** | package or handle the class |

> **Canonical:** The system shall add package or handle the class.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5939
  - High importance due to mandatory requirement ('need') (+1)

**REQ-044.20:** Please suggest how to resolve this issue with karaf 4.3.6 or 4.2.15.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | resolve |
| **Feature** | this issue |

> **Canonical:** The system shall resolve this issue.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5512
  - User pain point identified showing negative sentiment: 'issue' (+4)

**REQ-044.21:** Same issue exists for karaf 4.2.13, 4.2.14, 4.2.15 and 4.3.5 to 4.3.6.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5516
  - User pain point identified showing negative sentiment: 'issue' (+4)

**REQ-044.22:** Does it mean that it worked with Karaf 4.2.9 ?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5063
  - No strong signals; deferring to upstream priority

**REQ-044.23:** I'm not able to reproduce on Karaf 4.4.1-SNAPSHOT.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | reproduce |
| **Feature** | on Karaf 4.4.1 |

> **Canonical:** The system shall reproduce on Karaf 4.4.1.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5057
  - No strong signals; deferring to upstream priority

**REQ-044.24:** [KARAF-7074] Set default resolution parallelism to 2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5745
  - No strong signals; deferring to upstream priority

**REQ-044.25:** Test with karaf-4.4.3 : The REST services list page is not found (HTTP 404) at and all others booking services examples are unavailable too.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Quality** | unavailable |

> **Canonical:** The system shall with unavailable requirements.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5636
  - User pain point identified showing negative sentiment: 'unavailable' (+4)
  - High risk impact word detected: 'unavailable' (+4)
  - Specifies essential quality attributes: 'unavailable' (+1)

**REQ-044.26:** The karaf.log does not provide any explanation about it.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | provide |
| **Feature** | any explanation about |

> **Canonical:** The system shall provide any explanation about.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5066
  - No strong signals; deferring to upstream priority

**REQ-044.27:** Issue persists in karaf 4.2.15 with aries-jpa version 2.7.3.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5542
  - User pain point identified showing negative sentiment: 'issue' (+4)

**REQ-044.28:** Hi I just checked with the JpaExample from Karaf 4.2.x and it works without problem.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5136
  - User pain point identified showing negative sentiment: 'problem' (+4)

**REQ-044.29:** I just tried on Karaf 4.4.0-SNAPSHOT, and not exception in the log.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Karaf 4.4.0 |

> **Canonical:** The system shall Karaf 4.4.0.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5088
  - No strong signals; deferring to upstream priority

**REQ-044.30:** It works normally in the karaf 4.2x version, but the problem occurs from the karaf 4.3x version.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | normally |

> **Canonical:** The system shall normally.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5770
  - User pain point identified showing negative sentiment: 'problem' (+4)

---

## REQ-083: Json Configuration

**Priority:** 🔴 HIGH
**Summary:** The examples and itests are missing and need a JSON configuration use case.
**Analysis:** Cluster 'Json Configuration' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: HIGH.

### Requirements

**REQ-083.1:** The examples and itests are missing and need a JSON configuration use case.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | JSON configuration |

> **Canonical:** The system shall JSON configuration.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5867
  - User pain point identified showing negative sentiment: 'missing' (+4)
  - High importance due to mandatory requirement ('need') (+1)

---

## REQ-110: Apacheds

**Priority:** 🔴 HIGH
**Summary:** ApacheDS supports event protocol to launch ObjectChangeListener .
**Analysis:** Cluster 'Apacheds' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: HIGH.

### Requirements

**REQ-110.1:** When I used ApacheDS, it support event protocol to launch ObjectChangeListener (that has own drawbacks, like it's need a connection without read timeout).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | ApacheDS |

> **Canonical:** The system shall ApacheDS.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5682
  - User pain point identified showing negative sentiment: 'timeout' (+4)
  - High risk impact word detected: 'timeout' (+4)
  - High importance due to mandatory requirement ('need') (+1)

---

## REQ-144: Cluster 144

**Priority:** 🔴 HIGH
**Summary:** [jbonofre] This is critical bug for us.
**Analysis:** Cluster 'Cluster 144' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: HIGH.

### Requirements

**REQ-144.1:** [jbonofre] This is critical bug for us.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5116
  - Elevated priority due to urgency keyword: 'critical' (+3)
  - User pain point identified showing negative sentiment: 'bug' (+4)

---

## REQ-002: Upgrade Upgrade

**Priority:** 🔴 HIGH
**Summary:** upgrade to modello-maven-plugin 2.0.0 . upgrade to maven-assembly-patlugin 3.5.0 .
**Analysis:** Cluster 'Upgrade Upgrade' contains 35 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-002.1:** Upgrade to Apache POM 28.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5143
  - No strong signals; deferring to upstream priority

**REQ-002.2:** Upgrade to maven wagon 3.5.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5145
  - No strong signals; deferring to upstream priority

**REQ-002.3:** [KARAF-7510] Upgrade to maven wagon 3.5.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5140
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-002.4:** Upgrade to exec-maven-plugin 3.0.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5291
  - No strong signals; deferring to upstream priority

**REQ-002.5:** [KARAF-7495] Upgrade to exec-maven-plugin 3.0.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5321
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-002.6:** Upgrade to modello-maven-plugin 2.0.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5301
  - No strong signals; deferring to upstream priority

**REQ-002.7:** [KARAF-7497] Upgrade to modello-maven-plugin 2.0.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5299
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-002.8:** Use maven-invoker-plugin version from Apache POM.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Use |
| **Feature** | plugin version |

> **Canonical:** The system shall Use plugin version.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5374
  - No strong signals; deferring to upstream priority

**REQ-002.9:** KARAF-7984: Use maven-invoker-plugin version from Apache POM (#1971).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | maven- |
| **Action** | Use |

> **Canonical:** maven- shall Use.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5263
  - No strong signals; deferring to upstream priority

**REQ-002.10:** Decanter 2.9.0 is near fully reproducible: it's just hit my SM-5021 and we'll probably ignore generated manual artifact in the future.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | ignore |
| **Feature** | generated manual artifact |

> **Canonical:** The system shall ignore generated manual artifact.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5464
  - No strong signals; deferring to upstream priority

**REQ-002.11:** Upgrade to maven-javadoc-plugin 3.3.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5320
  - No strong signals; deferring to upstream priority

**REQ-002.12:** [KARAF-7529] Upgrade to maven-javadoc-plugin 3.3.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5319
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-002.13:** Upgrade to maven-project-info-reports-plugin 3.2.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | info- |

> **Canonical:** The system shall info-.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5311
  - No strong signals; deferring to upstream priority

**REQ-002.14:** [KARAF-7490] Upgrade to maven-project-info-reports-plugin 3.2.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5265
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-002.15:** Codify that requirement in maven-enforcer-plugin.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Codify |
| **Feature** | requirement |

> **Canonical:** The system shall Codify requirement.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5867
  - No strong signals; deferring to upstream priority

**REQ-002.16:** Upgrade to maven-bundle-plugin 5.1.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | plugin 5.1.2 |

> **Canonical:** The system shall plugin 5.1.2.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5339
  - No strong signals; deferring to upstream priority

**REQ-002.17:** maven-bundle-plugin 5.1.2 is currently on vote.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5455
  - No strong signals; deferring to upstream priority

**REQ-002.18:** [KARAF-7078] Upgrade to maven-bundle-plugin 5.1.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5326
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-002.19:** Upgrade maven-assembly-plugin to 3.6.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Upgrade |
| **Feature** | plugin |

> **Canonical:** The system shall Upgrade plugin.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5465
  - Highly requested feature ('plugin' mentioned in 33/646 items) (+3)

**REQ-002.20:** Upgrade maven artifacts to mitigate CVE-2021-26291.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Upgrade |
| **Feature** | maven artifacts |

> **Canonical:** The system shall Upgrade maven artifacts.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5536
  - Business-critical feature: CVE-2021-26291
  - Failure/blocking scenario: 'CVE-2021-26291'
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Sanity check: urgent + business-critical combination should be HIGH priority
  - Semantic layer said 'LOW' but final arbitration overrides to 'HIGH'

**REQ-002.21:** The fix for the specified CVE is Maven 3.8.1+.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5753
  - No strong signals; deferring to upstream priority

**REQ-002.22:** Upgrade to exec-maven-plugin 3.5.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5269
  - No strong signals; deferring to upstream priority

**REQ-002.23:** KARAF-7919: Upgrade to exec-maven-plugin 3.5.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5365
  - No strong signals; deferring to upstream priority

**REQ-002.24:** maven-bundle-plugin-5.1.5 has adopted bnd-6.2.0, which means the following is in effect by default ( ): This also cross-references OSGi R7.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5566
  - No strong signals; deferring to upstream priority

**REQ-002.25:** Can you share the pom.xml you are using to create the distribution ?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | share |
| **Feature** | pom.xml |

> **Canonical:** The system shall share pom.xml.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5137
  - No strong signals; deferring to upstream priority

**REQ-002.26:** Upgrade to maven-gpg-plugin 3.2.7.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5235
  - No strong signals; deferring to upstream priority

**REQ-002.27:** KARAF-7909: Upgrade to maven-gpg-plugin 3.2.7.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5340
  - No strong signals; deferring to upstream priority

**REQ-002.28:** Setting maven.compiler.release=17 results in:.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5276
  - No strong signals; deferring to upstream priority

**REQ-002.29:** Upgrade to maven-dependency-plugin 3.3.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | plugin 3.3.0 |

> **Canonical:** The system shall plugin 3.3.0.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5381
  - No strong signals; deferring to upstream priority

**REQ-002.30:** [KARAF-7484] Upgrade to maven-dependency-plugin 3.3.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5378
  - No strong signals; deferring to upstream priority

**REQ-002.31:** Upgrade maven-remote-resources-plugin to 3.1.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Upgrade |
| **Feature** | plugin |

> **Canonical:** The system shall Upgrade plugin.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5589
  - Highly requested feature ('plugin' mentioned in 33/646 items) (+3)

**REQ-002.32:** [KARAF-7759] Upgrade maven-remote-resources-plugin to 3.1.0 Signed-off-by: Robert Varga.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5282
  - No strong signals; deferring to upstream priority

**REQ-002.33:** [KARAF-7759] Upgrade maven-remote-resources-plugin to 3.1.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5555
  - No strong signals; deferring to upstream priority

**REQ-002.34:** Upgrade to maven-filtering 3.3.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5362
  - No strong signals; deferring to upstream priority

**REQ-002.35:** [KARAF-7475] Upgrade to maven-filtering 3.3.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5286
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

---

## REQ-005: Correct Steps Availble

**Priority:** 🔴 HIGH
**Summary:** karaf user maillinglist has added the address to the user mailing list . if you subscribe, you should be able to send a question to the administrator .
**Analysis:** Cluster 'Correct Steps Availble' contains 12 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-005.1:** I also tried to subscribe to the karaf user mailing list so i can post my question there (as i thought it is the place for questions and general discussions), but my request is not yet approved, so not sure if i did it right at all.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | post |
| **Constraint** | if i did it right at all |

> **Canonical:** The system shall post if i did it right at all.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5134
  - No strong signals; deferring to upstream priority

**REQ-005.2:** If possible, please give the correct steps to request such membership/subscription or if such requests take longer to process that's fine, i'll wait then.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | give |
| **Feature** | correct steps |

> **Canonical:** The system shall give correct steps.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5500
  - Business-critical feature: subscription
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-005.3:** Hi [vassilz], Yes, this question should be sent to mailinglist.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5264
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-005.4:** To subscribe the maillinglist, just sent a email to subject), and you should receive the automatic reply IIRC.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | receive |
| **Feature** | automatic reply IIRC |

> **Canonical:** The system shall receive automatic reply IIRC.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6114
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-005.5:** Or actually you can send question to directly, without subscribe the mailinglist.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | send |
| **Feature** | question |

> **Canonical:** The system shall send question.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5481
  - No strong signals; deferring to upstream priority

**REQ-005.6:** Acknowledgment: I have added the address to the user mailing list.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | added |
| **Feature** | address |

> **Canonical:** The system shall added address.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5123
  - No strong signals; deferring to upstream priority

**REQ-005.7:** It says Authorized Users Only Only authorized users can proceed in this area.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Authorized Users |

> **Canonical:** The system shall Authorized Users.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6001
  - No strong signals; deferring to upstream priority

**REQ-005.8:** You can use the form below to send a request to the administrators.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | use |
| **Feature** | form |

> **Canonical:** The system shall use form.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5973
  - No strong signals; deferring to upstream priority

**REQ-005.9:** Hi [vassilz], To be able to post directly on nabble forum, you need to register first.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | post |
| **Feature** | directly |

> **Canonical:** The system shall post directly.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5564
  - High importance due to mandatory requirement ('need') (+1)
  - Arbitration override to HIGH: Business-critical feature: register; Moderate mandatory language: 'need'

**REQ-005.10:** You should be able to find the Register link from the top-right of that nabble page.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | find |
| **Feature** | Register link |

> **Canonical:** The system shall find Register link.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5530
  - Medium importance due to expected requirement ('should') (+0.5)
  - Arbitration override to HIGH: Business-critical feature: register; Moderate mandatory language: 'should'

**REQ-005.11:** And if you subscribe the karaf user maillinglist already, you should be able to receive email as well, and you can actually reply the email directly.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | receive |
| **Feature** | email |

> **Canonical:** The system shall receive email.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5945
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-005.12:** And your reply will be availble from nabble forum as well.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Quality** | availble |

> **Canonical:** The system shall with availble requirements.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5056
  - Specifies essential quality attributes: 'availble' (+1)
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-013: Clearing Cache Pool

**Priority:** 🔴 HIGH
**Summary:** cache pool is cleared on every login via the initialize method 2 . the problem is to evict cache .
**Analysis:** Cluster 'Clearing Cache Pool' contains 4 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-013.1:** Cache is cleared on every login via the initialize method 2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.6199
  - Business-critical feature: login, cache
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-013.2:** I'm only clearing cache pool on Activator stop, not on start.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | clearing |
| **Feature** | cache pool |

> **Canonical:** The system shall clearing cache pool.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5270
  - Business-critical feature: cache
  - Cluster consistency: 2/3 siblings have higher priority — consider alignment
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-013.3:** The problem is to evict cache.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | evict |

> **Canonical:** The system shall evict.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5814
  - User pain point identified showing negative sentiment: 'problem' (+4)

**REQ-013.4:** But cache can be cleared for all users, not only for changed one, so it's suboptimal.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | all users |
| **Feature** | cleared |

> **Canonical:** all users shall cleared.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5798
  - Business-critical feature: cache
  - High user impact: 'all users'
  - Cluster consistency: 3/3 siblings have higher priority — consider alignment
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'HIGH'

---

## REQ-015: Upgrade Karaf Version

**Priority:** 🔴 HIGH
**Summary:** the karaf version has PAX logging >=1.11.11 or >=2.0.14 . it is taking the default version of PAX (1.11.6)
**Analysis:** Cluster 'Upgrade Karaf Version' contains 7 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-015.1:** Upgrade to Pax Logging 1.11.12.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5322
  - No strong signals; deferring to upstream priority

**REQ-015.2:** [KARAF-7301] Upgrade to Pax Logging 1.11.12.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5273
  - No strong signals; deferring to upstream priority

**REQ-015.3:** Upgrade to Pax Logging 1.11.15.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5344
  - No strong signals; deferring to upstream priority

**REQ-015.4:** Upgrade to Pax URL 2.6.16.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5299
  - No strong signals; deferring to upstream priority

**REQ-015.5:** I need to upgrade the karaf version from 4.2.9 to the version which has PAX logging >=1.11.11 or >=2.0.14.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | upgrade |
| **Feature** | karaf version |

> **Canonical:** The system shall upgrade karaf version.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5916
  - High importance due to mandatory requirement ('need') (+1)

**REQ-015.6:** Dear [jbonofre] As the goal is to solve the log4j vulnerability it also would fit if we can just update the PAX-version inside our existing KARAF version which is 4.2.9.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | PAX-version |
| **Constraint** | if we can just update |

> **Canonical:** The system shall PAX-version if we can just update.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5564
  - High risk impact word detected: 'vulnerability' (+4)
  - Arbitration override to HIGH: Business-critical feature: vulnerability; Failure/blocking scenario: 'vulnerability'

**REQ-015.7:** We tried updating maven dependencies for pax and log4j2 - but its not working as karaf bundles the Pax and logging internally and it is taking the default version of PAX (1.11.6) Do you see an easy way to update the pax logging without updating karaf?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | update |
| **Feature** | pax logging |

> **Canonical:** The system shall update pax logging.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5285
  - Failure/blocking scenario: 'not working'
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

---

## REQ-019: Using Upgrade

**Priority:** 🔴 HIGH
**Summary:** commons-io 2.10.0 will be released soon with the fix on the OSGi headers . influxDB appender doesn't start correctly due to missing private packages: .
**Analysis:** Cluster 'Using Upgrade' contains 36 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-019.1:** Upgrade to commons-lang3 3.14.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | commons |

> **Canonical:** The system shall commons.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5207
  - Highly requested feature ('commons' mentioned in 34/646 items) (+3)

**REQ-019.2:** KARAF-7788: Upgrade to commons-lang3 3.14.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5190
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-019.3:** I am using dependency common-lang3 in my pom and also i have it installed as a bundle.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | lang3 |
| **Action** | using |
| **Feature** | dependency common- |

> **Canonical:** lang3 shall using dependency common-.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5451
  - No strong signals; deferring to upstream priority

**REQ-019.4:** Upgrade sling-commons-johnzon to 1.2.14.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Upgrade |
| **Feature** | sling |

> **Canonical:** The system shall Upgrade sling.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5212
  - No strong signals; deferring to upstream priority

**REQ-019.5:** Upgrade to commons-pool2 2.9.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | pool2 2.9.0 |

> **Canonical:** pool2 2.9.0 shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5254
  - No strong signals; deferring to upstream priority

**REQ-019.6:** [KARAF-7272] Upgrade to commons-pool2 2.9.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5240
  - No strong signals; deferring to upstream priority

**REQ-019.7:** Upgrade to commons-compress 1.26.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | compress 1.26.1 |

> **Canonical:** The system shall compress 1.26.1.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5157
  - No strong signals; deferring to upstream priority

**REQ-019.8:** KARAF-7811: Upgrade to commons-compress 1.26.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5154
  - No strong signals; deferring to upstream priority

**REQ-019.9:** Upgrade to commons-logging 1.3.4.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | commons |

> **Canonical:** The system shall commons.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5317
  - Highly requested feature ('commons' mentioned in 34/646 items) (+3)

**REQ-019.10:** KARAF-7865: Upgrade to commons-logging 1.3.4.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5293
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-019.11:** Upgrade to commons-io 2.10.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | commons |

> **Canonical:** The system shall commons.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5287
  - Highly requested feature ('commons' mentioned in 34/646 items) (+3)

**REQ-019.12:** commons-io needs a new import which actually should be optional (com.sun.nio).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | io |
| **Feature** | new import |

> **Canonical:** io shall new import.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6023
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-019.13:** commons-io 2.10.0 will be released soon with the fix on the OSGi headers.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5609
  - High importance due to mandatory requirement ('will') (+1)

**REQ-019.14:** [KARAF-7167] Upgrade to commons-io 2.10.0-SNAPSHOT.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5101
  - No strong signals; deferring to upstream priority

**REQ-019.15:** [KARAF-7167] Upgrade to commons-io 2.10.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5225
  - No strong signals; deferring to upstream priority

**REQ-019.16:** Upgrade to Apache Commons FileUpload 1.5.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Apache Commons |

> **Canonical:** The system shall Apache Commons.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5306
  - No strong signals; deferring to upstream priority

**REQ-019.17:** Please upgrade to Apache Commons FileUpload 1.5, because of CVE-2023-24998.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5175
  - Business-critical feature: CVE-2023-24998
  - Failure/blocking scenario: 'CVE-2023-24998'
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Sanity check: urgent + business-critical combination should be HIGH priority
  - Semantic layer said 'LOW' but final arbitration overrides to 'HIGH'

**REQ-019.18:** InfluxDB appender doesn't start correctly.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | appender |

> **Canonical:** appender shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5474
  - Failure/blocking scenario: 'doesn't start'
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-019.19:** InfluxDB appender doesn't start correctly due to missing private packages:.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | appender |
| **Action** | start |

> **Canonical:** appender shall start.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5546
  - User pain point identified showing negative sentiment: 'missing' (+4)

**REQ-019.20:** [KARAF-7127] Fix influxdb appender headers.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Fix influxdb appender headers |

> **Canonical:** The system shall Fix influxdb appender headers.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5526
  - No strong signals; deferring to upstream priority

**REQ-019.21:** Upgrade to commons-lang 3.13.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | commons |

> **Canonical:** The system shall commons.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5238
  - Highly requested feature ('commons' mentioned in 34/646 items) (+3)

**REQ-019.22:** KARAF-7743: Upgrade to commons-lang 3.13.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5176
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-019.23:** Stepup to use latest commons-fileupload.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | use |
| **Feature** | latest commons |

> **Canonical:** The system shall use latest commons.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5447
  - No strong signals; deferring to upstream priority

**REQ-019.24:** Upgrade to commons-lang3 3.17.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | commons |

> **Canonical:** The system shall commons.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5220
  - Highly requested feature ('commons' mentioned in 34/646 items) (+3)

**REQ-019.25:** KARAF-7868: Upgrade to commons-lang3 3.17.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5202
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-019.26:** Upgrade to commons-compress 1.27.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | compress 1.27.1 |

> **Canonical:** The system shall compress 1.27.1.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5152
  - No strong signals; deferring to upstream priority

**REQ-019.27:** KARAF-7867: Upgrade to commons-compress 1.27.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5069
  - No strong signals; deferring to upstream priority

**REQ-019.28:** Upgrade to sling commons johnzon 1.2.14.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | sling commons |

> **Canonical:** The system shall sling commons.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5087
  - No strong signals; deferring to upstream priority

**REQ-019.29:** Upgrade to Common-IO 2.18.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5312
  - No strong signals; deferring to upstream priority

**REQ-019.30:** [KARAF-7885] Upgrade to Common-IO 2.18.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5308
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-019.31:** KARAF-7885: Upgrade to commons-io 2.18.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5287
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-019.32:** [KARAF-7885] Use version properties for Commons-IO and feature.xml.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Use |
| **Feature** | version properties |

> **Canonical:** The system shall Use version properties.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5652
  - No strong signals; deferring to upstream priority

**REQ-019.33:** Upgrade to xmlunit 1.6.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5284
  - No strong signals; deferring to upstream priority

**REQ-019.34:** [KARAF-7478] Upgrade to xmlunit 1.6.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5252
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-019.35:** Upgrade to commons-io 2.19.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | commons |

> **Canonical:** The system shall commons.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5292
  - Highly requested feature ('commons' mentioned in 34/646 items) (+3)

**REQ-019.36:** KARAF-7958: Upgrade to commons-io 2.19.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5266
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

---

## REQ-021: If I Run Unit Test Available

**Priority:** 🔴 HIGH
**Summary:** camel java project is upgraded from camel-core 2.22.0 to 3.22.3 . java11 from java8 is upgraded to the latest camel version (3.10.0) but file monitoring works .
**Analysis:** Cluster 'If I Run Unit Test Available' contains 23 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-021.1:** Hi, I am upgrading my camel java project from camel-core 2.22.0 to 3.22.3 and also upgraded to java11 from java8.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | upgrading |

> **Canonical:** The system shall upgrading.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5356
  - No strong signals; deferring to upstream priority

**REQ-021.2:** Unable to consume from Kafka topic using Karaf 4.3.1 with Camel 3.7.4.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | consume |

> **Canonical:** The system shall consume.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5266
  - No strong signals; deferring to upstream priority

**REQ-021.3:** Hello i have a very basic camel route (trying to consume and log Kafka topic message): If i run unit test on this route i see topics message, but when i deploy this bundle i don't get any message from my topic and there is no error Karaf just show me this logs: I do some tests and i see that even if i provide wrong username or password nothing happen (only when running on Karaf) it's look like it's not really connected to Kafka.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | If i run unit test |
| **Constraint** | when i deploy this bundle i don't get any message |
| **Constraint** | when running on Karaf) it's |

> **Canonical:** The system shall If i run unit test when i deploy this bundle i don't get any message, when running on Karaf) it's.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5408
  - User pain point identified showing negative sentiment: 'error' (+4)

**REQ-021.4:** Ok so after being completely blocked for two days i finally found that is camel bug is resolved by using the latest camel version (3.10.0)...

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5137
  - User pain point identified showing negative sentiment: 'bug' (+4)

**REQ-021.5:** I did perform similar tests with older versions (Karaf 4.2.9 and Camel 3.4.4), there the file monitoring works.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | perform |
| **Feature** | similar tests |

> **Canonical:** The system shall perform similar tests.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5580
  - Business-critical feature: monitoring
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-021.6:** We'd like to progress to upgrade our Karaf/Camel containers but file monitoring is of course essential here.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | progress |

> **Canonical:** The system shall progress.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5462
  - Elevated priority due to urgency keyword: 'essential' (+3)
  - Arbitration override to HIGH: Business-critical feature: monitoring; Strong mandatory language: 'essential'

**REQ-021.7:** With 4.4.1-SNAPSHOT, I did the following test: I started a karaf runtime locally, adding camel-blueprint and route.xml in the deploy folder (the route.xml is a simple blueprint route with timer from and log the body) I stopped the runtime, and package the folder as tar.gz I created a docker image Karaf regular build.sh and Dockerfile ( I started the docker container with docker run --name test mytestimage I can see the camel route execution in the log: I updated the route.xml directly in the container with docker exec -it test /bin/bash and I change the route in /opt/apache-karaf/deploy/route.xml (changing the body constant for instance) I can see in the docker container log: So, I'm not able to reproduce your issue: the route.xml update works fine (fileinstall detects the change and flush the route reload).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | reproduce |
| **Feature** | camel route execution |

> **Canonical:** The system shall reproduce camel route execution.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5637
  - User pain point identified showing negative sentiment: 'issue' (+4)

**REQ-021.8:** [jbonofre] when I'm using the pre-built official image and adding camel-blueprint inside the container, the deployment works.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | when I'm using the pre-built official image |

> **Canonical:** The system shall when I'm using the pre-built official image.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5493
  - Business-critical feature: deployment
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-021.9:** I started a karaf runtime locally, adding camel-blueprint and route.xml in the deploy folder (the route.xml is a simple blueprint route with timer from and log the body) I stopped the runtime, and package the folder as tar.gz.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5630
  - No strong signals; deferring to upstream priority

**REQ-021.10:** [jbonofre] could you provide me the exact commands for these steps you did I started a karaf runtime locally, adding camel-blueprint and route.xml in the deploy folder (the route.xml is a simple blueprint route with timer from and log the body) I stopped the runtime, and package the folder as tar.gz I created a docker image Karaf regular build.sh and Dockerfile ( ) Many thanks in advance.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | me |
| **Action** | provide |

> **Canonical:** me shall provide.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5615
  - Weak/optional language: 'could'

**REQ-021.11:** Karaf Jakarta 10 / CXF 4 / Camel 4 plans.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5136
  - No strong signals; deferring to upstream priority

**REQ-021.12:** For some time I am trying to find out what is the plan for Karaf CXF 4 and Camel 4 support.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | find out what is |

> **Canonical:** The system shall find out what is.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5165
  - No strong signals; deferring to upstream priority

**REQ-021.13:** However CXF-8723 does suggest this might be dependant on Karaf (for which reason OSGi support was apparently completely removed in CXF4 in CXF-8879) Also seen in Camel 4 release jiras/notes somewhere, that Camel community now refers to Karaf as "Legacy" platform.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5516
  - Weak/optional language: 'might'

**REQ-021.14:** As you can see on the camel dev mailing list, I started to rework camel-karaf to support camel 4 in Karaf.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | mailing list |

> **Canonical:** The system shall mailing list.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5188
  - No strong signals; deferring to upstream priority

**REQ-021.15:** [jbonofre] We are looking into Karaf CXF 4 and Camel 4 but can't get it to work.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5148
  - No strong signals; deferring to upstream priority

**REQ-021.16:** (see: With few tweaks, Karaf 4.4.2-SNAPSHOT works well with the above dependencies, with few restrictions: I've generally upgraded Servlet API jar/bundle used by Karaf to version 4 StandardFeaturesTest.installAriesBlueprintWebFeature and RestExampleTest.testWhiteboard need a compatibility bundle for Servlet API, so javax.servlet package is exported with version 3.1.0 (for blueprint.web and aries.jaxrs bundles) CamelExampleTest needs some polish, because I see that asm 5.0.4 bundle is installed from Camel features and it doesn't work with JDK17 PaxCdiFeaturesTest should be removed (IMO), because Pax CDI is no longer maintained - Pax Web works well with Aries CDI I've changed all <javase> elements of karaf-maven-plugin configuration to <javase>11</javase> WebSocketExampleTest no longer works, as it uses org.eclipse.jetty.websocket.api.annotations.WebSocket and org.eclipse.jetty.websocket.servlet.WebSocketServlet which are not available in Jetty 10 - however Pax Web 8+ itself fully works with JSR356 compatible web sockets (using ServletContainerInitializers for Jetty, Tomcat and Undertow).

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Quality** | available |

> **Canonical:** The system shall with available requirements.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5759
  - Specifies essential quality attributes: 'available' (+1)
  - High importance due to mandatory requirement ('need') (+1)

**REQ-021.17:** Duplicate metric names when using JMX collector and camel routes.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Duplicate |
| **Feature** | metric names |
| **Constraint** | when using JMX collector and camel routes |

> **Canonical:** The system shall Duplicate metric names when using JMX collector and camel routes.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5263
  - No strong signals; deferring to upstream priority

**REQ-021.18:** When I'm trying to collect Camel metrics from multiple routes, I'm adding something like this: object.name.routes=org.apache.camel:context=camelContext,type=routes,name= to org.apache.karaf.decanter.collector.jmx-local.cfg.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | collect |
| **Feature** | Camel metrics |

> **Canonical:** The system shall collect Camel metrics.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5326
  - No strong signals; deferring to upstream priority

**REQ-021.19:** As a result I expect to see at least one metric for every route in Prometeus.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5240
  - Medium importance due to expected requirement ('expect') (+0.5)

**REQ-021.20:** But only one metric is added, because all MBeans for routes have the same property name, like Counter, so I have exception in PropemeteusServlet on code line: gauge = Gauge.build().name(convertedProperty).help(property + "." + entry.getKey()).register(); Error message tells that gauge with this name is already registered.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5566
  - User pain point identified showing negative sentiment: 'error' (+4)

**REQ-021.21:** Make the inclusion of camel history configurable.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | inclusion of camel history |
| **Constraint** | configurable |

> **Canonical:** The system shall inclusion of camel history configurable.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5333
  - No strong signals; deferring to upstream priority

**REQ-021.22:** This distribution will include Camel, ActiveMQ, etc, as an alternative to ServiceMix assembly.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | include |
| **Feature** | Camel |

> **Canonical:** The system shall include Camel.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.6111
  - High importance due to mandatory requirement ('will') (+1)
  - Repeatedly requested feature ('Camel' mentioned in 21/646 items) (+1)

**REQ-021.23:** Related to that (as mentioned in the Camel mailing list), I'm working on camel-karaf to support Camel 4 in Karaf 4.5.x.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | camel- |

> **Canonical:** The system shall camel-.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5183
  - No strong signals; deferring to upstream priority

---

## REQ-032: Add Ssh Terminal Client

**Priority:** 🔴 HIGH
**Summary:** add JAAS Subject to Karaf shell session . we can use a ssh terminal client to enable/disable a specific shell command .
**Analysis:** Cluster 'Add Ssh Terminal Client' contains 8 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-032.1:** Consistent JAAS API usage across Karaf.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5664
  - No strong signals; deferring to upstream priority

**REQ-032.2:** I use the ssh terminal client on MacOS.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | use |
| **Feature** | ssh terminal client |

> **Canonical:** The system shall use ssh terminal client.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5479
  - No strong signals; deferring to upstream priority

**REQ-032.3:** Hi FYI, to enable/disable a specific shell command for a specific user, in Karaf we can use ACL configuration file(RBAC) to achieve this goal.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | use |
| **Feature** | ACL configuration file(RBAC) |

> **Canonical:** The system shall use ACL configuration file(RBAC).

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5994
  - Business-critical feature: rbac
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-032.4:** Add JAAS Subject to Karaf shell session.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Add |

> **Canonical:** The system shall Add.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5649
  - Business-critical feature: session
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-032.5:** We need to stick the JAAS Subject on the Karaf Shell Session to allow commands and other utilities the ability to get the current logged in user.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | stick |
| **Feature** | JAAS Subject |

> **Canonical:** The system shall stick JAAS Subject.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.6259
  - High importance due to mandatory requirement ('need') (+1)
  - Arbitration override to HIGH: Business-critical feature: session; Moderate mandatory language: 'need'

**REQ-032.6:** karaf/shell/console ShellUtil:.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5009
  - No strong signals; deferring to upstream priority

**REQ-032.7:** shell/ssh/src/main/java/org/apache/karaf/shell/ssh/ShellFactoryImpl.java: for (Map.Entry<String, String> e : environment.getEnv().entrySet()) { shell.put(e.getKey(), e.getValue()); } + shell.put(Subject.class.getName(), subject); Review Comment: Is it not potentially a security "issue" ?

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5566
  - User pain point identified showing negative sentiment: 'issue' (+4)

**REQ-032.8:** [KARAF-7805] Add JAAS Subject to SSH shell session.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | JAAS |
| **Action** | Add |

> **Canonical:** JAAS shall Add.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5632
  - Business-critical feature: session
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

---

## REQ-034: Fix Warnings

**Priority:** 🔴 HIGH
**Summary:** Equinox 3.17.100 should fix warnings when starting Karaf 4.3.6 with Java 17 . Java 8 provides jdk.net, which provides access to, potentially platform-specific, Karaf should expose this package if it is available .
**Analysis:** Cluster 'Fix Warnings' contains 11 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-034.1:** Equinox 3.17.100 should fix warnings when starting Karaf with Java 17.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | fix |
| **Feature** | warnings |
| **Constraint** | when starting Karaf with Java 17 |

> **Canonical:** The system shall fix warnings when starting Karaf with Java 17.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6210
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-034.2:** See: When launching Karaf 4.3.6 with Java 17 the following warning currently shows:.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | When launching Karaf 4.3.6 |

> **Canonical:** The system shall When launching Karaf 4.3.6.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5379
  - No strong signals; deferring to upstream priority

**REQ-034.3:** Seamless transition for Karaf users across JDKs, unless the starting supported LTS version is JDK 21 2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | Karaf users |

> **Canonical:** Karaf users shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5833
  - No strong signals; deferring to upstream priority

**REQ-034.4:** Java 8 provides jdk.net, which provides access to, potentially platform-specific, Karaf should expose this package if it is available.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | expose |
| **Constraint** | if it is available |

> **Canonical:** The system shall expose if it is available.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6173
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-034.5:** Require Java 11 to build karaf.git.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Require |
| **Feature** | Java 11 |

> **Canonical:** The system shall Require Java 11.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5677
  - High importance due to mandatory requirement ('require') (+1)

**REQ-034.6:** karaf.git effectively requires Java 11 to build.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | Java 11 |

> **Canonical:** Java 11 shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5791
  - No strong signals; deferring to upstream priority

**REQ-034.7:** Configuration: Java Version: JDK 11 Karaf Version: 4.3.1 etc/system properties is configured as follows: java.security.policy==${karaf.etc}/all.policy org.osgi.framework.security=osgi When using Equinox as framework I get this error: ERROR [CM Configuration Updater (Update: pid=org.ops4j.pax.logging)] Unexpected problem calling configuration plugin [org.osgi.service.cm.ConfigurationPlugin, id=108, bundle=26/mvn:org.apache.karaf.config/org.apache.karaf.config.core/4.3.1] java.security.AccessControlException: access denied ("java.lang.RuntimePermission" "getenv.ORGOPS4JPAXLOGGINGCOLORDEBUG") When using Felix as framework I get this one: [CM Configuration Updater (Update: pid=org.ops4j.pax.logging)] Unexpected problem calling configuration plugin [org.osgi.service.cm.ConfigurationPlugin, id=31, bundle=26/mvn:org.apache.karaf.config/org.apache.karaf.config.core/4.3.1]java.security.AccessControlException: access denied ("java.lang.RuntimePermission" "getenv.ORGOPS4JPAXLOGGINGCOLORDEBUG") at java.security.AccessControlContext.checkPermission(AccessControlContext.java:472) [?:?] Please note, that such configuration is well working with Karaf 4.1.0 and I get this error when upgrading to Karaf 4.3.1.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | When using Equinox as framework I get |
| **Constraint** | When using Felix as framework I get this one |
| **Constraint** | when upgrading to Karaf 4.3.1 |

> **Canonical:** The system shall When using Equinox as framework I get, When using Felix as framework I get this one, when upgrading to Karaf 4.3.1.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5794
  - User pain point identified showing negative sentiment: 'error, problem' (+4)
  - Arbitration override to HIGH: Business-critical feature: accesscontrolexception; Failure/blocking scenario: 'AccessControlException'

**REQ-034.8:** KARAF-7929: populate the JVM version in bin/client.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | populate |
| **Feature** | JVM version |

> **Canonical:** The system shall populate JVM version.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5655
  - No strong signals; deferring to upstream priority

**REQ-034.9:** Attempting to use JDK11-specific features with the updated plugin and Karaf-4.3.7 ends up with: This indicates that Karaf's jre.properties are incomplete at least for Java 11+.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | use |
| **Feature** | JDK11-specific features |

> **Canonical:** The system shall use JDK11-specific features.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5613
  - No strong signals; deferring to upstream priority

**REQ-034.10:** karaf version - 4.3.5 and 4.3.6 java version - openjdk 11.0.13 - (2021-10-19).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5300
  - No strong signals; deferring to upstream priority

**REQ-034.11:** Tested with Karaf 4.3.5/JDK11, no problem, no exception in the log.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5448
  - User pain point identified showing negative sentiment: 'problem' (+4)

---

## REQ-036: Execute Use Of It

**Priority:** 🔴 HIGH
**Summary:** this throws exception while executing the above command list . there is just one invocation and database connection is not established .
**Analysis:** Cluster 'Execute Use Of It' contains 8 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-036.1:** MS SQL driver is making use of it if package is available:.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | use of it |
| **Constraint** | if package is available |

> **Canonical:** The system shall use of it if package is available.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5763
  - No strong signals; deferring to upstream priority

**REQ-036.2:** Status check has SocketException.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5710
  - No strong signals; deferring to upstream priority

**REQ-036.3:** Once connection done, we are trying to execute following command list | grep -i <bundleName>.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | execute |
| **Feature** | following command list |

> **Canonical:** The system shall execute following command list.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5852
  - No strong signals; deferring to upstream priority

**REQ-036.4:** Below are the exceptions from 4.2.15 : This throws exception while executing the above command saying 'connection is reset'.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5728
  - No strong signals; deferring to upstream priority

**REQ-036.5:** Hibernate Core 5.4.32.Final issue resulting in no database connection.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Core |

> **Canonical:** The system shall Core.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5608
  - User pain point identified showing negative sentiment: 'issue' (+4)
  - Arbitration override to HIGH: Business-critical feature: database; Failure/blocking scenario: 'no database connection'

**REQ-036.6:** But there seems some issue in fetching the database connection.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5235
  - User pain point identified showing negative sentiment: 'issue' (+4)

**REQ-036.7:** In 4.2.14, there is just one invocation and database connection is not established.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5775
  - Business-critical feature: database
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-036.8:** Don't you have a connection issue (network or permission) to connect to your SQL server ?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | connection issue (network |

> **Canonical:** The system shall connection issue (network.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5404
  - User pain point identified showing negative sentiment: 'issue' (+4)

---

## REQ-042: Exception

**Priority:** 🔴 HIGH
**Summary:** KARAF-7691 Prevent exception on status check by terminating ShutdownSocketThread loop before socket closes .
**Analysis:** Cluster 'Exception' contains 4 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-042.1:** Calling a status check logs the following as well This seems to be caused by a socket being opened to check if it can connect to the shutdown port and then immediately being closed without a proper shutdown signal.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | if it can connect to the shutdown port |

> **Canonical:** The system shall if it can connect to the shutdown port.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5969
  - Elevated priority due to urgency keyword: 'immediately' (+3)

**REQ-042.2:** KARAF-7691 Prevent exception on status check by terminating ShutdownSocketThread loop before socket closes.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | exception |
| **Constraint** | before socket closes |

> **Canonical:** The system shall exception before socket closes.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6075
  - No strong signals; deferring to upstream priority

**REQ-042.3:** Exception with 4.3.6 - Renci.SshNet.Common.SshAuthenticationException: Permission denied (password).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5561
  - Business-critical feature: password, permission
  - Failure/blocking scenario: 'Permission denied'
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Sanity check: urgent + business-critical combination should be HIGH priority
  - Semantic layer said 'LOW' but final arbitration overrides to 'HIGH'

**REQ-042.4:** Renci.SshNet.Common.SshConnectionException: An established connection was aborted by the server.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5682
  - Cluster consistency: 2/3 siblings have higher priority — consider alignment

---

## REQ-007: Start Login Operations

**Priority:** 🔴 HIGH
**Summary:** places that perform login operations using LoginContext will need to by modified to set the readOnly flag via subject.setReadOnly(): ref: Deprecation: ref . Note, modules could call .destroy() on the session, but I think that's ok since they'd be invalidating their own Subject instance .
**Analysis:** Cluster 'Start Login Operations' contains 5 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-007.1:** Places like here will need to by modified to set the readOnly flag: ref: Deprecation: ref:.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5722
  - High importance due to mandatory requirement ('need, will') (+1)

**REQ-007.2:** Places that perform login operations using LoginContext will need to by modified to set the readOnly flag via subject.setReadOnly(): ref: Deprecation: ref:.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | login operations |

> **Canonical:** The system shall login operations.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.6092
  - High importance due to mandatory requirement ('need, will') (+1)
  - Arbitration override to HIGH: Business-critical feature: login; Moderate mandatory language: 'need'

**REQ-007.3:** Places that perform login operations using LoginContext will need to by modified to set the readOnly flag via subject.setReadOnly(): ref: Deprecation: ref: EDIT: Note, modules could call .destroy() on the session, but I think that's ok since they'd be invalidating their own Subject instance and any other access to that Subject instance should simply start failing due to permissions.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | login operations |

> **Canonical:** The system shall login operations.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.6331
  - High importance due to mandatory requirement ('need, will') (+1)
  - Arbitration override to HIGH: Business-critical feature: session, login; Moderate mandatory language: 'need, should'

**REQ-007.4:** Places that perform login operations using LoginContext will need to by modified to set the readOnly flag via subject.setReadOnly(): ref: Deprecation: ref: EDIT: Note, modules could call .destroy() on the session's Subject instance, but I think that's ok since they'd be invalidating their own Subject instance and any other access to that Subject instance should simply start failing due to permissions.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | start |
| **Feature** | login operations |

> **Canonical:** The system shall start login operations.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.6366
  - High importance due to mandatory requirement ('need, will') (+1)
  - Arbitration override to HIGH: Business-critical feature: session, login; Moderate mandatory language: 'need, should'

**REQ-007.5:** Places that perform login operations using LoginContext will need to by modified to set the readOnly flag via subject.setReadOnly(): ref: Deprecation: ref: ref:.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | login operations |

> **Canonical:** The system shall login operations.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.6099
  - High importance due to mandatory requirement ('need, will') (+1)
  - Arbitration override to HIGH: Business-critical feature: login; Moderate mandatory language: 'need'

---

## REQ-014: Thread Pile Up

**Priority:** 🔴 HIGH
**Summary:** LDAPLoginModule needs thread synchronization fixes to not rely on method-sync and class-level static cache field . Caches may pile up when repeatedly deployed via blueprint (since no Activator)
**Analysis:** Cluster 'Thread Pile Up' contains 10 requirement(s) grouped by semantic similarity. Cluster priority: HIGH. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-014.1:** LDAP login module cache fixes.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | login module |

> **Canonical:** The system shall login module.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5922
  - Business-critical feature: login, cache
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-014.2:** LDAPLoginModule needs thread synchronization fixes to not rely on method-sync and class-level static cache field.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | thread |
| **Feature** | synchronization fixes |

> **Canonical:** The system shall thread synchronization fixes.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.6331
  - Business-critical feature: cache
  - Moderate mandatory language: 'needs'
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'HIGH'

**REQ-014.3:** URL: - Move initial cache clear to the Activator - Add metrics to the LDAPCache object - Fix unit test to not disable cache - Update unit test to verify metrics counts and caching are working NOTE: Caches may pile up when deployed via blueprint.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | pile up |
| **Constraint** | when deployed via blueprint |

> **Canonical:** The system shall pile up when deployed via blueprint.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.6495
  - Business-critical feature: cache
  - Weak/optional language: 'may'
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-014.4:** URL: - Move initial cache clear to the Activator - Add metrics to the LDAPCache object - Fix unit test to not disable cache - Update unit test to verify metrics counts and caching are working NOTE: Caches may pile up when repeatedly deployed via blueprint (since no Activator).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | pile up |
| **Constraint** | when repeatedly deployed via blueprint (since no Activator) |

> **Canonical:** The system shall pile up when repeatedly deployed via blueprint (since no Activator).

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.6418
  - Business-critical feature: cache
  - Weak/optional language: 'may'
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-014.5:** @mattrpav I also modified LDAPCache behaviour on my own.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | modified |
| **Feature** | LDAPCache behaviour |

> **Canonical:** The system shall modified LDAPCache behaviour.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5196
  - No strong signals; deferring to upstream priority

**REQ-014.6:** OpenLDAP does not provide support for this.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | provide |
| **Feature** | support for this |

> **Canonical:** The system shall provide support for this.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5401
  - No strong signals; deferring to upstream priority

**REQ-014.7:** Anyway, LDAPCache "static" field with caches is a pain in ass.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | static" field |

> **Canonical:** The system shall static" field.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5334
  - No strong signals; deferring to upstream priority

**REQ-014.8:** If the LDAP server changes (connect-disconnect), it is not safe to presume the data will be the same.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6283
  - High importance due to mandatory requirement ('will') (+1)

**REQ-014.9:** [KARAF-7671] Fix LDAP cache handling so it does not reset on every login attempt (#1945) - Add metrics to the LDAPCache object - Fix unit test to not disable cache - Update unit test to verify metrics counts and caching are working.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.6078
  - Business-critical feature: login, cache
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-014.10:** [KARAF-7671] Fix LDAP cache handling so it does not reset on every login attempt (#2071) - Add metrics to the LDAPCache object - Fix unit test to not disable cache - Update unit test to verify metrics counts and caching are working Co-authored-by: Matt Pavlovich.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5649
  - Business-critical feature: login, cache
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

---

## REQ-092: Cluster 92

**Priority:** 🔴 HIGH
**Summary:** Key authentication doesn't work with ecdsa keys.
**Analysis:** Cluster 'Cluster 92' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: HIGH.

### Requirements

**REQ-092.1:** Key authentication doesn't work with ecdsa keys.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5815
  - Business-critical feature: authentication
  - Failure/blocking scenario: 'doesn't work'
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Sanity check: urgent + business-critical combination should be HIGH priority
  - Semantic layer said 'LOW' but final arbitration overrides to 'HIGH'

---

## REQ-093: Cluster 93

**Priority:** 🔴 HIGH
**Summary:** Key based authentication isn't working anymore.
**Analysis:** Cluster 'Cluster 93' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: HIGH.

### Requirements

**REQ-093.1:** Key based authentication isn't working anymore.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5347
  - Business-critical feature: authentication
  - Failure/blocking scenario: 'isn't working'
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Sanity check: urgent + business-critical combination should be HIGH priority
  - Semantic layer said 'LOW' but final arbitration overrides to 'HIGH'

---

## REQ-111: Cluster 111

**Priority:** 🔴 HIGH
**Summary:** @globalbus the cache needs to be cleared on any config change, data change and connection status change.
**Analysis:** Cluster 'Cluster 111' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: HIGH.

### Requirements

**REQ-111.1:** @globalbus the cache needs to be cleared on any config change, data change and connection status change.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | cleared |

> **Canonical:** The system shall cleared.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.6570
  - Business-critical feature: cache
  - Moderate mandatory language: 'needs'
  - High user impact: 'global'
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'HIGH'

---

## REQ-155: Cluster 155

**Priority:** 🔴 HIGH
**Summary:** AccessControlException after enable framework-security.
**Analysis:** Cluster 'Cluster 155' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: HIGH.

### Requirements

**REQ-155.1:** AccessControlException after enable framework-security.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | after enable framework-security |

> **Canonical:** The system shall after enable framework-security.

**Priority: HIGH** | Uncalibrated Classifier Score: 0.5792
  - Business-critical feature: accesscontrolexception
  - Failure/blocking scenario: 'AccessControlException'
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Sanity check: urgent + business-critical combination should be HIGH priority
  - Semantic layer said 'LOW' but final arbitration overrides to 'HIGH'

---

## REQ-001: Upgrade

**Priority:** 🟡 MEDIUM
**Summary:** [KARAF-7216] Upgrade to lucene 8.9.0 . upgrade to 9.5.0 .
**Analysis:** Cluster 'Upgrade' contains 6 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-001.1:** Upgrade to lucene 8.11.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5330
  - No strong signals; deferring to upstream priority

**REQ-001.2:** [KARAF-7346] Upgrade to lucene 8.11.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5108
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-001.3:** Upgrade to lucene 8.9.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5332
  - No strong signals; deferring to upstream priority

**REQ-001.4:** [KARAF-7216] Upgrade to lucene 8.9.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5293
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-001.5:** Upgrade to lucene 9.5.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5284
  - No strong signals; deferring to upstream priority

**REQ-001.6:** [KARAF-7664] Upgrade to lucene 9.5.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5274
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

---

## REQ-003: Upgrade

**Priority:** 🟡 MEDIUM
**Summary:** [KARAF-7140] Upgrade to easymock 5.0.1 . KARAF-7863: Upgrade to simplemock 4.4.0 .
**Analysis:** Cluster 'Upgrade' contains 6 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-003.1:** Upgrade to easymock 4.3.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5310
  - No strong signals; deferring to upstream priority

**REQ-003.2:** [KARAF-7140] Upgrade to easymock 4.3.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5220
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-003.3:** Upgrade to easymock 5.0.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5291
  - No strong signals; deferring to upstream priority

**REQ-003.4:** [KARAF-7411] Upgrade to easymock 5.0.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5346
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-003.5:** Upgrade to easymock 5.4.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5297
  - No strong signals; deferring to upstream priority

**REQ-003.6:** KARAF-7863: Upgrade to easymock 5.4.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5343
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

---

## REQ-004: Provide Upgrade

**Priority:** 🟡 MEDIUM
**Summary:** KARAF-7139: Upgrade to Spring 5.3.6 . WebContainer NullPointerException on deploying Spring Boot WAR sample application .
**Analysis:** Cluster 'Provide Upgrade' contains 18 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-004.1:** Upgrade to Spring 5.3.6.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5263
  - No strong signals; deferring to upstream priority

**REQ-004.2:** [KARAF-7139] Upgrade to Spring 5.3.6.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5086
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-004.3:** WebContainer NullPointerException on deploying Spring Boot WAR sample application.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5480
  - No strong signals; deferring to upstream priority

**REQ-004.4:** I download the Spring Booot sample from and mvn install it .

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | download |
| **Feature** | Spring Booot sample |

> **Canonical:** The system shall download Spring Booot sample.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5379
  - No strong signals; deferring to upstream priority

**REQ-004.5:** Upgrade to Spring Security 5.7.123.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Spring Security |

> **Canonical:** The system shall Spring Security.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5404
  - No strong signals; deferring to upstream priority

**REQ-004.6:** KARAF-7895: Upgrade to Spring Security 5.7.123.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5340
  - No strong signals; deferring to upstream priority

**REQ-004.7:** Upgrade to Spring 5.1.20.RELEASE.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5379
  - No strong signals; deferring to upstream priority

**REQ-004.8:** [KARAF-7066] Upgrade to Spring 5.1.20.RELEASE.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5376
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-004.9:** Upgrade to Hibernate Validator 7.0.2.Final.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5460
  - No strong signals; deferring to upstream priority

**REQ-004.10:** [KARAF-7415] Upgrade to Hibernate Validator 7.0.2.Final.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5297
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-004.11:** Upgrade to Spring 5.2.13.RELEASE.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5359
  - No strong signals; deferring to upstream priority

**REQ-004.12:** [KARAF-7063] Upgrade to Spring 5.2.13.RELEASE.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5305
  - No strong signals; deferring to upstream priority

**REQ-004.13:** Upgrade to Spring Security 5.6.1.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Spring Security |

> **Canonical:** The system shall Spring Security.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5487
  - No strong signals; deferring to upstream priority

**REQ-004.14:** [KARAF-7319] Upgrade to Spring Security 5.6.1.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5367
  - No strong signals; deferring to upstream priority

**REQ-004.15:** Provide Spring Security 5.4.21 feature.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Provide |
| **Feature** | Spring Security |

> **Canonical:** The system shall Provide Spring Security.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5951
  - No strong signals; deferring to upstream priority

**REQ-004.16:** [KARAF-7067] Provide Spring Security 5.4.2 feature.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Provide |
| **Feature** | Spring Security 5.4.2 |

> **Canonical:** The system shall Provide Spring Security 5.4.2.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5903
  - No strong signals; deferring to upstream priority

**REQ-004.17:** Upgrade to Hibernate Validator 7.0.1.Final.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5490
  - No strong signals; deferring to upstream priority

**REQ-004.18:** [KARAF-7059] Upgrade to Hibernate Validator 7.0.1.Final.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5336
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

---

## REQ-008: Upgrade

**Priority:** 🟡 MEDIUM
**Summary:** KARAF-7557: Upgrade to Aries SpiFly 1.3.5. Support for webSocket proxy . we were checking if it is possible to get rid of NGINX .
**Analysis:** Cluster 'Upgrade' contains 14 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-008.1:** Upgrade to Aries SpiFly 1.3.5.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5056
  - No strong signals; deferring to upstream priority

**REQ-008.2:** [KARAF-7557] Upgrade to Aries SpiFly 1.3.5.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5043
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-008.3:** Support for WebSocket proxy.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | WebSocket proxy |

> **Canonical:** The system shall WebSocket proxy.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5473
  - No strong signals; deferring to upstream priority

**REQ-008.4:** We were checking if it is possible to get rid of NGINX in our project and use Karaf ProxyService or http:proxy- commands instead.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5602
  - No strong signals; deferring to upstream priority

**REQ-008.5:** I did only pure HTTP proxy.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | HTTP proxy |

> **Canonical:** The system shall HTTP proxy.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5021
  - No strong signals; deferring to upstream priority

**REQ-008.6:** Upgrade to Aries Proxy 1.1.14.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5346
  - No strong signals; deferring to upstream priority

**REQ-008.7:** KARAF-7785: Upgrade to Aries Proxy 1.1.14.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5194
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-008.8:** Upgrade to Aries Transaction Blueprint 2.3.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5451
  - Business-critical feature: transaction
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-008.9:** [KARAF-7228] Upgrade to Aries Transaction Blueprint 2.3.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5425
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-008.10:** Upgrade to prometheus 0.11.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5234
  - No strong signals; deferring to upstream priority

**REQ-008.11:** [KARAF-7215] Upgrade to prometheus 0.11.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5264
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-008.12:** Upgrade to Aries Proxy Impl 1.1.12.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5392
  - No strong signals; deferring to upstream priority

**REQ-008.13:** [KARAF-7313] Upgrade to Aries Proxy 1.11.12.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5190
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-008.14:** [KARAF-7313] Upgrade to Aries Proxy 1.1.12.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5224
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

---

## REQ-009: Provide Upgrade

**Priority:** 🟡 MEDIUM
**Summary:** proxying WebSocket calls did not work . upgrade to javax.jms-api 2.0.1 and ActiveMQ 5.17.1 .
**Analysis:** Cluster 'Provide Upgrade' contains 7 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-009.1:** Upgrade to ActiveMQ 5.17.3.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5275
  - No strong signals; deferring to upstream priority

**REQ-009.2:** [KARAF-7644] Upgrade to ActiveMQ 5.17.3.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5018
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-009.3:** While it was fine to proxy HTTP calls, proxying WebSocket calls (precisely, to ActiveMQ websocket connector in another docker, e.g.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5804
  - No strong signals; deferring to upstream priority

**REQ-009.4:** ws://our-activemq-docker:61614) did not work.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5086
  - No strong signals; deferring to upstream priority

**REQ-009.5:** Upgrade to javax.jms-api 2.0.1 and ActiveMQ 5.17.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5437
  - No strong signals; deferring to upstream priority

**REQ-009.6:** [KARAF-7470] Upgrade to javax.jms-api 2.0.1 and ActiveMQ 5.17.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5387
  - No strong signals; deferring to upstream priority

**REQ-009.7:** I will provide a detailed plan just after ActiveMQ releases.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | provide |
| **Feature** | detailed plan |
| **Constraint** | after ActiveMQ releases |

> **Canonical:** The system shall provide detailed plan after ActiveMQ releases.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5805
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-010: Prepared Add Websocket Proxy

**Priority:** 🟡 MEDIUM
**Summary:** @holgerfriedrich Pax Web 8.0.30 already upgrade to Jetty 9.4.57.v20241219 . but it's pretty easy to add websocket proxy . in Karaf 4.5.x, we can completely remove jetty feature from Karaf and use pax-web-jetty from pax web instead .
**Analysis:** Cluster 'Prepared Add Websocket Proxy' contains 14 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-010.1:** Shouldn't this go along with setting jetty.version to 9.4.57.v20241219?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5009
  - No strong signals; deferring to upstream priority

**REQ-010.2:** @holgerfriedrich Pax Web 8.0.30 already upgrade to Jetty 9.4.57, I'm aligning Karaf in this PR.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5107
  - No strong signals; deferring to upstream priority

**REQ-010.3:** However, I think it's pretty easy to add websocket proxy (via jetty-websocket).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | add websocket proxy |

> **Canonical:** The system shall add websocket proxy.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5474
  - No strong signals; deferring to upstream priority

**REQ-010.4:** URL: [KARAF-7053] Upgrade to Jetty 9.4.38.v20210224 URL above to go to the specific comment.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5330
  - No strong signals; deferring to upstream priority

**REQ-010.5:** [KARAF-7054] Upgrade to Pax Web 7.3.13 [KARAF-7053] Upgrade to Jetty 9.4.38.v20210224.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5175
  - No strong signals; deferring to upstream priority

**REQ-010.6:** Upgrade to Pax Web 7.2.27 / Jetty 9.4.41.v20210516.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5128
  - No strong signals; deferring to upstream priority

**REQ-010.7:** I finished with custom webhook to clear cache (propagated by JMS to all nodes).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | webhook |

> **Canonical:** The system shall webhook.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5602
  - Business-critical feature: cache
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-010.8:** Upgrade to Jetty 10 and Pax Web 9.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Jetty 10 |

> **Canonical:** The system shall Jetty 10.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5158
  - No strong signals; deferring to upstream priority

**REQ-010.9:** I've prepared Pax Web branch to release Pax Web 9 with Jetty 10 upgrade (JDK11+).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | prepared |
| **Feature** | Pax Web branch |

> **Canonical:** The system shall prepared Pax Web branch.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5415
  - No strong signals; deferring to upstream priority

**REQ-010.10:** In ONAP via ODL/Karaf there is the request for Pax Web 9 with Jetty 10 because of problem with oauth registration.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5492
  - User pain point identified showing negative sentiment: 'problem' (+4)

**REQ-010.11:** URL: Centralize Jetty version in a property and clean up references to servlet-api, making future upgrades easier.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Centralize |
| **Feature** | Jetty version |

> **Canonical:** The system shall Centralize Jetty version.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6210
  - No strong signals; deferring to upstream priority

**REQ-010.12:** FYI: it's what we had before but we changed that as Jetty and servlet api is provided by Pax Web.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | before but we changed that |

> **Canonical:** The system shall before but we changed that.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5416
  - No strong signals; deferring to upstream priority

**REQ-010.13:** In Karaf 4.5.x, we can completely remove jetty feature from Karaf and use pax-web-jettty from pax web instead.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | remove |
| **Feature** | jetty feature |

> **Canonical:** The system shall remove jetty feature.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5767
  - No strong signals; deferring to upstream priority

**REQ-010.14:** [KARAF-7544] Use properties to centralize jetty version and servlet api maven coordinates Signed-off-by: Robert Varga.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Use |
| **Feature** | properties |

> **Canonical:** The system shall Use properties.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5565
  - Repeatedly requested feature ('properties' mentioned in 18/646 items) (+1)

---

## REQ-012: Deal Array Service

**Priority:** 🟡 MEDIUM
**Summary:** Scheduler throws ClassCastException when it detects a Runnable with array service pid: . the bug is in the calculation of the SetviceIdentifier when the configurationPid of the component is an Array and the scheduler.name property is not defined .
**Analysis:** Cluster 'Deal Array Service' contains 9 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-012.1:** Scheduler should deal with array service pid.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | deal |
| **Feature** | array service |

> **Canonical:** The system shall deal array service.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6610
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-012.2:** Scheduler throws ClassCastException when it detects a Runnable with array service pid:.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | throws |
| **Feature** | ClassCastException when it detects a Runnable with array service |

> **Canonical:** The system shall throws ClassCastException when it detects a Runnable with array service.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5804
  - No strong signals; deferring to upstream priority

**REQ-012.3:** The bug is in the calculation of the SetviceIdentifier when the configurationPid of the Component is an Array and the scheduler.name property is not defined.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | when the configurationPid of the Component is an Array and the |

> **Canonical:** The system shall when the configurationPid of the Component is an Array and the.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5957
  - User pain point identified showing negative sentiment: 'bug' (+4)

**REQ-012.4:** When the configurationPis is a String, the Scheduler correctly determines if the component should.be ignored.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | if the component should.be ignored |

> **Canonical:** The system shall if the component should.be ignored.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6158
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-012.5:** [KARAF-7113] Improve scheduler whiteboard name handling.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Improve |
| **Feature** | scheduler whiteboard name handling |

> **Canonical:** The system shall Improve scheduler whiteboard name handling.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5543
  - No strong signals; deferring to upstream priority

**REQ-012.6:** How to get any configuration within the job context of a org.apache.karaf.scheduler.Job.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5489
  - No strong signals; deferring to upstream priority

**REQ-012.7:** Following the karaf-scheduler-example for a Runnable service ( i implemented a similar Job-based service.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5525
  - No strong signals; deferring to upstream priority

**REQ-012.8:** Then the job was executed 5 times as expected, but each time if i tried to read from the JobContext the configuration attribute, it is always null (org.apache.karaf.scheduler.JobContext#getConfiguration).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | if i |

> **Canonical:** The system shall if i.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5816
  - No strong signals; deferring to upstream priority

**REQ-012.9:** I tried to figure out by looking at the scheduler sources (org.apache.karaf.scheduler.core.QuartzScheduler) how the job is scheduled, but couldn't find that there is any configuration set there in any case.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | figure |
| **Feature** | out |

> **Canonical:** The system shall figure out.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5359
  - No strong signals; deferring to upstream priority

---

## REQ-016: Upgrade

**Priority:** 🟡 MEDIUM
**Summary:** KARAF-7934: Upgrade to Pax Web 8.0.30 . upgrade to pax URL 2.6.16 .
**Analysis:** Cluster 'Upgrade' contains 10 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-016.1:** Upgrade to Pax Web 8.0.30.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5212
  - No strong signals; deferring to upstream priority

**REQ-016.2:** I can do a new Pax Web release if needed.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | do |
| **Feature** | new Pax Web release |
| **Constraint** | if needed |

> **Canonical:** The system shall do new Pax Web release if needed.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5396
  - No strong signals; deferring to upstream priority

**REQ-016.3:** KARAF-7934: Upgrade to Pax Web 8.0.30.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5277
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-016.4:** KARAF-7936: Upgrade to Pax URL 2.6.16.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5242
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-016.5:** Upgrade to Pax Web 7.3.13.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5208
  - No strong signals; deferring to upstream priority

**REQ-016.6:** [KARAF-7054] Upgrade to Pax Web 7.3.13.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5194
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-016.7:** Upgrade to Pax Web 7.3.14.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5204
  - No strong signals; deferring to upstream priority

**REQ-016.8:** [KARAF-7116] Upgrade to Pax Web 7.3.14.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5205
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-016.9:** Upgrade to Pax Web 8.0.15.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5213
  - No strong signals; deferring to upstream priority

**REQ-016.10:** [KARAF-7630] Upgrade to Pax Web 8.0.15.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5256
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

---

## REQ-017: Recognize Hawtio Version

**Priority:** 🟡 MEDIUM
**Summary:** hawtio-offline feature shows error in terminal window . project currently includes HawtIO version 1.5.10 .
**Analysis:** Cluster 'Recognize Hawtio Version' contains 8 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-017.1:** HawtIO-offline feature shows error in Terminal window.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | offline |

> **Canonical:** offline shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5853
  - User pain point identified showing negative sentiment: 'error' (+4)

**REQ-017.2:** My project currently includes HawtIO version 1.5.10.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | HawtIO version |

> **Canonical:** The system shall HawtIO version.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5467
  - No strong signals; deferring to upstream priority

**REQ-017.3:** Project has a custom feature including - <feature version="${hawtio.version}">hawtio-offline</feature> With the changes, HawtIO is coming up but gives error on HawtIO terminal screen - Error executing command: Method io/hawt/web/plugin/karaf/terminal/JLineTerminal.getPalette()Lorg/jline/utils/ColorPalette; is abstract If I update the HawtIO version to 2.14.3 (latest), it is not able to recognize hawtio-offline.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | recognize |
| **Feature** | hawtio-offline |
| **Constraint** | If I update the HawtIO version |

> **Canonical:** The system shall recognize hawtio-offline If I update the HawtIO version.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5677
  - User pain point identified showing negative sentiment: 'error' (+4)

**REQ-017.4:** In this case I have to change the feature to: <feature version="${hawtio.version}">hawtio</feature> But with this Terminal section is not present in HawtIO UI.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | change |
| **Feature** | feature |

> **Canonical:** The system shall change feature.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5829
  - Repeatedly requested feature ('feature' mentioned in 25/646 items) (+1)

**REQ-017.5:** What is the substitute now or best practice for using Hawtio with Karaf 4.2.14?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | substitute now or best |

> **Canonical:** The system shall substitute now or best.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5090
  - No strong signals; deferring to upstream priority

**REQ-017.6:** That's a Hawtio issue, as Hawtio should upgrade to latest jline version (at least align with Karaf jline version) and update the code.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | upgrade |

> **Canonical:** The system shall upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.6013
  - User pain point identified showing negative sentiment: 'issue' (+4)
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-017.7:** Upgrade to jline 3.21.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5213
  - No strong signals; deferring to upstream priority

**REQ-017.8:** [KARAF-7143] Upgrade to jline 3.21.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5036
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

---

## REQ-018: Update Upgrade

**Priority:** 🟡 MEDIUM
**Summary:** KARAF-7963: Upgrade to jansi 2.4.2 . we need to update jline to fully support Jansi 3.x .
**Analysis:** Cluster 'Update Upgrade' contains 7 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-018.1:** Upgrade to jansi 2.4.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5311
  - No strong signals; deferring to upstream priority

**REQ-018.2:** KARAF-7963: Upgrade to jansi 2.4.2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5127
  - No strong signals; deferring to upstream priority

**REQ-018.3:** We need to update jline (at least extending the import range) to fully support Jansi 3.x.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | update |
| **Feature** | jline ( |

> **Canonical:** The system shall update jline (.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6026
  - High importance due to mandatory requirement ('need') (+1)

**REQ-018.4:** Upgrade to geronimo-json1.1spec 1.5.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5174
  - No strong signals; deferring to upstream priority

**REQ-018.5:** [KARAF-7465] Upgrade to geronimo-json1.1spec 1.5.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5103
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-018.6:** Upgrade to jansi 2.4.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5316
  - No strong signals; deferring to upstream priority

**REQ-018.7:** KARAF-7790: Upgrade to jansi 2.4.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5210
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

---

## REQ-027: Remove Reproducible Timestamp

**Priority:** 🟡 MEDIUM
**Summary:** this issue does not affect functionality, but it is overloading logs with irrelevant exceptions which is an inconvenience .
**Analysis:** Cluster 'Remove Reproducible Timestamp' contains 12 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-027.1:** remove non-reproducible timestamp.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | remove |
| **Feature** | reproducible timestamp |

> **Canonical:** The system shall remove reproducible timestamp.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5818
  - No strong signals; deferring to upstream priority

**REQ-027.2:** This issue does not affect functionality, but it is overloading logs with irrelevant exceptions which is an inconvenience.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | affect |
| **Feature** | functionality |

> **Canonical:** The system shall affect functionality.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.6093
  - User pain point identified showing negative sentiment: 'issue' (+4)

**REQ-027.3:** I tried to log:set TRACE but it still gives no further information.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | log |
| **Feature** | set TRACE |

> **Canonical:** The system shall log set TRACE.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5008
  - No strong signals; deferring to upstream priority

**REQ-027.4:** Enable/disable log:tail command.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | tail |

> **Canonical:** tail shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5666
  - No strong signals; deferring to upstream priority

**REQ-027.5:** Hello, We need to make log:tail parametrized .Using some config ,we can enable or disable it .

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | enable |
| **Feature** | or disable it |

> **Canonical:** The system shall enable or disable it.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5726
  - High importance due to mandatory requirement ('need') (+1)

**REQ-027.6:** In fact,we have noticed that some users make log:tail on karaf and leave the instance open.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5539
  - No strong signals; deferring to upstream priority

**REQ-027.7:** Hi, two things: # we improved and fixed the log thread (using circular list).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5438
  - No strong signals; deferring to upstream priority

**REQ-027.8:** On which version ,the log thread has been fixed?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | log thread |

> **Canonical:** The system shall log thread.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5317
  - No strong signals; deferring to upstream priority

**REQ-027.9:** I recommend 4.2.11 as we also did couple of fixes in log: shell commands.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5555
  - No strong signals; deferring to upstream priority

**REQ-027.10:** Clean argument should not remove log folder by default.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | remove |
| **Feature** | log folder |

> **Canonical:** The system shall remove log folder.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6592
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-027.11:** clean removes the data folder including log folder.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | data folder |

> **Canonical:** The system shall data folder.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5955
  - No strong signals; deferring to upstream priority

**REQ-027.12:** [KARAF-7146] clean argument doesn't remove the log.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | clean argument |
| **Action** | remove |
| **Feature** | log |

> **Canonical:** clean argument shall remove log.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5433
  - Repeatedly requested feature ('log' mentioned in 29/646 items) (+1)

---

## REQ-028: Create Docker Image

**Priority:** 🟡 MEDIUM
**Summary:** Dockerfile looks like docker-composeLinux.yml looks like OS and docker release information . the deployment sample.xml seems to work without problem for me .
**Analysis:** Cluster 'Create Docker Image' contains 10 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-028.1:** Karaf file monitoring doesn't seem to work inside a docker container.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | file monitoring |

> **Canonical:** The system shall file monitoring.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5390
  - Business-critical feature: monitoring
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-028.2:** When performing a hot deployment inside the created container the file monitoring doesn't seem to work as expected.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.6020
  - Business-critical feature: deployment, monitoring
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-028.3:** Packaging the archive Creating and running the docker container The following does have no effect Dockerfile looks like docker-composeLinux.yml looks like The docker directory looks like OS and docker release information.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5804
  - No strong signals; deferring to upstream priority

**REQ-028.4:** I tried again on two docker machines (Linux and MacOS) with official image and it works without problem for me.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5158
  - User pain point identified showing negative sentiment: 'problem' (+4)

**REQ-028.5:** Installation Validation of the deployment sample.xml looks like Log shows Stop Karaf Docker image creation Docker container run Copy of the (changed) sample.xml to the docker container folder Nothing happens.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5801
  - Business-critical feature: deployment
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

**REQ-028.6:** Once you have tar.gz archive, you can create the docker image using the provided script: I'm suspecting that your docker image doesn't use the right path resolution (like you are using a volume with a different path and you don't update the cached files).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | create |
| **Feature** | docker image |

> **Canonical:** The system shall create docker image.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5904
  - No strong signals; deferring to upstream priority

**REQ-028.7:** [jbonofre] I pushed it to docker hub, you might pull it like (named it karaf instead of test).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | pull |

> **Canonical:** The system shall pull.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5334
  - Weak/optional language: 'might'

**REQ-028.8:** I will also test with your docker image.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | test |

> **Canonical:** The system shall test.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5276
  - High importance due to mandatory requirement ('will') (+1)

**REQ-028.9:** Cannot run docker image for apache/karaf:4.3.4.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | run |
| **Feature** | docker image |

> **Canonical:** The system shall run docker image.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5442
  - No strong signals; deferring to upstream priority

**REQ-028.10:** Running: docker run --rm -it apache/karaf:4.3.4 Yields: In contrast, version 4.3.1 works: docker run --rm -it apache/karaf:4.3.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5416
  - No strong signals; deferring to upstream priority

---

## REQ-030: Limit Dependency

**Priority:** 🟡 MEDIUM
**Summary:** CI is testing that via itests . the purpose is to limit the dependency with third parties .
**Analysis:** Cluster 'Limit Dependency' contains 8 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-030.1:** Also CI is testing that via itests.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5626
  - No strong signals; deferring to upstream priority

**REQ-030.2:** Is it an problem to have a spifly spec feature loaded at feature boot time (first stage) ?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5451
  - User pain point identified showing negative sentiment: 'problem' (+4)

**REQ-030.3:** e.g.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5091
  - No strong signals; deferring to upstream priority

**REQ-030.4:** The purpose is to limit the dependency with third parties.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | limit |
| **Feature** | dependency |

> **Canonical:** The system shall limit dependency.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5950
  - No strong signals; deferring to upstream priority

**REQ-030.5:** However, for backward compatibility we add a meta feature.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | add |
| **Feature** | meta feature |

> **Canonical:** The system shall add meta feature.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5913
  - No strong signals; deferring to upstream priority

**REQ-030.6:** It allowed to describe additional aspects which are enabled at runtime.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | describe |
| **Feature** | additional aspects |
| **Constraint** | at runtime |

> **Canonical:** The system shall describe additional aspects at runtime.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5823
  - No strong signals; deferring to upstream priority

**REQ-030.7:** One is scoped with this.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5283
  - No strong signals; deferring to upstream priority

**REQ-030.8:** and the other is method scoped.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5327
  - No strong signals; deferring to upstream priority

---

## REQ-031: Prototype Probably

**Priority:** 🟡 MEDIUM
**Summary:** the latter has a well-known API which user can exploit . we should provide, probably as part of the framework feature, bridging to a reasonably-configured platform provider .
**Analysis:** Cluster 'Prototype Probably' contains 7 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-031.1:** Prototype whether this idea works and implement it if it does.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Prototype |
| **Constraint** | if it does |

> **Canonical:** The system shall Prototype if it does.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5363
  - No strong signals; deferring to upstream priority

**REQ-031.2:** The latter has a well-known API which user can exploit and we should provide, probably as part the framework feature, perhaps bridging to a reasonably-configured platform provider.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | exploit |
| **Feature** | probably |

> **Canonical:** The system shall exploit probably.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.6025
  - High risk impact word detected: 'exploit' (+4)
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-031.3:** Add a few dependencies to assist in managing downstream builds.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Add |
| **Feature** | few dependencies |

> **Canonical:** The system shall Add few dependencies.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6036
  - No strong signals; deferring to upstream priority

**REQ-031.4:** This will allow referencing the -SNAPSHOT builds for further testing.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | allow |
| **Feature** | referencing the |

> **Canonical:** The system shall allow referencing the.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6137
  - High importance due to mandatory requirement ('will') (+1)

**REQ-031.5:** Only way to extend functionality is to copy/paste/fork code.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | extend |
| **Feature** | functionality |

> **Canonical:** The system shall extend functionality.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6101
  - No strong signals; deferring to upstream priority

**REQ-031.6:** The first idea is to work with those third party projects.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5592
  - No strong signals; deferring to upstream priority

**REQ-031.7:** Please find the following build task below.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | following build task |

> **Canonical:** The system shall following build task.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5395
  - No strong signals; deferring to upstream priority

---

## REQ-038: Config Json File Extension Available

**Priority:** 🟡 MEDIUM
**Summary:** deleting a factory configuration created with json doesn't delete the associated file . when the configuration is deleted it will try to delete the files . @jbonofre I just tested and it seems to work for me .
**Analysis:** Cluster 'Config Json File Extension Available' contains 10 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-038.1:** Test and example of JSON configuration.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5381
  - No strong signals; deferring to upstream priority

**REQ-038.2:** Rename config json file extension to cfg.json by default.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Rename |
| **Feature** | config json file extension |

> **Canonical:** The system shall Rename config json file extension.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5584
  - No strong signals; deferring to upstream priority

**REQ-038.3:** Deleting a factory configuration doesn't delete the associated json file.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Deleting |
| **Feature** | factory configuration |

> **Canonical:** The system shall Deleting factory configuration.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6007
  - No strong signals; deferring to upstream priority

**REQ-038.4:** Deleting a factory configuration created with json as the file type will leave the respective json file in the file system.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Deleting |
| **Feature** | factory configuration created |

> **Canonical:** The system shall Deleting factory configuration created.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6335
  - High importance due to mandatory requirement ('will') (+1)

**REQ-038.5:** URL: JsonConfigInstaller keeps tracks of configurations that are associated to a json file.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5803
  - No strong signals; deferring to upstream priority

**REQ-038.6:** When the configuration is deleted it will try to delete the file.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | delete |
| **Feature** | file |

> **Canonical:** The system shall delete file.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.6340
  - High importance due to mandatory requirement ('will') (+1)
  - Highly requested feature ('file' mentioned in 33/646 items) (+3)

**REQ-038.7:** @jbonofre I had the idea configuration properties wouldn't be available after receiving a ConfigurationEvent.CMDELETED.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Quality** | available |
| **Constraint** | after receiving a ConfigurationEvent |

> **Canonical:** The system shall with available requirements after receiving a ConfigurationEvent.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5395
  - Specifies essential quality attributes: 'available' (+1)

**REQ-038.8:** I just tested and it seems to work for me ;) Here's what I did: # I created a configuration file etc/my.config-foo.json # I deleted the configuration (with the UUID): config:delete my.config.31132131321 # The json file is deleted from the etc folder Do you use something different ?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5246
  - No strong signals; deferring to upstream priority

**REQ-038.9:** I tried also the following: # I created a configuration file etc/my.configfoo.json # I deleted the configuration with config:delete my.configfoo # The json file is deleted from the etc folder It looks good to me as well.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5364
  - No strong signals; deferring to upstream priority

**REQ-038.10:** KARAF-7736: fix PID/filename parsing for json cfg file.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | fix PID/filename parsing |

> **Canonical:** The system shall fix PID/filename parsing.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5547
  - No strong signals; deferring to upstream priority

---

## REQ-039: Include Upgrade

**Priority:** 🟡 MEDIUM
**Summary:** KARAF-7772: Upgrade to sshd 2.9.0 . it works with Karaf 4.4.5-SNAPSHOT which has been upgraded .
**Analysis:** Cluster 'Include Upgrade' contains 12 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-039.1:** Upgrade to sshd 2.9.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5275
  - No strong signals; deferring to upstream priority

**REQ-039.2:** [KARAF-7528] Upgrade to sshd 2.9.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5201
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

**REQ-039.3:** To reproduce follow the manual but replace "rsa" with "ecdsa" for the key creation: sshd Log Karaf 4.4.4 Same part of the log with Karaf 4.4.3.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5783
  - No strong signals; deferring to upstream priority

**REQ-039.4:** It could be related to sshd upgrade.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5789
  - Weak/optional language: 'could'

**REQ-039.5:** However, it works with Karaf 4.4.5-SNAPSHOT which has been upgraded to use sshd 2.11.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5614
  - No strong signals; deferring to upstream priority

**REQ-039.6:** As I'm also planning to upgrade to sshd 2.13.1, so I will include a fix for this one.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | include |

> **Canonical:** The system shall include.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5510
  - High importance due to mandatory requirement ('will') (+1)

**REQ-039.7:** I just tested with sshd 2.13.1 and the problem is fixed (it's an issue in sshd 2.12.1).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5281
  - User pain point identified showing negative sentiment: 'issue, problem' (+4)

**REQ-039.8:** It’s probably related to sshd upgrade.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5190
  - No strong signals; deferring to upstream priority

**REQ-039.9:** We are blocked because of this ssh issue.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5036
  - User pain point identified showing negative sentiment: 'issue' (+4)

**REQ-039.10:** Upgrade to sshd 2.11.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5309
  - No strong signals; deferring to upstream priority

**REQ-039.11:** Test failure is unrelated to sshd update.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5959
  - High risk impact word detected: 'failure' (+4)

**REQ-039.12:** KARAF-7772: Upgrade to sshd 2.11.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5280
  - No strong signals; deferring to upstream priority

---

## REQ-040: Run Karaf Shell

**Priority:** 🟡 MEDIUM
**Summary:** the assemblies/features/standard/src/main/feature/feature.xml config "org.apache.karaf.shell" defines disableLogout and disableEofExit . the instance file contains sigAlgorithms which are missing from the assembly template .
**Analysis:** Cluster 'Run Karaf Shell' contains 7 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-040.1:** different topic but same issue with different config file (template) content: The assemblies/features/standard/src/main/feature/feature.xml config "org.apache.karaf.shell" defines disableLogout and disableEofExit which are missing in instance/src/main/resources, on the other hand the instance file contains sigAlgorithms which are missing from the assembly template.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5722
  - User pain point identified showing negative sentiment: 'issue, missing' (+4)

**REQ-040.2:** Karaf 4.3.1 Display Errors When Framework Security is enabled.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | When Framework Security is enabled |

> **Canonical:** The system shall When Framework Security is enabled.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5904
  - Cluster consistency: 4/6 siblings have higher priority — consider alignment

**REQ-040.3:** Dears, When enabling karaf framework-security feature and start karaf, the errors below are displayed in the log.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5999
  - Cluster consistency: 4/6 siblings have higher priority — consider alignment

**REQ-040.4:** Apache Karaf 4.4.6 giving AuthConfigFactory error when running karaf shell.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | when running karaf shell |

> **Canonical:** The system shall when running karaf shell.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5500
  - User pain point identified showing negative sentiment: 'error' (+4)

**REQ-040.5:** When I run the karaf shell I get the following error in log.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | run |
| **Feature** | karaf shell |

> **Canonical:** The system shall run karaf shell.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5554
  - User pain point identified showing negative sentiment: 'error' (+4)

**REQ-040.6:** I stop Karaf and change etc/org.apache.karaf.shell.cfg with: I launch Karaf and the client (via bin/client ).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5495
  - Cluster consistency: 4/6 siblings have higher priority — consider alignment

**REQ-040.7:** etc/system.properties unmark and karaf log appear ERROR.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5745
  - User pain point identified showing negative sentiment: 'error' (+4)

---

## REQ-046: Cluster 46

**Priority:** 🟡 MEDIUM
**Summary:** Some REST example features fail to install.
**Analysis:** Cluster 'Cluster 46' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-046.1:** Some REST example features fail to install.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5904
  - User pain point identified showing negative sentiment: 'fail' (+4)

---

## REQ-047: Cluster 47

**Priority:** 🟡 MEDIUM
**Summary:** Some of the REST Example features fail to install due to missing dependencies.
**Analysis:** Cluster 'Cluster 47' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-047.1:** Some of the REST Example features fail to install due to missing dependencies.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5824
  - User pain point identified showing negative sentiment: 'fail, missing' (+4)

---

## REQ-049: Cluster 49

**Priority:** 🟡 MEDIUM
**Summary:** - Correct schemaLocation attribute - Add missing feature and bundle dependencies . remove unneeded servicemix bundle dependency . add whiteboard documentation .
**Analysis:** Cluster 'Cluster 49' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-049.1:** - Correct the schemaLocation attribute - Add missing feature and bundle dependencies - Remove unneeded servicemix bundle dependencies - Remove HTTP prerequisites as they are installed by the features - Add Whiteboard documentation.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.6189
  - User pain point identified showing negative sentiment: 'missing' (+4)

---

## REQ-078: Upgrade

**Priority:** 🟡 MEDIUM
**Summary:** [KARAF-7057] Upgrade to Pax Transx 0.5.0, Pax JMS 1.1.0 and Pax JDBC 1.5.0.
**Analysis:** Cluster 'Upgrade' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-078.1:** [KARAF-7057] Upgrade to Pax Transx 0.5.0, Pax JMS 1.1.0 and Pax JDBC 1.5.0.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5416
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

---

## REQ-082: Upgrade

**Priority:** 🟡 MEDIUM
**Summary:** [KARAF-7660] Upgrade to orientdb-client 3.2.15.
**Analysis:** Cluster 'Upgrade' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-082.1:** [KARAF-7660] Upgrade to orientdb-client 3.2.15.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade |

> **Canonical:** The system shall Upgrade.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5310
  - Highly requested feature ('Upgrade' mentioned in 172/646 items) (+3)

---

## REQ-100: Cluster 100

**Priority:** 🟡 MEDIUM
**Summary:** Then I execute: I get this error: There is no hint on what is causing this NullPointerException .
**Analysis:** Cluster 'Cluster 100' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-100.1:** Then I execute: I get this error: There is no hint on what is causing this NullPointerException .

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5256
  - User pain point identified showing negative sentiment: 'error' (+4)

---

## REQ-106: Cluster 106

**Priority:** 🟡 MEDIUM
**Summary:** java.lang.ClassNotFoundException: org.apache.geronimo.components.jaspi.AuthConfigFactoryImpl not found . at javax.security.auth.message.config .
**Analysis:** Cluster 'Cluster 106' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-106.1:** Can you help me what I am missing here AuthConfigFactory error: java.lang.ClassNotFoundException: org.apache.geronimo.components.jaspi.AuthConfigFactoryImpl not found by org.apache.geronimo.specs.geronimo-jaspic1.0spec [319] java.lang.SecurityException: AuthConfigFactory error: java.lang.ClassNotFoundException: org.apache.geronimo.components.jaspi.AuthConfigFactoryImpl not found by org.apache.geronimo.specs.geronimo-jaspic1.0spec [319] at javax.security.auth.message.config.AuthConfigFactory.getFactory(AuthConfigFactory.java:77) [?:?] at org.eclipse.jetty.security.jaspi.JaspiAuthenticatorFactory.getAuthenticator(JaspiAuthenticatorFactory.java:90) [?:?] at org.eclipse.jetty.security.SecurityHandler.doStart(SecurityHandler.java:388) [?:?] at org.eclipse.jetty.security.ConstraintSecurityHandler.doStart(ConstraintSecurityHandler.java:417) [?:?] at org.eclipse.jetty.util.component.AbstractLifeCycle.start(AbstractLifeCycle.java:73) [?:?] at org.eclipse.jetty.util.component.ContainerLifeCycle.start(ContainerLifeCycle.java:169) [?:?] at org.eclipse.jetty.util.component.ContainerLifeCycle.doStart(ContainerLifeCycle.java:110) [?:?] at org.eclipse.jetty.server.handler.AbstractHandler.doStart(AbstractHandler.java:97) [?:?] at org.eclipse.jetty.server.handler.ScopedHandler.doStart(ScopedHandler.java:120) [?:?] at org.eclipse.jetty.server.session.SessionHandler.doStart(SessionHandler.java:505) [?:?] at org.eclipse.jetty.util.component.AbstractLifeCycle.start(AbstractLifeCycle.java:73) [?:?] at org.eclipse.jetty.util.component.ContainerLifeCycle.start(ContainerLifeCycle.java:169) [?:?] at org.eclipse.jetty.util.component.ContainerLifeCycle.doStart(ContainerLifeCycle.java:110) [?:?] at org.eclipse.jetty.server.handler.AbstractHandler.doStart(AbstractHandler.java:97) [?:?] at org.eclipse.jetty.server.handler.ScopedHandler.doStart(ScopedHandler.java:120) [?:?] at org.eclipse.jetty.server.handler.ContextHandler.startContext(ContextHandler.java:975) [?:?] at org.eclipse.jetty.servlet.ServletContextHandler.startContext(ServletContextHandler.java:375) [?:?] at org.ops4j.pax.web.service.jetty.internal.PaxWebServletContextHandler.startContext(PaxWebServletContextHandler.java:279) [?:?] at org.eclipse.jetty.server.handler.ContextHandler.doStart(ContextHandler.java:916) [?:?] at org.eclipse.jetty.servlet.ServletContextHandler.doStart(ServletContextHandler.java:288) [?:?] at org.ops4j.pax.web.service.jetty.internal.PaxWebServletContextHandler.doStart(PaxWebServletContextHandler.java:307) [?:?] at org.eclipse.jetty.util.component.AbstractLifeCycle.start(AbstractLifeCycle.java:73) [?:?] at org.ops4j.pax.web.service.jetty.internal.JettyServerWrapper.ensureServletContextStarted(JettyServerWrapper.java:2424) [?:?] at org.ops4j.pax.web.service.jetty.internal.JettyServerWrapper.lambda$visitServletModelChange$7(JettyServerWrapper.java:1234) [?:?] at java.util.ArrayList.forEach(ArrayList.java:1541) [?:?] at java.util.Collections$UnmodifiableCollection.forEach(Collections.java:1085) [?:?] at org.ops4j.pax.web.service.jetty.internal.JettyServerWrapper.visitServletModelChange(JettyServerWrapper.java:1143) [?:?] at org.ops4j.pax.web.service.spi.task.ServletModelChange.accept(ServletModelChange.java:101) [?:?] at org.ops4j.pax.web.service.spi.task.Batch.accept(Batch.java:430) [?:?] at org.ops4j.pax.web.service.jetty.internal.JettyServerController.sendBatch(JettyServerController.java:168) [?:?] at org.ops4j.pax.web.service.internal.HttpServiceEnabled.lambda$doRegisterServlet$1(HttpServiceEnabled.java:526) [?:?] at org.ops4j.pax.web.service.spi.model.ServerModel.lambda$run$2(ServerModel.java:541) [?:?] at java.util.concurrent.CompletableFuture$AsyncSupply.run(CompletableFuture.java:1700) [?:?] at java.util.concurrent.Executors$RunnableAdapter.call(Executors.java:515) [?:?] at java.util.concurrent.FutureTask.run(FutureTask.java:264) [?:?] at java.util.concurrent.ScheduledThreadPoolExecutor$ScheduledFutureTask.run(ScheduledThreadPoolExecutor.java:304) [?:?] at java.util.concurrent.ThreadPoolExecutor.runWorker(ThreadPoolExecutor.java:1128) [?:?] at java.util.concurrent.ThreadPoolExecutor$Worker.run(ThreadPoolExecutor.java:628) [?:?] at java.lang.Thread.run(Thread.java:829) [?:?] Caused by: java.lang.ClassNotFoundException: org.apache.geronimo.components.jaspi.AuthConfigFactoryImpl not found by org.apache.geronimo.specs.geronimo-jaspic1.0spec [319] at org.apache.felix.framework.BundleWiringImpl.findClassOrResourceByDelegation(BundleWiringImpl.java:1591) [?:?] at org.apache.felix.framework.BundleWiringImpl.access$300(BundleWiringImpl.java:79) [?:?] at org.apache.felix.framework.BundleWiringImpl$BundleClassLoader.loadClass(BundleWiringImpl.java:1976) [?:?] at java.lang.ClassLoader.loadClass(ClassLoader.java:527) [?:?] at java.lang.Class.forName0(Native Method) [?:?] at java.lang.Class.forName(Class.java:398) [?:?] at org.apache.geronimo.osgi.locator.ProviderLocator.loadClass(ProviderLocator.java:195) [?:?] at javax.security.auth.message.config.AuthConfigFactory$3.run(AuthConfigFactory.java:68) [?:?] at java.security.AccessController.doPrivileged(Native Method) [?:?] at javax.security.auth.message.config.AuthConfigFactory.getFactory(AuthConfigFactory.java:64) [?:?] ...

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5243
  - User pain point identified showing negative sentiment: 'error, missing' (+4)

---

## REQ-107: Cluster 107

**Priority:** 🟡 MEDIUM
**Summary:** even 100 deploys would be small memory impact . all the caches get cleared .
**Analysis:** Cluster 'Cluster 107' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-107.1:** This shouldn't be an issue, since even 100 deploys would be small memory impact, and eventually all the caches get cleared.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5852
  - User pain point identified showing negative sentiment: 'issue' (+4)

---

## REQ-108: Cluster 108

**Priority:** 🟡 MEDIUM
**Summary:** [jbonofre] This issue is not resolved, pull request was closed without merging.
**Analysis:** Cluster 'Cluster 108' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-108.1:** [jbonofre] This issue is not resolved, pull request was closed without merging.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5377
  - User pain point identified showing negative sentiment: 'issue' (+4)

---

## REQ-140: Cluster 140

**Priority:** 🟡 MEDIUM
**Summary:** o.a.k.management.internal.Activator.doStart 195 - Can't init JMXConnectorServer: sun/rmi/registry/RegistryImpl The above error log comes at the start of the karaf container.
**Analysis:** Cluster 'Cluster 140' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-140.1:** o.a.k.management.internal.Activator.doStart 195 - Can't init JMXConnectorServer: sun/rmi/registry/RegistryImpl The above error log comes at the start of the karaf container.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5591
  - User pain point identified showing negative sentiment: 'error' (+4)

---

## REQ-150: Cluster 150

**Priority:** 🟡 MEDIUM
**Summary:** AuthConfigFactory error: java.lang.ClassNotFoundException: org.apache.geronimo.components.jaspi.AuthConfigFactoryImpl not found by org.apache.geronimo.specs.geronimo-jaspic1.0spec [167].
**Analysis:** Cluster 'Cluster 150' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-150.1:** AuthConfigFactory error: java.lang.ClassNotFoundException: org.apache.geronimo.components.jaspi.AuthConfigFactoryImpl not found by org.apache.geronimo.specs.geronimo-jaspic1.0spec [167].

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5241
  - User pain point identified showing negative sentiment: 'error' (+4)

---

## REQ-152: Available

**Priority:** 🟡 MEDIUM
**Summary:** A new karaf distribution will be available: karaf-integration.
**Analysis:** Cluster 'Available' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-152.1:** A new karaf distribution will be available: karaf-integration.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | karaf- |
| **Quality** | available |

> **Canonical:** karaf- shall with available requirements.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5541
  - Specifies essential quality attributes: 'available' (+1)
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-055: Support Jdk Jaas Api Migration

**Priority:** 🟡 MEDIUM
**Summary:** Support JDK JAAS API migration.
**Analysis:** Cluster 'Support Jdk Jaas Api Migration' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-055.1:** Support JDK JAAS API migration.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Support |
| **Feature** | JDK JAAS API migration |

> **Canonical:** The system shall Support JDK JAAS API migration.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5611
  - Business-critical feature: migration
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

---

## REQ-062: Static Config

**Priority:** 🟡 MEDIUM
**Summary:** Factory PIDs not working with static config admin.
**Analysis:** Cluster 'Static Config' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-062.1:** Factory PIDs not working with static config admin.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | static config |

> **Canonical:** The system shall static config.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5721
  - Failure/blocking scenario: 'not working'
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

---

## REQ-080: Fix A

**Priority:** 🟡 MEDIUM
**Summary:** Please Upgrade to fix a potential DOS attack vector ->.
**Analysis:** Cluster 'Fix A' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-080.1:** Please Upgrade to fix a potential DOS attack vector ->.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | fix a |

> **Canonical:** The system shall fix a.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5558
  - Failure/blocking scenario: 'attack'
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

---

## REQ-094: Cluster 94

**Priority:** 🟡 MEDIUM
**Summary:** I can confirm that the login with ecdsa keys is possible with Karaf 4.4.5 Thanks.
**Analysis:** Cluster 'Cluster 94' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-094.1:** I can confirm that the login with ecdsa keys is possible with Karaf 4.4.5 Thanks.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | login |
| **Action** | confirm |

> **Canonical:** login shall confirm.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5608
  - Business-critical feature: login
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

---

## REQ-112: Cluster 112

**Priority:** 🟡 MEDIUM
**Summary:** I'm not married to the static class, but injecting anything into Karaf's JAAS module system is complicated to get consistent via all the provisioning methods .
**Analysis:** Cluster 'Cluster 112' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-112.1:** I'm not married to the static class, but injecting anything into Karaf's JAAS module system is complicated to get consistent via all the provisioning methods: cfg file, blueprint deployment or scr deployment.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5699
  - Business-critical feature: deployment
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

---

## REQ-132: Cluster 132

**Priority:** 🟡 MEDIUM
**Summary:** There are two variables used in the start() method (starts line 91) named 'session' of different type.
**Analysis:** Cluster 'Cluster 132' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-132.1:** There are two variables used in the start() method (starts line 91) named 'session' of different type.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5820
  - Business-critical feature: session
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

---

## REQ-133: Removing The

**Priority:** 🟡 MEDIUM
**Summary:** the solution is to start passing around the Subject in-session so we can safely start removing the AccessController references in parts of Karaf .
**Analysis:** Cluster 'Removing The' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: MEDIUM.

### Requirements

**REQ-133.1:** The solution is to start passing around the Subject in-session, so we can safely start removing the AccessController references in parts of Karaf.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | removing the |

> **Canonical:** The system shall removing the.

**Priority: MEDIUM** | Uncalibrated Classifier Score: 0.5913
  - Business-critical feature: session
  - Sanity check: business-critical feature was marked LOW — correcting upward
  - Semantic layer said 'LOW' but final arbitration overrides to 'MEDIUM'

---

## REQ-011: Cause Inclusion Of History

**Priority:** 🟢 LOW
**Summary:** history should be written to the field "history" every history item is added at the top level with other fields like properties, headers and body . includeHistory propery makes inclusion of history configurable .
**Analysis:** Cluster 'Cause Inclusion Of History' contains 7 requirement(s) grouped by semantic similarity. Cluster priority: LOW. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-011.1:** The history within the event can cause a lot of unstructed data.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | cause |
| **Feature** | lot of unstructed data |

> **Canonical:** The system shall cause lot of unstructed data.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5666
  - No strong signals; deferring to upstream priority

**REQ-011.2:** Every history item is added at the top level with other fields like properties, inHeaders, ...

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5687
  - No strong signals; deferring to upstream priority

**REQ-011.3:** History should be written to the field "history".

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6176
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-011.4:** It can be configured whether history should be written or not like properties, headers and body.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6317
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-011.5:** URL: - includeHistory propery makes inclusion of history configurable - history stored as list within property "history" in the data object like headers, etc.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5979
  - No strong signals; deferring to upstream priority

**REQ-011.6:** [KARAF-7257] Make inclusion of history configurable.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | inclusion of history |

> **Canonical:** The system shall inclusion of history.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5394
  - No strong signals; deferring to upstream priority

**REQ-011.7:** [KARAF-7257] Make inclusion of history configurable for EventNotifier as well.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | inclusion of history |

> **Canonical:** The system shall inclusion of history.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5666
  - No strong signals; deferring to upstream priority

---

## REQ-022: Preventing Kar File

**Priority:** 🟢 LOW
**Summary:** kar file not installed automatically from deploy folder . featuresService > listFeatures() doesn't have entries for feature . only when after starting the karaf, it is picked up .
**Analysis:** Cluster 'Preventing Kar File' contains 7 requirement(s) grouped by semantic similarity. Cluster priority: LOW. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-022.1:** kar file not installed automatically from deploy folder.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5904
  - No strong signals; deferring to upstream priority

**REQ-022.2:** With 4.2.9 I used to keep the kar file in deploy folder and when karaf used to start, it used to pick the kar file for installing the feature from my code where FeaturesService > listFeatures() had the entries for kar file feature.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5783
  - No strong signals; deferring to upstream priority

**REQ-022.3:** But in {}4.2.14{}, on starting karaf FeaturesService > listFeatures() doesn't have entries for kar file feature.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5528
  - No strong signals; deferring to upstream priority

**REQ-022.4:** This is preventing kar file to load and required feature/s are not installed.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | preventing |
| **Feature** | kar file |

> **Canonical:** The system shall preventing kar file.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6166
  - Strong mandatory language: 'required'

**REQ-022.5:** Only when after starting the karaf, if I put the kar file in deploy folder, it is picked up.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | after starting the karaf |

> **Canonical:** The system shall after starting the karaf.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5700
  - No strong signals; deferring to upstream priority

**REQ-022.6:** I need to put the kar file in deploy well in advance.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | put |
| **Feature** | kar file |

> **Canonical:** The system shall put kar file.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5210
  - High importance due to mandatory requirement ('need') (+1)

**REQ-022.7:** I can't add the repository as there will be variety of kar file that can be put inside deploy folder based on requirement.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | add |
| **Feature** | repository |

> **Canonical:** The system shall add repository.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5963
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-025: Update Spi-Fly Metadata

**Priority:** 🟢 LOW
**Summary:** woodstox provides SPI-Fly metadata since version 6.3.0 . current specs feature repo references woodstx-6.2.4 .
**Analysis:** Cluster 'Update Spi-Fly Metadata' contains 5 requirement(s) grouped by semantic similarity. Cluster priority: LOW. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-025.1:** I strongly suspect this relates to wiring Woodstox.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5032
  - No strong signals; deferring to upstream priority

**REQ-025.2:** Woodstox provides SPI-Fly metadata since version 6.3.0, so as long as SPI-Fly is pulled in (as it should be by users of woodstox), everything will Just Work(tm).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | provides |
| **Feature** | SPI-Fly metadata |

> **Canonical:** The system shall provides SPI-Fly metadata.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6092
  - High importance due to mandatory requirement ('will') (+1)

**REQ-025.3:** Update woodstox to 6.2.8.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | woodstox |
| **Action** | Update |

> **Canonical:** woodstox shall Update.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5369
  - No strong signals; deferring to upstream priority

**REQ-025.4:** Current specs feature repo references woodstox-6.2.4.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | repo references |

> **Canonical:** The system shall repo references.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5486
  - No strong signals; deferring to upstream priority

**REQ-025.5:** [KARAF-7501] Update woodstox to 6.2.8.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | woodstox |
| **Action** | Update |

> **Canonical:** woodstox shall Update.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5261
  - No strong signals; deferring to upstream priority

---

## REQ-033: Global Root Context Path Available

**Priority:** 🟢 LOW
**Summary:** the global root context path can be changed from / to /foo in Karaf . it was possible to implement a REST bundle mapped to "/example/api" context path .
**Analysis:** Cluster 'Global Root Context Path Available' contains 4 requirement(s) grouped by semantic similarity. Cluster priority: LOW. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-033.1:** Alternatively, how can the global root context path be changed from / to /foo in Karaf?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | global root context path |

> **Canonical:** The system shall global root context path.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5475
  - High user impact: 'global'

**REQ-033.2:** Overlapped context path conflict between WAB and REST bundles.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Overlapped |
| **Feature** | context path conflict |

> **Canonical:** The system shall Overlapped context path conflict.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5650
  - No strong signals; deferring to upstream priority

**REQ-033.3:** Before karaf-4.4, it was possible to implement a REST bundle mapped to "/example/api" root context path beside a WAB bundle mapped to inner "/example" context path : REST services are available at "/example/api" from any "/example" frontend resource hosted in the WAB.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | implement |
| **Feature** | REST bundle mapped |
| **Quality** | available |

> **Canonical:** The system shall implement REST bundle mapped with available requirements.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6097
  - Specifies essential quality attributes: 'available' (+1)

**REQ-033.4:** Should REST and WAB contexts be adjusted in order to work together ?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | REST |
| **Feature** | and WAB contexts |

> **Canonical:** The system shall REST and WAB contexts.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5333
  - Medium importance due to expected requirement ('should') (+0.5)

---

## REQ-037: Before Invoking

**Priority:** 🟢 LOW
**Summary:** "pid" is the SERVICEPID of the ManagedServiceFactory . the service pid should be checked against the configuration's factory PID, not the configuration PID itself . cfg.json is an extension for json files .
**Analysis:** Cluster 'Before Invoking' contains 10 requirement(s) grouped by semantic similarity. Cluster priority: LOW. Clustering quality (silhouette): 0.66 (good).

### Requirements

**REQ-037.1:** For more information, the culprit is this line in the code handling ManagedServiceFactory configurations, which is performed before invoking the "{}factory.updated{}" method: where "pid" is the SERVICEPID of the ManagedServiceFactory, which is "org.ops4j.datasource" for PAX JDBC.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | before invoking |

> **Canonical:** The system shall before invoking.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5730
  - No strong signals; deferring to upstream priority

**REQ-037.2:** As far as I can tell, for ManagedServiceFactory the SERVICEPID correspondence should be checked against the configuration's factory PID, not the configuration PID itself.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6193
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-037.3:** Additionally, the line should be changed too, in order to pass to the ManagedServiceFactory update method, the actual configuration PID, not the "base" factory PID.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6647
  - Medium importance due to expected requirement ('should') (+0.5)

**REQ-037.4:** Service PID for a JSON configuration.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | JSON configuration |

> **Canonical:** The system shall JSON configuration.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5750
  - No strong signals; deferring to upstream priority

**REQ-037.5:** For example I created a test.cfg.json: I can see that Karaf read this config viac config:list But what is little surprise for me is that a service pid is "test.cfg".

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5262
  - No strong signals; deferring to upstream priority

**REQ-037.6:** I assume that cfg.json is an extension for json files in the Karaf and the service pid is constructed as <pid>.cfg.json.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5644
  - No strong signals; deferring to upstream priority

**REQ-037.7:** We have lot of blueprints where config (with cfg extension) is referenced with "<pid>.cfg" scheme.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | blueprints |

> **Canonical:** The system shall blueprints.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5636
  - No strong signals; deferring to upstream priority

**REQ-037.8:** Service PID for JSON is created by this method As for me it would be better if parseFilename created pid also from a file extension, what do you mean?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | if parseFilename created pid also from a file extension |

> **Canonical:** The system shall if parseFilename created pid also from a file extension.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5368
  - No strong signals; deferring to upstream priority

**REQ-037.9:** Pid will be the same i.e .cfg .config .cfg.json all will have the same pid.{color:#888888} {color}.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5987
  - Cosmetic/minor classification: 'color' (-2)
  - High importance due to mandatory requirement ('will') (+1)

**REQ-037.10:** The ConfigurationPID provides already a method which takes a file extension into account and has tests for different extensions (and result is always the same PID).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6152
  - No strong signals; deferring to upstream priority

---

## REQ-045: Cluster 45

**Priority:** 🟢 LOW
**Summary:** URL: -- URL above to go to the specific comment.
**Analysis:** Cluster 'Cluster 45' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-045.1:** URL: -- URL above to go to the specific comment.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5444
  - No strong signals; deferring to upstream priority

---

## REQ-048: Jackson Features

**Priority:** 🟢 LOW
**Summary:** use Jackson features instead of individual bundles . add feature dependencies dependencys for clients that can be used with remote providers .
**Analysis:** Cluster 'Jackson Features' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-048.1:** URL: - Use Jackson features instead of individual bundles - Add feature dependencies dependences for clients that can be use with remote providers, i.e.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Use |
| **Feature** | Jackson features |

> **Canonical:** The system shall Use Jackson features.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6169
  - No strong signals; deferring to upstream priority

---

## REQ-050: Cluster 50

**Priority:** 🟢 LOW
**Summary:** The REST Example installation is working fine on my laptop.
**Analysis:** Cluster 'Cluster 50' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-050.1:** The REST Example installation is working fine on my laptop.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5155
  - No strong signals; deferring to upstream priority

---

## REQ-051: Cluster 51

**Priority:** 🟢 LOW
**Summary:** Upgrade to equinox 3.17.100.
**Analysis:** Cluster 'Cluster 51' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-051.1:** Upgrade to equinox 3.17.100.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5129
  - No strong signals; deferring to upstream priority

---

## REQ-052: Cluster 52

**Priority:** 🟢 LOW
**Summary:** :slightlysmilingface: -- URL above to go to the specific comment.
**Analysis:** Cluster 'Cluster 52' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-052.1:** :slightlysmilingface: -- URL above to go to the specific comment.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5202
  - No strong signals; deferring to upstream priority

---

## REQ-053: Create Dedicated Jira For Equinox

**Priority:** 🟢 LOW
**Summary:** @wborn indeed, let me create a dedicated Jira for equinox 3.17.200.
**Analysis:** Cluster 'Create Dedicated Jira For Equinox' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-053.1:** @wborn indeed, let me create a dedicated Jira for equinox 3.17.200.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | create |
| **Feature** | dedicated Jira for equinox |

> **Canonical:** The system shall create dedicated Jira for equinox.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5014
  - No strong signals; deferring to upstream priority

---

## REQ-054: Cluster 54

**Priority:** 🟢 LOW
**Summary:** -- URL above to go to the specific comment.
**Analysis:** Cluster 'Cluster 54' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-054.1:** -- URL above to go to the specific comment.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5242
  - No strong signals; deferring to upstream priority

---

## REQ-056: Support End-State Jaas Apis

**Priority:** 🟢 LOW
**Summary:** JDK 11 and 17 do not support the end-state JAAS APIs (specifically Subject.current()) 2.
**Analysis:** Cluster 'Support End-State Jaas Apis' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-056.1:** JDK 11 and 17 do not support the end-state JAAS APIs (specifically Subject.current()) 2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | support |
| **Feature** | end-state JAAS APIs |

> **Canonical:** The system shall support end-state JAAS APIs.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5728
  - No strong signals; deferring to upstream priority

---

## REQ-057: Cluster 57

**Priority:** 🟢 LOW
**Summary:** users switch JDKs for the same Karaf and any code that uses JAAS security APIs .
**Analysis:** Cluster 'Cluster 57' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-057.1:** Mixing JAAS APIs will break if users switch JDKs for the same Karaf and any code that uses JAAS security APIs.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | break |
| **Constraint** | if users switch JDKs for the same Karaf and any code |

> **Canonical:** The system shall break if users switch JDKs for the same Karaf and any code.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6331
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-058: Cluster 58

**Priority:** 🟢 LOW
**Summary:** Upgrade to bndlib 6.3.1.
**Analysis:** Cluster 'Cluster 58' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-058.1:** Upgrade to bndlib 6.3.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5248
  - No strong signals; deferring to upstream priority

---

## REQ-059: Cluster 59

**Priority:** 🟢 LOW
**Summary:** [KARAF-7472] Upgrade to bndlib 6.3.1.
**Analysis:** Cluster 'Cluster 59' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-059.1:** [KARAF-7472] Upgrade to bndlib 6.3.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5142
  - No strong signals; deferring to upstream priority

---

## REQ-060: Cluster 60

**Priority:** 🟢 LOW
**Summary:** Apache karaf throwing message exception when it hits StringUtils.containsIgnoreCase in code( commons-lang3 jar).
**Analysis:** Cluster 'Cluster 60' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-060.1:** Apache karaf throwing message exception when it hits StringUtils.containsIgnoreCase in code( commons-lang3 jar).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | when it hits StringUtils.containsIgnoreCase in code( commons-lang3 jar) |

> **Canonical:** The system shall when it hits StringUtils.containsIgnoreCase in code( commons-lang3 jar).

**Priority: LOW** | Uncalibrated Classifier Score: 0.5399
  - No strong signals; deferring to upstream priority

---

## REQ-061: When I Have Debugged The Code

**Priority:** 🟢 LOW
**Summary:** it throws exceptions at stringUtils.containsIgnoreCase() .
**Analysis:** Cluster 'When I Have Debugged The Code' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-061.1:** It gives me a message exception and when I have debugged the code remotely I see it throws exceptions at the following method: StringUtils.containsIgnoreCase().

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | when I have debugged the code |

> **Canonical:** The system shall when I have debugged the code.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5541
  - No strong signals; deferring to upstream priority

---

## REQ-063: Cluster 63

**Priority:** 🟢 LOW
**Summary:** The static config component, used in static Karaf runtimes, does not correctly handle Factory PIDs.
**Analysis:** Cluster 'Cluster 63' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-063.1:** The static config component, used in static Karaf runtimes, does not correctly handle Factory PIDs.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5940
  - No strong signals; deferring to upstream priority

---

## REQ-064: Static Configuration

**Priority:** 🟢 LOW
**Summary:** features leveraging factory configurations, like PAX JDBC, does not detect static configuration defined in the karaf etc folder.
**Analysis:** Cluster 'Static Configuration' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-064.1:** As a result, features leveraging factory configurations, like PAX JDBC, does not detect static configuration defined in the karaf etc folder.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | static configuration |

> **Canonical:** The system shall static configuration.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6008
  - No strong signals; deferring to upstream priority

---

## REQ-065: Cluster 65

**Priority:** 🟢 LOW
**Summary:** the configuration PID would be defined in a file named "org.ops4j.datasource-dsname.cfg" in the Karaf's etc directory .
**Analysis:** Cluster 'Cluster 65' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-065.1:** As an example, for a DS configuration of Pax JDBC, the configuration PID would be defined in a file named "org.ops4j.datasource-dsname.cfg" inside the Karaf's etc directory, so its PID would be "org.ops4j.datasource-dsname", with the factory PID "org.ops4j.datasource".

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6073
  - No strong signals; deferring to upstream priority

---

## REQ-066: Cluster 66

**Priority:** 🟢 LOW
**Summary:** the static config component of Karaf should be changed in order to check for the configuration correspondence on the factory PID.
**Analysis:** Cluster 'Cluster 66' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-066.1:** So, the static config component of Karaf should be changed, in order to check for the configuration correspondence on the factory PID.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6229
  - Medium importance due to expected requirement ('should') (+0.5)

---

## REQ-067: Remove Our Patching Of Javax.Xml .Ws

**Priority:** 🟢 LOW
**Summary:** As noted in it seems we can remove our patching of javax.xml(.ws) by including SPI Fly directly in the system.
**Analysis:** Cluster 'Remove Our Patching Of Javax.Xml .Ws' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-067.1:** As noted in it seems we can remove our patching of javax.xml(.ws) by including SPI Fly directly in the system.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | remove |
| **Feature** | our patching of javax.xml(.ws |

> **Canonical:** The system shall remove our patching of javax.xml(.ws.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5714
  - No strong signals; deferring to upstream priority

---

## REQ-068: Cluster 68

**Priority:** 🟢 LOW
**Summary:** This wiring we are seeking to replace was introduced KARAF-5680.
**Analysis:** Cluster 'Cluster 68' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-068.1:** This wiring we are seeking to replace was introduced KARAF-5680.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | replace |

> **Canonical:** The system shall replace.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5331
  - No strong signals; deferring to upstream priority

---

## REQ-069: Cluster 69

**Priority:** 🟢 LOW
**Summary:** URL: specs.locator and related logic just dances around the need to integrate with ServiceLoader.
**Analysis:** Cluster 'Cluster 69' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-069.1:** URL: specs.locator and related logic just dances around the need to integrate with ServiceLoader.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | integrate |

> **Canonical:** The system shall integrate.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5641
  - High importance due to mandatory requirement ('need') (+1)

---

## REQ-070: Cluster 70

**Priority:** 🟢 LOW
**Summary:** we should be bridging to either # SPI-Fly as a consumer, or # XML Parser Service as specified as OSGi Companion R8 .
**Analysis:** Cluster 'Cluster 70' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-070.1:** So, as far as I am reading this right, specification-wise, we should be bridging to either # SPI-Fly as a consumer, or # XML Parser Service as specified as OSGi Companion R8 The former boils down to a Require-Capability header, which can be added via the wrap: protocol.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6030
  - High importance due to mandatory requirement ('require') (+1)

---

## REQ-071: Cluster 71

**Priority:** 🟢 LOW
**Summary:** features.core implies Jackson, which implies woodstox . our JSON library brings into the picture a StAX implementation .
**Analysis:** Cluster 'Cluster 71' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-071.1:** Also note that features.core implies Jackson, which implies woodstox, which implies stax2-api: our JSON library brings into the picture a StAX implementation which has its own OSGi injection mechanism.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5568
  - No strong signals; deferring to upstream priority

---

## REQ-072: Say All Karaf Installations

**Priority:** 🟢 LOW
**Summary:** we can say all Karaf installations are using woodStox for XML parsing .
**Analysis:** Cluster 'Say All Karaf Installations' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-072.1:** We need to decide how this dependency is integrated: we can say all Karaf installations are using WoodStox for XML parsing -- which feels like a third parsing option.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | say |
| **Feature** | all Karaf installations |

> **Canonical:** The system shall say all Karaf installations.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5832
  - High importance due to mandatory requirement ('need') (+1)

---

## REQ-073: Cluster 73

**Priority:** 🟢 LOW
**Summary:** I placed it in a module within the existing examples project only for local testing purpose .
**Analysis:** Cluster 'Cluster 73' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-073.1:** I placed it in a module within the existing examples project only for local testing purpose, so please don't mind the official groupId/package..

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5317
  - No strong signals; deferring to upstream priority

---

## REQ-074: Cluster 74

**Priority:** 🟢 LOW
**Summary:** Upgrade to jakarta.el-api 3.0.3.
**Analysis:** Cluster 'Cluster 74' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-074.1:** Upgrade to jakarta.el-api 3.0.3.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5232
  - No strong signals; deferring to upstream priority

---

## REQ-075: Cluster 75

**Priority:** 🟢 LOW
**Summary:** [KARAF-7574] Upgrade to jakarta.el-api 3.0.3.
**Analysis:** Cluster 'Cluster 75' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-075.1:** [KARAF-7574] Upgrade to jakarta.el-api 3.0.3.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5128
  - No strong signals; deferring to upstream priority

---

## REQ-076: Update Pax Transx

**Priority:** 🟢 LOW
**Summary:** Update Pax Transx, Pax JMS and Pax JDBC.
**Analysis:** Cluster 'Update Pax Transx' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-076.1:** Update Pax Transx, Pax JMS and Pax JDBC.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Update |
| **Feature** | Pax Transx |

> **Canonical:** The system shall Update Pax Transx.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5612
  - No strong signals; deferring to upstream priority

---

## REQ-077: Cluster 77

**Priority:** 🟢 LOW
**Summary:** org.apache.karaf.itests.examples.JpaExampleTest fails with: checking...
**Analysis:** Cluster 'Cluster 77' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-077.1:** org.apache.karaf.itests.examples.JpaExampleTest fails with: checking...

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5174
  - No strong signals; deferring to upstream priority

---

## REQ-079: Fix Integration Tests

**Priority:** 🟢 LOW
**Summary:** [KARAF-7057] Fix integration tests after Pax Transx/JMS/JDBC update.
**Analysis:** Cluster 'Fix Integration Tests' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-079.1:** [KARAF-7057] Fix integration tests after Pax Transx/JMS/JDBC update.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Fix integration tests |
| **Constraint** | after Pax Transx/JMS/JDBC |

> **Canonical:** The system shall Fix integration tests after Pax Transx/JMS/JDBC.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5746
  - No strong signals; deferring to upstream priority

---

## REQ-081: Cluster 81

**Priority:** 🟢 LOW
**Summary:** Upgrade to orientdb-client 3.2.15.
**Analysis:** Cluster 'Cluster 81' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-081.1:** Upgrade to orientdb-client 3.2.15.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5368
  - No strong signals; deferring to upstream priority

---

## REQ-084: Data Types

**Priority:** 🟢 LOW
**Summary:** JSON configuration includes data types desribed in section 150.3.4 of the OSGi 8 Compendium .
**Analysis:** Cluster 'Data Types' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-084.1:** URL: - JSON configuration includes data types desribed in section 150.3.4 of the OSGi 8 Compendium - Corrected XML schema definition of the features file.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | data types |

> **Canonical:** The system shall data types.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5804
  - No strong signals; deferring to upstream priority

---

## REQ-085: Cluster 85

**Priority:** 🟢 LOW
**Summary:** KARAF-7708 Add example and test for JSON configuration (#1725) KARAF-7708 Add example and test for JSON configuration Co-authored-by: Paul Spencer.
**Analysis:** Cluster 'Cluster 85' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-085.1:** KARAF-7708 Add example and test for JSON configuration (#1725) KARAF-7708 Add example and test for JSON configuration Co-authored-by: Paul Spencer.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5234
  - No strong signals; deferring to upstream priority

---

## REQ-086: Cluster 86

**Priority:** 🟢 LOW
**Summary:** URL: URL above to go to the specific comment.
**Analysis:** Cluster 'Cluster 86' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-086.1:** URL: URL above to go to the specific comment.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5471
  - No strong signals; deferring to upstream priority

---

## REQ-087: Cluster 87

**Priority:** 🟢 LOW
**Summary:** Aligning commons-pool2 from enterprise features repo with pax-jdbc and pax-jms.
**Analysis:** Cluster 'Cluster 87' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-087.1:** Aligning commons-pool2 from enterprise features repo with pax-jdbc and pax-jms.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5874
  - No strong signals; deferring to upstream priority

---

## REQ-088: Cluster 88

**Priority:** 🟢 LOW
**Summary:** Karaf client should be updated to use slf4j2.
**Analysis:** Cluster 'Cluster 88' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-088.1:** Karaf client should be updated to use slf4j2.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | client |
| **Action** | use |

> **Canonical:** client shall use.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6605
  - Medium importance due to expected requirement ('should') (+0.5)

---

## REQ-089: Slf4J Provider

**Priority:** 🟢 LOW
**Summary:** KARAF-7898: Use slf4j provider in Karaf client.
**Analysis:** Cluster 'Slf4J Provider' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-089.1:** KARAF-7898: Use slf4j provider in Karaf client.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Use |
| **Feature** | slf4j provider |

> **Canonical:** The system shall Use slf4j provider.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5756
  - No strong signals; deferring to upstream priority

---

## REQ-090: Upgrade Extension

**Priority:** 🟢 LOW
**Summary:** [KARAF-7451] Upgrade extension to .cfg.json by default.
**Analysis:** Cluster 'Upgrade Extension' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-090.1:** [KARAF-7451] Upgrade extension to .cfg.json by default.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | Upgrade extension |

> **Canonical:** The system shall Upgrade extension.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5413
  - No strong signals; deferring to upstream priority

---

## REQ-091: Cluster 91

**Priority:** 🟢 LOW
**Summary:** KARAF-7691 Prevent SocketException on status check.
**Analysis:** Cluster 'Cluster 91' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-091.1:** KARAF-7691 Prevent SocketException on status check.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | SocketException |
| **Action** | Prevent |

> **Canonical:** SocketException shall Prevent.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5894
  - No strong signals; deferring to upstream priority

---

## REQ-095: Installation

**Priority:** 🟢 LOW
**Summary:** a vanilla Karaf installation was created w/ some additional components .
**Analysis:** Cluster 'Installation' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-095.1:** After the creation of a vanilla Karaf installation w/ some additional components I did wrap the installation into a docker image/container.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | installation |

> **Canonical:** The system shall installation.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5560
  - No strong signals; deferring to upstream priority

---

## REQ-096: Cluster 96

**Priority:** 🟢 LOW
**Summary:** the route will be deployed as expected and is running properly .
**Analysis:** Cluster 'Cluster 96' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-096.1:** Steps to reproduce Base installation Feature installation Testing the pre-installed Karaf sample1.xml looks like The route will be deployed as expected and is running properly.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6011
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-097: Cluster 97

**Priority:** 🟢 LOW
**Summary:** I could reproduce the behaviour w/ Apache Karaf 4.4.1 as well.
**Analysis:** Cluster 'Cluster 97' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-097.1:** I could reproduce the behaviour w/ Apache Karaf 4.4.1 as well.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | behaviour |
| **Action** | reproduce |

> **Canonical:** behaviour shall reproduce.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5481
  - Weak/optional language: 'could'

---

## REQ-098: Cluster 98

**Priority:** 🟢 LOW
**Summary:** jbonofre's image is a final image . it's possible to install the features as needed .
**Analysis:** Cluster 'Cluster 98' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-098.1:** [jbonofre] Other way around, might it be possible to take the official image, start it and install the features as needed, than create a final image from?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5311
  - Weak/optional language: 'might'

---

## REQ-099: Update Bouncycastle To

**Priority:** 🟢 LOW
**Summary:** KARAF-7710 - Update BouncyCastle to 1.75.
**Analysis:** Cluster 'Update Bouncycastle To' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-099.1:** KARAF-7710 - Update BouncyCastle to 1.75.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Update |
| **Feature** | BouncyCastle |

> **Canonical:** The system shall Update BouncyCastle.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5319
  - No strong signals; deferring to upstream priority

---

## REQ-101: Deploy Several Spring Boot Apps

**Priority:** 🟢 LOW
**Summary:** my ultimate goal is to deploy several Spring Boot apps as WARs . based on context-path .
**Analysis:** Cluster 'Deploy Several Spring Boot Apps' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-101.1:** My ultimate goal is to deploy several Spring Boot apps as WARs to let Karaf's Jetty route calls to these apps based on their context-path .

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | deploy |
| **Feature** | several Spring Boot apps |

> **Canonical:** The system shall deploy several Spring Boot apps.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5727
  - No strong signals; deferring to upstream priority

---

## REQ-102: Cluster 102

**Priority:** 🟢 LOW
**Summary:** This occurs either via config:delete or webconsole.
**Analysis:** Cluster 'Cluster 102' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-102.1:** This occurs either via config:delete or webconsole.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | delete |

> **Canonical:** The system shall delete.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5898
  - No strong signals; deferring to upstream priority

---

## REQ-103: Cluster 103

**Priority:** 🟢 LOW
**Summary:** If Karaf is restarted, the configuration will be recreated.
**Analysis:** Cluster 'Cluster 103' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-103.1:** If Karaf is restarted, the configuration will be recreated.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | configuration |

> **Canonical:** configuration shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6146
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-104: Cluster 104

**Priority:** 🟢 LOW
**Summary:** I think it also occurred when creating config via config: edit.
**Analysis:** Cluster 'Cluster 104' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-104.1:** I think it also occurred when creating config via config: edit.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | when creating config via config |

> **Canonical:** The system shall when creating config via config.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5269
  - No strong signals; deferring to upstream priority

---

## REQ-105: Cluster 105

**Priority:** 🟢 LOW
**Summary:** Upgrade to Pax JMS 1.1.1.
**Analysis:** Cluster 'Cluster 105' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-105.1:** Upgrade to Pax JMS 1.1.1.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5138
  - No strong signals; deferring to upstream priority

---

## REQ-109: Cluster 109

**Priority:** 🟢 LOW
**Summary:** @jbonofre would you please go ahead and merge to main and 4.4.x branch once the tests pass?
**Analysis:** Cluster 'Cluster 109' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-109.1:** @jbonofre would you please go ahead and merge to main and 4.4.x branch once the tests pass?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | once the tests pass |

> **Canonical:** The system shall once the tests pass.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5052
  - No strong signals; deferring to upstream priority

---

## REQ-113: Cluster 113

**Priority:** 🟢 LOW
**Summary:** This will cause an OOM : Bellow is a screenshot from the Memory investigation dump: !image-2021-03-17-10-09-59-994.png!
**Analysis:** Cluster 'Cluster 113' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-113.1:** This will cause an OOM : Bellow is a screenshot from the Memory investigation dump: !image-2021-03-17-10-09-59-994.png!

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | cause |

> **Canonical:** The system shall cause.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5399
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-114: Add Config

**Priority:** 🟢 LOW
**Summary:** Is it possible to add a config to enable/disable this caommand?
**Analysis:** Cluster 'Add Config' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-114.1:** Is it possible to add a config to enable/disable this caommand?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | add |
| **Feature** | config |

> **Canonical:** The system shall add config.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5413
  - Repeatedly requested feature ('config' mentioned in 19/646 items) (+1)

---

## REQ-115: Cluster 115

**Priority:** 🟢 LOW
**Summary:** You can take a look at the doc here to get more details.
**Analysis:** Cluster 'Cluster 115' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-115.1:** You can take a look at the doc here to get more details.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | look |
| **Action** | take |

> **Canonical:** look shall take.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5042
  - No strong signals; deferring to upstream priority

---

## REQ-116: Disable Access

**Priority:** 🟢 LOW
**Summary:** # you can disable access to commands using ACL (as explained by Freeman).
**Analysis:** Cluster 'Disable Access' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-116.1:** # you can disable access to commands using ACL (as explained by Freeman).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | disable |
| **Feature** | access |

> **Canonical:** The system shall disable access.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5710
  - No strong signals; deferring to upstream priority

---

## REQ-117: Provide Karaf Specs

**Priority:** 🟢 LOW
**Summary:** Actually , I plan to provide Karaf specs with Jakarta namespace support.
**Analysis:** Cluster 'Provide Karaf Specs' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-117.1:** Actually , I plan to provide Karaf specs with Jakarta namespace support.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | provide |
| **Feature** | Karaf specs |

> **Canonical:** The system shall provide Karaf specs.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5652
  - No strong signals; deferring to upstream priority

---

## REQ-118: Cluster 118

**Priority:** 🟢 LOW
**Summary:** the plan B is to create wrapping in Karaf directly . it's still possible to wrap with "uber" bundles .
**Analysis:** Cluster 'Cluster 118' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-118.1:** If it's too challenging, the plan B is to create wrapping in Karaf directly (it's still possible to wrap with "uber" bundles wrapping the third party projects).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5884
  - No strong signals; deferring to upstream priority

---

## REQ-119: Pr

**Priority:** 🟢 LOW
**Summary:** For Jakarta namespace, we have a PR in progress to provide them as feature.
**Analysis:** Cluster 'Pr' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-119.1:** For Jakarta namespace, we have a PR in progress to provide them as feature.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | PR |

> **Canonical:** The system shall PR.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5569
  - No strong signals; deferring to upstream priority

---

## REQ-120: Timed Out

**Priority:** 🟢 LOW
**Summary:** This is from test client: client should have timed out before 2nd date command, but it didn't.
**Analysis:** Cluster 'Timed Out' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-120.1:** This is from test client: client should have timed out before 2nd date command, but it didn't.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | client |
| **Feature** | timed out |
| **Constraint** | before 2nd date command |

> **Canonical:** client shall timed out before 2nd date command.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5362
  - Medium importance due to expected requirement ('should') (+0.5)

---

## REQ-121: Cluster 121

**Priority:** 🟢 LOW
**Summary:** our containers started running out of memory and it was caused by many "client" instances open within container.
**Analysis:** Cluster 'Cluster 121' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-121.1:** We only noticed that because our containers started running out of memory and it was caused by many "client" instances open within container.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5510
  - No strong signals; deferring to upstream priority

---

## REQ-122: Cluster 122

**Priority:** 🟢 LOW
**Summary:** After 90s, I confirm that the client is not disconnected whereas it should.
**Analysis:** Cluster 'Cluster 122' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-122.1:** After 90s, I confirm that the client is not disconnected whereas it should.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Actor** | client |
| **Constraint** | After 90s |

> **Canonical:** client shall After 90s.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5574
  - Medium importance due to expected requirement ('should') (+0.5)

---

## REQ-123: Cluster 123

**Priority:** 🟢 LOW
**Summary:** The work-in-progress branch is for you [jbonofre] to check.
**Analysis:** Cluster 'Cluster 123' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-123.1:** The work-in-progress branch is for you [jbonofre] to check.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5474
  - No strong signals; deferring to upstream priority

---

## REQ-124: Manual Merge

**Priority:** 🟢 LOW
**Summary:** I will do a manual merge to test and squash.
**Analysis:** Cluster 'Manual Merge' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-124.1:** I will do a manual merge to test and squash.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | do |
| **Feature** | manual merge |

> **Canonical:** The system shall do manual merge.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5070
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-125: Module

**Priority:** 🟢 LOW
**Summary:** Fix --patch-module on Instance startup.
**Analysis:** Cluster 'Module' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-125.1:** Fix --patch-module on Instance startup.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | module |

> **Canonical:** The system shall module.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5721
  - No strong signals; deferring to upstream priority

---

## REQ-126: Cluster 126

**Priority:** 🟢 LOW
**Summary:** the path used in --patch-module is not fully correct when starting child instance . root instance instead of absolute path is incorrect .
**Analysis:** Cluster 'Cluster 126' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-126.1:** When starting child instance (in the InstanceService), the path used in --patch-module is not fully correct (relative to root instance instead of absolute path).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6079
  - No strong signals; deferring to upstream priority

---

## REQ-127: Cluster 127

**Priority:** 🟢 LOW
**Summary:** KARAF-7669: Fix --patch-module on child instances.
**Analysis:** Cluster 'Cluster 127' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-127.1:** KARAF-7669: Fix --patch-module on child instances.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5524
  - No strong signals; deferring to upstream priority

---

## REQ-128: Set Compiler Target Version

**Priority:** 🟢 LOW
**Summary:** Set compiler target version to 11.
**Analysis:** Cluster 'Set Compiler Target Version' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-128.1:** Set compiler target version to 11.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Set |
| **Feature** | compiler target version |

> **Canonical:** The system shall Set compiler target version.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5851
  - No strong signals; deferring to upstream priority

---

## REQ-129: Change Lot Of Files

**Priority:** 🟢 LOW
**Summary:** .cfg for every cm:managed-properties element will be appendable .
**Analysis:** Cluster 'Change Lot Of Files' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-129.1:** That is why I will have to change lot of files if it is necessary to append .cfg for every cm:managed-properties elements.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | change |
| **Feature** | lot of files |
| **Constraint** | if it is necessary to append .cfg |

> **Canonical:** The system shall change lot of files if it is necessary to append .cfg.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5745
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-130: Cluster 130

**Priority:** 🟢 LOW
**Summary:** I fixed that in FileInstall 3.7.4 (and so in Karaf 4.2.15 currently in vote).
**Analysis:** Cluster 'Cluster 130' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-130.1:** I fixed that in FileInstall 3.7.4 (and so in Karaf 4.2.15 currently in vote).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5423
  - No strong signals; deferring to upstream priority

---

## REQ-131: Cluster 131

**Priority:** 🟢 LOW
**Summary:** KARAF-7795 Fix handling of custom info providers in shell:info command.
**Analysis:** Cluster 'Cluster 131' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-131.1:** KARAF-7795 Fix handling of custom info providers in shell:info command.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5768
  - No strong signals; deferring to upstream priority

---

## REQ-134: Cluster 134

**Priority:** 🟢 LOW
**Summary:** the Subject should be created with the readOnly flag set to 'true'
**Analysis:** Cluster 'Cluster 134' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-134.1:** To ensure any Karaf command or other module using the Subject do not modify the contents, the Subject should be created with the readOnly flag set to 'true'.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.6816
  - Medium importance due to expected requirement ('should') (+0.5)

---

## REQ-135: Cluster 135

**Priority:** 🟢 LOW
**Summary:** I suspect some amount of pruning will be in order.
**Analysis:** Cluster 'Cluster 135' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-135.1:** I suspect some amount of pruning will be in order.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5027
  - High importance due to mandatory requirement ('will') (+1)

---

## REQ-136: Build On Services

**Priority:** 🟢 LOW
**Summary:** This change breaks build on services/interceptor/impl .
**Analysis:** Cluster 'Build On Services' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-136.1:** This change breaks build on services/interceptor/impl .

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | build on services |

> **Canonical:** The system shall build on services.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5645
  - No strong signals; deferring to upstream priority

---

## REQ-137: Cluster 137

**Priority:** 🟢 LOW
**Summary:** FYI, as mentioned in the Jira, this change breaks itests on services/interceptor/impl.
**Analysis:** Cluster 'Cluster 137' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-137.1:** FYI, as mentioned in the Jira, this change breaks itests on services/interceptor/impl.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5487
  - No strong signals; deferring to upstream priority

---

## REQ-138: Cluster 138

**Priority:** 🟢 LOW
**Summary:** I'm checking why it seems to work on Jenkins (I tested on two different machines locally).
**Analysis:** Cluster 'Cluster 138' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-138.1:** I'm checking why it seems to work on Jenkins (I tested on two different machines locally).

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5027
  - No strong signals; deferring to upstream priority

---

## REQ-139: Init Jmxconnectorserver

**Priority:** 🟢 LOW
**Summary:** Can't init JMXConnectorServer.
**Analysis:** Cluster 'Init Jmxconnectorserver' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-139.1:** Can't init JMXConnectorServer.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | init JMXConnectorServer |

> **Canonical:** The system shall init JMXConnectorServer.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5046
  - No strong signals; deferring to upstream priority

---

## REQ-141: Cluster 141

**Priority:** 🟢 LOW
**Summary:** Karaf is built by karaf-maven-plugin.
**Analysis:** Cluster 'Cluster 141' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-141.1:** Karaf is built by karaf-maven-plugin.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5439
  - No strong signals; deferring to upstream priority

---

## REQ-142: Race Condition

**Priority:** 🟢 LOW
**Summary:** Yes, but it could be a race condition depending how you build your karaf distribution.
**Analysis:** Cluster 'Race Condition' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-142.1:** Yes, but it could be a race condition depending how you build your karaf distribution.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | race condition |

> **Canonical:** The system shall race condition.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5218
  - Weak/optional language: 'could'

---

## REQ-143: Cluster 143

**Priority:** 🟢 LOW
**Summary:** We are trying to connect to karaf server 4.3.6 via ssh in C# using ssh.net library ( ) .
**Analysis:** Cluster 'Cluster 143' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-143.1:** We are trying to connect to karaf server 4.3.6 via ssh in C# using ssh.net library ( ) .

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | connect |

> **Canonical:** The system shall connect.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5408
  - No strong signals; deferring to upstream priority

---

## REQ-145: Cluster 145

**Priority:** 🟢 LOW
**Summary:** pax-url-aether is also affected by the commons-io vulnerabilities, as it contains an embedded old version of commons-io.
**Analysis:** Cluster 'Cluster 145' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-145.1:** pax-url-aether is also affected by the commons-io vulnerabilities, as it contains an embedded old version of commons-io.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5827
  - No strong signals; deferring to upstream priority

---

## REQ-146: Cluster 146

**Priority:** 🟢 LOW
**Summary:** We have to merge #1805 to have spifly feature resolve.
**Analysis:** Cluster 'Cluster 146' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-146.1:** We have to merge #1805 to have spifly feature resolve.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | merge |
| **Feature** | #1805 |

> **Canonical:** The system shall merge #1805.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5565
  - No strong signals; deferring to upstream priority

---

## REQ-147: Add Way

**Priority:** 🟢 LOW
**Summary:** Add a way to get the path to the executing karaf in KarafTestSupport.
**Analysis:** Cluster 'Add Way' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-147.1:** Add a way to get the path to the executing karaf in KarafTestSupport.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Add |
| **Feature** | way |

> **Canonical:** The system shall Add way.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5347
  - No strong signals; deferring to upstream priority

---

## REQ-148: Cluster 148

**Priority:** 🟢 LOW
**Summary:** the karaf.log file of an executed pax exam . the file contains the text "Exception"
**Analysis:** Cluster 'Cluster 148' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-148.1:** I would like to programmatically read the karaf.log file of an executed pax exam karaf integration test, to be able to assert if the file contains the text "Exception".

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Constraint** | if the file contains the text "Exception" |

> **Canonical:** The system shall if the file contains the text "Exception".

**Priority: LOW** | Uncalibrated Classifier Score: 0.5697
  - No strong signals; deferring to upstream priority

---

## REQ-149: Nice

**Priority:** 🟢 LOW
**Summary:** a subclass of the KarafTestSupport class would be nice to have .
**Analysis:** Cluster 'Nice' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-149.1:** So a convenient way for a subclass of the KarafTestSupport class, to find the "target/exam/<somehash>" directory would be nice to have.

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Quality** | nice |

> **Canonical:** The system shall with nice requirements.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5424
  - Specifies essential quality attributes: 'nice' (+1)

---

## REQ-151: Provide Karaf-Integration Distribution

**Priority:** 🟢 LOW
**Summary:** Provide karaf-integration distribution.
**Analysis:** Cluster 'Provide Karaf-Integration Distribution' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-151.1:** Provide karaf-integration distribution.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Action** | Provide |
| **Feature** | karaf-integration distribution |

> **Canonical:** The system shall Provide karaf-integration distribution.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5711
  - No strong signals; deferring to upstream priority

---

## REQ-153: Available

**Priority:** 🟢 LOW
**Summary:** Since karaf-4.4, the services provided by the REST bundle are no longer available (HTTP 404).
**Analysis:** Cluster 'Available' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-153.1:** Since karaf-4.4, the services provided by the REST bundle are no longer available (HTTP 404).

*Type: 📊 Non-Functional*

| Attribute | Value |
|-----------|-------|
| **Quality** | available |

> **Canonical:** The system shall with available requirements.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5525
  - Specifies essential quality attributes: 'available' (+1)

---

## REQ-154: Cluster 154

**Priority:** 🟢 LOW
**Summary:** Since karaf-4.4, there is now a conflict between the CXF root context path and the default WAB context path.
**Analysis:** Cluster 'Cluster 154' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-154.1:** Since karaf-4.4, there is now a conflict between the CXF root context path and the default WAB context path.

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|

> **Canonical:** The system shall.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5830
  - No strong signals; deferring to upstream priority

---

## REQ-156: Way

**Priority:** 🟢 LOW
**Summary:** Is there a way to downgrade the version of the "org.apache.karaf.log.core" bundle like the questioner's opinion?
**Analysis:** Cluster 'Way' contains 1 requirement(s) grouped by semantic similarity. Cluster priority: LOW.

### Requirements

**REQ-156.1:** Is there a way to downgrade the version of the "org.apache.karaf.log.core" bundle like the questioner's opinion?

*Type: ⚙️ Functional*

| Attribute | Value |
|-----------|-------|
| **Feature** | way |

> **Canonical:** The system shall way.

**Priority: LOW** | Uncalibrated Classifier Score: 0.5187
  - No strong signals; deferring to upstream priority

---

## Limitations & Operational Scope

While SUTRAVA outputs structured, clustered, and prioritised drafts, the following operational boundaries apply:

- **Clustering Behaviour:** Uses Sentence-BERT embeddings with UMAP dimensionality reduction and HDBSCAN density clustering (noise points `-1` are promoted to singleton groups). Dense groups may exhibit mixed topical purity when shared technical terms co-occur.
- **NER Domain Shift:** Model performance is strong on in-distribution templates but degrades on out-of-distribution issue-tracker jargon, package paths, and stack traces; empty canonical stubs (`The system shall.`) require analyst review.
- **Ingestion Scope:** Architectural OAuth2 REST connectors exist for Jira, Slack, and JSON payloads via MongoDB persistence, while empirical validation covers annotated conversational corpora and public Apache Karaf Jira issues.
- **Prioritisation Governance:** Deterministic 3-layer cascade (10-signal heuristic scoring, unified semantic arbitration, and post-arbitration 30% HIGH batch guard with optional uninvoked LLM audit hook). Priority labels are triage drafts and not substitutes for practitioner judgement.

---
