
"""Tests for DataPilot data standardisation."""

import pandas as pd
import pytest

from datapilot.cleaning.standardisation import standardise_text


def test_standardise_text_to_title_case():
    dataframe = pd.DataFrame(
        {"State": [" johor ", "JOHOR", "kuala lumpur"]}
    )

    cleaned, summary = standardise_text(
        dataframe,
        columns=["State"],
    )

    assert cleaned["State"].tolist() == [
        "Johor",
        "Johor",
        "Kuala Lumpur",
    ]
    assert summary["case"] == "title"


def test_standardise_text_to_lowercase():
    dataframe = pd.DataFrame(
        {"State": ["Johor", "KUALA LUMPUR"]}
    )

    cleaned, _summary = standardise_text(
        dataframe,
        columns=["State"],
        case="lower",
    )

    assert cleaned["State"].tolist() == [
        "johor",
        "kuala lumpur",
    ]


def test_standardise_text_to_uppercase():
    dataframe = pd.DataFrame(
        {"State": ["Johor", "Kuala Lumpur"]}
    )

    cleaned, _summary = standardise_text(
        dataframe,
        columns=["State"],
        case="upper",
    )

    assert cleaned["State"].tolist() == [
        "JOHOR",
        "KUALA LUMPUR",
    ]


def test_standardise_multiple_columns():
    dataframe = pd.DataFrame(
        {
            "State": [" johor "],
            "City": [" muar "],
        }
    )

    cleaned, summary = standardise_text(
        dataframe,
        columns=["State", "City"],
    )

    assert cleaned.iloc[0]["State"] == "Johor"
    assert cleaned.iloc[0]["City"] == "Muar"
    assert len(summary["selected_columns"]) == 2


def test_disable_whitespace_stripping():
    dataframe = pd.DataFrame(
        {"State": [" johor "]}
    )

    cleaned, _summary = standardise_text(
        dataframe,
        columns=["State"],
        strip_whitespace=False,
    )

    assert cleaned.iloc[0]["State"] == " Johor "


def test_original_dataframe_is_preserved():
    dataframe = pd.DataFrame(
        {"State": [" johor "]}
    )

    standardise_text(dataframe, columns=["State"])

    assert dataframe.iloc[0]["State"] == " johor "


def test_empty_column_selection_raises_error():
    dataframe = pd.DataFrame(
        {"State": ["Johor"]}
    )

    with pytest.raises(ValueError):
        standardise_text(dataframe, columns=[])


def test_invalid_column_raises_error():
    dataframe = pd.DataFrame(
        {"State": ["Johor"]}
    )

    with pytest.raises(ValueError):
        standardise_text(
            dataframe,
            columns=["Unknown"],
        )


def test_invalid_case_raises_error():
    dataframe = pd.DataFrame(
        {"State": ["Johor"]}
    )

    with pytest.raises(ValueError):
        standardise_text(
            dataframe,
            columns=["State"],
            case="invalid",
        )


def test_non_string_column_raises_error():
    dataframe = pd.DataFrame(
        {"Age": [25, 30]}
    )

    with pytest.raises(ValueError):
        standardise_text(
            dataframe,
            columns=["Age"],
        )
