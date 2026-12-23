---
title: "围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南"
description: "Few-shot 与反例在 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets）场景的落地：任务书…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南

「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-new-014）。本页按 Few-shot 与反例组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「挑 2–3 个覆盖主要分支的真实（脱敏）样例（补充：见「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」）。」，核验日期 2026-12-16；算例口径种子 3376 示例：帧长 24 B、CRC16=0xCE30、RSSI -61 dBm、退避 2 s、输入约 896 token/输出约 136 token（示例单价折算 USD 0.000432）。

## 工程锚点表：围绕LwIP/TCP 协议栈与…（D02-new-014）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D02-new-014 |
| 主题焦点 | Few-shot 与反例在 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) /… · 记录 D02-new-014 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D02-new-014 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D02-new-014 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D02-new-014 |
| 验收指标 | 挑 2–3 个覆盖主要分支的真实（脱敏）样例。· 记录 D02-new-014 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D02-new-014 |

## 协议参数与错误码速查：围绕LwIP/TCP 协议栈与 Socket…（D02-new-014）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D02-new-014） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3376 示例：帧长 24 B、CRC16=0xCE30、RSSI -61 dBm、退避 2 s、输入约 896 token/输出约 136 token（示例单价折算 USD 0.000432） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-new-014 的版本、链接与复查周期 |

## 核验事实列表（D02-new-014）

- **事实 1：** Few-shot 示例选 2–4 个高信息量样例即可，超过 5 个边际收益低且占用大量上下文。（D02-new-014）
- **事实 2：** 每个示例包含输入、期望输出与一句判定理由，格式必须与真实输出 schema 完全一致。（D02-new-014）
- **事实 3：** 反例（错误输出/日志）比正例更能约束模型避开常见错误，至少配 1 个反例。（D02-new-014）
- **事实 4：** 示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-new-014）
- **事实 5：** 示例顺序把最接近当前任务的放最后，并明确「按示例格式输出，不解释过程」。（D02-new-014）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D02-new-014）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D02-new-014）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D02-new-014）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D02-new-014）
- **事实 10：** 种子 3376 示例：帧长 24 B、CRC16=0xCE30、RSSI -61 dBm、退避 2 s、输入约 896 token/输出约 136 token（示例单价折算 USD 0.000432）（D02-new-014）

## 工程边界与上下文：围绕LwIP/TCP 协议栈与…（D02-new-014）

面向 LwIP/TCP 协议栈与 Socket 排错的「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」（D02-new-014）：先列 Few-shot 与反例的输入/输出与判定阈值，再运行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 对照结果（补充：见「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」）。（记录 S3376-6864/1） 风险前置检查：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算；同时避免未设置 recv/send 超时导致任务永久阻塞。两项都要写成失败注入或回归用例（补充：见「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」）。（记录 S3376-6864/2）

复核清单第 D02-new-014 项：典型故障现象：大包发送卡住/半包解析错（编号 S3376-6864）。工作底稿里应保留这一条：日志样例：W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3（D02-new-014 / S3376-6864）。在 D02-new-014 的核查（编号 S3376-6864）中，示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算。

在 LwIP/TCP 协议栈与 Socket 排错任务里，未设置 recv/send 超时导致任务永久阻塞，随后用 D02-new-014/S3376-6864 的记录对照预期。执行 Few-shot 与反例时注意：TCP 未处理部分读/写与 EAGAIN；最终由 D02-new-014 的清单核验（S3376-6864）。记录 D02-new-014/S3376-6864 的示例参数：24 B 帧、0xCE30 校验、-61 dBm、2 s 退避、896/136 token（USD 0.000432）。

关键参数包括 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，寄存器/协议字段涉及 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」）。（记录 S3376-6864/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S3376-6864/4）

对 D02-new-014 的验收而言，构造 1 个典型错误输出反例并标注错因；核对通过后登记 S3376-6864。针对 Few-shot 与反例的落地：在验收样例上测试格式遵循率与内容正确率；把 D02-new-014 的判定结果写入 S3376-6864。对 D02-new-014 的验收而言，每个示例包含输入、期望输出与一句判定理由，格式必须与真实输出 schema 完全一致。（D02-new-014）；核对通过后登记 S3376-6864（补充：见「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」）。本页 S3376-6864 复算样例：0xCE30（CRC16）、24 B 载荷、-61 dBm、2 s、896/136 token、USD 0.000432，记录于 D02-new-014。

面向 LwIP/TCP 协议栈与 Socket 排错的「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」（D02-new-014）：先列 Few-shot 与反例的输入/输出与判定阈值，再运行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 对照结果（补充：见「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」）。（记录 S3376-6864/5） 对 D02-new-014 的预算口径（S3376-6864）：输入 896 token、输出 136 token、折算 USD 0.000432；伴随 0xCE30/24 B/-61 dBm/2 s 的复算参数。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」）。（记录 S3376-6864/6）

复核清单第 D02-new-014 项：示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-new-014）（编号 S3376-6864）。面向 LwIP/TCP 协议栈与 Socket 排错的交叉验证：IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440（补充：见「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」）。（D02-new-014），与 S3376-6864 对应的日志/抓包时间窗一并归档（D02-new-014）。对 D02-new-014 的验收而言，recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D02-new-014）；核对通过后登记 S3376-6864（补充：见「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」）。

## 关键要点（8 条）（D02-new-014）

1. **范围与完成定义。** 处理「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」时先固定完成定义：以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复跑并满足「挑 2–3 个覆盖主要分支的真实（脱敏）样例。」，改动范围限定在 LwIP/TCP 协议栈与 Socket 排错，不顺手修改无关模块。记录 D02-new-014：对象 LwIP/TCP 协议栈与 Socket 排错，方法 Few-shot 与反例，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 lwIP 2.1.x 官方文档，噪声日志先裁剪并保留行号。本页输入标识 few-shot-lwip-tcp，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 3376 示例：帧长 24 B、CRC16=0xCE30、RSSI -61 dBm、退避 2 s、输入约 896 token/输出约 136 token（示例单价折算 USD 0.000432）。
3. **事实参数与口径。** 引用官方来源 lwIP 2.1.x 官方文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D02-new-014：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D02-new-014：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D02-new-014）：挑 2–3 个覆盖主要分支的真实（脱敏）样例。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D02-new-014）：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算；次级风险未设置 recv/send 超时导致任务永久阻塞。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D02-new-014）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D02-new-014）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D02-new-014）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与 Few-shot 与反例的路径改写后执行，输出与版本需保存到证据目录（记录 D02-new-014）（补充：见「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 3376 示例：帧长 24 B、CRC16=0xCE30、RSSI -61 dBm、退避 2 s、输入约 896 token/输出约 136 token（示例单价折算 USD 0.000432）
sha256sum evidence_D02-new-014.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-new-014）

```yaml
task_id: D02-new-014
objective: "围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南"
domain: "lwip-tcp"
method: "Few-shot 与反例"
params: "IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "10% 丢包下重连/重试成功"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 检查维度对照（D02-new-014）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「围绕LwIP/TCP 协议栈与 Socket…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「围绕LwIP/TCP 协议栈与 Socket…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「围绕LwIP/TCP 协议栈与 Socket…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「围绕LwIP/TCP 协议栈与 Socket…」核对：挑 2–3 个覆盖主要分支的真实（脱敏）样例。| 是否满足「挑 2–3 个覆盖主要分支的真实（脱敏）样例。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D02-new-014） |
| 检查维度 5 | 「围绕LwIP/TCP 协议栈与 Socket…」核对：构造 1 个典型错误输出反例并标注错因。| 是否满足「构造 1 个典型错误输出反例并标注错因。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D02-new-014） |

## 预算与权限边界表（D02-new-014）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 896 token / 输出约 136 token | 按示例单价折算 USD 0.000432；种子 3376 示例：帧长 24 B、CRC16=0xCE30、RSSI -61 dBm、退避 2 s、输入约 896 token/输出约 136 token（示例单价折算 USD 0.000432） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -61 dBm，帧长 24 B，CRC16=0xCE30 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-new-014 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D02-new-014）

- **误区 1：** 把「示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-new-014）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D02-new-014）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D02-new-014）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D02-new-014）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未设置 recv/send 超时导致任务永久阻塞，必须保留失败输出与 diff（D02-new-014）。纠正：TCP 未处理部分读/写与 EAGAIN（记录 D02-new-014）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3376 示例：帧长 24 B、CRC16=0xCE30、RSSI -61 dBm、退避 2 s、输入约 896 token/输出约 136 token（示例单价折算 USD 0.000432） 仅作口径说明，上板需仪器与环境记录（D02-new-014）。纠正：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算（记录 D02-new-014）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-new-014）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D02-new-014）。

## 验收核对表（D02-new-014）

- [ ] 挑 2–3 个覆盖主要分支的真实（脱敏）样例。（D02-new-014）
- [ ] 构造 1 个典型错误输出反例并标注错因。（D02-new-014）
- [ ] 统一输入输出格式与字段名。（D02-new-014）
- [ ] 在验收样例上测试格式遵循率与内容正确率。（D02-new-014）
- [ ] 任务书含验收命令与禁止项（D02-new-014）
- [ ] 上下文先给路径/时间窗再看全文（D02-new-014）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D02-new-014）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D02-new-014）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-new-014）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-new-014）

## 参考与互链（D02-new-014）

- 配套深化页：[r05-deepen-014-few-shot-lwip-tcp-upgrade-regression.md](r05-deepen-014-few-shot-lwip-tcp-upgrade-regression.md)
- 同模块关联：[r05-006-context-budget-wifi-provision.md](r05-006-context-budget-wifi-provision.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与访问日期（D02-new-014）

以下来源用于「围绕LwIP/TCP 协议栈与 Socket…」 口径核对（记录 D02-new-014），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-014）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-014）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-014）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-014）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-014）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-014）

---

**上一篇**：[Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法](./r05-013-few-shot-mqtt-tls.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Few-shot 与反例模板：Wireshark/tcpdump 抓包与空口分析调试任务单](./r05-015-few-shot-packet-capture.md)
