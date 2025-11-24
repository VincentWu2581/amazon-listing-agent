# Amazon Listing AI Generator

基于 **Qwen-VL-Max** 多模态大模型的亚马逊产品 Listing 生成工具，支持视觉理解和违禁词合规检测。

## ✨ 功能特点

- 🖼️ **多模态理解**: 上传产品图片，AI 自动分析产品特征
- 🔍 **SEO 优化**: 智能融合关键词到标题和五点描述
- 🛡️ **合规检测**: 内置 200+ 违禁词库，自动规避平台违规风险
- ⚡ **一键生成**: 快速产出高转化率的 Amazon Listing

## 🚀 部署到 Streamlit Community Cloud

### 前置要求

1. **GitHub 账号**: 用于托管代码
2. **Streamlit Community Cloud 账号**: 免费注册 [https://streamlit.io/cloud](https://streamlit.io/cloud)
3. **DashScope API Key**: 从阿里云获取 [https://dashscope.console.aliyun.com/](https://dashscope.console.aliyun.com/)

### 部署步骤

#### 1️⃣ 推送代码到 GitHub

```powershell
# 初始化 Git 仓库
git init

# 添加所有文件
git add .

# 提交代码
git commit -m "Initial commit for Amazon Listing Agent"

# 添加远程仓库（替换为你的 GitHub 仓库地址）
git remote add origin https://github.com/你的用户名/你的仓库名.git

# 推送到 GitHub
git branch -M main
git push -u origin main
```

#### 2️⃣ 在 Streamlit Cloud 上部署

1. 访问 [https://share.streamlit.io/](https://share.streamlit.io/)
2. 点击 **"New app"**
3. 选择你的 GitHub 仓库和分支（main）
4. 主文件路径设为：`app.py`
5. 点击 **"Deploy"**

#### 3️⃣ 配置 API Key（重要！）

部署后，应用会提示缺少 API Key。请按以下步骤配置：

1. 在 Streamlit Cloud 的应用管理页面，点击 **"Settings"** (⚙️ 图标)
2. 选择 **"Secrets"** 标签
3. 添加以下内容（替换为你的真实 API Key）:

```toml
DASHSCOPE_API_KEY = "sk-你的真实API密钥"
```

4. 点击 **"Save"**，应用会自动重启

#### 4️⃣ 测试应用

- 应用部署成功后，会获得一个公开访问的 URL（如 `https://your-app.streamlit.app`）
- 上传产品图片，填写产品信息，测试生成功能

## 💻 本地开发

### 安装依赖

```powershell
pip install -r requirements.txt
```

### 配置本地密钥

1. 复制示例配置文件:
```powershell
Copy-Item .streamlit\secrets.toml.example .streamlit\secrets.toml
```

2. 编辑 `.streamlit\secrets.toml`，填入真实的 API Key

### 运行应用

```powershell
streamlit run app.py
```

## 📁 项目结构

```
amazon-listing-agent/
├── app.py                          # 主应用程序
├── requirements.txt                # Python 依赖
├── 违禁词.txt                      # 违禁词库
├── .gitignore                      # Git 忽略文件
├── .streamlit/
│   └── secrets.toml.example        # 密钥配置示例
└── README.md                       # 本文档
```

## 🔒 安全提示

- ⚠️ **绝不要**将真实的 API Key 提交到 GitHub
- ✅ 使用 Streamlit Secrets 或环境变量管理敏感信息
- ✅ `.gitignore` 已配置忽略 `secrets.toml` 文件

## 📝 依赖说明

- **streamlit**: Web 应用框架
- **dashscope**: 阿里云通义千问 SDK
- **pillow**: 图片处理
- **langchain-community**: LangChain 社区工具
- **requests**: HTTP 请求库

## 🐛 常见问题

### 1. 应用启动后显示 "未配置 API Key"

**解决方法**: 确保在 Streamlit Cloud 的 Secrets 设置中正确添加了 `DASHSCOPE_API_KEY`。

### 2. 图片上传后提示错误

**解决方法**: 检查图片格式是否为 jpg/jpeg/png，大小建议不超过 5MB。

### 3. 部署失败

**解决方法**: 
- 检查 `requirements.txt` 中的依赖是否都可用
- 查看 Streamlit Cloud 的日志输出
- 确保 Python 版本兼容（建议 3.8-3.11）

## 📄 License

MIT License

## 👨‍💻 作者

如有问题，请提交 GitHub Issue 或联系开发者。

---

**🎉 祝部署顺利！如有问题欢迎反馈。**
