import streamlit as st

st.set_page_config(
    page_title="Mermaid App",
    page_icon="🧜",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://docs.streamlit.io/en/stable/',
        'Report a bug': "https://docs.streamlit.io/en/stable/",
        'About': "# 这是一个测试网站!"
    }
)

# 标题
st.title("streamlit 入门演示")
st.header("streamlit 一级标题")
st.subheader("streamlit 二级标题")

#段落文字
st.write("美人鱼是流传于世界各地的神话生物，通常被描绘成上半身为美丽女性、下半身为鱼尾的神秘存在。她们栖息在深海之中，拥有动人的歌喉与迷人的容貌，传说其歌声能蛊惑水手，令船只触礁沉没。在不同文化中，美人鱼的形象各异：北欧传说中她们是引发海难的危险生物，而在希腊神话里，她们与塞壬女妖的意象相互交融。现代流行文化则赋予美人鱼更多浪漫色彩，迪士尼的《小美人鱼》让爱丽儿成为勇敢追爱的象征。美人鱼也常被视为海洋的守护者，提醒人们敬畏自然。从古代航海者的恐惧到当代童话的梦幻，美人鱼始终承载着人类对海洋的想象与向往，成为跨越时空的文化符号。")

#图片
st.image('./resources/beauty.jpeg')

#视频
st.video("./resources/mermaid.mov")

#音频
st.audio("./resources/mermaidsong.mp3")

#logo
st.logo('./resources/logo.jpg')

#表格
product_data = { "Product": [ ":material/ devices: Widget Pro", ":material/ smart_toy: Smart Device", ":material/ inventory: Premium Kit", ], "Category": [":blue[Electronics]", ":green[IoT]", ":violet[Bundle]"], "Stock": ["🟢 Full", "🟡 Low", "🔴 Empty"], "Units sold": [1247, 892, 654], "Revenue": [125000, 89000, 98000], }
st. table(product_data, border="horizontal")

#输入框

name = st.text_input("请为你的美人鱼命名：")
st.write(f"恭喜！你的美人鱼名字是 {name}")

passward = st.text_input("请输入密码：",type="password")
st.write(f"输入的密码是：{passward}")

#单选按钮
st.radio("请输入性别：",["男","女"])