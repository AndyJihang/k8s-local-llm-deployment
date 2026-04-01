import streamlit as st
import requests

# 🎯 极其安全：前端服务器在内网直接呼叫 K8s 窗口
API_URL = "http://127.0.0.1:50548/v1/chat/completions"

st.set_page_config(page_title="Andy's K8s AI Cluster", page_icon="🚀")
st.title("🚀 Andy的本地 K8s 高并发模型集群")
st.caption("底层架构：Mac 统一内存 -> Minikube -> K8s Service -> DistilGPT2 (2 Replicas)")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 提示朋友们这是续写模型
if prompt := st.chat_input("输入一个英文故事开头 (如: In a dark forest...)"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown("⏳ K8s 集群正在调度空闲 Pod 计算中...")
        
        try:
            # 向本地 K8s 窗口发射请求
            response = requests.post(
                API_URL, 
                headers={"Content-Type": "application/json"}, 
                json={"messages": st.session_state.messages},
                timeout=120
            )
            
            if response.status_code == 200:
                answer = response.json()["choices"][0]["message"]["content"]
                message_placeholder.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            else:
                message_placeholder.markdown(f"❌ K8s 报错: {response.status_code}")
        except Exception as e:
            message_placeholder.markdown(f"❌ 连接 K8s 集群失败: {e}")
