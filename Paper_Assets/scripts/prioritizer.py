"""
prioritizer.py — Multi-Signal Requirement Prioritization
==========================================================
Assigns priority (HIGH / MEDIUM / LOW) using multiple signals:

  1. PRIORITY_INDICATOR entities from NER  (+3)
  2. Urgency keywords in text              (+3)
  3. Business value keywords              (+3)
  4. Time constraints in CONSTRAINT        (+2)
  5. Sentiment analysis (negative = urgent) (+4)
  6. Impact words (data loss, downtime)     (+4)
  7. QUALITY_ATTRIBUTE presence             (+1)
  8. Cosmetic/minor words                   (-2)
  9. Modal verbs (must > should > could)    (+1 / +0.5)
 10. Frequency of mentions (batch context)  (+3 / +1)

Scoring:  score >= 5 → HIGH | score >= 2 → MEDIUM | else LOW

Each signal produces an explainable reason string.

Usage:
    from prioritization.prioritizer import RequirementPrioritizer
    prioritizer = RequirementPrioritizer()
    scored = prioritizer.prioritize_requirement(req_dict)
"""

import math
import re
from collections import Counter
from typing import Any


GENERIC_FREQ_STOPWORDS = {"pick", "work", "use", "get", "set", "add", "run", "test", "make"}


def _contains_term(text: str, term: str) -> bool:
    """Match term using word boundaries so substrings inside identifiers do not collide."""
    return bool(re.search(rf"\b{re.escape(term)}\b", text))


# ---------------------------------------------------------------------------
# Signal dictionaries
# ---------------------------------------------------------------------------
HIGH_PRIORITY_KEYWORDS = {
    "urgent", "critical", "immediately", "asap", "blocker",
    "showstopper", "high priority", "must fix", "p0", "p1",
    "essential", "mandatory", "crucial", "vital",
}

BUSINESS_VALUE_WORDS = {
    "revenue", "roi", "compliance", "legal", "cost", 
    "customer retention", "conversion", "billing", "payment"
}

COSMETIC_WORDS = {
    "color", "font", "padding", "margin", "aesthetic",
    "look and feel", "cosmetic", "typo", "minor", "tweak"
}

IMPACT_WORDS = {
    "data loss", "security breach", "downtime", "crash", "failure",
    "outage", "vulnerability", "exploit", "corruption", "unavailable",
    "broken", "unresponsive", "timeout",
}

STRONG_MODALS = {"must", "shall", "will", "require", "need"}
MEDIUM_MODALS = {"should", "expect", "want"}
WEAK_MODALS = {"could", "may", "might", "consider"}

TIME_CONSTRAINT_PATTERN = re.compile(
    r"within\s+\d+\s*(seconds?|minutes?|hours?|ms|milliseconds?)"
    r"|under\s+\d+\s*(seconds?|minutes?|hours?|ms|milliseconds?)"
    r"|in\s+real\s*time"
    r"|real-time",
    re.IGNORECASE,
)

# Simple lexicon-based sentiment for requirement-domain text
NEGATIVE_WORDS = {
    "slow", "fail", "crash", "error", "bug", "broken", "complaint",
    "complaining", "issue", "problem", "timeout", "delay", "lag",
    "unresponsive", "unavailable", "poor", "bad", "weak", "insecure",
    "vulnerable", "difficult", "confusing", "frustrating", "missing",
}


class RequirementPrioritizer:
    """
    Multi-signal requirement prioritizer with explainable scoring.
    """

    def __init__(self):
        # For frequency counting across a batch
        self._sentence_counts: Counter = Counter()

    def prioritize_requirement(
        self,
        requirement: dict[str, Any],
        all_sentences: list[str] | None = None,
    ) -> dict[str, Any]:
        """
        Compute priority for a single requirement using multiple signals.

        Returns the original dict augmented with:
            priority, priority_score, priority_reasons
        """
        score = 0
        reasons = []
        grouped = requirement.get("grouped", {})
        sentence = requirement.get("sentence", "")
        sentence_lower = sentence.lower()
        words = set(sentence_lower.split())

        # --- Signal 1: PRIORITY_INDICATOR entity (+3) -----------------------
        priority_indicators = grouped.get("PRIORITY_INDICATOR", [])
        if priority_indicators:
            score += 3
            reasons.append(
                f"Elevated priority due to explicit indicator: '{', '.join(priority_indicators)}' (+3)"
            )

        # --- Signal 2: Urgency keywords in text (+3) ------------------------
        if not priority_indicators:
            for keyword in HIGH_PRIORITY_KEYWORDS:
                if _contains_term(sentence_lower, keyword):
                    score += 3
                    reasons.append(f"Elevated priority due to urgency keyword: '{keyword}' (+3)")
                    break

        # --- Signal 3: Business Value keywords (+3) -------------------------
        for keyword in BUSINESS_VALUE_WORDS:
            if _contains_term(sentence_lower, keyword):
                score += 3
                reasons.append(f"High business value detected: '{keyword}' (+3)")
                break

        # --- Signal 4: Time constraint in CONSTRAINT (+2) -------------------
        constraints = grouped.get("CONSTRAINT", [])
        for constraint in constraints:
            if TIME_CONSTRAINT_PATTERN.search(constraint):
                score += 2
                reasons.append(f"Contains critical time constraints: '{constraint}' (+2)")
                break

        # --- Signal 5: Sentiment analysis (+4 for negative) -----------------
        neg_found = {nw for nw in NEGATIVE_WORDS if _contains_term(sentence_lower, nw)}
        if neg_found:
            score += 4
            reasons.append(
                f"User pain point identified showing negative sentiment: '{', '.join(sorted(neg_found))}' (+4)"
            )

        # --- Signal 6: Impact words (+4) ------------------------------------
        for impact in IMPACT_WORDS:
            if _contains_term(sentence_lower, impact):
                score += 4
                reasons.append(f"High risk impact word detected: '{impact}' (+4)")
                break

        # --- Signal 7: QUALITY_ATTRIBUTE (+1) -------------------------------
        quality_attrs = grouped.get("QUALITY_ATTRIBUTE", [])
        if quality_attrs:
            score += 1
            reasons.append(
                f"Specifies essential quality attributes: '{', '.join(quality_attrs)}' (+1)"
            )

        # --- Signal 8: Cosmetic/Negative signals (-2) -----------------------
        for cosmetic in COSMETIC_WORDS:
            if _contains_term(sentence_lower, cosmetic):
                score -= 2
                reasons.append(f"Cosmetic/minor classification: '{cosmetic}' (-2)")
                break

        # --- Signal 9: Modal verb strength (+1 strong, +0.5 medium) ---------
        strong_found = {m for m in STRONG_MODALS if _contains_term(sentence_lower, m)}
        med_found = {m for m in MEDIUM_MODALS if _contains_term(sentence_lower, m)}
        if strong_found:
            score += 1
            reasons.append(f"High importance due to mandatory requirement ('{', '.join(sorted(strong_found))}') (+1)")
        elif med_found:
            score += 0.5
            reasons.append(f"Medium importance due to expected requirement ('{', '.join(sorted(med_found))}') (+0.5)")

        # --- Signal 10: Batch-normalized document frequency (+3 / +1) -------
        if all_sentences:
            n_docs = len(all_sentences)
            high_thresh = max(3, math.ceil(0.05 * n_docs))
            low_thresh = max(2, math.ceil(0.02 * n_docs))
            key_features = grouped.get("FEATURE", [])
            freq_bonus = 0
            for feat in key_features:
                feat_clean = feat.strip().lower()
                if len(feat_clean) < 3 or feat_clean in GENERIC_FREQ_STOPWORDS:
                    continue
                count = sum(1 for s in all_sentences if _contains_term(s.lower(), feat_clean))
                if count >= high_thresh:
                    freq_bonus = 3
                    reasons.append(
                        f"Highly requested feature ('{feat}' mentioned in {count}/{n_docs} items) (+3)"
                    )
                    break
                elif count >= low_thresh:
                    freq_bonus = max(freq_bonus, 1)
                    reasons.append(
                        f"Repeatedly requested feature ('{feat}' mentioned in {count}/{n_docs} items) (+1)"
                    )
            score += freq_bonus

        # --- Map score to priority level ------------------------------------
        if score >= 5:
            priority = "HIGH"
        elif score >= 2:
            priority = "MEDIUM"
        else:
            priority = "LOW"

        if not reasons:
            reasons.append("No priority signals detected")

        requirement["priority"] = priority
        requirement["priority_score"] = score
        requirement["priority_reasons"] = reasons

        return requirement

    def prioritize_all(
        self,
        requirements: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        """Prioritize a list of requirements with frequency context and distribution guard."""
        all_sentences = [r.get("sentence", "") for r in requirements]
        prioritized = [
            self.prioritize_requirement(r, all_sentences)
            for r in requirements
        ]
        return self._apply_distribution_guard(prioritized)

    def _apply_distribution_guard(self, requirements: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """
        Post-pass distribution guard to ensure ~20-30% HIGH priority max.
        If too many HIGHs exist, demote the weakest ones to MEDIUM.
        """
        if not requirements:
            return requirements
            
        highs = [r for r in requirements if r["priority"] == "HIGH"]
        high_ratio = len(highs) / len(requirements)
        
        # Target max 30% HIGH
        if high_ratio > 0.30:
            target_high_count = int(len(requirements) * 0.30)
            # Sort HIGHs by score ascending (weakest first)
            highs.sort(key=lambda x: x["priority_score"])
            
            # Demote the weakest ones until we hit the target
            demote_count = len(highs) - target_high_count
            for i in range(demote_count):
                highs[i]["priority"] = "MEDIUM"
                highs[i]["priority_reasons"].append("Demoted to MEDIUM by distribution guard (target ~30% HIGH)")
                
        return requirements

    def apply_batch_distribution_guard(
        self,
        requirements: list[dict[str, Any]],
        max_high_ratio: float = 0.30,
    ) -> list[dict[str, Any]]:
        """
        Apply a batch-wide distribution guard post-arbitration so HIGH priority
        assignments do not exceed `max_high_ratio` of the batch (for N >= 4).
        Demotes the weakest HIGH items first using a deterministic severity-aware
        key: (severity_tier, priority_score, arb_confidence, clf_confidence, sentence).
        """
        if not requirements or len(requirements) < 4:
            return requirements

        highs = [r for r in requirements if r.get("priority") == "HIGH"]
        if (len(highs) / len(requirements)) > max_high_ratio:
            target_high_count = max(1, int(len(requirements) * max_high_ratio))

            def _guard_keep_key(req: dict[str, Any]) -> tuple:
                arb = req.get("final_arbitration", {})
                sigs = arb.get("signals_detected", {})
                severity_tier = (
                    (2 if sigs.get("business_critical") else 0)
                    + (2 if sigs.get("urgency") else 0)
                    + (1 if sigs.get("high_user_impact") else 0)
                )
                return (
                    severity_tier,
                    float(req.get("priority_score", 0)),
                    float(arb.get("confidence", 0.0)),
                    float(req.get("confidence", 0.0)),
                    req.get("sentence", ""),
                )

            highs.sort(key=_guard_keep_key)
            demote_count = len(highs) - target_high_count
            for i in range(demote_count):
                highs[i]["priority"] = "MEDIUM"
                reasons = list(highs[i].get("priority_reasons", []))
                reasons.append(
                    f"Demoted to MEDIUM by post-arbitration batch distribution guard (cap {int(max_high_ratio*100)}% HIGH)"
                )
                highs[i]["priority_reasons"] = reasons

        return requirements

    def prioritize_clusters(
        self,
        clusters: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        """
        Compute Layer 1 multi-signal scores within clusters and assign initial cluster priority.
        Note: Distribution guarding is applied batch-wide post-arbitration in the pipeline
        rather than per-cluster inside Layer 1.
        """
        priority_order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}

        # Collect ALL sentences for batch frequency analysis
        all_sentences = []
        for cluster in clusters:
            for req in cluster["requirements"]:
                all_sentences.append(req.get("sentence", ""))

        for cluster in clusters:
            reqs = [
                self.prioritize_requirement(r, all_sentences)
                for r in cluster["requirements"]
            ]
            cluster["requirements"] = reqs

            if reqs:
                best = min(
                    reqs,
                    key=lambda r: priority_order.get(r.get("priority", "LOW"), 2),
                )
                cluster["cluster_priority"] = best["priority"]
                cluster["cluster_priority_score"] = best["priority_score"]
            else:
                cluster["cluster_priority"] = "LOW"
                cluster["cluster_priority_score"] = 0

        clusters.sort(
            key=lambda c: priority_order.get(c["cluster_priority"], 2)
        )
        return clusters
