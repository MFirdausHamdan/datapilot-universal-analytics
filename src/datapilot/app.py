
"""DataPilot Streamlit application entry point."""

import streamlit as st

from datapilot import __version__
from datapilot.config import settings
from datapilot.ingestion.csv_loader import load_csv
from datapilot.logging_config import configure_logging
from datapilot.profiling.dataset_profiler import profile_dataset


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
        "Phase 3: Data Understanding & Exploratory Data Analysis."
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

            # Dataset profiling
            profile = profile_dataset(dataframe)

            st.header("2. Dataset overview")

            col1, col2, col3, col4, col5 = st.columns(5)

            col1.metric(
                "Total rows",
                f"{profile['total_rows']:,}",
            )

            col2.metric(
                "Total columns",
                f"{profile['total_columns']:,}",
            )

            col3.metric(
                "Missing values",
                f"{profile['missing_values']:,}",
            )

            col4.metric(
                "Duplicate rows",
                f"{profile['duplicate_rows']:,}",
            )

            col5.metric(
                "Memory usage",
                f"{profile['memory_usage_bytes'] / 1024:.2f} KB",
            )

            # Dataset preview
            st.header("3. Dataset preview")

            st.dataframe(
                dataframe.head(100),
                use_container_width=True,
            )

            # Column profiling
            st.header("4. Column profiling")

            column_profiles = profile["columns"]

            st.dataframe(
                column_profiles,
                use_container_width=True,
            )

            # Research interpretation
            st.header("5. Initial dataset observations")

            if profile["missing_values"] > 0:
                st.warning(
                    f"The dataset contains "
                    f"{profile['missing_values']:,} missing values."
                )
            else:
                st.success("No missing values detected.")

            if profile["duplicate_rows"] > 0:
                st.warning(
                    f"The dataset contains "
                    f"{profile['duplicate_rows']:,} duplicate rows."
                )
            else:
                st.success("No duplicate rows detected.")

            st.caption(
                "These are automated profiling results. "
                "They do not independently establish data accuracy "
                "or research validity."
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
