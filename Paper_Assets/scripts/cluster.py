"""
cluster.py — Semantic Requirement Clustering
=============================================
Groups similar requirement sentences using:
  1. Sentence-BERT embeddings (all-MiniLM-L6-v2, 384-dim)
  2. UMAP dimensionality reduction (5D cosine space)
  3. HDBSCAN density-based clustering (noise -1 promoted to singletons)
"""

import re
import numpy as np
import umap
import hdbscan
from collections import defaultdict, Counter
from typing import Any
from sklearn.metrics import silhouette_score
from clustering.embeddings import SentenceEmbedder

class RequirementClusterer:
    """
    Cluster requirement sentences by semantic similarity using UMAP + HDBSCAN.
    """

    def __init__(
        self,
        embedder: SentenceEmbedder | None = None,
    ):
        self.embedder = embedder or SentenceEmbedder()

    def cluster(
        self,
        requirements: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        """
        Cluster a list of requirement dicts.
        """
        if not requirements:
            return []

        # --- Step 1: Compute embeddings -------------------------------------
        sentences = [r["sentence"] for r in requirements]
        embeddings = self.embedder.encode(sentences)

        # Handle edge case: too few sentences for clustering
        if len(sentences) <= 2:
            return [{
                "cluster_id": 0,
                "cluster_name": self._generate_cluster_name(requirements, 0),
                "requirements": requirements,
            }]

        # --- Step 2: UMAP Dimensionality Reduction --------------------------
        # Ensure n_neighbors doesn't exceed dataset size
        n_neighbors = min(12, len(sentences) - 1)
        if n_neighbors < 2:
            n_neighbors = 2
            
        n_components = min(5, max(2, len(sentences) - 2))
        reducer = umap.UMAP(
            n_neighbors=n_neighbors,
            min_dist=0.05,
            n_components=n_components,
            metric='cosine',
            random_state=42
        )
        reduced_embeddings = reducer.fit_transform(embeddings)

        # --- Step 3: HDBSCAN Clustering -------------------------------------
        # Ensure min_cluster_size is appropriate for small datasets
        min_cluster_size = min(4, len(sentences))
        if min_cluster_size < 2:
            min_cluster_size = 2
            
        clusterer = hdbscan.HDBSCAN(
            min_cluster_size=min_cluster_size,
            metric='euclidean',
            cluster_selection_method='eom'
        )
        labels = clusterer.fit_predict(reduced_embeddings)
        n_clusters = len(set(labels)) - (1 if -1 in labels else 0)

        # --- Step 4: Compute silhouette score (cluster quality) -------------
        sil_score = -1.0
        # For silhouette, ignore noise points (-1)
        mask = labels != -1
        if np.sum(mask) > min_cluster_size and n_clusters > 1:
            try:
                sil_score = silhouette_score(reduced_embeddings[mask], labels[mask])
            except Exception:
                pass

        # --- Step 4.5: Save configuration for the paper ---
        import json, os
        try:
            with open("clustering_log.json", "w") as f:
                json.dump({
                    "algorithm": "HDBSCAN + UMAP",
                    "umap_params": {
                        "n_neighbors": int(n_neighbors),
                        "min_dist": 0.05,
                        "n_components": int(n_components),
                        "metric": "cosine",
                        "random_state": 42
                    },
                    "hdbscan_params": {
                        "min_cluster_size": int(min_cluster_size),
                        "metric": "euclidean",
                        "cluster_selection_method": "eom"
                    },
                    "evaluation_metrics": {
                        "silhouette_score": float(sil_score),
                        "total_clusters": int(n_clusters),
                        "noise_points": int(np.sum(labels == -1))
                    }
                }, f, indent=4)
        except Exception:
            pass

        # --- Step 5: Group requirements by cluster --------------------------
        cluster_map: dict[int, list[dict[str, Any]]] = defaultdict(list)
        noise_counter = max(labels) + 1 if len(labels) > 0 else 1
        
        for idx, label in enumerate(labels):
            if label == -1:
                # Map noise to singleton clusters
                cluster_map[noise_counter].append(requirements[idx])
                noise_counter += 1
            else:
                cluster_map[label].append(requirements[idx])

        # --- Step 6: Build output -------------------------------------------
        clusters = []
        for cluster_id, reqs in sorted(cluster_map.items()):
            cluster_name = self._generate_cluster_name(reqs, cluster_id)
            clusters.append({
                "cluster_id": cluster_id,
                "cluster_name": cluster_name,
                "requirements": reqs,
                "silhouette_score": round(sil_score, 4) if len(reqs) > 1 else 0.0,
            })

        return clusters

    @staticmethod
    def _generate_cluster_name(
        requirements: list[dict[str, Any]],
        cluster_id: int,
    ) -> str:
        """
        Auto-generate a professional cluster name from extracted entities.
        """
        feature_counts: Counter = Counter()
        action_counts: Counter = Counter()
        quality_counts: Counter = Counter()

        for req in requirements:
            grouped = req.get("grouped", {})
            for feature in grouped.get("FEATURE", []):
                feature_counts[feature.lower()] += 1
            for action in grouped.get("ACTION", []):
                action_counts[action.lower()] += 1
            for quality in grouped.get("QUALITY_ATTRIBUTE", []):
                quality_counts[quality.lower()] += 1
            for constraint in grouped.get("CONSTRAINT", []):
                if "offline" in constraint.lower():
                    quality_counts["offline support"] += 1

        def _clean_label_part(raw: str) -> str:
            cleaned = re.sub(r"[^A-Za-z0-9\s./-]+", " ", raw)
            cleaned = re.sub(r"\s+", " ", cleaned).strip(" ./-")
            return cleaned

        parts = []

        # 1. Start with the core feature
        if feature_counts:
            for feat, _ in feature_counts.most_common():
                cleaned_feat = _clean_label_part(feat)
                if len(cleaned_feat) >= 2 and any(ch.isalpha() for ch in cleaned_feat):
                    parts.append(cleaned_feat.title())
                    break

        # 2. Add modifying quality/context
        if quality_counts:
            for qual, _ in quality_counts.most_common():
                cleaned_qual = _clean_label_part(qual)
                if len(cleaned_qual) >= 2 and any(ch.isalpha() for ch in cleaned_qual):
                    parts.append(cleaned_qual.title())
                    break

        # 3. Prepend specific action (avoiding generic verbs)
        if action_counts and parts and not quality_counts:
            for act, _ in action_counts.most_common():
                cleaned_act = _clean_label_part(act)
                if len(cleaned_act) >= 2 and cleaned_act.lower() not in {"work", "use", "do", "make", "be"}:
                    parts.insert(0, cleaned_act.title())
                    break

        if parts:
            return " ".join(parts).replace("  ", " ").strip()
        
        return f"Cluster {cluster_id + 1}"
