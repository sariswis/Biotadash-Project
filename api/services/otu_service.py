import numpy as np
import pandas as pd
from skbio.stats.ordination import pcoa
from scipy.spatial.distance import squareform

from repositories import otu_repository, anthro_repository
from repositories.dimensions import dim_microorganism_repository, dim_study_repository
from services.variables_service import to_snake_case, not_convertible

def get_alpha_diversity_metrics_by_variable(metric: str, categorical_variable: str) -> dict:
    """
    Get alpha diversity metrics by a categorical variable.
    """
    results = otu_repository.get_alpha_diversity_metric_by_variable(metric, categorical_variable)
    group_to_values = {}

    for group_value, obtained_metric in results:
        if categorical_variable not in not_convertible:
            label = to_snake_case(getattr(group_value, "value", group_value))
        else:
            label = str(group_value)

        if obtained_metric is not None:
            group_to_values.setdefault(label, []).append(obtained_metric)

    traces = [
        {"label": label, "observations": values} for label, values in group_to_values.items()
    ]

    return {
        "x_axis": categorical_variable,
        "y_axis": metric,
        "traces": traces,
    }

def get_taxonomic_rank_top_counts(rank: str, top_n: int = 12) -> dict:
    """
    Get the top counts of a specific taxonomic rank.
    """
    rank_field = rank

    # Handle the special case for "class" since it is a reserved word in Python
    if rank == "class":
        rank_field = "class_"

    if not dim_microorganism_repository.has_attribute(rank_field):
        raise ValueError(f"Rank '{rank_field.replace('_', '')}' not found.")

    results = otu_repository.get_taxonomic_rank_top_counts(rank_field, top_n)

    rank_values = [rank_value for rank_value, _ in results]
    counts = [count for _, count in results]

    return {
        "variable": rank,
        "labels": rank_values,
        "counts": counts
    }

def get_beta_diversities(beta_diversity_variable: str, categorical_variable: str) -> dict:
    """
    Fetches beta diversity metrics for a specific beta diversity variable, grouped by a categorical variable.
    """
    study_id = dim_study_repository.find_id_first_study()

    results = otu_repository.get_beta_diversities(study_id, beta_diversity_variable)
    if not results:
        return {"x_axis": "", "y_axis": "", "traces": []}

    # Get unique subject IDs involved in the distance matrix
    subject_ids = sorted(set([s1 for s1, _, _ in results] + [s2 for _, s2, _ in results]))
    id_to_index = {sid: i for i, sid in enumerate(subject_ids)}
    n = len(subject_ids)

    # Build condensed distance matrix
    condensed = np.zeros(n * (n - 1) // 2)
    for s1, s2, dist in results:
        i, j = id_to_index[s1], id_to_index[s2]
        if i > j:
            i, j = j, i
        idx = i * n - i * (i + 1) // 2 + j - i - 1
        condensed[idx] = dist

    # Convert to squareform and perform PCoA
    square_dist = squareform(condensed)
    pcoa_results = pcoa(square_dist)
    pc = pcoa_results.samples
    pc.index = subject_ids

    # Get group values for each subject
    group_tuples = anthro_repository.get_categorical_variable_by_subject_ids(categorical_variable, subject_ids)
    subject_to_group = {sid: to_snake_case(value.value if hasattr(value, "value") else str(value)) 
                        for sid, value in group_tuples}
    
    # Build DataFrame for accessing
    pcoa_df = pd.DataFrame({
        "PC1": pc["PC1"].values,
        "PC2": pc["PC2"].values,
        "group": [subject_to_group.get(sid, "unknown") for sid in subject_ids]
    })

    # Create plot traces by group
    traces = []
    for group in pcoa_df["group"].unique():
        group_data = pcoa_df[pcoa_df["group"] == group]
        traces.append({
            "label": str(group),
            "x": group_data["PC1"].tolist(),
            "y": group_data["PC2"].tolist(),
        })

    x_axis = f"PC1 ({pcoa_results.proportion_explained['PC1']:.2%})"
    y_axis = f"PC2 ({pcoa_results.proportion_explained['PC2']:.2%})"

    return {
        "x_axis": x_axis,
        "y_axis": y_axis,
        "traces": sorted(traces, key=lambda trace: trace["label"])
    }
