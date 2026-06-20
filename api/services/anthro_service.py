import pandas as pd
from repositories import anthro_repository
from services.variables_service import to_snake_case, not_convertible

def get_map_locations() -> dict:
    """
    Retrieve map locations with the number of subjects from each place.
    Returns a dictionary with places, their coordinates, and the number of subjects.
    """
    results = anthro_repository.get_map_locations()

    places_list = [
        {
            "name": place,
            "latitude": lat,
            "longitude": lon,
            "num_subjects": num_subjects
        }
        for place, lat, lon, num_subjects in results
    ]

    return {"places": places_list}

def get_population_pyramid() -> dict:
    """
    Retrieve population pyramid data.
    Returns a dictionary with age ranges and counts of subjects by sex.
    """
    results = anthro_repository.get_population_pyramid()

    counts = {}
    for age_range, sex, count in results:
        if age_range not in counts:
            counts[age_range] = {"Male": 0, "Female": 0}
        counts[age_range][sex] = count

    labels = list(counts.keys())

    women_bins = [-counts[label].get("Female", 0) for label in labels]
    men_bins = [counts[label].get("Male", 0) for label in labels]

    return {
        "women_bins": women_bins,
        "men_bins": men_bins,
        "y": labels
    }

def get_grouped_categorical_variable_counts(variable: str) -> dict:
    """
    Fetch counts of a categorical variable grouped by its values.
    """
    global not_convertible

    results = anthro_repository.get_grouped_categorical_variable_counts(variable)

    counts = {}
    for val in results:
        label = val[0].value if hasattr(val[0], "value") else str(val[0])
        counts[label] = counts.get(label, 0) + val[1]

    labels = list(counts.keys())
    custom_labels = [to_snake_case(label) for label in labels] if variable not in not_convertible else labels
    value_counts = [counts[label] for label in labels]

    return {
        "variable": variable,
        "labels": custom_labels,
        "counts": value_counts,
    }

def get_scatter_plot(var1: str, var2: str, categorical_variable: str) -> dict:
    """
    Fetches data for a scatter plot with two numerical variables and a categorical variable.
    Returns a dictionary with x and y values grouped by the categorical variable.
    """
    global not_convertible

    x_values = anthro_repository.get_numeric_variable(var1)
    y_values = anthro_repository.get_numeric_variable(var2)
    categories = anthro_repository.get_categorical_variable(categorical_variable)

    if not (len(x_values) == len(y_values) == len(categories)):
        raise ValueError("Variables do not have aligned lengths.")

    # Group values by category
    traces_dict = {}
    for x, y, cat in zip(x_values, y_values, categories):
        if cat is None or x is None or y is None:
            continue
        label = to_snake_case(cat.value if hasattr(cat, "value") else str(cat)) if categorical_variable not in not_convertible else cat
        if label not in traces_dict:
            traces_dict[label] = {"x": [], "y": []}
        traces_dict[label]["x"].append(x)
        traces_dict[label]["y"].append(y)

    traces = [{"label": label, "x": data["x"], "y": data["y"]} for label, data in traces_dict.items()]

    return {
        "x_axis": var1,
        "y_axis": var2,
        "traces": traces
    }

def get_correlation_heatmap(selected_cols: str) -> dict:
    """
    Fetches correlation data for the selected numeric variables.
    Returns a dictionary with labels and correlation matrix values.
    """
    selected_columns = [col.strip() for col in selected_cols.split(',')]
    
    data_dict = {}
    
    for col in selected_columns:
        values = anthro_repository.get_numeric_variable(col)
        data_dict[col] = values
    
    df_data = {}
    max_length = max(len(values) for values in data_dict.values())
    
    for col, values in data_dict.items():
        # Pad with NaN if lengths differ
        padded_values = values + [None] * (max_length - len(values))
        df_data[col] = padded_values
    
    df = pd.DataFrame(df_data)
    
    # Drop rows with missing values for correlation calculation
    df_clean = df.dropna()
    
    # Check if we have enough data after dropping NA values
    if df_clean.shape[0] < 2:
        raise ValueError("Not enough valid data points to calculate correlations after removing missing values.")
    
    correlation_matrix = df_clean.corr()
    
    return {
        "labels": selected_columns,
        "z": correlation_matrix.values.round(2).tolist()
    }