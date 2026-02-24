import pytest
from project import total_expense, expenses_by_category, highest_expense, monthly_summary

# -------------------Testing TOTAL EXSPENSE---------------------


def test_valid_total_expense(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
        "2025-01-01,Food,12.50,Tea and Snacks\n"
        "2025-01-02,Transport,1.50,Bus to university\n"
    )
    assert total_expense(file) == 14.00


def test_total_expense_only_headers(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
    )
    assert total_expense(file) == 00.00


def test_invalid_total_expense_ignored(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
        "2025-01-01,Food,Tea,Tea and Snacks\n"
        "2025-01-02,Transport,1.50,Bus to university\n"
    )
    assert total_expense(file) == 1.50


def test_total_expense_no_file(tmp_path):
    file = tmp_path/"missing.csv"
    assert total_expense(file) is None

# ---------------Testing EXSPENSE BY CATEGORY------------------


def test_valid_expenses_by_category(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
        "2025-01-01,Food,12.50,Tea and Snacks\n"
        "2025-01-02,Transport,1.50,Bus to university\n"
        "2025-01-05,Rent,300,January Rent\n"
    )
    assert expenses_by_category(file) == {"Food": 12.50,
                                          "Transport": 1.50,
                                          "Rent": 300}


def test_multiple_valid_expenses_same_category(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
        "2025-01-01,Food,12.50,Tea and Snacks\n"
        "2025-01-02,Food,20.50,Lunch\n"
        "2025-01-02,Food,18.50,Dinner\n"
    )
    assert expenses_by_category(file) == {"Food": 51.50}


def test_invalid_expenses_by_category_ignored(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
        "2025-01-01,Food,12.50,Tea and Snacks\n"
        "2025-01-02,Food,Lunch,Lunch\n"
        "2025-01-05,Rent,300,January Rent\n"
    )
    assert expenses_by_category(file) == {"Food": 12.50,
                                          "Rent": 300}


def test_expenses_by_category_only_headers(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
    )
    assert expenses_by_category(file) == {}


def test_expense_by_category_no_file(tmp_path):
    file = tmp_path/"missing.csv"
    assert total_expense(file) is None

# ---------------Testing HIGHEST EXSPENSE------------------


def test_valid_highest_expense(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
        "2025-01-01,Food,12.50,Tea and Snacks\n"
        "2025-01-02,Transport,1.50,Bus to university\n"
        "2025-01-05,Rent,300,January Rent\n"
    )
    result = highest_expense(file)

    assert len(result) == 1
    assert result[0]["amount"] == "300"
    assert result[0]["category"] == "Rent"


def test_multiple_valid_highest_expense(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
        "2025-01-01,Food,12.50,Tea and Snacks\n"
        "2025-01-02,Transport,1.50,Bus to university\n"
        "2025-01-01,Foof,12.50,Lunch\n"
    )
    result = highest_expense(file)

    assert len(result) == 2
    assert all(r["amount"] == "12.50" for r in result)


def test_invalid_highest_expense_ignored(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
        "2025-01-01,Food,12.50,Tea and Snacks\n"
        "2025-01-02,Transport,1.50,Bus to university\n"
        "2025-01-01,Foof,abc,Lunch\n"
    )
    result = highest_expense(file)

    assert len(result) == 1
    assert result[0]["amount"] == "12.50"


def test_highest_expenses_only_headers(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
    )
    assert highest_expense(file) == []


def test_highest_expense_no_file(tmp_path):
    file = tmp_path/"missing.csv"
    assert highest_expense(file) is None

# -------------------Testing MONTHLY SUMMARY ---------------------


def test_valid_monthly_summary(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
        "2025-01-01,Food,12.50,Tea and Snacks\n"
        "2025-01-02,Transport,1.50,Bus to university\n"
        "2025-01-05,Rent,300,January Rent\n"
    )
    assert monthly_summary(file) == {
        "2025-01": 314}


def test_input_monthly_summary(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
        "2025-01-01,Food,12.50,Tea and Snacks\n"
        "2025-01-02,Transport,1.50,Bus to university\n"
        "2025-02-05,Rent,300,February Rent\n"
    )
    assert monthly_summary(file, "2025-01") == {
        "2025-01": 14.0}


def test_monthly_summary_no_results(tmp_path):
    file = tmp_path/"expense.csv"
    file.write_text(
        "date,category,amount,description\n"
        "2025-01-01,Food,12.50,Tea and Snacks\n"
        "2025-01-02,Transport,1.50,Bus to university\n"
        "2025-01-05,Rent,300,January Rent\n"
    )
    assert monthly_summary(file, "2025-02") == {}


def test_monthly_summary_no_file(tmp_path):
    file = tmp_path/"missing.csv"
    assert monthly_summary(file) is None
