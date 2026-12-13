"""DataPilot Streamlit application entry point."""

import streamlit as st

from datapilot import __version__
from datapilot.config import settings
from datapilot.logging_config import configure_logging


def main() -> None:
    configure_logging()

    st.set_page_config(
        page_title="DataPilot",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    with st.sidebar:
        st.title("📊 DataPilot")
        st.caption("Universal Research & Analytics")
        st.divider()
        st.markdown("**Workspace**")
        st.caption("Project management — planned")
        st.caption("Data sources — planned")
        st.caption("Data quality — planned")
        st.caption("Analytics — planned")
        st.caption("Reports — planned")

    st.title("Welcome to DataPilot")
    st.subheader("Your guided data analytics workspace")
    st.write(
        "DataPilot is being built to help technical and non-technical users "
        "conduct structured, transparent and reproducible data analysis."
    )

    st.info(
        "This is the Phase 1 foundation. Data ingestion, quality assessment, "
        "cleaning, analysis and reporting will be implemented in later phases."
    )

    first, second, third = st.columns(3)
    first.metric("Application version", __version__)
    second.metric("Environment", settings.environment.title())
    third.metric("AI assistant", "Optional")

    st.divider()
    st.markdown("### The research workflow")
    steps = [
        "1. Define the research question",
        "2. Connect or import data",
        "3. Profile and assess data quality",
        "4. Clean and prepare data",
        "5. Perform appropriate analysis",
        "6. Validate results and assumptions",
        "7. Visualize and report findings",
    ]
    for step in steps:
        st.write(step)

    st.caption(
        "Principle: a successful automated check is evidence about a defined "
        "rule, not proof that a dataset or research conclusion is true."
    )


if __name__ == "__main__":
    main()
