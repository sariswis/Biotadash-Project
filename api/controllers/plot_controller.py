from fastapi import APIRouter, Depends, HTTPException
from services import variables_service, anthro_service, otu_service
from .auth.dependencies import get_current_user

router = APIRouter(
    prefix="/plots", 
    tags=["plots"],
    dependencies=[Depends(get_current_user)],
)

# Globals (loaded once at startup)
DASHBOARD_PLOTS = None

def load_plots() -> None:
    """
    Load the dashboard plots configuration.
    This function initializes the DASHBOARD_PLOTS global variable with the
    configuration for various plots used in the dashboard.
    It should be called once at application startup.
    """
    global DASHBOARD_PLOTS
    categorical_demographic_variables = variables_service.get_categorical_demographic_variables()
    categorical_clinical_variables = variables_service.get_categorical_clinical_variables()
    categorical_demo_clin_variables = variables_service.get_categorical_demo_clin_variables()
    overall_categorical_demo_clin_variables = ['overall'] + categorical_demo_clin_variables
    numerical_demo_clin_micr_variables = variables_service.get_numerical_demo_clin_micr_variables()

    DASHBOARD_PLOTS = {
        "map_locations": {
            "handler": lambda: anthro_service.get_map_locations(),
            "title": "map_locations",
        },
        "population_pyramid": {
            "handler": lambda: anthro_service.get_population_pyramid(),
            "title": "population_pyramid",
        },
        "variable_counts": {
            "handler": lambda variable: anthro_service.get_grouped_categorical_variable_counts(variable),
            "number_of_inputs": 1,
            "available_variables": categorical_demographic_variables,
            "input_labels": [
                "categorical_variable"
            ],
        },
        "pie_plot": {
            "handler": lambda variable: anthro_service.get_grouped_categorical_variable_counts(variable),
            "number_of_inputs": 1,
            "available_variables": categorical_clinical_variables,
            "input_labels": [
                "categorical_variable"
            ],
        },
        "scatter_plot": {
            "handler": lambda *variables: anthro_service.get_scatter_plot(*variables),
            "title": "scatter_plot",
            "number_of_inputs": 3,
            "available_variables": [
                numerical_demo_clin_micr_variables, 
                numerical_demo_clin_micr_variables,
                categorical_demo_clin_variables, 
            ],
            "input_labels": [
                "x_variable",
                "y_variable",
                "categorical_variable",
            ],
        },
        "correlation_heatmap": {
            "handler": lambda variable: anthro_service.get_correlation_heatmap(variable),
            "title": "correlation_heatmap",
            "number_of_inputs": -1,  # Sentinel value: unlimited inputs
            "available_variables": numerical_demo_clin_micr_variables,
            "split": False,
        },
        "alpha_diversity_metrics": {
            "handler": lambda *variables: otu_service.get_alpha_diversity_metrics_by_variable(*variables),
            "title": "alpha_diversity_metrics",
            "number_of_inputs": 2,
            "available_variables": [
                variables_service.get_alpha_diversity_variables(),
                overall_categorical_demo_clin_variables,
            ],
            "input_labels": [
                "metric",
                "categorical_variable",
            ],
        },
        "taxonomic_rank_top_counts": {
            "handler": lambda variable: otu_service.get_taxonomic_rank_top_counts(variable),
            "title": "taxonomic_rank_top_counts",
            "number_of_inputs": 1,
            "available_variables": variables_service.get_categorical_microorganisms_variables(),
            "input_labels": [
                "taxonomy_rank"
            ],
        },
        "beta_diversity_metrics": {
            "handler": lambda *variables: otu_service.get_beta_diversities(*variables),
            "title": "pcoa_plot",
            "number_of_inputs": 2,
            "available_variables": [
                variables_service.get_beta_diversity_variables(),
                overall_categorical_demo_clin_variables,
            ],
            "input_labels": [
                "metric",
                "categorical_variable",
            ],
        },
    }

@router.get("/{plot}")
def get_plot(plot: str, variable: str = ""):
    """
    Endpoint to fetch data for specific dashboard plots.
    """
    plot_data = DASHBOARD_PLOTS.get(plot, None)
    if not plot_data:
        raise HTTPException(status_code=404, detail=f"Plot {plot} not found")
    handler = plot_data.get("handler")
    if not handler:
        raise HTTPException(status_code=404, detail=f"Handler for plot {plot} not found")
    
    try:
        if variable:
            available_variables = plot_data.get("available_variables")
            if not variables_service.variable_in_available_variables(variable, available_variables):
                raise HTTPException(status_code=404, detail=f"Variable {variable} not available for plot {plot}")
            split = plot_data.get("split", True)
            if split:
                variables = [f.strip() for f in variable.split(",")]
                return handler(*variables)
            else:
                return handler(variable)
        else:
            return handler()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Plot error: {str(e)}")
    
@router.get("/{plot}/available_info")
def get_available_info(plot: str):
    """
    Endpoint to fetch available variables and other info for specific dashboard plots.
    """
    plot_data = DASHBOARD_PLOTS.get(plot, None)
    if not plot_data:
        raise HTTPException(status_code=404, detail=f"Plot {plot} not found")
    
    title = plot_data.get("title", "")
    number_of_inputs = plot_data.get("number_of_inputs", 0)
    available_variables = plot_data.get("available_variables", [])
    input_labels = plot_data.get("input_labels", [])
    split = plot_data.get("split", True)

    return {
        "title": title,
        "number_of_inputs": number_of_inputs,
        "available_variables": available_variables,
        "input_labels": input_labels,
        "split": split,
    }