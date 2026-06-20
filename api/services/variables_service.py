from repositories import variables_repository

def load_variables() -> None:
    """
    Loads the variables from the repository.
    """
    variables_repository.load_variables()

def get_categorical_demo_clin_variables() -> list[str]:
    """
    Returns the categorical demographic and clinical variables.
    """
    if not variables_repository.there_are_variables():
        raise ValueError("Variables not loaded. Please call load_variables() first.")
    return variables_repository.get_categorical_demo_clin_variables()

def get_categorical_demographic_variables() -> list[str]:
    """
    Returns the categorical demographic variables.
    """
    if not variables_repository.there_are_variables():
        raise ValueError("Variables not loaded. Please call load_variables() first.")
    return variables_repository.get_categorical_demographic_variables()

def get_categorical_clinical_variables() -> list[str]:
    """
    Returns the categorical clinical variables.
    """
    if not variables_repository.there_are_variables():
        raise ValueError("Variables not loaded. Please call load_variables() first.")
    return variables_repository.get_categorical_clinical_variables()

def get_numerical_demo_clin_micr_variables() -> list[str]:
    """
    Returns the numerical demographic, clinical and microorganisms variables.
    """
    if not variables_repository.there_are_variables():
        raise ValueError("Variables not loaded. Please call load_variables() first.")
    return variables_repository.get_numerical_demo_clin_micr_variables()

def get_alpha_diversity_variables() -> list[str]:
    """
    Returns the alpha diversity variables.
    """
    if not variables_repository.there_are_variables():
        raise ValueError("Variables not loaded. Please call load_variables() first.")
    return variables_repository.get_alpha_diversity_variables()

def get_beta_diversity_variables() -> list[str]:
    """
    Returns the beta diversity variables.
    """
    if not variables_repository.there_are_variables():
        raise ValueError("Variables not loaded. Please call load_variables() first.")
    return variables_repository.get_beta_diversity_variables()

def get_categorical_microorganisms_variables() -> list[str]:
    """
    Returns the categorical microorganisms variables.
    """
    if not variables_repository.there_are_variables():
        raise ValueError("Variables not loaded. Please call load_variables() first.")
    return variables_repository.get_categorical_microorganisms_variables()

# List of variables that should not be converted to snake_case
# For example, proper nouns
not_convertible = {"place"}

# Utility functions
def to_snake_case(s) -> str:
    """
    Convert a string with spaces to snake_case.
    """
    return str(s).lower().replace(' ', '_')

def _in_cartesian_product(var_to_validate: str, variables: list[list[str]]) -> bool:
    """
    Checks if the var_to_validate is a valid result of a cartesian product.
    """
    parts = var_to_validate.split(",")
    if len(parts) != len(variables):
        return False
    return all(part in dimension for part, dimension in zip(parts, variables))

def _in_all_permutations_of_variables(var_to_validate: str, variables: list[str]) -> bool:
    """
    Checks if var_to_validate is a valid permutation (subset, in order).
    """
    parts = var_to_validate.split(",")
    if len(parts) > len(variables):
        return False
    seen = set()
    for p in parts:
        if p not in variables or p in seen:
            return False
        seen.add(p)
    return True

def variable_in_available_variables(variable: str, available_variables: list[list[str]] | list[str]) -> bool:
    """
    Checks if variable is in available variables.
    """
    if not isinstance(variable, str):
        raise ValueError("Variable must be a string")
    
    if isinstance(available_variables, list) and all(isinstance(v, list) for v in available_variables):
        return _in_cartesian_product(variable, available_variables)
    elif isinstance(available_variables, list) and all(isinstance(v, str) for v in available_variables):
        return _in_all_permutations_of_variables(variable, available_variables)
    else:
        raise ValueError("Invalid type for available variables")