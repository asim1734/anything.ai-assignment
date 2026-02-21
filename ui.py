import streamlit as st
from bot.orders import place_market_order, place_limit_order, place_stop_limit_order

st.set_page_config(page_title="Binance Futures Bot", layout="centered")

st.title("📈 Binance Futures Testnet Bot")
st.write("Execute trades instantly via the API.")

# UI Form
with st.form("order_form"):
    symbol = st.text_input("Symbol", value="BTCUSDT").upper()
    col1, col2 = st.columns(2)
    with col1:
        side = st.selectbox("Side", ["BUY", "SELL"])
    with col2:
        order_type = st.selectbox("Order Type", ["MARKET", "LIMIT", "STOP_LIMIT"])
        
    quantity = st.number_input("Quantity", min_value=0.001, format="%.3f", step=0.001)
    
    # Conditionally show price fields based on order type
    price = 0.0
    stop_price = 0.0
    
    if order_type in ["LIMIT", "STOP_LIMIT"]:
        price = st.number_input("Limit Price", min_value=0.0, format="%.2f", step=10.0)
    if order_type == "STOP_LIMIT":
        stop_price = st.number_input("Stop Price (Trigger)", min_value=0.0, format="%.2f", step=10.0)

    submitted = st.form_submit_button("Submit Order")

    if submitted:
        try:
            with st.spinner("Executing order..."):
                if order_type == "MARKET":
                    res = place_market_order(symbol, side, quantity)
                elif order_type == "LIMIT":
                    res = place_limit_order(symbol, side, quantity, price)
                elif order_type == "STOP_LIMIT":
                    res = place_stop_limit_order(symbol, side, quantity, price, stop_price)
                
                # Handle both standard and algo order ID keys
                order_id = res.get('orderId') or res.get('algoId')
                st.success(f"Order Successful! ID: {order_id}")
                st.json(res)
        except Exception as e:
            st.error(f"Failed to place order: {e}")