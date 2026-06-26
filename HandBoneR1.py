import streamlit as st

st.set_page_config(
    page_title="Wrist & Hand Bones",
    page_icon="🩺",
    layout="centered"
)

st.title("Wrist & Hand Bones")
st.caption("Fracture • Arthritis • Gout • Doctor Quick Reminder")
st.caption("Rule-based • No AI")

st.warning(
    "Concise clinical reminder only. Use clinical judgment and local referral guidelines."
)

tab1, tab2 = st.tabs(["🚩 Red Flags", "🧠 Differential Diagnoses"])

with tab1:
    st.subheader("Red Flags")

    st.markdown("""
### Trauma
- Open fracture or dislocation
- Gross deformity
- Rotational deformity of finger
- Suspected scaphoid fracture
- High-energy crush injury

### Neurovascular
- Pale, cold, or cyanotic finger/hand
- Delayed capillary refill
- Progressive numbness or weakness
- Severe pain out of proportion

### Infection / Joint
- Hot swollen joint with fever
- Suspected septic arthritis
- Bite wound over joint
- Rapidly spreading redness or swelling

### Functional
- Inability to flex or extend finger
- Loss of grip or pinch function
- Persistent severe pain despite initial care
""")

with tab2:
    st.subheader("Differential Diagnoses")

    st.markdown("""
### Fracture / Dislocation
- Distal radius fracture
- Scaphoid fracture
- Metacarpal fracture
- Phalangeal fracture
- Finger dislocation
- Thumb UCL injury

### Arthritis / Joint Disease
- Osteoarthritis
- Rheumatoid arthritis
- Psoriatic arthritis
- Gout
- Pseudogout
- Septic arthritis

### Wrist / Carpal Disorders
- Carpal instability
- Kienböck disease
- TFCC injury
- Ulnar-sided wrist pain

### Bone / Mass
- Ganglion with bony irritation
- Bone cyst
- Enchondroma
- Bone tumor or metastasis

### Referred / Systemic
- Cervical radiculopathy
- Peripheral neuropathy
- Inflammatory polyarthritis
""")

st.divider()

st.caption("KU KPS Infirmary")
