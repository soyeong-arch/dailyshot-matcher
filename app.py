import streamlit as st
import pandas as pd
from rapidfuzz import process

st.set_page_config(page_title="데일리샷 상품 매칭기", layout="wide")
st.title("🍷 데일리샷 상품 매칭기")
st.write("업체 상품 CSV와 데일리샷 상품 DB CSV를 업로드하면 매칭 결과를 확인할 수 있습니다.")

vendor_file = st.file_uploader("📂 업체 상품 CSV 업로드 (첫 열에 상품명)", type=["csv"])
ds_file = st.file_uploader("📂 데일리샷 DB CSV 업로드 (첫 열에 상품명)", type=["csv"])

threshold = st.slider("매칭 유사도 기준 (%)", 50, 100, 80)

if vendor_file and ds_file and st.button("매칭 실행"):
    vendor_df = pd.read_csv(vendor_file)
    ds_df = pd.read_csv(ds_file)

    vendor_names = vendor_df.iloc[:, 0].dropna().astype(str).tolist()
    ds_names = ds_df.iloc[:, 0].dropna().astype(str).tolist()

    results = []
    for name in vendor_names:
        match, score, _ = process.extractOne(name, ds_names)
        if score >= threshold:
            results.append([name, "O", match, f"{score:.1f}"])
        else:
            results.append([name, "X", "", f"{score:.1f}"])

    result_df = pd.DataFrame(results, columns=["업체상품명", "존재여부", "데일리샷상품명", "유사도점수"])
    st.dataframe(result_df, use_container_width=True)

    csv = result_df.to_csv(index=False, encoding="utf-8-sig")
    st.download_button("📥 결과 CSV 다운로드", csv, "dailyshot_match.csv", "text/csv")
