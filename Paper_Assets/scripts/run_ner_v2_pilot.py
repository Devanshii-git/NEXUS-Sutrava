"""
run_ner_v2_pilot.py
===================
Non-destructive isolated NER v2 experiment in experiments_v2/ testing whether
adding a small set of real Apache Karaf Jira sentences (DRAFT spans strictly
disjoint from Karaf120, Real92, and Test592!) lifts wild-Jira OOD NER F1
without harming Test592 or Real92.

CRITICAL:
- NEVER modifies model/ner_model/output/model-best, model/data/ner/*, or any paper file.
- Asserts ZERO exact normalized overlap against Karaf120, Real92, and Test592.
- All draft Jira spans are saved to data/karaf_ner_draft_for_manual_verification.json
  for mandatory manual verification BEFORE claiming "hand-annotated" in any paper.
- Uses spaCy continual adaptation (600 steps, low LR) on GPU from the existing
  model-best checkpoint (saved ONLY under experiments_v2/ner_v2/).
"""

import json
import os
import re
import subprocess
import sys
import spacy
from spacy.tokens import DocBin
from spacy.training import Example
from spacy.scorer import Scorer

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXP = os.path.join(ROOT, "experiments_v2")
DATA_DIR = os.path.join(EXP, "data")
RES_DIR = os.path.join(EXP, "results")
NER_DIR = os.path.join(EXP, "ner_v2")
for d in (DATA_DIR, RES_DIR, NER_DIR):
    os.makedirs(d, exist_ok=True)

norm = lambda s: re.sub(r"\s+", " ", str(s).strip().lower())

# Real disjoint Karaf sentences (strictly filtered against Karaf120/Real92/Test592 below!)
# Span format: (exact_sentence, [(substring, label), ...])
DRAFT_KARAF_NER = [
    ("Upgrade to OSGi R8.", [("Upgrade", "ACTION"), ("OSGi R8", "FEATURE")]),
    ("Upgrade to org.osgi.util.promise 1.3.0.", [("Upgrade", "ACTION"), ("org.osgi.util.promise 1.3.0", "FEATURE")]),
    ("Upgrade to Felix SCR 2.2.12.", [("Upgrade", "ACTION"), ("Felix SCR 2.2.12", "FEATURE")]),
    ("Upgrade to Felix eventadmin 1.6.4.", [("Upgrade", "ACTION"), ("Felix eventadmin 1.6.4", "FEATURE")]),
    ("Upgrade to Felix Framework 7.0.4.", [("Upgrade", "ACTION"), ("Felix Framework 7.0.4", "FEATURE")]),
    ("We should update target to v4.4.9.", [("We", "ACTOR"), ("update", "ACTION"), ("target", "FEATURE"), ("to v4.4.9", "CONSTRAINT")]),
    ("Add JDK20 packages in etc/jre.properties.", [("Add", "ACTION"), ("JDK20 packages", "FEATURE"), ("in etc/jre.properties", "CONSTRAINT")]),
    ("Add constants for up to Java 18.", [("Add", "ACTION"), ("constants", "FEATURE"), ("up to Java 18", "CONSTRAINT")]),
    ("Remove karaf.specs.", [("Remove", "ACTION"), ("karaf.specs", "FEATURE")]),
    ("Add additional dependencies to karaf-bom.", [("Add", "ACTION"), ("additional dependencies", "FEATURE"), ("to karaf-bom", "CONSTRAINT")]),
    ("Upgrade to modello-maven-plugin 2.0.0.", [("Upgrade", "ACTION"), ("modello-maven-plugin 2.0.0", "FEATURE")]),
    ("Upgrade to maven-javadoc-plugin 3.3.2.", [("Upgrade", "ACTION"), ("maven-javadoc-plugin 3.3.2", "FEATURE")]),
    ("Upgrade maven-assembly-plugin to 3.6.0.", [("Upgrade", "ACTION"), ("maven-assembly-plugin", "FEATURE"), ("to 3.6.0", "CONSTRAINT")]),
    ("Upgrade maven artifacts to mitigate CVE-2021-26291.", [("Upgrade", "ACTION"), ("maven artifacts", "FEATURE"), ("to mitigate CVE-2021-26291", "CONSTRAINT")]),
    ("Upgrade to maven-gpg-plugin 3.2.7.", [("Upgrade", "ACTION"), ("maven-gpg-plugin 3.2.7", "FEATURE")]),
    ("Upgrade to maven-dependency-plugin 3.3.0.", [("Upgrade", "ACTION"), ("maven-dependency-plugin 3.3.0", "FEATURE")]),
    ("Upgrade to maven-filtering 3.3.0.", [("Upgrade", "ACTION"), ("maven-filtering 3.3.0", "FEATURE")]),
    ("Upgrade to Pax Logging 1.11.12.", [("Upgrade", "ACTION"), ("Pax Logging 1.11.12", "FEATURE")]),
    ("Upgrade sling-commons-johnzon to 1.2.14.", [("Upgrade", "ACTION"), ("sling-commons-johnzon", "FEATURE"), ("to 1.2.14", "CONSTRAINT")]),
    ("Upgrade to commons-pool2 2.9.0.", [("Upgrade", "ACTION"), ("commons-pool2 2.9.0", "FEATURE")]),
    ("Upgrade to commons-io 2.10.0.", [("Upgrade", "ACTION"), ("commons-io 2.10.0", "FEATURE")]),
    ("Upgrade to commons-lang 3.13.0.", [("Upgrade", "ACTION"), ("commons-lang 3.13.0", "FEATURE")]),
    ("Upgrade to commons-compress 1.27.1.", [("Upgrade", "ACTION"), ("commons-compress 1.27.1", "FEATURE")]),
    ("Upgrade to xmlunit 1.6.", [("Upgrade", "ACTION"), ("xmlunit 1.6", "FEATURE")]),
    ("Upgrade to commons-io 2.19.0.", [("Upgrade", "ACTION"), ("commons-io 2.19.0", "FEATURE")]),
    ("Make the inclusion of camel history configurable.", [("Make", "ACTION"), ("inclusion of camel history", "FEATURE"), ("configurable", "QUALITY")]),
    ("Upgrade to lucene 8.9.0.", [("Upgrade", "ACTION"), ("lucene 8.9.0", "FEATURE")]),
    ("Upgrade to lucene 9.5.0.", [("Upgrade", "ACTION"), ("lucene 9.5.0", "FEATURE")]),
    ("Upgrade to easymock 5.4.0.", [("Upgrade", "ACTION"), ("easymock 5.4.0", "FEATURE")]),
    ("KARAF-7727: Fix org.osgi.util.promise version and use properties.", [("Fix", "ACTION"), ("org.osgi.util.promise version", "FEATURE")]),
    ("Resolver parallelism can fail on kubernetes as the resolverParallelism is not accurate.", [("Resolver parallelism", "FEATURE"), ("on kubernetes", "CONSTRAINT")]),
    ("The default should be at least 2.", [("default", "FEATURE"), ("at least 2", "CONSTRAINT")]),
    ("KARAF-7690: add jdk.net to the exported packages.", [("add", "ACTION"), ("jdk.net", "FEATURE"), ("to the exported packages", "CONSTRAINT")]),
    ("Fix export packages globally for jre.", [("Fix", "ACTION"), ("export packages", "FEATURE"), ("for jre", "CONSTRAINT")]),
    ("Add missing java.nio.file.spi to etc/jre.properties.", [("Add", "ACTION"), ("missing java.nio.file.spi", "FEATURE"), ("to etc/jre.properties", "CONSTRAINT")]),
    ("Karaf server SSH connection not happing via ssh.net dll.", [("Karaf server", "ACTOR"), ("SSH connection", "FEATURE"), ("via ssh.net dll", "CONSTRAINT")]),
    ("Apache Karaf should update to use later versions of Maven resolver etc so that this vulnerability is mitigated.", [("Apache Karaf", "ACTOR"), ("update", "ACTION"), ("Maven resolver", "FEATURE")]),
    ("Set default resolution parallelism to 2.", [("Set", "ACTION"), ("default resolution parallelism", "FEATURE"), ("to 2", "CONSTRAINT")]),
    ("The examples and itests are missing and need a JSON configuration use case.", [("examples and itests", "FEATURE"), ("need", "ACTION"), ("JSON configuration use case", "FEATURE")]),
    ("Cache is cleared on every login via the initialize method 2.", [("Cache", "FEATURE"), ("cleared", "ACTION"), ("on every login", "CONSTRAINT")]),
    ("Fix influxdb appender headers.", [("Fix", "ACTION"), ("influxdb appender headers", "FEATURE")]),
    ("Add JAAS Subject to SSH shell session.", [("Add", "ACTION"), ("JAAS Subject", "FEATURE"), ("to SSH shell session", "CONSTRAINT")]),
    ("Equinox 3.17.100 should fix warnings when starting Karaf with Java 17.", [("Equinox 3.17.100", "ACTOR"), ("fix", "ACTION"), ("warnings", "FEATURE"), ("when starting Karaf with Java 17", "CONSTRAINT")]),
    # Hard negative / log / status items with EMPTY entities (teaches NER NOT to hallucinate entities on metadata!)
    ("Not tested any other 4.3 versions.", []),
    ("I use Oracle JDK 11.0.13.", []),
    ("I pushed fixed images.", []),
    ("Tested with Karaf 4.3.5/JDK11, no problem, no exception in the log.", []),
    ("karaf version - 4.3.5 and 4.3.6 java version - openjdk 11.0.13 - (2021-10-19).", []),
    ("Hi, I have installed Apache karaf 4.4.6 .", []),
    ("4.2.10, 4.2.11 and 4.3.0 AFAIR.", []),
    ("I will include in a 4.4.9.", []),
    ("Issue(s): 1.", []),
]


def to_spacy_format(draft_items, forbidden_norms):
    out = []
    skipped = []
    for text, spans in draft_items:
        if norm(text) in forbidden_norms:
            skipped.append(text)
            continue
        ents = []
        used = []
        for sub, lbl in spans:
            idx = text.find(sub)
            if idx < 0:
                continue
            s, e = idx, idx + len(sub)
            # Prevent overlapping spans
            if any(not (e <= us or s >= ue) for us, ue in used):
                continue
            ents.append([s, e, lbl])
            used.append((s, e))
        ents.sort(key=lambda x: x[0])
        out.append([text, {"entities": ents}])
    return out, skipped


def evaluate_spacy(nlp, spacy_path):
    db = DocBin().from_disk(spacy_path)
    docs = list(db.get_docs(nlp.vocab))
    examples = []
    for gold in docs:
        pred = nlp(gold.text)
        examples.append(Example(pred, gold))
    sc = Scorer().score(examples)
    per = {}
    for k, v in (sc.get("ents_per_type") or {}).items():
        per[k] = {"p": round(v["p"], 4), "r": round(v["r"], 4), "f": round(v["f"], 4)}
    return {
        "n_docs": len(docs),
        "ents_p": round(float(sc.get("ents_p", 0.0)), 4),
        "ents_r": round(float(sc.get("ents_r", 0.0)), 4),
        "ents_f": round(float(sc.get("ents_f", 0.0)), 4),
        "per_type": per,
    }


def main():
    # Gather ALL forbidden test texts (zero leakage!)
    k120_path = os.path.join(ROOT, "model", "data", "ner", "karaf_ood_test_120.json")
    r92_path = os.path.join(ROOT, "model", "data", "ner", "real_formal_test_92.json")
    t592_path = os.path.join(ROOT, "model", "data", "ner", "requirements_ner_test.json")

    forbidden = set()
    for p in (k120_path, r92_path, t592_path):
        for item in json.load(open(p, encoding="utf-8")):
            forbidden.add(norm(item[0]))

    # Keep only items that actually match a sentence inside karaf_reproducible_results.json (disjoint from forbidden!)
    kd = json.load(open(os.path.join(ROOT, "model", "output", "karaf_reproducible_results.json"), encoding="utf-8"))
    k646_norms = {norm(r["sentence"]) for g in kd["requirement_groups"] for r in g["requirements"] if r.get("sentence")}

    valid_raw = []
    for text, spans in DRAFT_KARAF_NER:
        if norm(text) in k646_norms or any(norm(text) in kn for kn in k646_norms):
            valid_raw.append((text, spans))

    draft_spacy_json, skipped = to_spacy_format(valid_raw, forbidden)
    draft_path = os.path.join(DATA_DIR, "karaf_ner_draft_for_manual_verification.json")
    with open(draft_path, "w", encoding="utf-8") as f:
        json.dump(draft_spacy_json, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(draft_spacy_json)} strictly disjoint draft Karaf NER items (skipped {len(skipped)} overlaps) to {draft_path}")

    # Load existing exported model-best (READ-ONLY) and evaluate baseline on all 3 frozen benchmarks
    base_model_path = os.path.join(ROOT, "model", "ner_model", "output", "model-best")
    t592_spacy = os.path.join(ROOT, "model", "data", "ner", "test.spacy")
    r92_spacy = os.path.join(ROOT, "model", "data", "ner", "real_formal_test_92.spacy")
    k120_spacy = os.path.join(ROOT, "model", "data", "ner", "karaf_ood_test_120.spacy")

    spacy.prefer_gpu()
    nlp_base = spacy.load(base_model_path)
    base_res = {
        "Test592": evaluate_spacy(nlp_base, t592_spacy),
        "Real92": evaluate_spacy(nlp_base, r92_spacy),
        "Karaf120": evaluate_spacy(nlp_base, k120_spacy),
    }
    print("BASELINE model-best:", {k: v["ents_f"] for k, v in base_res.items()})

    # Build small balanced continual-adaptation DocBin:
    # 5x upsampled draft real Karaf (~220 docs) + 400 sampled original train docs (replay buffer to prevent forgetting!)
    orig_tr_db = DocBin().from_disk(os.path.join(ROOT, "model", "data", "ner", "train.spacy"))
    orig_docs = list(orig_tr_db.get_docs(nlp_base.vocab))
    import random
    rng = random.Random(42)
    replay_docs = rng.sample(orig_docs, min(400, len(orig_docs)))

    examples_adapt = []
    # Replay buffer
    for d in replay_docs:
        spans_l = [(e.start_char, e.end_char, e.label_) for e in d.ents]
        examples_adapt.append(Example.from_dict(nlp_base.make_doc(d.text), {"entities": spans_l}))
    # 5x real Karaf draft items
    karaf_valid = 0
    for _ in range(5):
        for text, meta in draft_spacy_json:
            doc_tmp = nlp_base.make_doc(text)
            valid_ents = []
            for s, e, lbl in meta["entities"]:
                sp = doc_tmp.char_span(s, e, label=lbl, alignment_mode="contract")
                if sp is not None:
                    valid_ents.append((sp.start_char, sp.end_char, lbl))
            if not meta["entities"] or valid_ents:
                examples_adapt.append(Example.from_dict(doc_tmp, {"entities": valid_ents}))
                karaf_valid += 1
    print(f"Continual adaptation pool: {len(replay_docs)} replay + {karaf_valid} upsampled draft Karaf = {len(examples_adapt)} examples")

    # Continual adaptation from a COPY of nlp_base (in memory, NEVER writes to model-best!)
    nlp_v2 = spacy.load(base_model_path)
    optimizer = nlp_v2.resume_training()
    optimizer.learn_rate = 1e-5
    from spacy.util import minibatch, compounding
    n_epochs = 5
    for ep in range(1, n_epochs + 1):
        rng.shuffle(examples_adapt)
        losses = {}
        batches = minibatch(examples_adapt, size=compounding(8.0, 32.0, 1.001))
        for batch in batches:
            nlp_v2.update(batch, sgd=optimizer, drop=0.25, losses=losses)
        print(f"  Epoch {ep}/{n_epochs} | losses={ {k: round(v, 2) for k, v in losses.items()} }")

    v2_out = os.path.join(NER_DIR, "model_v2_pilot")
    nlp_v2.to_disk(v2_out)

    v2_res = {
        "Test592": evaluate_spacy(nlp_v2, t592_spacy),
        "Real92": evaluate_spacy(nlp_v2, r92_spacy),
        "Karaf120": evaluate_spacy(nlp_v2, k120_spacy),
    }
    print("NER v2 PILOT:", {k: v["ents_f"] for k, v in v2_res.items()})
    print("Karaf120 per-type BASE:", base_res["Karaf120"]["per_type"])
    print("Karaf120 per-type V2:  ", v2_res["Karaf120"]["per_type"])

    out_json = {
        "note": "Isolated experiments_v2 continual-adaptation pilot (5 epochs, LR=1e-5, replay=400 + 5x disjoint draft Karaf). Original model-best & paper UNTOUCHED. Draft spans require manual verification before citing as hand-annotated.",
        "n_draft_karaf_unique": len(draft_spacy_json),
        "skipped_overlaps": skipped,
        "n_replay_orig_train": len(replay_docs),
        "baseline_model_best": base_res,
        "ner_v2_pilot": v2_res,
    }
    res_path = os.path.join(RES_DIR, "ner_v2_comparison.json")
    with open(res_path, "w", encoding="utf-8") as f:
        json.dump(out_json, f, indent=2)
    print("Saved NER v2 comparison JSON:", res_path)


if __name__ == "__main__":
    main()
