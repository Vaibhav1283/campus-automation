import streamlit as st
import time
import random

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Smart Campus Monitor",
    page_icon="🏫",
    layout="wide"
)

# --- DATA: DEFINING THE DEVICES ---
ROUTERS = [
    {"Name": "Gateway_Main", "IP": "10.0.0.1"},
    {"Name": "Lib_Router_L1", "IP": "192.168.10.1"},
    {"Name": "Hostel_Modem_A", "IP": "192.168.20.1"},
    {"Name": "Admin_Switch", "IP": "192.168.50.1"},
]

# --- SIDEBAR: JUDGE'S CONTROLS ---
st.sidebar.title("🎛️ Simulation Controls")

# 1. NETWORK CONTROLS
st.sidebar.header("1. Network Targets")
# Dropdown to break specific routers
failed_routers = st.sidebar.multiselect(
    "Select Failed Routers:",
    options=[r["Name"] for r in ROUTERS],
    default=[]
)
# Slider to break random cameras
cctv_fail_rate = st.sidebar.slider("Simulate Broken Cameras (%)", 0, 100, 0)

# 2. IoT CONTROLS
st.sidebar.header("2. Classroom Devices")
is_class_time = st.sidebar.checkbox("Is it Class Time?", value=True)
projector_current = st.sidebar.slider("Projector Current (Amps)", 0.0, 10.0, 2.1)

# 3. SERVER CONTROLS
st.sidebar.header("3. Safety Sensors")
server_temp = st.sidebar.slider("Server Room Temp (°C)", 18, 60, 22)

# --- DASHBOARD HEADER ---
st.title("🏫 Unified Campus Command Center")
st.markdown("**System Status:** 🟢 Online | **Mode:** Administrator View")
st.markdown("---")

tab1, tab2, tab3 = st.tabs(["📡 Network & CCTVs", "🔌 IoT Devices", "🔥 Facility Safety"])

# =========================================================
# TAB 1: NETWORK (The "2 Space" Layout)
# =========================================================
with tab1:
    # We split the screen into 2 EQUAL columns (Like IoT tab)
    col_routers, col_cams = st.columns(2)

    # --- LEFT SPACE: ROUTERS & MODEMS ---
    with col_routers:
        st.subheader("📶 Wi-Fi & Modems")
        
        # Display each router as a status row
        for device in ROUTERS:
            name = device["Name"]
            ip = device["IP"]
            
            # Check if this specific router is selected to fail
            if name in failed_routers:
                st.error(f"❌ **{name}** (DOWN)\n\nIP: {ip} | Pkt Loss: 100%")
            else:
                st.success(f"✅ **{name}** (ACTIVE)\n\nIP: {ip} | Latency: 12ms")

    # --- RIGHT SPACE: CCTV CAMERAS ---
    with col_cams:
        st.subheader("📹 CCTV Surveillance")
        
        # Grid layout for cameras inside this column
        cam_cols = st.columns(3) # Mini grid of 3 columns
        
        for i in range(1, 13): # 12 Cameras
            # Logic: Randomly break cameras based on slider
            is_broken = random.randint(1, 100) <= cctv_fail_rate
            
            # Place cam in the mini grid
            with cam_cols[(i-1) % 3]:
                if is_broken:
                    st.error(f"❌ CAM-{i:02d}")
                else:
                    st.success(f"🎥 CAM-{i:02d}")
        
        # Summary Metric at the bottom
        if cctv_fail_rate > 0:
            st.caption("⚠️ Alert: Some cameras are offline.")
        else:
            st.caption("✅ All Video Feeds Stable.")

# =========================================================
# TAB 2: IoT DEVICES (Projector)
# =========================================================
with tab2:
    st.subheader("Classroom 101: Equipment Monitor")
    
    # 1. Logic
    MAX_CURRENT = 5.0
    if projector_current > MAX_CURRENT:
        status = "DANGER"
        msg = f"🔥 OVERLOAD ({projector_current}A)! Safety Cut."
        color = "error"
    elif projector_current == 0.0:
        if is_class_time:
            status = "FAULT"
            msg = "⚠️ FAULT: Should be ON but Current is 0A."
            color = "warning"
        else:
            status = "STANDBY"
            msg = "💤 OFF: Schedule OK."
            color = "info"
    else:
        status = "NORMAL"
        msg = f"✅ Operating normally at {projector_current}A."
        color = "success"

    # 2. The "2 Space" Layout
    c1, c2 = st.columns(2)
    with c1:
        st.metric("Live Current", f"{projector_current} A")
        st.progress(min(projector_current/10, 1.0))
    with c2:
        if color == "error": st.error(msg)
        elif color == "warning": st.warning(msg)
        elif color == "info": st.info(msg)
        else: st.success(msg)

# =========================================================
# TAB 3: SAFETY (Server Temp)
# =========================================================
with tab3:
    st.subheader("Server Room Environment")
    
    # The "2 Space" Layout
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.metric("Temperature", f"{server_temp} °C")
        st.progress(server_temp / 60)
        
    with col_b:
        if server_temp > 28:
            st.error("🚨 **CRITICAL ALERT**\n\nAC Failure Detected! Risk of Overheating.")
        else:
            st.success("✅ **COOLING OPTIMAL**\n\nServers running efficiently.")

# Auto-refresh
time.sleep(1)
st.rerun()