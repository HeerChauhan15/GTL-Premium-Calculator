import streamlit as st


GST_RATE = 0.18


def calc_premiums(sum_assured: float, rate_gst_inclusive: float) -> tuple[float, float]:
    """
    Your formula (GST included rate):
      premium_inc_gst = sumAssured * rate / 100000
      premium_ex_gst = premium_inc_gst / 1.18
    """
    premium_inc_gst = (sum_assured * rate_gst_inclusive) / 100000.0
    premium_ex_gst = premium_inc_gst / (1.0 + GST_RATE)
    return premium_ex_gst, premium_inc_gst


def format_inr(value: float) -> str:
    # Simple formatting; avoids dependency on system locales.
    return f"₹{value:,.2f}"

st.set_page_config(page_title="GTL Premium Calculator", page_icon="₹", layout="centered")

st.markdown(
    """
<style>
  .block-container { max-width: 720px; padding-top: 2rem; }
  .app-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 1.25rem 1.25rem 1rem 1.25rem;
    box-shadow: 0 10px 26px rgba(125, 211, 252, 0.18);
  }
  .hint {
    font-size: 0.9rem;
    color: #64748b;
    background: #f0fdfa;
    border: 1px solid #ccfbf1;
    padding: 0.5rem 0.65rem;
    border-radius: 10px;
    margin-bottom: 0.9rem;
  }
  .result-card {
    background: linear-gradient(180deg, #f0f9ff 0%, #f0fdfa 100%);
    border: 1px solid #bae6fd;
    border-radius: 12px;
    padding: 0.9rem 1rem;
    margin-top: 1rem;
  }
</style>
""",
    unsafe_allow_html=True,
)

st.markdown('<div class="app-card">', unsafe_allow_html=True)
st.title("GTL Premium Calculator")
st.markdown('<div class="hint">Rates are GST inclusive: 650, 800, 767</div>', unsafe_allow_html=True)

with st.form("gtl_form"):
    sum_assured = st.number_input("Sum Assured", min_value=0.0, value=0.0, step=1000.0, format="%.2f")
    _age = st.number_input("Age", min_value=0, value=0, step=1)
    _loan_amount = st.number_input("Loan Amount", min_value=0.0, value=0.0, step=1000.0, format="%.2f")

    rate = st.selectbox("Rate (GST included)", options=[650.0, 800.0, 767.0], index=0)
    submitted = st.form_submit_button("Calculate")

if submitted:
    premium_ex_gst, premium_inc_gst = calc_premiums(sum_assured=float(sum_assured), rate_gst_inclusive=float(rate))
    st.markdown('<div class="result-card">', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    c1.metric("Premium (Excluding GST)", format_inr(premium_ex_gst))
    c2.metric("Premium (Including GST)", format_inr(premium_inc_gst))
    st.caption("Formula: premium_inc_gst = sum_assured × rate / 100000; premium_ex_gst = premium_inc_gst / 1.18")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

