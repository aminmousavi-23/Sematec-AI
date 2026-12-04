# region etc ...

# pip install streamlit


# endregion

# region Libraries ...

# import streamlit as st

# endregion

# region Streamlit ... Text

# my_text = "Vahid Ghorbani"
# st.title(my_text)
# streamlit run streamlit_app
# streamlit run .\Session4_1.py --server.port 8888
# st.title("Welcome to Streamlit App!!!", help="Greeting")
# st.title("Sematec IT Institute", help="Sematec")
# st.title(":red[Sematec] :red-background[IT Institute] :heart:", help="Sematec")
# st.header("Sematec")
# sample_text = "<h1>Vahid Ghorbani </h1>"
# st.markdown(sample_text)
# st.markdown(sample_text, unsafe_allow_html=True)
# st.markdown("*Vahid Ghorbani*")
# st.markdown("**Vahid Ghorbani**")
# st.markdown("***Vahid Ghorbani***")
# st.markdown("****Vahid Ghorbani****")
# st.header("Seamtec")
# st.subheader("Sematec")
# st.caption(":red[Sematec] :red-background[IT Institute] :heart:")

# Single Line Comment => # => ctrl + /
# Multi-Line Comment => '''     '''

# python_code = '''
# import pandas as pd
# df = pd.read_csv("titanic.csv")
# print(df.head())
# '''
# #
# # # Explicit is better than Implicit
# st.code(python_code, language="python")
#
# st.divider()
#
# c_sharp_code = '''
# public int sum_of_values(int number_1, int number_2) {
#     return number_1 + number_2;
# }
# int result = sum_of_values(10,20)
# '''
#
# st.code(c_sharp_code, language="csharp")

# '''
# Vahid Ghorbani
# Sematec
# AI
# '''

# st.latex(r'''
# \begin{cases}
#    a &\text{if } b \\
#    c &\text{if } d
# \end{cases}
# '''
#          )
#
# st.divider()
#
# st.latex(r'''
# x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
# ''')
#
# st.divider()
#
# st.latex(r'''
# \sum_{i=1}^{n} i = \frac{n(n+1)}{2}
# ''')

# st.success("Sematec Learning Management System")
# st.warning("Sematec Learning Management System")
# st.error("Sematec Learning Management System")
# st.info("Sematec Learning Management System")
#
# st.divider()

# endregion

# region Streamlit ... Button
# caption:str = "Submit!!!"
# st.button(caption)
# st.button(caption, key="btn_submit")
# # st.button(caption, key="btn_submit_primary")
# st.button(caption, key="btn_submit_primary", type="primary")
# st.button(caption, key="btn_submit_secondary", type="secondary")
# st.button(caption, key="btn_submit_fit", use_container_width=True)

# st.download_button("Download File !!!",
#                    data="ID, FirstName, LastName, Education", #DataFrame=Table
#                    mime= "text/csv",
#                    file_name="StudentList.csv"
#                    )

# st.link_button("وب سایت سماتک 🌐" , "https://www.Sematec-co.com")
# st.checkbox("Master", key="Master", value=True)

# education_dict = {
#     1: "Diploma",
#     2: "Bachelor",
#     3: "Master",
#     4: "PhD"
# }
#
# for key, value in education_dict.items():
#     st.checkbox(str(value), key=str(key))

# st.divider()

# selected = []
#
# for key, value in education_dict.items():
#     checked = st.checkbox(value, key=f"education_{key}")
#     if checked:
#         selected.append(key)
#
# st.write("Selected Items: ", selected)

# st.multiselect("EducationList", options=["Diploma", "Bachelor", "Master", "PhD"])
#
# st.divider()
#
# st.toggle("is Active") # True/False => Flag
#
# st.divider()

# st.radio("EducationList", options=["Diploma", "Bachelor", "Master", "PhD"], index=2)

# st.radio("EducationList", options=["Diploma", "Bachelor", "Master", "PhD"],horizontal=True, index=2)

# st.selectbox(
#                 "EducationList",
#                 options=["Diploma", "Bachelor", "Master", "PhD"],
#                 index=1,
#                 placeholder="Select Education: ",
#                 disabled=True
# )

# st.time_input("Time: ", value="now")
# st.date_input("Date: ", format="YYYY/MM/DD")
# st.divider()

# st.text_input("Education: ", placeholder="Enter your education example: master")
# st.text_input("Password: ", type="password", max_chars=50)
#
# st.text_area("Description: ",
#              max_chars=250,
#              height=300,
#              placeholder="Enter your description here")

# endregion

# region Streamlit Sample_App_1

# tts => Text To Speech
# Hugging Face => Fine Tune
# edge-tts

# pip install streamlit pandas pillow edge_tts

# import streamlit as st
# import pandas as pd
# import PIL
# import edge_tts as tts
#
# print(tts.__version__) # 7.4.2
#
# voice_male:str = "fa-IR-FaridNeural" # صدای آقا
# voice_female:str = "fa-IR-DilaraNeural" # صدای خانم

# text:str = "سلام، دوره جامع هوش مصنوعی دَر سِماتِک دَر حال بَرگزاری است."
# '''
# A S D َ   ُ   ِ
# '''

# # text:str = '''
# دوره جامع مهندسی هوش مصنوعی سماتک شامل آموزش مبانی ریاضی و پایتون، یادگیری ماشین، یادگیری عمیق، پردازش تصویر، بینایی ماشین، پردازش زبان طبیعی (NLP) و استقرار مدل‌های هوش مصنوعی است. در این دوره، مفاهیم تخصصی توسعه و پیاده‌سازی مدل‌های هوشمند را در کنار انجام پروژه‌های عملی یاد می‌گیرید. آموزش‌ها به دو شیوه حضوری و آنلاین برگزار می‌شوند و برای ورود تخصصی به حوزه AI Engineering مناسب هستند.
# '''


# audio_file_path:str = f"voice_result/{voice_male}.mp3"
# audio_file_path:str = f"voice_result/{voice_female}.mp3"
#
# communicate = tts.Communicate(
#     text = text,
#     voice = voice_male
# )
#
# # VahidDotNet
# communicate.save_sync(audio_fname= audio_file_path)


# endregion

# region Streamlit Sample_App_2

# import streamlit as st
# import pandas as pd
# import PIL
# import edge_tts as tts
# from edge_tts import Communicate

# import edge_tts as tts

# from edge_tts import Communicate


# Text To Speech
# Variable
# File

# voice:str = "fa-IR-DilaraNeural"
#
# with open("files/sample_file.txt", mode="rt", encoding="utf-8") as file:
#     text:str = file.read()
#
# cmn = Communicate(
#     text=text,
#     voice=voice,
#     rate = "+5%", # سرعت خواندن متن
#     # صدای گوینده خبر خانم میانسال بم
#     pitch = "-10Hz", # میزان زیر و بمی صداست
#
#     # صدای دختر بچه
#     # pitch = "+20Hz",
# )
#
# cmn.save_sync(
#     audio_fname= "voice_result/output1.mp3"
# )

# endregion

# region Streamlit Sample_App UI

from edge_tts import Communicate
import streamlit as st

# Sidebar => Settings
st.sidebar.title("تنظیمات صدا")

voice = st.sidebar.selectbox("صدا", ["fa-IR-DilaraNeural", "fa-IR-FaridNeural"])
rate = st.sidebar.slider("سرعت", -50, 50, 0, format="%d%%")
pitch = st.sidebar.slider("زیر و بمی صدا", -50, 50, 0, format="%dHz")
volume = st.sidebar.slider("بلندی صدا", -50, 50, 0, format="%d%%")

file = st.file_uploader("فایل متنی", type="txt")

if file and st.button("تبدیل به ویس"):
    text = file.read().decode("utf-8")
    progress = st.progress(0, text="0%")
    progress.progress(30, text="30%")

    cmn = Communicate(
        text=text,
        voice=voice,
        rate=f"{rate:+d}%",
        volume=f"{volume:+d}%",
        pitch=f"{pitch:+d}Hz",
    )
    progress.progress(70, text="70%")
    cmn.save_sync("output.mp3")
    progress.progress(100, text="100%")
    st.audio("output.mp3")



# endregion
