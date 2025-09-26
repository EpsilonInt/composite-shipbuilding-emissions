import streamlit as st

# === Emission Factor Lookup Constants ===
BASIC_MANUAL_EF = {33:83.0,34:89.0,35:94.0,36:100.0,37:106.0,38:112.0,39:117.0,40:123.0,
                   41:129.0,42:134.0,43:140.0,44:146.0,45:152.0,46:157.0,47:163.0,48:169.0,49:174.0,50:180.0}
BASIC_MECH_ATOMIZED_EF = {33:111.0,34:126.0,35:140.0,36:154.0,37:168.0,38:183.0,39:197.0,
                          40:211.0,41:225.0,42:240.0,43:254.0,44:268.0,45:283.0,46:297.0,47:311.0,48:325.0,49:340.0,50:354.0}
BASIC_MECH_CS_EF = {33:86.0,34:97.0,35:108.0,36:119.0,37:130.0,38:141.0,39:152.0,40:163.0,
                    41:174.0,42:185.0,43:196.0,44:207.0,45:218.0,46:229.0,47:240.0,48:251.0,49:262.0,50:273.0}
BASIC_MECH_NON_ATOMIZED_EF = {33:71.0,34:74.0,35:77.0,36:80.0,37:83.0,38:86.0,39:89.0,40:93.0,
                               41:96.0,42:99.0,43:102.0,44:105.0,45:108.0,46:111.0,47:115.0,48:118.0,49:121.0,50:124.0}
BASIC_MNA_DCPD_EF = {33:95.0,34:98.0,35:101.0,36:104.0,37:108.0,38:111.0,39:114.0,40:117.0,
                     41:120.0,42:124.0,43:127.0,44:130.0,45:133.0,46:136.0,47:140.0,48:143.0,49:146.0,50:149.0}
BASIC_FILAMENT_EF = {33:122.0,34:127.0,35:133.0,36:138.0,37:144.0,38:149.0,39:155.0,40:160.0,
                     41:166.0,42:171.0,43:177.0,44:182.0,45:188.0,46:193.0,47:199.0,48:204.0,49:210.0,50:215.0}
BASIC_FILAMENT_VSR_EF = {33:79.0,34:83.0,35:86.0,36:90.0,37:93.0,38:97.0,39:100.0,40:104.0,
                          41:108.0,42:111.0,43:115.0,44:118.0,45:122.0,46:125.0,47:129.0,48:133.0,49:136.0,50:140.0}
BASIC_GELCOAT_EF = {33:294.0,34:315.0,35:336.0,36:356.0,37:377.0,38:398.0,39:418.0,40:439.0,
                    41:460.0,42:481.0,43:501.0,44:522.0,45:543.0,46:564.0,47:584.0,48:605.0,49:626.0,50:646.0}
BASIC_GELCOAT_CS_EF = {33:215.0,34:230.0,35:245.0,36:260.0,37:275.0,38:290.0,39:305.0,40:321.0,
                       41:336.0,42:351.0,43:366.0,44:381.0,45:396.0,46:411.0,47:427.0,48:442.0,49:457.0,50:472.0}
BASIC_GELCOAT_NA_EF = {33:196.0,34:205.0,35:214.0,36:223.0,37:232.0,38:241.0,39:250.0,40:259.0,
                        41:268.0,42:278.0,43:287.0,44:296.0,45:305.0,46:314.0,47:323.0,48:332.0,49:341.0,50:350.0}
BASIC_GELCOAT_LA_EF = {30:194.0,31:206.0,32:217.0,33:229.0,34:241.0,35:252.0,36:264.0,37:276.0,
                        38:287.0,39:299.0,40:311.0,41:322.0,42:334.0,43:346.0,44:357.0,45:369.0,46:381.0,47:392.0,48:404.0,49:416.0,50:428.0}
BASIC_MMA_EF = {i:15.0 * i for i in range(1,20)}

# Laser Cutting Emission Rates (g/m)
LASER_CUTTING_EF = {
    ("CF-Epoxy", "Contour"): {"PM": 0.144, "VOCs": 0.086},
    ("CF-Epoxy", "Multipass"): {"PM": 0.081, "VOCs": 0.081},
    ("CF-Epoxy", "Multipass with breaks"): {"PM": 0.058, "VOCs": 0.161},
    ("CF-PPS", "Contour"): {"PM": 0.021, "VOCs": 0.043},
    ("CF-PPS", "Multipass"): {"PM": 0.043, "VOCs": 0.057},
    ("CF-PPS", "Multipass with breaks"): {"PM": 0.074, "VOCs": 0.104}
}

# === Calculation Functions ===
# Manual
def compute_manual_ef(pct):
    if pct<0: raise ValueError
    if pct<33: return 0.126*pct*20
    if pct<=50: return BASIC_MANUAL_EF[int(round(pct))]
    return ((0.286*(pct/100))-0.0529)*2000

def compute_manual(pct,tons): ef=compute_manual_ef(pct); return ef,ef*tons

def compute_cc(pct,tons): ef=compute_manual_ef(pct)*0.80; return ef,ef*tons

def compute_cc_nr(pct,tons): ef=compute_manual_ef(pct)*0.50; return ef,ef*tons

def compute_vsr(pct,tons,red):
    if not 0<=red<=1: raise ValueError
    base=compute_manual_ef(pct); ef=base*(1-0.5*red); return ef,ef*tons

# Mechanical Atomized
def compute_ma_ef(pct):
    if pct<0: raise ValueError
    if pct<33: return 0.169*pct*20
    if pct<=50: return BASIC_MECH_ATOMIZED_EF[int(round(pct))]
    return ((0.714*(pct/100))-0.18)*2000

def compute_ma(pct,tons): ef=compute_ma_ef(pct); return ef,ef*tons

def compute_ma_cc(pct,tons): ef=compute_ma_ef(pct)*0.85; return ef,ef*tons

def compute_ma_ccnr(pct,tons): ef=compute_ma_ef(pct)*0.55; return ef,ef*tons

def compute_ma_vsr(pct,tons,red):
    if not 0<=red<=1: raise ValueError
    base=compute_ma_ef(pct); ef=base*(1-0.45*red); return ef,ef*tons

def compute_ma_cs(pct,tons):
    if pct<33: ef=0.13*pct*20
    elif pct<=50: ef=BASIC_MECH_CS_EF[int(round(pct))]
    else: ef=0.77*((0.714*(pct/100))-0.18)*2000
    return ef,ef*tons

def compute_ma_cs_vsr(pct,tons,red):
    if not 0<=red<=1: raise ValueError
    base=compute_ma_cs(pct,1)[0]; ef=base*(1-0.45*red); return ef,ef*tons

# Mechanical Non-Atomized
def compute_mna_ef(pct):
    if pct<0: raise ValueError
    if pct<33: return 0.107*pct*20
    if pct<=50: return BASIC_MECH_NON_ATOMIZED_EF[int(round(pct))]
    return ((0.157*(pct/100))-0.0165)*2000

def compute_mna(pct,tons): ef=compute_mna_ef(pct); return ef,ef*tons

def compute_mna_cc(pct,tons): ef=compute_mna_ef(pct)*0.85; return ef,ef*tons

def compute_mna_ccnr(pct,tons):
    if pct<0: raise ValueError
    if pct<33: ef=0.107*pct*20*0.55
    elif pct<=50: ef=BASIC_MECH_NON_ATOMIZED_EF[int(round(pct))]*0.55
    else: ef=((0.157*(pct/100))-0.0165)*2000*0.55
    return ef,ef*tons

def compute_mna_vsr(pct,tons,red):
    if not 0<=red<=1: raise ValueError
    base=compute_mna_ef(pct); ef=base*(1-0.45*red); return ef,ef*tons

def compute_mna_ms(pct,tons): base=compute_mna_ef(pct); ef=base*0.55; return ef,ef*tons

def compute_mna_dcpd_ef(pct):
    if pct<0: raise ValueError
    if pct<33: return 0.144*pct*20
    if pct<=50: return BASIC_MNA_DCPD_EF[int(round(pct))]
    return ((0.1603*(pct/100))-0.0055)*2000

def compute_mna_dcpd(pct,tons): ef=compute_mna_dcpd_ef(pct); return ef,ef*tons

# Filament
def compute_filament_ef(pct):
    if pct<0: raise ValueError
    if pct<33: return 0.184*pct*20
    if pct<=50: return BASIC_FILAMENT_EF[int(round(pct))]
    return ((0.2746*(pct/100))-0.0298)*2000

def compute_filament(pct,tons): ef=compute_filament_ef(pct); return ef,ef*tons

def compute_filament_vsr(pct,tons):
    if pct<0: raise ValueError
    if pct<33: ef=0.12*pct*20
    elif pct<=50: ef=BASIC_FILAMENT_VSR_EF[int(round(pct))]
    else: ef=0.65*((0.2746*(pct/100))-0.0298)*2000
    return ef,ef*tons

# Gelcoat
def compute_gelcoat_ef(pct):
    if pct<0: raise ValueError
    if pct<33: return 0.445*pct*20
    if pct<=50: return BASIC_GELCOAT_EF[int(round(pct))]
    return ((1.03646*(pct/100))-0.195)*2000

def compute_gelcoat(pct,tons): ef=compute_gelcoat_ef(pct); return ef,ef*tons

def compute_gelcoat_cs(pct,tons):
    if pct<0: raise ValueError
    if pct<33: ef=0.325*pct*20
    elif pct<=50: ef=BASIC_GELCOAT_CS_EF[int(round(pct))]
    else: ef=0.73*((1.03646*(pct/100))-0.195)*2000
    return ef,ef*tons

def compute_gelcoat_na(pct,tons):
    if pct<0: raise ValueError
    if pct<19:
        ef=0.185*pct*20
    elif pct<33:
        ef=((0.4506*(pct/100))-0.0505)*2000
    elif pct<=50:
        ef=BASIC_GELCOAT_NA_EF[int(round(pct))]
    else:
        ef=((0.4506*(pct/100))-0.0505)*2000
    return ef,ef*tons

def compute_gelcoat_la(pct,tons):
    if pct<0: raise ValueError
    if pct<30:
        ef=0.323*pct*20
    elif pct<=50:
        ef=BASIC_GELCOAT_LA_EF[int(round(pct))]
    else:
        ef=((0.5842*(pct/100))-0.07825)*2000
    return ef,ef*tons

# MMA Gelcoat
def compute_mma_ef(pct):
    if pct < 0:
        raise ValueError("MMA percentage must be non-negative")
    if pct <= 19:
        return BASIC_MMA_EF.get(int(round(pct)), 0)  # Lookup for 1–19%
    return 0.75 * pct * 20  # Formula for >19%

def compute_mma(pct, tons):
    ef = compute_mma_ef(pct)
    return ef, ef * tons

# Laser Cutting
def compute_laser_cutting(material, process, length):
    if length < 0:
        raise ValueError("Cutting length must be non-negative")
    rates = LASER_CUTTING_EF.get((material, process), {"PM": 0, "VOCs": 0})
    pm = rates["PM"] * length
    vocs = rates["VOCs"] * length
    return rates["PM"], rates["VOCs"], pm, vocs

# === Streamlit UI ===
st.title("Composite Shipbuilding Emissions Calculator")

# Initialize total emissions
total_styrene = 0
total_mma = 0
total_methyl_styrene = 0
total_pm = 0
total_vocs = 0

# Manual Processes
st.subheader("Manual Processes")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.write("Manual")
    man_pct = st.number_input("Styrene % (Manual)", min_value=0.0, value=0.0, step=0.1, key="man_pct")
    man_tons = st.number_input("Tons (Manual)", min_value=0.0, value=0.0, step=0.01, key="man_tons")
    if man_pct > 0 and man_tons > 0:
        try:
            ef, emissions = compute_manual(man_pct, man_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for Manual")

with col2:
    st.write("Manual with Covered-Cure (Roll-Out)")
    cc_pct = st.number_input("Styrene % (CC)", min_value=0.0, value=0.0, step=0.1, key="cc_pct")
    cc_tons = st.number_input("Tons (CC)", min_value=0.0, value=0.0, step=0.01, key="cc_tons")
    if cc_pct > 0 and cc_tons > 0:
        try:
            ef, emissions = compute_cc(cc_pct, cc_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for Covered-Cure")

with col3:
    st.write("Manual with Covered-Cure (No Roll-Out)")
    cc_nr_pct = st.number_input("Styrene % (CC-NR)", min_value=0.0, value=0.0, step=0.1, key="cc_nr_pct")
    cc_nr_tons = st.number_input("Tons (CC-NR)", min_value=0.0, value=0.0, step=0.01, key="cc_nr_tons")
    if cc_nr_pct > 0 and cc_nr_tons > 0:
        try:
            ef, emissions = compute_cc_nr(cc_nr_pct, cc_nr_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for Covered-Cure No Roll-Out")

with col4:
    st.write("Manual with VSR")
    vsr_pct = st.number_input("Styrene % (VSR)", min_value=0.0, value=0.0, step=0.1, key="vsr_pct")
    vsr_tons = st.number_input("Tons (VSR)", min_value=0.0, value=0.0, step=0.01, key="vsr_tons")
    vsr_red = st.number_input("VSR Reduction (0-1)", min_value=0.0, max_value=1.0, value=0.0, step=0.01, key="vsr_red")
    if vsr_pct > 0 and vsr_tons > 0:
        try:
            ef, emissions = compute_vsr(vsr_pct, vsr_tons, vsr_red)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid VSR reduction factor")

# Mechanical Atomized Processes
st.subheader("Mechanical Atomized Processes")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.write("Mechanical Atomized")
    ma_pct = st.number_input("Styrene % (MA)", min_value=0.0, value=0.0, step=0.1, key="ma_pct")
    ma_tons = st.number_input("Tons (MA)", min_value=0.0, value=0.0, step=0.01, key="ma_tons")
    if ma_pct > 0 and ma_tons > 0:
        try:
            ef, emissions = compute_ma(ma_pct, ma_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for Mechanical Atomized")

with col2:
    st.write("Mechanical Atomized with Covered-Cure")
    ma_cc_pct = st.number_input("Styrene % (MA-CC)", min_value=0.0, value=0.0, step=0.1, key="ma_cc_pct")
    ma_cc_tons = st.number_input("Tons (MA-CC)", min_value=0.0, value=0.0, step=0.01, key="ma_cc_tons")
    if ma_cc_pct > 0 and ma_cc_tons > 0:
        try:
            ef, emissions = compute_ma_cc(ma_cc_pct, ma_cc_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for MA Covered-Cure")

with col3:
    st.write("Mechanical Atomized with Covered-Cure (No Roll-Out)")
    ma_ccnr_pct = st.number_input("Styrene % (MA-CCNR)", min_value=0.0, value=0.0, step=0.1, key="ma_ccnr_pct")
    ma_ccnr_tons = st.number_input("Tons (MA-CCNR)", min_value=0.0, value=0.0, step=0.01, key="ma_ccnr_tons")
    if ma_ccnr_pct > 0 and ma_ccnr_tons > 0:
        try:
            ef, emissions = compute_ma_ccnr(ma_ccnr_pct, ma_ccnr_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for MA Covered-Cure No Roll-Out")

with col4:
    st.write("Mechanical Atomized with VSR")
    ma_vsr_pct = st.number_input("Styrene % (MA-VSR)", min_value=0.0, value=0.0, step=0.1, key="ma_vsr_pct")
    ma_vsr_tons = st.number_input("Tons (MA-VSR)", min_value=0.0, value=0.0, step=0.01, key="ma_vsr_tons")
    ma_vsr_red = st.number_input("VSR Reduction (MA-VSR)", min_value=0.0, max_value=1.0, value=0.0, step=0.01, key="ma_vsr_red")
    if ma_vsr_pct > 0 and ma_vsr_tons > 0:
        try:
            ef, emissions = compute_ma_vsr(ma_vsr_pct, ma_vsr_tons, ma_vsr_red)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid VSR reduction factor")

# Mechanical Atomized Controlled Spray
st.subheader("Mechanical Atomized Controlled Spray")
col1, col2 = st.columns(2)

with col1:
    st.write("Controlled Spray")
    ma_cs_pct = st.number_input("Styrene % (MA-CS)", min_value=0.0, value=0.0, step=0.1, key="ma_cs_pct")
    ma_cs_tons = st.number_input("Tons (MA-CS)", min_value=0.0, value=0.0, step=0.01, key="ma_cs_tons")
    if ma_cs_pct > 0 and ma_cs_tons > 0:
        try:
            ef, emissions = compute_ma_cs(ma_cs_pct, ma_cs_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for Controlled Spray")

with col2:
    st.write("Controlled Spray with VSR")
    ma_cs_vsr_pct = st.number_input("Styrene % (MA-CS-VSR)", min_value=0.0, value=0.0, step=0.1, key="ma_cs_vsr_pct")
    ma_cs_vsr_tons = st.number_input("Tons (MA-CS-VSR)", min_value=0.0, value=0.0, step=0.01, key="ma_cs_vsr_tons")
    ma_cs_vsr_red = st.number_input("VSR Reduction (MA-CS-VSR)", min_value=0.0, max_value=1.0, value=0.0, step=0.01, key="ma_cs_vsr_red")
    if ma_cs_vsr_pct > 0 and ma_cs_vsr_tons > 0:
        try:
            ef, emissions = compute_ma_cs_vsr(ma_cs_vsr_pct, ma_cs_vsr_tons, ma_cs_vsr_red)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid VSR reduction factor")

# Mechanical Non-Atomized Processes
st.subheader("Mechanical Non-Atomized Processes")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.write("Non-Atomized")
    mna_pct = st.number_input("Styrene % (MNA)", min_value=0.0, value=0.0, step=0.1, key="mna_pct")
    mna_tons = st.number_input("Tons (MNA)", min_value=0.0, value=0.0, step=0.01, key="mna_tons")
    if mna_pct > 0 and mna_tons > 0:
        try:
            ef, emissions = compute_mna(mna_pct, mna_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for Non-Atomized")

with col2:
    st.write("Non-Atomized with Covered-Cure")
    mna_cc_pct = st.number_input("Styrene % (MNA-CC)", min_value=0.0, value=0.0, step=0.1, key="mna_cc_pct")
    mna_cc_tons = st.number_input("Tons (MNA-CC)", min_value=0.0, value=0.0, step=0.01, key="mna_cc_tons")
    if mna_cc_pct > 0 and mna_cc_tons > 0:
        try:
            ef, emissions = compute_mna_cc(mna_cc_pct, mna_cc_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for MNA Covered-Cure")

with col3:
    st.write("Non-Atomized with Covered-Cure (No Roll-Out)")
    mna_ccnr_pct = st.number_input("Styrene % (MNA-CCNR)", min_value=0.0, value=0.0, step=0.1, key="mna_ccnr_pct")
    mna_ccnr_tons = st.number_input("Tons (MNA-CCNR)", min_value=0.0, value=0.0, step=0.01, key="mna_ccnr_tons")
    if mna_ccnr_pct > 0 and mna_ccnr_tons > 0:
        try:
            ef, emissions = compute_mna_ccnr(mna_ccnr_pct, mna_ccnr_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for MNA Covered-Cure No Roll-Out")

with col4:
    st.write("Non-Atomized with VSR")
    mna_vsr_pct = st.number_input("Styrene % (MNA-VSR)", min_value=0.0, value=0.0, step=0.1, key="mna_vsr_pct")
    mna_vsr_tons = st.number_input("Tons (MNA-VSR)", min_value=0.0, value=0.0, step=0.01, key="mna_vsr_tons")
    mna_vsr_red = st.number_input("VSR Reduction (MNA-VSR)", min_value=0.0, max_value=1.0, value=0.0, step=0.01, key="mna_vsr_red")
    if mna_vsr_pct > 0 and mna_vsr_tons > 0:
        try:
            ef, emissions = compute_mna_vsr(mna_vsr_pct, mna_vsr_tons, mna_vsr_red)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid VSR reduction factor")

# Mechanical Non-Atomized Special Cases
st.subheader("Mechanical Non-Atomized Special Cases")
col1, col2 = st.columns(2)

with col1:
    st.write("Non-Atomized with Methyl Styrene")
    mna_ms_pct = st.number_input("Styrene % (MNA-MS)", min_value=0.0, value=0.0, step=0.1, key="mna_ms_pct")
    mna_ms_tons = st.number_input("Tons (MNA-MS)", min_value=0.0, value=0.0, step=0.01, key="mna_ms_tons")
    if mna_ms_pct > 0 and mna_ms_tons > 0:
        try:
            ef, emissions = compute_mna_ms(mna_ms_pct, mna_ms_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Methyl Styrene: {emissions:.2f} lb")
            total_methyl_styrene += emissions
        except ValueError:
            st.error("Invalid input for Methyl Styrene")

with col2:
    st.write("Non-Atomized Filled DCPD Resins")
    mna_dcpd_pct = st.number_input("Styrene % (MNA-DCPD)", min_value=0.0, value=0.0, step=0.1, key="mna_dcpd_pct")
    mna_dcpd_tons = st.number_input("Tons (MNA-DCPD)", min_value=0.0, value=0.0, step=0.01, key="mna_dcpd_tons")
    if mna_dcpd_pct > 0 and mna_dcpd_tons > 0:
        try:
            ef, emissions = compute_mna_dcpd(mna_dcpd_pct, mna_dcpd_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for DCPD Resins")

# Filament Processes
st.subheader("Filament Processes")
col1, col2 = st.columns(2)

with col1:
    st.write("Filament Application")
    fil_pct = st.number_input("Styrene % (Filament)", min_value=0.0, value=0.0, step=0.1, key="fil_pct")
    fil_tons = st.number_input("Tons (Filament)", min_value=0.0, value=0.0, step=0.01, key="fil_tons")
    if fil_pct > 0 and fil_tons > 0:
        try:
            ef, emissions = compute_filament(fil_pct, fil_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for Filament")

with col2:
    st.write("Filament with VSR")
    fil_vsr_pct = st.number_input("Styrene % (Fil-VSR)", min_value=0.0, value=0.0, step=0.1, key="fil_vsr_pct")
    fil_vsr_tons = st.number_input("Tons (Fil-VSR)", min_value=0.0, value=0.0, step=0.01, key="fil_vsr_tons")
    if fil_vsr_pct > 0 and fil_vsr_tons > 0:
        try:
            ef, emissions = compute_filament_vsr(fil_vsr_pct, fil_vsr_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for Filament VSR")

# Gelcoat Processes
st.subheader("Gelcoat Processes")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.write("Gelcoat Application")
    gel_pct = st.number_input("Styrene % (Gelcoat)", min_value=0.0, value=0.0, step=0.1, key="gel_pct")
    gel_tons = st.number_input("Tons (Gelcoat)", min_value=0.0, value=0.0, step=0.01, key="gel_tons")
    if gel_pct > 0 and gel_tons > 0:
        try:
            ef, emissions = compute_gelcoat(gel_pct, gel_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for Gelcoat")

with col2:
    st.write("Gelcoat Controlled Spray")
    gel_cs_pct = st.number_input("Styrene % (Gel-CS)", min_value=0.0, value=0.0, step=0.1, key="gel_cs_pct")
    gel_cs_tons = st.number_input("Tons (Gel-CS)", min_value=0.0, value=0.0, step=0.01, key="gel_cs_tons")
    if gel_cs_pct > 0 and gel_cs_tons > 0:
        try:
            ef, emissions = compute_gelcoat_cs(gel_cs_pct, gel_cs_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for Gelcoat CS")

with col3:
    st.write("Gelcoat Non-Atomized")
    gel_na_pct = st.number_input("Styrene % (Gel-NA)", min_value=0.0, value=0.0, step=0.1, key="gel_na_pct")
    gel_na_tons = st.number_input("Tons (Gel-NA)", min_value=0.0, value=0.0, step=0.01, key="gel_na_tons")
    if gel_na_pct > 0 and gel_na_tons > 0:
        try:
            ef, emissions = compute_gelcoat_na(gel_na_pct, gel_na_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for Gelcoat NA")

with col4:
    st.write("Gelcoat Lesser Atomized")
    gel_la_pct = st.number_input("Styrene % (Gel-LA)", min_value=0.0, value=0.0, step=0.1, key="gel_la_pct")
    gel_la_tons = st.number_input("Tons (Gel-LA)", min_value=0.0, value=0.0, step=0.01, key="gel_la_tons")
    if gel_la_pct > 0 and gel_la_tons > 0:
        try:
            ef, emissions = compute_gelcoat_la(gel_la_pct, gel_la_tons)
            st.write(f"Emission rate: {ef:.2f} lb/ton")
            st.write(f"Styrene: {emissions:.2f} lb")
            total_styrene += emissions
        except ValueError:
            st.error("Invalid input for Gelcoat LA")

# MMA Gelcoat
st.subheader("Methyl Methacrylate (MMA) in Gelcoat")
mma_pct = st.number_input("MMA % (Gelcoat)", min_value=0.0, value=0.0, step=0.1, key="mma_pct")
mma_tons = st.number_input("Tons (MMA)", min_value=0.0, value=0.0, step=0.01, key="mma_tons")
if mma_pct > 0 and mma_tons > 0:
    try:
        ef, emissions = compute_mma(mma_pct, mma_tons)
        st.write(f"Emission rate: {ef:.2f} lb/ton")
        st.write(f"MMA: {emissions:.2f} lb")
        total_mma += emissions
    except ValueError:
        st.error("Invalid MMA percentage")

# Laser Cutting
st.subheader("(Laser) Cutting")
col1, col2, col3 = st.columns(3)
with col1:
    material = st.selectbox("Material", ["CF-Epoxy", "CF-PPS"], key="laser_material")
with col2:
    process = st.selectbox("Cutting Process", ["Contour", "Multipass", "Multipass with breaks"], key="laser_process")
with col3:
    length = st.number_input("Cutting Length (m)", min_value=0.0, value=0.0, step=0.1, key="laser_length")
if length > 0:
    try:
        pm_rate, vocs_rate, pm, vocs = compute_laser_cutting(material, process, length)
        st.write(f"PM Emission rate: {pm_rate:.3f} g/m")
        st.write(f"VOCs Emission rate: {vocs_rate:.3f} g/m")
        st.write(f"Particulate Matter: {pm:.2f} g")
        st.write(f"VOCs: {vocs:.2f} g")
        total_pm += pm
        total_vocs += vocs
    except ValueError:
        st.error("Invalid cutting length")

# Emissions Summary
st.subheader("Emissions/Quantity")
st.write(f"Styrene (lbs): {total_styrene:.2f}")
st.write(f"Methyl Methacrylate (lbs): {total_mma:.2f}")
st.write(f"Methyl Styrene (lbs): {total_methyl_styrene:.2f}")
st.write(f"Particulate Matter (g): {total_pm:.2f}")
st.write(f"VOCs (g): {(total_styrene + total_mma + total_methyl_styrene) * 453.592 + total_vocs:.2f}")