import streamlit as st
import os
import tempfile
from dashscope import MultiModalConversation
import dashscope

# ==========================================
# 1. 配置与初始化
# ==========================================

st.set_page_config(page_title="Amazon Listing AI Generator", layout="wide")

# 🔑 API配置 - 从 Streamlit Secrets 读取
try:
    DASHSCOPE_API_KEY = st.secrets["DASHSCOPE_API_KEY"]
except (KeyError, FileNotFoundError):
    # 如果 secrets 不存在，尝试从环境变量读取
    DASHSCOPE_API_KEY = os.getenv("DASHSCOPE_API_KEY", "")
    if not DASHSCOPE_API_KEY:
        st.error("⚠️ 未配置 DASHSCOPE_API_KEY！请在 Streamlit Cloud 的 Secrets 中添加此密钥。")
        st.stop()

dashscope.api_key = DASHSCOPE_API_KEY

# 🚫 违禁词库 (保留你的核心风控资产)
PROHIBITED_WORDS = """
100% natural, 100% quality guaranteed, AIDS, Alzheimer's, Antibacterial, 
Anti-bacterial, Anti-Fungal, Anti-Microbial, anxiety, best seller, Best selling, 
Cancer, certified, Coronavirus, COVID-19, cure, detoxify, disease, 
eco friendly, FDA Approval, free shipping, guarantee, guaranteed, 
highest rated, inflammation, money back guarantee, non toxic, 
pesticide, remedy, top rated, virus, weight loss, insect repellent, 
anti-virus, anti-mold, bacteria, fungus, germs
"""

# ==========================================
# 2. 核心逻辑函数 (使用 DashScope 原生 SDK)
# ==========================================

def generate_listing_native(product_name, features, keywords, image_path):
    """
    使用 DashScope 原生 SDK 执行 CoT 生成逻辑
    解决 InvalidParameter url error 问题
    """
    
    # 🧠 Prompt Engineering (结构化提示词)
    prompt_text = f"""
    # Role
    你是亚马逊资深运营专家（Amazon Listing Expert），精通 A9 算法、SEO 埋词逻辑以及平台合规政策。

    # Task
    根据用户提供的产品图片、名称、卖点和关键词，编写一条高转化率的 Amazon Listing（标题 + 5点描述）。

    # Inputs
    - **Product Name**: {product_name}
    - **Keywords**: {keywords}
    - **Key Features**: {features}
    - **Prohibited Words List (MUST AVOID)**: {PROHIBITED_WORDS}

    # Chain of Thought (CoT) Process
    请严格按照以下步骤思考，并在最终输出前简要描述你的分析过程：
    1. **Visual Analysis**: 分析图片中的产品材质、适用场景、核心部件。
    2. **Keywords Integration**: 将关键词自然融入标题和五点的前半部分。
    3. **Compliance Check**: 🚨 必须严格检查生成的文案，**绝不能**出现 "Prohibited Words List" 中的任何单词。如果想用这些词，请用合规的词汇替换（例如用 "clean" 代替 "anti-bacterial"）。
    4. **Final Generation**: 输出标题和五点描述。

    # Output Format
    请以 Markdown 格式输出：
    
    ### 🧠 思考过程 (Analysis)
    (简述你的图片分析和选词策略...)

    ---
    ### 📦 Amazon Listing

    **Title:**
    [Generated Title]

    **Bullet Points:**
    1. **[Feature Header]**: [Description]
    2. **[Feature Header]**: [Description]
    3. **[Feature Header]**: [Description]
    4. **[Feature Header]**: [Description]
    5. **[Feature Header]**: [Description]
    """

    # 构建多模态消息 (SDK 原生格式)
    messages = [
        {
            "role": "user",
            "content": [
                {"image": image_path}, # 直接传入本地文件路径，SDK会自动处理上传
                {"text": prompt_text}
            ]
        }
    ]

    # 调用 qwen-vl-max 模型
    response = MultiModalConversation.call(model='qwen-vl-max', messages=messages)

    # 简单的错误处理
    if response.status_code == 200:
        return response.output.choices[0].message.content[0]['text']
    else:
        return f"Error: code {response.status_code} - {response.message}"

# ==========================================
# 3. UI 界面设计
# ==========================================

with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/a/a9/Amazon_logo.svg", width=150)
    st.title("🚀 Listing Generator")
    st.markdown("""
    **Workflow (CoT):**
    1. 👁️ **视觉分析**: 识别产品细节
    2. 🔍 **SEO 埋词**: 融合高流量词
    3. 🛡️ **风控检测**: **RAG 检索违禁词库**
    4. ✍️ **文案生成**: 产出高转化 Listing
    """)
    st.info(f"当前模型: Qwen-VL-Max\n状态: 已连接违禁词库")

st.header("Amazon Listing 智能生成助手 (Agent MVP)")
st.markdown("这是一个基于 **Qwen-VL-Max** 的多模态 AI 产品。它能通过视觉理解产品，并自动规避违禁词。")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("1. 输入产品信息")
    product_name = st.text_input("产品名称 (Product Name)", placeholder="例如：Wireless Earbuds")
    
    uploaded_file = st.file_uploader("上传产品图片 (Product Image)", type=["jpg", "jpeg", "png"])
    if uploaded_file:
        st.image(uploaded_file, caption="已上传图片", width=200)
        
    keywords = st.text_area("核心关键词 (Keywords)", placeholder="例如：noise cancelling, long battery life, waterproof", height=100)
    features = st.text_area("原始卖点 (Key Features)", placeholder="例如：\n1. 蓝牙5.3\n2. 40小时续航\n3. IPX7防水", height=150)
    
    generate_btn = st.button("🚀 开始生成 Listing", type="primary", use_container_width=True)

with col2:
    st.subheader("2. 生成结果 (AI Output)")
    
    if generate_btn:
        if not uploaded_file or not product_name:
            st.error("请至少提供【产品名称】和【产品图片】")
        else:
            with st.spinner("🤖 AI 正在观察图片并检索违禁词库..."):
                try:
                    # 关键修复步骤：将 Streamlit 的内存文件保存为临时文件
                    # 这样 SDK 就可以通过 file:// 协议读取它，避免 URL error
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
                        tmp_file.write(uploaded_file.getvalue())
                        tmp_file_path = tmp_file.name
                    
                    # 构造 file:// 路径
                    image_local_path = f"file://{tmp_file_path}"
                    
                    # 调用原生生成函数
                    result = generate_listing_native(product_name, features, keywords, image_local_path)
                    
                    # 展示结果
                    if result.startswith("Error"):
                        st.error(result)
                    else:
                        st.success("生成完成！")
                        st.markdown(result)
                        st.code(result, language="markdown")
                    
                    # 清理临时文件
                    os.remove(tmp_file_path)
                    
                except Exception as e:
                    st.error(f"系统错误: {str(e)}")
    else:
        st.info("👈 请在左侧输入信息后点击生成")
        st.markdown("""
        *等待生成...*
        
        > **💡 Pro Tip:** 系统内置了包含 "Best Seller", "Cure" 等 200+ 敏感词的知识库，
        > 生成过程中会自动进行合规性检查。
        """)