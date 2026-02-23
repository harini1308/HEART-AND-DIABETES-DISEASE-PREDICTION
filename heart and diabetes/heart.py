import os
import pickle
import streamlit as st
from streamlit_option_menu import option_menu
import Home

st.set_page_config(page_title="Health Assistant",
                   layout="wide",
                   page_icon="🧑‍⚕")


working_dir = os.path.dirname(os.path.abspath(__file__))


diabetes_model = pickle.load(open('C:/Users/harin/Desktop/heart and diabetes/saved models/diabetes_model.sav', 'rb'))
heart_disease_model = pickle.load(open('C:/Users/harin/Desktop/heart and diabetes/saved models/heart_disease_model.sav', 'rb'))


with st.sidebar:
    selected = option_menu('Health Diagnosis',
                            ['Home', 'Doctor Instructions', 'Diabetes and Heart Disease Prediction', 'Diet Plans', 'Medicine'],
                            icons=['house-fill', 'clipboard', 'activity', 'card-checklist', 'file-text-fill'],
                            default_index=0)


if selected == 'Home':
    Home.show_home()


elif selected == 'Diabetes and Heart Disease Prediction':
    st.title('Diabetes and Heart Disease Prediction using ML')
    col1, col2, col3 = st.columns(3)

    col1.text_input('Number of Pregnancies', key='pregnancies')
    col2.text_input('Glucose Level (mg/dL)', key='glucose')
    col3.text_input('Blood Pressure (mmHg)', key='blood_pressure')
    col1.text_input('Skin Thickness (mm)', key='skin_thickness')
    col2.text_input('Insulin Level (µU/mL)', key='insulin')
    col3.text_input('BMI (kg/m²)', key='bmi')
    col1.text_input('Diabetes Pedigree Function', key='diabetes_pedigree')
    col2.text_input('Age of the Person', key='age_diabetes')

    diab_diagnosis = ''

    if 'diabetes_test_result' not in st.session_state:
        st.session_state.diabetes_test_result = False

    if st.button('Diabetes Test Result'):
        st.snow()
        try:
            user_input = [
                float(st.session_state.get('pregnancies', 0)),
                float(st.session_state.get('glucose', 0)),
                float(st.session_state.get('blood_pressure', 0)),
                float(st.session_state.get('skin_thickness', 0)),
                float(st.session_state.get('insulin', 0)),
                float(st.session_state.get('bmi', 0)),
                float(st.session_state.get('diabetes_pedigree', 0)),
                float(st.session_state.get('age_diabetes', 0))
            ]
            diab_prediction = diabetes_model.predict([user_input])

            if diab_prediction[0] == 1:
                diab_diagnosis = 'The person is diabetic'
                st.session_state.diabetes_test_result = True

                # Show diagnostic breakdown
                st.subheader("Conditions for Confirmed Diabetes:")
                if user_input[1] >= 126: st.write("- Glucose (Fasting, mg/dL) ≥ 126")
                if user_input[1] >= 200: st.write("- Glucose (Random or After Meal, mg/dL) ≥ 200")
                if user_input[2] >= 140: st.write("- Blood Pressure (mmHg) ≥ 140/90")
                if user_input[5] >= 30: st.write("- BMI (kg/m²) ≥ 30 (Obese)")
                if user_input[4] >= 50: st.write("- Insulin (µU/mL) ≥ 50 (Possible insulin resistance)")
                if user_input[3] > 30: st.write("- Skin Thickness (mm) > 30 (Risk of diabetes)")
                if user_input[6] > 1.0: st.write("- Diabetes Pedigree Function > 1.0 (Strong genetic risk)")
            else:
                diab_diagnosis = 'The person is not diabetic'
                st.session_state.diabetes_test_result = False

        except ValueError:
            st.error("Please enter valid numerical values for all fields.")
            st.stop()

    if diab_diagnosis:
        st.success(diab_diagnosis)

  
    if st.session_state.diabetes_test_result:
        st.warning('As you are diabetic, check for heart disease.')
        st.subheader('Heart Disease Details:')

        col1, col2, col3 = st.columns(3)
        col1.text_input('Age', key='age_heart', value=st.session_state.get('age_diabetes', ''))
        col2.text_input('Sex (F-0, M-1)', key='sex')
        col3.text_input('Chest Pain types', key='cp')
        col1.text_input('Resting Blood Pressure', key='trestbps')
        col2.text_input('Serum Cholestoral (mg/dl)', key='chol')
        col3.text_input('Fasting Blood Sugar', key='fbs')
        col1.text_input('Resting Electrocardiographic results', key='restecg')
        col2.text_input('Max Heart Rate achieved', key='thalach')
        col3.text_input('Exercise Induced Angina', key='exang')
        col1.text_input('ST depression induced by exercise', key='oldpeak')
        col2.text_input('Slope of peak exercise ST segment', key='slope')
        col3.text_input('Major vessels colored by flourosopy', key='ca')
        col1.text_input('Thal', key='thal')

        if st.button('Heart Disease Test Result'):
            try:
                user_input = [
                    float(st.session_state.get('age_heart', 0)),
                    float(st.session_state.get('sex', 0)),
                    float(st.session_state.get('cp', 0)),
                    float(st.session_state.get('trestbps', 0)),
                    float(st.session_state.get('chol', 0)),
                    float(st.session_state.get('fbs', 0)),
                    float(st.session_state.get('restecg', 0)),
                    float(st.session_state.get('thalach', 0)),
                    float(st.session_state.get('exang', 0)),
                    float(st.session_state.get('oldpeak', 0)),
                    float(st.session_state.get('slope', 0)),
                    float(st.session_state.get('ca', 0)),
                    float(st.session_state.get('thal', 0))
                ]
                heart_prediction = heart_disease_model.predict([user_input])

                if heart_prediction[0] == 1:
                    st.success('The person has heart disease')
                #  st.subheader("Conditions for Confirmed Heart Disease:")
                    if user_input[2] >= 2: st.write("- Chest Pain: Severe Pain or Angina")
                    if user_input[3] >= 140: st.write("- Resting Blood Pressure ≥ 140/90")
                    if user_input[4] >= 240: st.write("- Cholesterol ≥ 240 (High)")
                    if user_input[5] >= 126: st.write("- Fasting Blood Sugar ≥ 126")
                    if user_input[6] == 2: st.write("- ECG: LV Hypertrophy - High Risk")
                    if user_input[7] < 120: st.write("- Max Heart Rate < 120")
                    if user_input[8] == 2: st.write("- Exercise-Induced Angina: Severe")
                    if user_input[9] == 3: st.write("- ST Depression: Downsloping")
                    if user_input[11] >= 3: st.write("- CA Vessels: 3-4 (Severe Blockage)")
                    if user_input[12] == 3: st.write("- Thalassemia: Reversible Defect")
                else:
                    st.success('The person does not have heart disease')
            except ValueError:
                st.error("Please enter valid numerical values for heart disease fields.")


elif selected == 'Diet Plans':
    st.title('Diet Plans')
    age_group = st.selectbox("Select Age Group", ["5-20", "20-30", "31-40", "41-50", "51-60", "61-70", "71-80", "81-90", "90+"])
    condition = st.selectbox("Select Condition", ["Diabetes", "Heart Disease"])

    if st.button("Show Diet Plan"):
        if condition == "Diabetes":
            st.write(f"## Diabetes Diet Plan for {age_group} Age Group:")
            if age_group == "5-20": st.write("- Focus on whole grains, lean proteins, fruits and vegetables. Limit sugary drinks and processed foods.")
            elif age_group == "20-30": st.write("- Focus on whole grains, lean proteins, non-starchy vegetables. Limit sugary drinks and processed foods.")
            elif age_group == "31-40": st.write("- More fiber-rich foods like beans and lentils. Monitor carbohydrate intake. Regular meals to stabilize blood sugar.")
            elif age_group == "41-50": st.write("- Increase omega-3 fatty acids. Pay attention to portion sizes and calorie intake. Focus on maintaining a healthy weight.")
            elif age_group == "51-60": st.write("- Prioritize lean proteins and healthy fats. Reduce sodium intake. Regular monitoring of blood sugar levels.")
            elif age_group == "61-70": st.write("- Nutrient-dense foods. Ensure adequate calcium and vitamin D. Smaller, frequent meals.")
            elif age_group == "71-80": st.write("- Easy-to-digest foods. Stay hydrated. Consult with a dietitian for advice.")
            elif age_group == "81-90": st.write("- Maintain muscle mass with protein. Ensure sufficient fiber intake. Regular monitoring of nutritional needs.")
            elif age_group == "90+": st.write("- Easy meals. Adequate hydration. Regular consultations with healthcare providers.")
        elif condition == "Heart Disease":
            st.write(f"## Heart Disease Diet Plan for {age_group} Age Group:")
            if age_group == "5-20": st.write("- Low level of getting heart disease")
            elif age_group == "20-30": st.write("- Limit saturated and trans fats. Increase fruits, vegetables, lean proteins, whole grains.")
            elif age_group == "31-40": st.write("- Balanced diet with omega-3 fatty acids. Reduce sodium intake. Regular exercise.")
            elif age_group == "41-50": st.write("- Increase fiber intake to lower cholesterol. Monitor cholesterol and blood pressure. Healthy cooking methods.")
            elif age_group == "51-60": st.write("- Heart-healthy fats. Limit processed foods and sugary drinks. Regular health check-ups.")
            elif age_group == "61-70": st.write("- Increase antioxidants. Manage weight and stress. Consult with a cardiologist.")
            elif age_group == "71-80": st.write("- Nutrient-rich foods. Regular monitoring of heart health. Maintain a healthy lifestyle.")
            elif age_group == "81-90": st.write("- Easy-to-digest meals. Adequate hydration and nutrients. Regular medical supervision.")
            elif age_group == "90+": st.write("- Overall health and well-being. Balanced, nutritious meals. Regular medical consultations.")


elif selected == 'Medicine':
    st.title('Medicine')
    age_group = st.selectbox("Select Age Group", ["5-20", "20-30", "31-40", "41-50", "51-60", "61-70", "71-80", "81-90", "90+"])
    condition = st.selectbox("Select Condition", ["Diabetes", "Heart Disease"])

    if st.button("Show Medicine"):
        if condition == "Diabetes":
            st.write(f"## Diabetes Medicine for {age_group} Age Group:")
            if age_group == "5-20": st.write("- Metformin, dosages vary greatly. Determined by a pediatric endocrinologist.")
            elif age_group == "20-30": st.write("- Metformin, 500-1000 mg per day.")
            elif age_group == "31-40": st.write("- Sulfonylureas or DPP-4 inhibitors. Dosage depends on medication and individual.")
            elif age_group == "41-50": st.write("- Insulin therapy. Dosage varies on individual needs.")
            elif age_group == "51-60": st.write("- Combination therapy. Dosage varies on medications and individual.")
            elif age_group == "61-70": st.write("- Dosage adjustments may be needed. Consult a geriatrician.")
            elif age_group == "71-80": st.write("- Careful monitoring and gentle medication. Consult a healthcare provider.")
            elif age_group == "81-90": st.write("- Minimal and cautious medication use. Consult a doctor regularly.")
            elif age_group == "90+": st.write("- Comfort and quality of life. Consult a geriatric specialist.")
        elif condition == "Heart Disease":
            st.write(f"## Heart Disease Medicine for {age_group} Age Group:")
            if age_group == "5-20": st.write("- Low level of getting heart disease")
            elif age_group == "20-30": st.write("- Statins or beta-blockers. Dosage depends on medication and individual.")
            elif age_group == "31-40": st.write("- ACE inhibitors or antiplatelet drugs. Dosage depends on medication and individual.")
            elif age_group == "41-50": st.write("- Combination therapy. Dosage depends on medications and individual.")
            elif age_group == "51-60": st.write("- Nitrates or calcium channel blockers. Dosage depends on medication and individual.")
            elif age_group == "61-70": st.write("- Diuretics or anticoagulants. Dosage depends on medication and individual.")
            elif age_group == "71-80": st.write("- Careful monitoring and gentle medication. Consult a healthcare provider.")
            elif age_group == "81-90": st.write("- Minimal and cautious medication use. Consult a doctor regularly.")
            elif age_group == "90+": st.write("- Comfort and quality of life. Consult a geriatric specialist.")


elif selected == 'Doctor Instructions':
    st.title('Common Doctor Instructions')
    st.subheader('General Instructions:')
    st.write('- Follow a balanced diet.')
    st.write('- Engage in regular physical activity.')
    st.write('- Monitor vital signs regularly.')
    st.write('- Attend medical appointments.')
    st.write('- Take prescribed medications as directed.')
    st.write('- Manage stress.')
    st.write('- Get adequate sleep.')
    st.write('- Avoid smoking and limit alcohol.')

    st.subheader('For Diabetes:')
    st.write('- Monitor blood glucose levels regularly.')
    st.write('- Follow a carbohydrate-controlled diet.')
    st.write('- Inspect feet daily for injury or infection.')
    st.write('- Maintain a healthy weight.')

    st.subheader('For Heart Disease:')
    st.write('- Limit sodium intake.')
    st.write('- Reduce saturated and trans fats.')
    st.write('- Maintain a healthy cholesterol level.')
    st.write('- Monitor blood pressure regularly.')
    st.write('- Quit smoking.')
    st.write('- Maintain a healthy weight.')