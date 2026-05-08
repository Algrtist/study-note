# Wireshark 实验笔记

---

## 实验 1：入门（Getting Started v8.1）

> 对应教材：第1章 | 实验时间：2026-05-08

### 实验目的
熟悉 Wireshark 抓包工具，完成首次 HTTP 抓包并理解协议分层。

### 关键配置
- **关闭 VPN**：VPN 会加密上层协议数据
- **禁用浏览器 QUIC/HTTP3**：避免 HTTP 走加密通道
- **访问 `http://` 而非 `https://`**：HTTPS 加密无法观察 HTTP 明文
- **选择正确的网络接口**（WiFi 或以太网）

### Q&A

**Q1：抓包文件中 Protocol 列出现了哪些协议？**

预期答案：TCP、HTTP、DNS、UDP

说明：访问网页前先有 DNS 查询（UDP 53 端口）解析主机名，然后 TCP 三次握手建立连接，最后 HTTP 请求/响应。如果 DNS 已缓存则可能没有 DNS/UDP。

**Q2：HTTP GET 到 HTTP OK 的间隔时间？**

约 0.25 秒（中美之间 RTT，约 250ms）

**Q3：服务器的 IP 地址和你的 IP 地址？**

| 主机 | IP |
|------|-----|
| gaia.cs.umass.edu | 128.119.245.12（公网 IP） |
| 本机 | 10.61.67.195（私有 IP，位于 NAT 后） |

**Q4a：User-Agent 字段显示什么浏览器？**

Microsoft Edge（`Edg/147.0.0.0`）

**Q4b：HTTP 请求的目标端口号？**

80（HTTP 默认端口）

**Q5：导出 HTTP GET 和 HTTP OK 两条报文：**

| 方向 | 报文 |
|------|------|
| 客户端 → 服务器 | `GET /wireshark-labs/INTRO-wireshark-file1.html HTTP/1.1` |
| 服务器 → 客户端 | `HTTP/1.1 200 OK (text/html)` |

### 核心知识点

- **抓包器原理**：被动复制链路层帧 → 逐层解封装（以太网帧 → IP 数据报 → TCP 段 → HTTP 报文）
- **Wireshark 五大区域**：命令菜单、分组列表、分组首部详情、分组内容、显示过滤器
- **过滤器语法**：协议名小写（如 `http`、`dns`、`tcp`）
- **协议封装层次**：链路层帧 ⊃ IP 数据报 ⊃ TCP 段 ⊃ HTTP 报文

---

