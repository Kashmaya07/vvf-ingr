import streamlit as st
import pandas as pd

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("final_ingredient_dataset.csv")

# clean column names (important)
df.columns = df.columns.str.strip()

# -----------------------------
# APP TITLE
# -----------------------------
st.title("Ingredient Tool")

# -----------------------------
# GET INGREDIENT LIST
# -----------------------------
ingredients = sorted(df["Ingredient_std"].dropna().unique())

# -----------------------------
# SINGLE INGREDIENT SEARCH
# -----------------------------
st.subheader("🔍 Single Ingredient Analysis")

selected = st.selectbox("Select Ingredient", ingredients)

if selected:
    result = df[df["Ingredient_std"] == selected]

    # safe column selection
    cols = ["Product", "Brand", "Company", "Ultimate Company", "Manufacturer"]
    
    if "Company Country" in df.columns:
        cols.append("Company Country")

    st.write(f"### 📊 Results for: {selected}")
    st.write(f"Total Products: {len(result)}")
    st.write(f"Unique Companies: {result['Company'].nunique()}")

    st.dataframe(result[cols])

    # top manufacturers
    st.write("### 🏭 Top Manufacturers")
    st.dataframe(
        result["Manufacturer"].value_counts().head(10).reset_index()
        .rename(columns={"index": "Manufacturer", "Manufacturer": "Count"})
    )

# -----------------------------
# INTERSECTION ANALYSIS
# -----------------------------
st.subheader("🔗 Intersection Analysis (Multi-Ingredient)")

selected_multi = st.multiselect(
    "Select 2 or more ingredients",
    ingredients
)

if len(selected_multi) == 1:
    st.warning("Select at least 2 ingredients")

if len(selected_multi) > 1:

    temp = df[df["Ingredient_std"].isin(selected_multi)]

    # -----------------------------
    # COMMON COMPANIES
    # -----------------------------
    company_group = temp.groupby("Company")["Ingredient_std"].nunique()
    common_companies = company_group[
        company_group == len(selected_multi)
    ].index.tolist()

    st.write("### 🏢 Common Companies")

    if common_companies:
        st.dataframe(pd.DataFrame(common_companies, columns=["Company"]))
    else:
        st.write("No overlap found")

    # -----------------------------
    # COMMON PRODUCTS
    # -----------------------------
    product_group = temp.groupby("Product")["Ingredient_std"].nunique()
    common_products = product_group[
        product_group == len(selected_multi)
    ].index.tolist()

    st.write("### 🧴 Common Products")

    if common_products:
        st.dataframe(pd.DataFrame(common_products, columns=["Product"]))
    else:
        st.write("No overlap found")

    # -----------------------------
    # DETAILED TABLE
    # -----------------------------
    if common_companies:
        st.write("### 📊 Detailed Data")

        cols = ["Product", "Brand", "Company", "Ultimate Company", "Manufacturer"]
        
        if "Company Country" in df.columns:
            cols.append("Company Country")

        detailed = temp[temp["Company"].isin(common_companies)]

        st.dataframe(detailed[cols])