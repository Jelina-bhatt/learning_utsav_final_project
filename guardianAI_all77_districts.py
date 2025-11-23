import streamlit as st
import folium
from streamlit_folium import folium_static
from datetime import datetime
import pandas as pd

st.set_page_config(layout="wide")
st.title("🚨 GuardianAI – Women Safety Web App (Nepal)")

# -------------------------------
# 1️⃣ Full list of 77 districts with simulated risk data
# lat/lon are approximate centroids
# -------------------------------
districts_data = [
    {"District":"Bara","lat":27.01,"lon":85.00,"risk_zone":"Yellow","reason":"Traffic and petty theft","women_tip":"Avoid isolated streets at night","night_risk":True},
    {"District":"Bardiya","lat":28.33,"lon":81.50,"risk_zone":"Green","reason":"No major risks","women_tip":"Normal precautions","night_risk":False},
    {"District":"Bhaktapur","lat":27.67,"lon":85.43,"risk_zone":"Yellow","reason":"Crowded areas, petty theft","women_tip":"Travel in groups, use well-lit streets","night_risk":False},
    {"District":"Bhojpur","lat":27.00,"lon":87.00,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions suffice","night_risk":False},
    {"District":"Chitwan","lat":27.55,"lon":84.40,"risk_zone":"Yellow","reason":"Traffic, crowded areas","women_tip":"Be alert in busy streets","night_risk":True},
    {"District":"Dadeldhura","lat":29.28,"lon":80.58,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Dailekh","lat":28.88,"lon":81.55,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Dang","lat":28.00,"lon":82.52,"risk_zone":"Yellow","reason":"Minor theft reported","women_tip":"Avoid traveling alone at night","night_risk":True},
    {"District":"Darchula","lat":29.88,"lon":80.55,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Dhading","lat":27.95,"lon":84.88,"risk_zone":"Yellow","reason":"Crowded markets","women_tip":"Use well-lit streets, stay alert","night_risk":False},
    {"District":"Dhankuta","lat":26.98,"lon":87.33,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Dhanusa","lat":26.97,"lon":85.97,"risk_zone":"Red","reason":"Theft, harassment","women_tip":"Travel in groups, stay alert","night_risk":True},
    {"District":"Dolakha","lat":27.77,"lon":86.20,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Dolpa","lat":29.20,"lon":82.30,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Doti","lat":29.35,"lon":80.80,"risk_zone":"Yellow","reason":"Minor theft","women_tip":"Avoid traveling alone at night","night_risk":True},
    {"District":"Gorkha","lat":28.00,"lon":84.63,"risk_zone":"Yellow","reason":"Crowded areas, petty theft","women_tip":"Be cautious","night_risk":False},
    {"District":"Gulmi","lat":28.10,"lon":83.10,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Humla","lat":30.03,"lon":81.92,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Ilam","lat":26.92,"lon":87.92,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Jajarkot","lat":28.70,"lon":82.20,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Jhapa","lat":26.62,"lon":88.12,"risk_zone":"Red","reason":"Theft, harassment","women_tip":"Travel in groups, stay alert","night_risk":True},
    {"District":"Jumla","lat":29.27,"lon":82.18,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Kailali","lat":28.70,"lon":80.60,"risk_zone":"Yellow","reason":"Minor theft","women_tip":"Avoid traveling alone at night","night_risk":True},
    {"District":"Kalikot","lat":28.83,"lon":82.75,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Kanchanpur","lat":28.60,"lon":80.45,"risk_zone":"Red","reason":"Theft, harassment","women_tip":"Travel in groups, stay alert","night_risk":True},
    {"District":"Kapilvastu","lat":27.52,"lon":83.00,"risk_zone":"Yellow","reason":"Crowded areas","women_tip":"Be cautious","night_risk":False},
    {"District":"Kaski","lat":28.21,"lon":83.98,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Kathmandu","lat":27.71,"lon":85.32,"risk_zone":"Red","reason":"Pickpocketing, crowded areas","women_tip":"Be cautious in crowded markets, avoid isolated streets","night_risk":True},
    {"District":"Kavrepalanchok","lat":27.63,"lon":85.52,"risk_zone":"Yellow","reason":"Crowded markets","women_tip":"Stay alert","night_risk":False},
    {"District":"Khotang","lat":27.25,"lon":86.95,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Lalitpur","lat":27.67,"lon":85.32,"risk_zone":"Yellow","reason":"Crowded areas, petty theft","women_tip":"Travel in groups, use well-lit streets","night_risk":False},
    {"District":"Lamjung","lat":28.22,"lon":84.40,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Mahottari","lat":26.92,"lon":85.85,"risk_zone":"Red","reason":"Harassment, theft","women_tip":"Travel in groups, stay alert","night_risk":True},
    {"District":"Makwanpur","lat":27.45,"lon":85.02,"risk_zone":"Yellow","reason":"Crowded markets","women_tip":"Stay alert","night_risk":True},
    {"District":"Manang","lat":28.65,"lon":84.00,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Morang","lat":26.68,"lon":87.35,"risk_zone":"Red","reason":"Theft, harassment","women_tip":"Travel in groups, stay alert","night_risk":True},
    {"District":"Mugu","lat":29.80,"lon":82.75,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Mustang","lat":28.99,"lon":83.90,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Myagdi","lat":28.40,"lon":83.63,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Nawalparasi","lat":27.57,"lon":83.55,"risk_zone":"Yellow","reason":"Crowded areas","women_tip":"Stay alert","night_risk":False},
    {"District":"Nuwakot","lat":27.93,"lon":85.13,"risk_zone":"Yellow","reason":"Traffic, petty theft","women_tip":"Use well-lit streets","night_risk":False},
    {"District":"Okhaldhunga","lat":27.30,"lon":86.35,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Palpa","lat":27.88,"lon":83.53,"risk_zone":"Yellow","reason":"Crowded markets","women_tip":"Avoid traveling alone at night","night_risk":False},
    {"District":"Panchthar","lat":27.13,"lon":87.97,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Parbat","lat":28.22,"lon":83.78,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Parsa","lat":27.00,"lon":84.97,"risk_zone":"Yellow","reason":"Traffic and petty theft","women_tip":"Be alert","night_risk":True},
    {"District":"Ramechhap","lat":27.38,"lon":86.13,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Rasuwa","lat":28.25,"lon":85.38,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Rautahat","lat":26.83,"lon":85.25,"risk_zone":"Red","reason":"Harassment, theft","women_tip":"Travel in groups, stay alert","night_risk":True},
    {"District":"Rolpa","lat":28.39,"lon":82.53,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Rukum East","lat":28.58,"lon":82.88,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Rukum West","lat":28.62,"lon":82.70,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Rupandehi","lat":27.50,"lon":83.45,"risk_zone":"Yellow","reason":"Traffic and crowded areas","women_tip":"Be alert","night_risk":True},
    {"District":"Salyan","lat":28.37,"lon":82.07,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Sankhuwasabha","lat":27.53,"lon":87.25,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Saptari","lat":26.57,"lon":86.77,"risk_zone":"Red","reason":"Theft, harassment","women_tip":"Travel in groups, stay alert","night_risk":True},
    {"District":"Sarlahi","lat":26.95,"lon":85.55,"risk_zone":"Red","reason":"Theft, harassment","women_tip":"Travel in groups, stay alert","night_risk":True},
    {"District":"Sindhuli","lat":27.32,"lon":85.99,"risk_zone":"Yellow","reason":"Crowded areas, petty theft","women_tip":"Be alert","night_risk":False},
    {"District":"Sindhupalchok","lat":27.93,"lon":85.87,"risk_zone":"Yellow","reason":"Crowded areas","women_tip":"Use well-lit streets","night_risk":False},
    {"District":"Siraha","lat":26.67,"lon":86.25,"risk_zone":"Red","reason":"Theft, harassment","women_tip":"Travel in groups, stay alert","night_risk":True},
    {"District":"Solukhumbu","lat":27.70,"lon":86.75,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Sunsari","lat":26.67,"lon":87.28,"risk_zone":"Red","reason":"Theft, harassment","women_tip":"Travel in groups, stay alert","night_risk":True},
    {"District":"Surkhet","lat":28.63,"lon":81.61,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Syangja","lat":28.10,"lon":83.90,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Tanahun","lat":27.92,"lon":84.40,"risk_zone":"Yellow","reason":"Crowded areas","women_tip":"Be alert","night_risk":False},
    {"District":"Taplejung","lat":27.32,"lon":87.60,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Terhathum","lat":27.00,"lon":87.75,"risk_zone":"Green","reason":"Safe district","women_tip":"Normal precautions","night_risk":False},
    {"District":"Udayapur","lat":26.97,"lon":86.80,"risk_zone":"Yellow","reason":"Crowded areas, minor theft","women_tip":"Be alert, travel in groups","night_risk":False}
]

# -------------------------------
# 2️⃣ Streamlit Inputs
# -------------------------------
district_names = [d["District"] for d in districts_data]
start = st.selectbox("Select Start District:", district_names)
destination = st.selectbox("Select Destination District:", district_names)

def get_info(name):
    for d in districts_data:
        if d["District"] == name:
            return d

start_info = get_info(start)
dest_info = get_info(destination)

# -------------------------------
# 3️⃣ Display Travel Info
# -------------------------------
st.subheader("📍 Travel Info")
for info, label in zip([start_info, dest_info], ["Start","Destination"]):
    st.markdown(f"**{label}: {info['District']} – {info['risk_zone']} Zone**")
    st.markdown(f"- Reason: {info['reason']}")
    st.markdown(f"- Women Tip: {info['women_tip']}")

# -------------------------------
# 4️⃣ Night Risk Alerts
# -------------------------------
current_hour = datetime.now().hour
night_time = current_hour >= 19 or current_hour <= 5
for info, label in zip([start_info, dest_info], ["Start","Destination"]):
    if info["night_risk"] and night_time:
        st.warning(f"⚠️ {label} district ({info['District']}) is high risk at night!")

# -------------------------------
# 5️⃣ Map Visualization
# -------------------------------
risk_colors = {"Red":"red","Yellow":"orange","Green":"green"}
m = folium.Map(location=[28.2,84], zoom_start=6)

for d in districts_data:
    popup_text = f"{d['District']}: {d['risk_zone']} Zone\nReason: {d['reason']}\nTip: {d['women_tip']}"
    if night_time and d["night_risk"]:
        popup_text += "\n⚠️ High risk at this time!"
    folium.CircleMarker(
        location=[d["lat"], d["lon"]],
        radius=8,
        color=risk_colors[d["risk_zone"]],
        fill=True,
        fill_color=risk_colors[d["risk_zone"]],
        popup=popup_text
    ).add_to(m)

# Highlight start & destination
folium.Marker([start_info["lat"], start_info["lon"]], popup=f"Start: {start}", icon=folium.Icon(color='blue')).add_to(m)
folium.Marker([dest_info["lat"], dest_info["lon"]], popup=f"Destination: {destination}", icon=folium.Icon(color='green')).add_to(m)

folium_static(m)

# -------------------------------
# 6️⃣ Suggested Safer Route
# -------------------------------
route = [start]
for d in district_names:
    d_info = get_info(d)
    if d not in (start,destination) and d_info["risk_zone"]!="Red":
        route.append(d)
route.append(destination)
st.subheader("🛣️ Suggested Safer Route (avoiding Red zones)")
st.write(" → ".join(route))

# -------------------------------
# 7️⃣ Risk Data Table
# -------------------------------
df = pd.DataFrame(districts_data)
df_display = df[['District','risk_zone','reason','women_tip']]
st.subheader("📊 District Risk Data")
st.dataframe(df_display)
