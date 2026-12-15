
"""DataPilot Streamlit application entry point."""

import streamlit as st

from datapilot import __version__
from datapilot.config import settings
from datapilot.ingestion.csv_loader import load_csv
from datapilot.logging_config import configure_logging


def main() -> None:
    configure_logging()

    st.set_page_config(
        page_title="DataPilot",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Sidebar navigation
    with st.sidebar:
        st.title("📊 DataPilot")
        st.caption("Universal Research & Analytics")
        st.divider()

        st.markdown("**Workspace**")
        st.caption("Project management — planned")
        st.caption("Data sources")
        st.caption("Data quality — planned")
        st.caption("Analytics — planned")
        st.caption("Reports — planned")

    # Welcome section
    st.title("Welcome to DataPilot")
    st.subheader("Your guided data analytics workspace")

    st.write(
        "DataPilot helps users conduct structured, transparent "
        "and reproducible data analysis."
    )

    st.info(
        "Phase 2: Universal Data Ingestion — CSV support is now available."
    )

    # CSV ingestion
    st.divider()
    st.header("1. Upload your dataset")

    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"],
        help="Upload a CSV dataset for inspection.",
    )

    if uploaded_file is not None:
        try:
            dataframe = load_csv(uploaded_file)

            st.success("CSV file successfully imported!")

            st.header("2. Dataset overview")

            col1, col2, col3 = st.columns(3)

            col1.metric("Total rows", f"{len(dataframe):,}")
            col2.metric("Total columns", f"{len(dataframe.columns):,}")
            col3.metric(
                "Missing values",
                f"{int(dataframe.isna().sum().sum()):,}",
            )

            st.header("3. Dataset preview")

            st.dataframe(
                dataframe.head(100),
                use_container_width=True,
            )

            st.header("4. Column information")

            column_info = dataframe.dtypes.astype(str).reset_index()
            column_info.columns = ["Column", "Data type"]

            st.dataframe(
                column_info,
                use_container_width=True,
            )

        except (ValueError, UnicodeError) as error:
            st.error(f"Unable to import CSV: {error}")

    # Research workflow
    st.divider()
    st.header("The Research Workflow")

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

    st.info(
        "Principle: a successful automated check is evidence about "
        "a defined rule, not proof that a dataset or research "
        "conclusion is true."
    )

    # Application footer
    st.divider()

    st.caption(
        f"DataPilot version {__version__} | "
        f"Environment: {settings.environment.title()}"
    )


if __name__ == "__main__":
    main()
