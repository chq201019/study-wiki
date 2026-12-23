---
title: "模板库与版本管理——面向LwIP/TCP的上下文与提示设计"
description: "模板库与版本管理在 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets）场景的落地：任务书…（核验日期 2026-12-16）。"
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

# 模板库与版本管理——面向LwIP/TCP的上下文与提示设计

「模板库与版本管理——面向LwIP/TCP的上下文与提示设计」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-new-029）。本页按模板库与版本管理组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「把验证有效的提示词/检查表沉淀为模板并编号（补充：见「模板库与版本管理——面向LwIP/TCP的上下文与提示设计」）。」，核验日期 2026-12-16；算例口径种子 4831 示例：帧长 39 B、CRC16=0x732F、RSSI -86 dBm、退避 2 s、输入约 951 token/输出约 151 token（示例单价折算 USD 0.000467）。

## 对象、参数与验收锚点：模板库与版本管理——面向LwIP…（D02-new-029）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D02-new-029 |
| 主题焦点 | 模板库与版本管理在 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux… · 记录 D02-new-029 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D02-new-029 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D02-new-029 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D02-new-029 |
| 验收指标 | 把验证有效的提示词/检查表沉淀为模板并编号。· 记录 D02-new-029 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D02-new-029 |

## 参数、时序与日志速查：模板库与版本管理——面向LwIP…（D02-new-029）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D02-new-029） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4831 示例：帧长 39 B、CRC16=0x732F、RSSI -86 dBm、退避 2 s、输入约 951 token/输出约 151 token（示例单价折算 USD 0.000467） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-new-029 的版本、链接与复查周期 |

## 具体事实（10 项）（D02-new-029）

- **事实 1：** 模板库按任务类型（配网/抓包/OTA/代码审查）组织，每个模板带版本号、适用 SDK/模型版本与更新日期。（D02-new-029）
- **事实 2：** 模板包含变量替换标记（如 {{log_window}}、{{firmware_sha}}），禁止硬编码个人密钥或临时路径。（D02-new-029）
- **事实 3：** 模板变更与回归样例一起提交审查，旧版本保留可回滚。（D02-new-029）
- **事实 4：** 每季度按易变信息复查（工具版本/价格/API）更新模板，并记录修订原因。（D02-new-029）
- **事实 5：** 模板使用率与失败率纳入评估，低效模板定期淘汰。（D02-new-029）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D02-new-029）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D02-new-029）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D02-new-029）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D02-new-029）
- **事实 10：** 种子 4831 示例：帧长 39 B、CRC16=0x732F、RSSI -86 dBm、退避 2 s、输入约 951 token/输出约 151 token（示例单价折算 USD 0.000467）（D02-new-029）

## 问题背景与适用边界：模板库与版本管理——面向LwIP…（D02-new-029）

对「模板库与版本管理——面向LwIP/TCP的上下文与提示设计」而言（D02-new-029），最省时间的顺序是先核对 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，再按模板库与版本管理执行并保留 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出。（记录 S4831-7984/1） 若日志或抓包与预期不符，先复核 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 与版本信息，再调整假设（D02-new-029）。（记录 S4831-7984/2）

本页证据要求写明：典型故障现象：recv 长期返回 0 或 EAGAIN，并据此记录 S4831-7984。对 D02-new-029 的验收而言，日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000；核对通过后登记 S4831-7984。工作底稿里应保留这一条：日志样例：E (16200) lwip: mem_malloc: could not allocate pbuf（D02-new-029 / S4831-7984）（补充：见「模板库与版本管理——面向LwIP/TCP的上下文与提示设计」）。

结合模板库与版本管理，模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token；若与预期不符，按 S4831-7984 回到原始证据定位（D02-new-029）。从风险控制角度，LwIP pbuf/socket 池配置过小或泄漏；在 D02-new-029 中把它写成失败注入或回归用例（S4831-7984）。示例值核对行（D02-new-029 / S4831-7984）：39 B、CRC16=0x732F、-86 dBm、退避 2 s、token 951/151、费用 USD 0.000467（补充：见「模板库与版本管理——面向LwIP/TCP的上下文与提示设计」）。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「模板库与版本管理——面向LwIP/TCP的上下文与提示设计」）。（记录 S4831-7984/3） 本页算例/预算口径：种子 4831 示例：帧长 39 B、CRC16=0x732F、RSSI -86 dBm、退避 2 s、输入约 951 token/输出约 151 token（示例单价折算 USD 0.000467）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S4831-7984/4）

在 D02-new-029 的证据表中补一行：把验证有效的提示词/检查表沉淀为模板并编号（编号 S4831-7984）。针对模板库与版本管理的落地：配 2 个正例与 1 个反例作为模板测试；把 D02-new-029 的判定结果写入 S4831-7984。复核 D02-new-029 时逐字确认：模板库按任务类型（配网/抓包/OTA/代码审查）组织，每个模板带版本号、适用 SDK/模型版本与更新日期。（D02-new-029）（S4831-7984）。示例值核对行（D02-new-029 / S4831-7984）：39 B、CRC16=0x732F、-86 dBm、退避 2 s、token 951/151、费用 USD 0.000467（补充：见「模板库与版本管理——面向LwIP/TCP的上下文与提示设计」）。

「模板库与版本管理——面向LwIP/TCP的上下文与提示设计」是 D02-new-029 的核心记录：对象 LwIP/TCP 协议栈与 Socket 排错，方法模板库与版本管理，所有数值均标注来源/测试条件，种子 4831 示例：帧长 39 B、CRC16=0x732F、RSSI -86 dBm、退避 2 s、输入约 951 token/输出约 151 token（示例单价折算 USD 0.000467）。（记录 S4831-7984/5） 对 D02-new-029 的预算口径（S4831-7984）：输入 951 token、输出 151 token、折算 USD 0.000467；伴随 0x732F/39 B/-86 dBm/2 s 的复算参数。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 LwIP/TCP 协议栈与 Socket 排错故障先读本页清单避免重复踩坑（补充：见「模板库与版本管理——面向LwIP/TCP的上下文与提示设计」）。（记录 S4831-7984/6）

在 D02-new-029 的核查（编号 S4831-7984）中，模板变更与回归样例一起提交审查，旧版本保留可回滚。（D02-new-029）。结合模板库与版本管理，模板使用率与失败率纳入评估，低效模板定期淘汰。（D02-new-029）；若与预期不符，按 S4831-7984 回到原始证据定位（D02-new-029）。复核清单第 D02-new-029 项：TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D02-new-029）（编号 S4831-7984）。

## 交付要点（8 条）（D02-new-029）

1. **范围与完成定义。** 「模板库与版本管理——面向LwIP/TCP的上下文与提示设计」的第一约束是边界：对象 LwIP/TCP 协议栈与 Socket 排错，方法模板库与版本管理，禁止把示例值当实测，任何范围外优化另立任务。记录 D02-new-029：对象 LwIP/TCP 协议栈与 Socket 排错，方法模板库与版本管理，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 把 lwIP 2.1.x 官方文档的适用版本、章节与本地 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 template-lib-lwip-tcp，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 4831 示例：帧长 39 B、CRC16=0x732F、RSSI -86 dBm、退避 2 s、输入约 951 token/输出约 151 token（示例单价折算 USD 0.000467）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 4831 示例：帧长 39 B、CRC16=0x732F、RSSI -86 dBm、退避 2 s、输入约 951 token/输出约 151 token（示例单价折算 USD 0.000467） 仅用于说明计算口径。核验口径 D02-new-029：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D02-new-029：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖把验证有效的提示词/检查表沉淀为模板并编号。与异常路径；保留 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D02-new-029）：把验证有效的提示词/检查表沉淀为模板并编号。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token；次级风险：未设置 recv/send 超时导致任务永久阻塞。两者都应写成反例/失败注入并加入回归集。反例记录（D02-new-029）：模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token；次级风险未设置 recv/send 超时导致任务永久阻塞。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D02-new-029）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D02-new-029）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D02-new-029）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与模板库与版本管理的路径改写后执行，输出与版本需保存到证据目录（记录 D02-new-029）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 4831 示例：帧长 39 B、CRC16=0x732F、RSSI -86 dBm、退避 2 s、输入约 951 token/输出约 151 token（示例单价折算 USD 0.000467）
sha256sum evidence_D02-new-029.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-new-029）

```yaml
task_id: D02-new-029
objective: "模板库与版本管理——面向LwIP/TCP的上下文与提示设计"
domain: "lwip-tcp"
method: "模板库与版本管理"
params: "IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "10% 丢包下重连/重试成功"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 风险与证据矩阵（D02-new-029）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「模板库与版本管理——面向LwIP/TCP的上下文与提…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「模板库与版本管理——面向LwIP/TCP的上下文与提…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「模板库与版本管理——面向LwIP/TCP的上下文与提…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「模板库与版本管理——面向LwIP/TCP的上下文与提…」核对：把验证有效的提示词/检查表沉淀为模板并编号。| 是否满足「把验证有效的提示词/检查表沉淀为模板并编号。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D02-new-029） |
| 检查维度 5 | 「模板库与版本管理——面向LwIP/TCP的上下文与提…」核对：抽取变量替换标记并写清必填项。| 是否满足「抽取变量替换标记并写清必填项。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D02-new-029） |

## 资源与成本口径（D02-new-029）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 951 token / 输出约 151 token | 按示例单价折算 USD 0.000467；种子 4831 示例：帧长 39 B、CRC16=0x732F、RSSI -86 dBm、退避 2 s、输入约 951 token/输出约 151 token（示例单价折算 USD 0.000467） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -86 dBm，帧长 39 B，CRC16=0x732F | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-new-029 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D02-new-029）

- **误区 1：** 把「模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-new-029）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D02-new-029）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D02-new-029）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D02-new-029）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未设置 recv/send 超时导致任务永久阻塞，必须保留失败输出与 diff（D02-new-029）。纠正：TCP 未处理部分读/写与 EAGAIN（记录 D02-new-029）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4831 示例：帧长 39 B、CRC16=0x732F、RSSI -86 dBm、退避 2 s、输入约 951 token/输出约 151 token（示例单价折算 USD 0.000467） 仅作口径说明，上板需仪器与环境记录（D02-new-029）。纠正：模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token（记录 D02-new-029）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-new-029）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D02-new-029）。

## 交付前自查（D02-new-029）

- [ ] 把验证有效的提示词/检查表沉淀为模板并编号。（D02-new-029）
- [ ] 抽取变量替换标记并写清必填项。（D02-new-029）
- [ ] 配 2 个正例与 1 个反例作为模板测试。（D02-new-029）
- [ ] 登记版本、适用范围与复查日期，纳入评审。（D02-new-029）
- [ ] 任务书含验收命令与禁止项（D02-new-029）
- [ ] 上下文先给路径/时间窗再看全文（D02-new-029）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D02-new-029）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D02-new-029）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-new-029）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-new-029）

## 相关页面（D02-new-029）

- 同模块关联：[r05-022-injection-isolation-ble-gatt.md](r05-022-injection-isolation-ble-gatt.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与核验日期（D02-new-029）

以下来源用于「模板库与版本管理——面向LwIP/TCP的上下文与提示设计」 口径核对（记录 D02-new-029），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-029）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-029）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-029）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-029）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-029）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-029）

---

**上一篇**：[MQTT 3.1.1/5 over TLS 联网与重连项目如何做模板库与版本管理](./r05-028-template-lib-mqtt-tls.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表](./r05-030-template-lib-packet-capture.md)
