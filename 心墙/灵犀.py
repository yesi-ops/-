import streamlit as st
import os
from openai import OpenAI

st.set_page_config(
    page_title="Mermaid",
    page_icon="🧜",
    layout="wide",

    initial_sidebar_state="expanded",

    menu_items={
        'Get Help': 'https://deepseek.com',
        'Report a bug': "https://deepseek.com",
        'About': "# 这是灵犀!"
    }

)

#标题
st.title("Mermaid")

#logo
current_dir = os.path.dirname(__file__)
logo_path = os.path.join(current_dir, "resources", "logo.jpg")
user_avatar_path = os.path.join(current_dir, "resources", "user.jpeg")
assistant_avatar_path = os.path.join(current_dir, "resources", "assistant.jpg")

st.logo(logo_path, size="large")


st.logo(logo_path, size="large")
#初始化
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

#遍历展示聊天信息
for message in st.session_state.chat_history:
    avatar_image = user_avatar_path if message["role"] == "user" else assistant_avatar_path
    st.chat_message(message["role"], avatar=avatar_image).write(message["content"])

#输入
prompt = st.chat_input("您好！")
if prompt:
    st.chat_message('user', avatar=user_avatar_path).write(prompt)

    print('------------------用户输入------------------')
    print(prompt)

    st.session_state.chat_history.append({"role": "user", "content": prompt})


    #调用AI大模型
    client = OpenAI(
        api_key=os.environ.get('DEEPSEEK_API_KEY'),
        base_url="https://api.deepseek.com",
    )

    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system",
             "content": "you are a very cute assistant,your name is linglong.You need to answer user's questions with a gentle and cute tone "},
            *st.session_state.chat_history,

        ],
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}},
    )
    #非流式输出
    # st.chat_message('assistant', avatar=assistant_avatar_path).write(response.choices[0].message.content)

    #流式输出
    response_st = st.empty()
    full_response = ""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
           content = chunk.choices[0].delta.content

           full_response += content
           # 流式输出
           response_st.chat_message('assistant', avatar=assistant_avatar_path).write(full_response)


    print('------------------大模型输出------------------')
    print(full_response)

    st.session_state.chat_history.append({"role": "assistant", "content": full_response})
