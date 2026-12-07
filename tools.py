import pandas as pd
import Forecastpc


# -------------------------------
# 1. LOAD DATA (COMMON HELPER)
# -------------------------------
def load_data(file_path="dataset.csv"):
    """
    Loads and cleans transaction data.

    Uses the shared loader in Forecastpc.py so both the original
    dataset and Streamlit-generated temporary CSV files are parsed
    consistently.
    """
    try:
        return Forecastpc.load_and_clean_data(file_path)
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error loading data: {e}"
        }


# -------------------------------
# 2. TOTAL SPEND
# -------------------------------
def get_total_spend(month=None, file_path="dataset.csv"):
    df = load_data(file_path)

    if isinstance(df, dict) and df.get("status") == "error":
        return df

    if month:
        try:
            month_period = pd.Period(month, freq="M")
            df = df[df["date"].dt.to_period("M") == month_period]
        except Exception as e:
            return {
                "status": "error",
                "message": f"Invalid month format: {e}"
            }

    total = df["amount"].sum()

    return {
        "status": "success",
        "month": month,
        "total_spend": round(float(total), 2)
    }


# -------------------------------
# 3. CATEGORY SPEND
# -------------------------------
def get_category_spend(category, month=None, file_path="dataset.csv"):
    df = load_data(file_path)

    if isinstance(df, dict) and df.get("status") == "error":
        return df

    df = df[
        df["category"].str.lower() == str(category).lower()
        ]

    if month:
        try:
            month_period = pd.Period(month, freq="M")
            df = df[df["date"].dt.to_period("M") == month_period]
        except Exception as e:
            return {
                "status": "error",
                "message": f"Invalid month format: {e}"
            }

    total = df["amount"].sum()

    return {
        "status": "success",
        "category": category,
        "month": month,
        "spend": round(float(total), 2)
    }


# -------------------------------
# 4. TOP SPENDING DRIVERS
# -------------------------------
def get_top_spending_drivers(month=None, top_n=3, file_path="dataset.csv"):
    df = load_data(file_path)

    if isinstance(df, dict) and df.get("status") == "error":
        return df

    if month:
        try:
            month_period = pd.Period(month, freq="M")
            df = df[df["date"].dt.to_period("M") == month_period]
        except Exception as e:
            return {
                "status": "error",
                "message": f"Invalid month format: {e}"
            }

    grouped = (
        df.groupby("category")["amount"]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
    )

    return {
        "status": "success",
        "month": month,
        "top_categories": {
            k: round(float(v), 2)
            for k, v in grouped.to_dict().items()
        }
    }


# -------------------------------
# 5. FORECAST CATEGORY
# -------------------------------
def forecast_category(category, file_path="dataset.csv", periods=6):
    """
    Uses Forecastpc.py forecast logic.
    """
    try:
        return Forecastpc.run_forecast_for_category(
            category=category,
            file_path=file_path,
            periods=periods
        )
    except Exception as e:
        return {
            "status": "error",
            "message": f"Forecast error: {e}"
        }


# -------------------------------
# 6. BUDGET VARIANCE
# -------------------------------
def check_budget_variance(
        category,
        budget_limit=500,
        file_path="dataset.csv"
):
    """
    Uses Forecastpc.py budget variance logic.
    """
    try:
        return Forecastpc.check_budget_variance(
            category=category,
            budget_limit=budget_limit,
            file_path=file_path
        )
    except Exception as e:
        return {
            "status": "error",
            "message": f"Budget variance error: {e}"
        }


# -------------------------------
# 7. SAVINGS SUGGESTIONS
# -------------------------------
def get_savings_suggestions(
        category,
        budget_limit=500,
        file_path="dataset.csv"
):
    try:
        return Forecastpc.get_savings_suggestions(
            category=category,
            budget_limit=budget_limit,
            file_path=file_path
        )
    except Exception as e:
        return {
            "status": "error",
            "message": f"Savings suggestion error: {e}"
        }


# -------------------------------
# 8. GOAL TRACKING
# -------------------------------
def track_savings_goal(
        budgets=None,
        savings_goal=3000,
        months_to_save=6,
        file_path="dataset.csv"
):
    try:
        if budgets is None:
            budgets = {
                "Coffee": 400,
                "Restaurant": 1000,
                "Health": 500,
                "Market": 600,
                "Clothing": 400
            }

        return Forecastpc.track_savings_goal(
            budgets=budgets,
            savings_goal=savings_goal,
            months_to_save=months_to_save,
            file_path=file_path
        )
    except Exception as e:
        return {
            "status": "error",
            "message": f"Goal tracking error: {e}"
        }


# -------------------------------
# 9. FINANCIAL INSIGHTS
# -------------------------------
def get_financial_insights(file_path="dataset.csv", top_n=5):
    try:
        return Forecastpc.get_nlp_financial_insights(
            file_path=file_path,
            top_n=top_n
        )
    except Exception as e:
        return {
            "status": "error",
            "message": f"Financial insights error: {e}"
        }


# -------------------------------
# 10. WHAT-IF SPENDING SIMULATION
# -------------------------------
def simulate_spending_scenario(
        category,
        reduction_percent,
        months=6,
        file_path="dataset.csv"
):
    """
    Simulates the impact of reducing future spending
    in a selected category.
    """
    try:
        return Forecastpc.simulate_spending_scenario(
            category=category,
            reduction_percent=reduction_percent,
            months=months,
            file_path=file_path
        )
    except Exception as e:
        return {
            "status": "error",
            "message": f"What-if simulation error: {e}"
        }

# -------------------------------
# 10. TOOL REGISTRY
# -------------------------------
TOOLS = {
    "get_total_spend": get_total_spend,
    "get_category_spend": get_category_spend,
    "get_top_spending_drivers": get_top_spending_drivers,
    "forecast_category": forecast_category,
    "check_budget_variance": check_budget_variance,
    "get_savings_suggestions": get_savings_suggestions,
    "track_savings_goal": track_savings_goal,
    "get_financial_insights": get_financial_insights,
    "simulate_spending_scenario": simulate_spending_scenario,
}

if __name__ == "__main__":
    print(
        simulate_spending_scenario(
            category="Restaurant",
            reduction_percent=20,
            months=6
        )
    )