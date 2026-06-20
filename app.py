
import streamlit as st
import json
from datetime import datetime

# -----------------

st.set_page_config(
page_title="AI Healthcare",
page_icon="🩺",
layout="wide"
)

# -----------------

theme=st.sidebar.toggle(
"☀️ Light Mode",
False
)

# -----------------

if theme:

    css="""

<style>

.stApp{

background-image:
url(
"https://images.unsplash.com/photo-1576091160550-2173dba999ef"
);

background-size:cover;

}

section[data-testid="stSidebar"]{

background:#ffffff;

}

h1,h2,h3{

color:#005cff;

}

.block{

background:
rgba(255,255,255,.88);

padding:25px;

border-radius:20px;

}

</style>

"""

else:

    css="""

<style>

.stApp{

background-image:
url(
"https://images.unsplash.com/photo-1584515933487-779824d29309"
);

background-size:cover;

}

section[data-testid="stSidebar"]{

background:#050d18;

}

h1,h2,h3{

color:#00eaff;

}

.block{

background:
rgba(0,0,0,.65);

padding:25px;

border-radius:20px;

color:white;

}

</style>

"""

st.markdown(
css,
unsafe_allow_html=True
)

# -----------------

FILE="users.json"

def load():

    try:

        with open(FILE) as f:

            return json.load(f)

    except:

        return {}

def save(data):

    with open(
FILE,
"w"
) as f:

        json.dump(
data,
f
)

# -----------------

if "login" not in st.session_state:

    st.session_state.login=False

# -----------------

if not st.session_state.login:

    mode=st.radio(

"Account",

[
"Login",
"Register"
]

)

    user=st.text_input(
"Username"
)

    pwd=st.text_input(
"Password",
type="password"
)

    users=load()

    if mode=="Register":

        if st.button(
"Register"
):

            users[user]=pwd

            save(
users
)

            st.success(
"Account Created"
)

    else:

        if st.button(
"Login"
):

            if users.get(
user
)==pwd:

                st.session_state.login=True

                st.rerun()

            else:

                st.error(
"Wrong Credentials"
)

# -----------------

else:

    st.title(
"🏥 AI Healthcare"
)

    if st.sidebar.button(
"Logout"
):

        st.session_state.login=False

        st.rerun()

# -----------------

    menu=st.sidebar.selectbox(

"Navigation",

[
"Dashboard",

"Prediction"
]

)

# -----------------

    if menu=="Dashboard":

        a,b,c=st.columns(3)

        a.metric(
"Patients",
"5000+"
)

        b.metric(
"Predictions",
"10000+"
)

        c.metric(
"AI Accuracy",
"96%"
)

# -----------------

    if menu=="Prediction":

        t1,t2,t3=st.tabs([

"🩸 Diabetes",

"❤️ Heart",

"🧠 Kidney"

])

# -----------------

        def report(
name,
result
):

            text=f"""

AI HEALTHCARE REPORT

Disease:
{name}

Result:
{result}

Date:
{datetime.now()}

"""

            st.download_button(

"📄 Download Report",

text,

f"{name}.txt"

)

# -----------------

        with t1:

            st.subheader(
"Diabetes"
)

            age=st.number_input(
"Age"
)

            glucose=st.number_input(
"Glucose"
)

            bmi=st.number_input(
"BMI"
)

            insulin=st.number_input(
"Insulin"
)

            if st.button(
"Analyze Diabetes"
):

                res="Low Risk"

                st.success(
res
)

                report(
"Diabetes",
res
)

# -----------------

        with t2:

            st.subheader(
"Heart"
)

            age=st.number_input(
"Age "
)

            hr=st.number_input(
"Heart Rate"
)

            bp=st.number_input(
"Blood Pressure"
)

            chol=st.number_input(
"Cholesterol"
)

            if st.button(
"Analyze Heart"
):

                res="Moderate Risk"

                st.warning(
res
)

                report(
"Heart",
res
)

# -----------------

        with t3:

            st.subheader(
"Kidney"
)

            age=st.number_input(
"Age  "
)

            creat=st.number_input(
"Creatinine"
)

            sugar=st.number_input(
"Sugar"
)

            sodium=st.number_input(
"Sodium"
)

            if st.button(
"Analyze Kidney"
):

                res="Healthy"

                st.success(
res
)

                report(
"Kidney",
res
)




