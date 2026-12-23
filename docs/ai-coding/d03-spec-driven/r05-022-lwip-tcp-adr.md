---
title: "架构决策记录 ADR模板：LwIP/TCP协议栈规格包"
description: "为 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets）编写架构决策记录 ADR：字段…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK"
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 架构决策记录 ADR模板：LwIP/TCP协议栈规格包

「架构决策记录 ADR模板：LwIP/TCP协议栈规格包」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-new-022）。本页按架构决策记录 ADR 组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因（补充：见「架构决策记录 ADR模板：LwIP/TCP协议栈规格包」）。」，核验日期 2026-12-16；算例口径种子 5161 示例：帧长 9 B、CRC16=0x5159、RSSI -86 dBm、退避 2 s、输入约 1281 token/输出约 481 token（示例单价折算 USD 0.000961）。

## 事实速查与参数表：架构决策记录 ADR模板：LwIP…（D03-new-022）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D03-new-022 |
| 主题焦点 | 为 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets… · 记录 D03-new-022 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D03-new-022 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D03-new-022 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D03-new-022 |
| 验收指标 | ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。· 记录 D03-new-022 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D03-new-022 |

## 寄存器与命令速查：架构决策记录 ADR模板：LwIP…（D03-new-022）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D03-new-022） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5161 示例：帧长 9 B、CRC16=0x5159、RSSI -86 dBm、退避 2 s、输入约 1281 token/输出约 481 token（示例单价折算 USD 0.000961） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-new-022 的版本、链接与复查周期 |

## 数据与来源事实（D03-new-022）

- **事实 1：** ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。（D03-new-022）
- **事实 2：** 嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）。（D03-new-022）
- **事实 3：** ADR 状态可演进：Superseded 时应指向新 ADR 编号，保留历史链接。（D03-new-022）
- **事实 4：** ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文。（D03-new-022）
- **事实 5：** 协议栈选择 ADR 示例：LwIP vs W5500 硬件栈、Mosquitto 桥接 vs 直连、Thread vs Zigbee。（D03-new-022）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D03-new-022）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D03-new-022）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D03-new-022）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D03-new-022）
- **事实 10：** 种子 5161 示例：帧长 9 B、CRC16=0x5159、RSSI -86 dBm、退避 2 s、输入约 1281 token/输出约 481 token（示例单价折算 USD 0.000961）（D03-new-022）

## 场景拆解与适用边界：架构决策记录 ADR模板：LwIP…（D03-new-022）

本页 D03-new-022 的讨论边界限定在 LwIP/TCP 协议栈与 Socket 排错：不做无关 refactor，只围绕架构决策记录 ADR 收集可验证证据，种子 5161 示例：帧长 9 B、CRC16=0x5159、RSSI -86 dBm、退避 2 s、输入约 1281 token/输出约 481 token（示例单价折算 USD 0.000961）。（记录 S5161-3674/1） 操作时先读 lwIP 2.1.x 官方文档的版本与章节，再对照本地 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出；若结果不符，回到 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 检查配置差异。（记录 S5161-3674/2）

记录 D03-new-022 的关键前提：典型故障现象：recv 长期返回 0 或 EAGAIN；对应 S5161-3674 的证据文件。本页证据要求写明：日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000，并据此记录 S5161-3674。工作底稿里应保留这一条：日志样例：E (16200) lwip: mem_malloc: could not allocate pbuf（D03-new-022 / S5161-3674）（补充：见「架构决策记录 ADR模板：LwIP/TCP协议栈规格包」）。

面向 LwIP/TCP 协议栈与 Socket 排错的交叉验证：ADR 缺少可测字段或版本引用，与 S5161-3674 对应的日志/抓包时间窗一并归档（D03-new-022）。从风险控制角度，未设置 recv/send 超时导致任务永久阻塞；在 D03-new-022 中把它写成失败注入或回归用例（S5161-3674）。对 D03-new-022 的预算口径（S5161-3674）：输入 1281 token、输出 481 token、折算 USD 0.000961；伴随 0x5159/9 B/-86 dBm/2 s 的复算参数。

如果 lwIP 2.1.x 官方文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「架构决策记录 ADR模板：LwIP/TCP协议栈规格包」）。（记录 S5161-3674/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 LwIP/TCP 协议栈与 Socket 排错故障先读本页清单避免重复踩坑。（记录 S5161-3674/4）

围绕 D03-new-022，ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因；该条对应记录编号 S5161-3674。从 LwIP/TCP 协议栈与 Socket 排错的观测点出发，ADR 状态可演进：Superseded 时应指向新 ADR 编号，保留历史链接；D03-new-022 的复跑结果记入 S5161-3674。现场核对项（D03-new-022）：收集官方手册章节与现有实现，同时保留 S5161-3674 的原始输出。记录 D03-new-022/S5161-3674 的示例参数：9 B 帧、0x5159 校验、-86 dBm、2 s 退避、1281/481 token（USD 0.000961）。

对「架构决策记录 ADR模板：LwIP/TCP协议栈规格包」而言（D03-new-022），最省时间的顺序是先核对 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，再按架构决策记录 ADR 执行并保留 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出。（记录 S5161-3674/5） 本页 S5161-3674 复算样例：0x5159（CRC16）、9 B 载荷、-86 dBm、2 s、1281/481 token、USD 0.000961，记录于 D03-new-022。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「架构决策记录 ADR模板：LwIP/TCP协议栈规格包」）。（记录 S5161-3674/6）

把以下内容写入 D03-new-022 的复现记录：评审并映射测试/验收证据（S5161-3674）。从 LwIP/TCP 协议栈与 Socket 排错的观测点出发，嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）。（D03-new-022）；D03-new-022 的复跑结果记入 S5161-3674。现场记录要点：ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文。（D03-new-022）；填写时附上 D03-new-022 与编号 S5161-3674。

## 关键结论与口径（8 条）（D03-new-022）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的退出码/摘要，再决定是否修改配置或代码。记录 D03-new-022：对象 LwIP/TCP 协议栈与 Socket 排错，方法架构决策记录 ADR，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 lwIP 2.1.x 官方文档，噪声日志先裁剪并保留行号。本页输入标识 lwip-tcp-adr，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 5161 示例：帧长 9 B、CRC16=0x5159、RSSI -86 dBm、退避 2 s、输入约 1281 token/输出约 481 token（示例单价折算 USD 0.000961）。
3. **事实参数与口径。** 引用官方来源 lwIP 2.1.x 官方文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D03-new-022：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D03-new-022：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D03-new-022）：ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D03-new-022）：ADR 缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D03-new-022）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D03-new-022）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D03-new-022）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与架构决策记录 ADR 的路径改写后执行，输出与版本需保存到证据目录（记录 D03-new-022）（补充：见「架构决策记录 ADR模板：LwIP/TCP协议栈规格包」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 5161 示例：帧长 9 B、CRC16=0x5159、RSSI -86 dBm、退避 2 s、输入约 1281 token/输出约 481 token（示例单价折算 USD 0.000961）
sha256sum evidence_D03-new-022.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 架构决策记录 ADR 字段模板（D03-new-022）

```yaml
- field: "标题与状态（Proposed/Accepted/Superseded）"
- field: "背景与约束"
- field: "候选方案（≥2）"
- field: "决策与理由"
- field: "后果与风险"
- field: "复查日期与关联 ADR"
  source: "LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5…"
  acceptance: "10% 丢包下重连/重试成功"
  status: draft
```

## 检查维度对照（D03-new-022）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「架构决策记录 ADR模板：LwIP…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「架构决策记录 ADR模板：LwIP…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「架构决策记录 ADR模板：LwIP…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「架构决策记录 ADR模板：LwIP…」核对：ADR 记录为什么选 A 不选 B，必须列出至少 2… | 是否满足「ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D03-new-022） |
| 检查维度 5 | 「架构决策记录 ADR模板：LwIP…」核对：嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如… | 是否满足「嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部…」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D03-new-022） |

## 时间窗口与预算（D03-new-022）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1281 token / 输出约 481 token | 按示例单价折算 USD 0.000961；种子 5161 示例：帧长 9 B、CRC16=0x5159、RSSI -86 dBm、退避 2 s、输入约 1281 token/输出约 481 token（示例单价折算 USD 0.000961） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -86 dBm，帧长 9 B，CRC16=0x5159 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-new-022 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D03-new-022）

- **误区 1：** 把「ADR 缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-new-022）。纠正：规格与测试/接口契约不一致（记录 D03-new-022）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D03-new-022）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D03-new-022）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-new-022）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D03-new-022）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5161 示例：帧长 9 B、CRC16=0x5159、RSSI -86 dBm、退避 2 s、输入约 1281 token/输出约 481 token（示例单价折算 USD 0.000961） 仅作口径说明，上板需仪器与环境记录（D03-new-022）。纠正：ADR 缺少可测字段或版本引用（记录 D03-new-022）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-new-022）。纠正：规格与测试/接口契约不一致（记录 D03-new-022）。

## 交付前自查（D03-new-022）

- [ ] ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。（D03-new-022）
- [ ] 嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）。（D03-new-022）
- [ ] ADR 状态可演进：Superseded 时应指向新 ADR 编号，保留历史链接。（D03-new-022）
- [ ] ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文。（D03-new-022）
- [ ] 协议栈选择 ADR 示例：LwIP vs W5500 硬件栈、Mosquitto 桥接 vs 直连、Thread vs Zigbee。（D03-new-022）
- [ ] 字段带型号/版本/来源章节（D03-new-022）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D03-new-022）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D03-new-022）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-new-022）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-new-022）

## 相关条目（D03-new-022）

- 配套深化页：[r05-deepen-022-lwip-tcp-adr-team-seat.md](r05-deepen-022-lwip-tcp-adr-team-seat.md)
- 同模块关联：[r05-017-coap-thread-adr.md](r05-017-coap-thread-adr.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与访问日期（D03-new-022）

以下来源用于「架构决策记录 ADR模板：LwIP/TCP协议栈规格包」 口径核对（记录 D03-new-022），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-022）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-022）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-022）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-022）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-022）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-022）

---

**上一篇**：[LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收](./r05-021-lwip-tcp-prd.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LwIP/TCP 协议栈与 Socket 排错接口契约撰写指南](./r05-023-lwip-tcp-contract.md)
