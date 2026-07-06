import tempfile
import pandas as pd
import streamlit as st
from PIL import Image
from predictions import predict_damage
from constants import DAMAGE_ADVICE, CLASS_NAMES

st.set_page_config(
    page_title='AI Road Infrasctructure Inspector',
    page_icon='🛣️',
    layout='wide',
)

st.markdown(
    """
    <div style="background-color:#0E1117;padding:25px;border-radius:12px;margin-bottom:25px">
        <h1 style="color:white;margin-bottom:5px;">🛣️ AI Road Infrastructure Inspector</h1>
        <p style="color:#D3D3D3;font-size:18px;">
        Computer Vision application for detecting road surface damage using a YOLOv8 object detection model.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    'Upload a road surface image',
    type=['jpg', 'jpeg', 'png']
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    st.subheader('📷 Original Image')
    st.image(image, use_container_width=True)

    with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as temp_file:
        image.save(temp_file.name)
        temp_image_path = temp_file.name

    st.markdown('---')

    if st.button("Detect Road Damage"):

        result = predict_damage(temp_image_path)
        annotated_image = result.plot()

        st.subheader("🎯 Detection Result")
        st.image(annotated_image, use_container_width=True)

        detections = []

        for box in result.boxes:
            class_id = int(box.cls[0])
            confidence = float(box.conf[0])
            class_name = CLASS_NAMES[class_id]

            detections.append({
                "Damage Type": class_name,
                "Confidence": round(confidence, 3),
                "Recommended Action": DAMAGE_ADVICE[class_name]
            })

        st.markdown("---")

        if detections:
            st.subheader("📊 Detection Summary")

            detections_df = pd.DataFrame(detections)
            st.dataframe(detections_df, use_container_width=True)

            detected_classes = detections_df["Damage Type"].unique()

            if "Pothole" in detected_classes:
                priority = "High Priority"
                message = "Potholes were detected. Road inspection and repair are recommended as soon as possible."
                color = "#8B0000"
                icon = "🔴"

            elif "Alligator Crack" in detected_classes:
                priority = "Medium-High Priority"
                message = "Alligator cracking was detected. This may indicate structural pavement deterioration."
                color = "#FF8C00"
                icon = "🟠"

            else:
                priority = "Inspection Recommended"
                message = "Cracks were detected. Monitoring and preventive maintenance are recommended."
                color = "#2E8B57"
                icon = "🟢"

            st.markdown(
                f"""
                    <div style="background-color:{color};padding:22px;border-radius:12px;margin-top:20px">
                        <h2 style="color:white;margin-bottom:5px;">{icon} {priority}</h2>
                        <p style="color:white;font-size:17px;">{message}</p>
                    </div>
                    """,
                unsafe_allow_html=True
            )

        else:
            st.info("No road damage detected with the current confidence threshold.")


    else:
        st.info("Upload a road image to start the inspection.")

    st.markdown("---")
    st.markdown(
        """
        <div style="text-align:center;color:gray">
            AI Road Infrastructure Inspector · Computer Vision · YOLOv8 · Streamlit
        </div>
        """,
        unsafe_allow_html=True
    )
