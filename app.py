import os

from dashboard_core import ProjectConfig, run_project_app


CONFIG = ProjectConfig(
    key="Project 08",
    title="Air Quality Forecasting",
    subtitle="Environmental forecasting for AQI-informed decision making",
    icon="🌫️",
    domain="Environmental intelligence and public health",
    objective="Forecast air quality indicators from meteorological and pollution features.",
    business_value="Supports public advisories, smart-city planning, and exposure risk mitigation.",
    prediction_label="AQI Forecast",
    highlights=[
        "Builds forecasting models for proactive AQI risk communication.",
        "Supports scenario analysis via fast model prediction workflows.",
        "Presents reproducible model comparisons across gradient boosting families.",
        "Improves stakeholder trust through clear visual evidence and notebook lineage.",
        "Demonstrates practical application of ML for societal impact use cases.",
    ],
)


run_project_app(CONFIG, os.path.dirname(__file__))
