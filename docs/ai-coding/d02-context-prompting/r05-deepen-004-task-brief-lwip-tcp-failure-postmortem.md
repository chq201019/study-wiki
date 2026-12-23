---
title: "深化：LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘"
description: "失败案例复盘：围绕「LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套」补充 LwIP/TCP 协议栈与 Socket 排错的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-004-task-brief-lwip-tcp.md"
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘

「深化：LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-004）。本页按任务书五件套组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「写目标与完成定义（一条可执行验收命令）（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘」）。」，核验日期 2026-12-16；算例口径种子 2419 示例：帧长 27 B、CRC16=0xE383、RSSI -94 dBm、退避 16 s、输入约 1339 token/输出约 139 token（示例单价折算 USD 0.000568）。

## 对象、参数与验收锚点：深化：LwIP/TCP 协议栈与…（D02-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D02-deepen-004 |
| 主题焦点 | 失败案例复盘：围绕「LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套」补充 LwIP/TCP 协议栈与 Socket 排错的失败样例、裁剪前后 token 对比、反例与团队复用清单 · 记录 D02-deepen-004 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D02-deepen-004 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D02-deepen-004 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D02-deepen-004 |
| 验收指标 | 写目标与完成定义（一条可执行验收命令）。· 记录 D02-deepen-004 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D02-deepen-004 |

## 协议字段与现象速查：深化：LwIP/TCP 协议栈与…（D02-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D02-deepen-004） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2419 示例：帧长 27 B、CRC16=0xE383、RSSI -94 dBm、退避 16 s、输入约 1339 token/输出约 139 token（示例单价折算 USD 0.000568） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-004 的版本、链接与复查周期 |

## 具体事实（10 项）（D02-deepen-004）

- **事实 1：** 任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-deepen-004）
- **事实 2：** 目标必须写成可验证结果（测试通过/日志无错误/时延达标），禁止写「优化一下」这类不可验收目标。（D02-deepen-004）
- **事实 3：** 输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-deepen-004）
- **事实 4：** 事实参数写清单位、位宽、协议版本与来源章节，例如 MQTT 3.1.1 Keep Alive 60 s、2.4 GHz 信道 6。（D02-deepen-004）
- **事实 5：** 边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-deepen-004）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D02-deepen-004）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D02-deepen-004）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D02-deepen-004）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D02-deepen-004）
- **事实 10：** 种子 2419 示例：帧长 27 B、CRC16=0xE383、RSSI -94 dBm、退避 16 s、输入约 1339 token/输出约 139 token（示例单价折算 USD 0.000568）（D02-deepen-004）

## 问题背景与适用边界：深化：LwIP/TCP 协议栈与…（D02-deepen-004）

把「深化：LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘」当作一次可复跑的小工程（D02-deepen-004）：对象 LwIP/TCP 协议栈与 Socket 排错，关键约束 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，并用任务书五件套固定变量。（记录 S2419-5915/1） 团队复用时把本页的检查清单和模板放入 LwIP/TCP 协议栈与 Socket 排错的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S2419-5915/2）

对 D02-deepen-004 的验收而言，典型故障现象：大包发送卡住/半包解析错；核对通过后登记 S2419-5915。检查 D02-deepen-004 时不要漏掉：日志样例：W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3；把它对应到编号 S2419-5915 的命令输出。对 D02-deepen-004 的验收而言，任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；核对通过后登记 S2419-5915。

结合任务书五件套，未设置 recv/send 超时导致任务永久阻塞；若与预期不符，按 S2419-5915 回到原始证据定位（D02-deepen-004）。针对任务书五件套的落地：TCP 未处理部分读/写与 EAGAIN；把 D02-deepen-004 的判定结果写入 S2419-5915。本页 D02-deepen-004 的种子算例（S2419-5915）：帧长 27 B、CRC16=0xE383、RSSI -94 dBm、退避 16 s、输入约 1339 token/输出约 139 token（USD 0.000568）（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘」）。

关键参数包括 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，寄存器/协议字段涉及 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘」）。（记录 S2419-5915/3） 完成后把本页 D02-deepen-004 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S2419-5915/4）

将固定事实参数与来源，标注未知项列为 D02-deepen-004 的必填证据（编号 S2419-5915）。在执行记录中补充：任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-deepen-004），并由 D02-deepen-004 的验收清单核对（S2419-5915）。复核 D02-deepen-004 时逐字确认：输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-deepen-004）（S2419-5915）。本页 D02-deepen-004 的种子算例（S2419-5915）：帧长 27 B、CRC16=0xE383、RSSI -94 dBm、退避 16 s、输入约 1339 token/输出约 139 token（USD 0.000568）（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘」）。

页面 D02-deepen-004 面向需要交付结果的读者：核心是 LwIP/TCP 协议栈与 Socket 排错的任务书五件套，参数按 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 核对，种子 2419 示例：帧长 27 B、CRC16=0xE383、RSSI -94 dBm、退避 16 s、输入约 1339 token/输出约 139 token（示例单价折算 USD 0.000568）。（记录 S2419-5915/5） 本页 D02-deepen-004 的种子算例（S2419-5915）：帧长 27 B、CRC16=0xE383、RSSI -94 dBm、退避 16 s、输入约 1339 token/输出约 139 token（USD 0.000568）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘」）。（记录 S2419-5915/6）

检查 D02-deepen-004 时不要漏掉：边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-deepen-004）；把它对应到编号 S2419-5915 的命令输出。执行任务书五件套时注意：TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D02-deepen-004）；最终由 D02-deepen-004 的清单核验（S2419-5915）。在 D02-deepen-004 的证据表中补一行：LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D02-deepen-004）（编号 S2419-5915）。

## 落地步骤要点（8 条）（D02-deepen-004）

1. **范围与完成定义。** 「深化：LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘」的第一约束是边界：对象 LwIP/TCP 协议栈与 Socket 排错，方法任务书五件套，禁止把示例值当实测，任何范围外优化另立任务。记录 D02-deepen-004：对象 LwIP/TCP 协议栈与 Socket 排错，方法任务书五件套，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 lwIP 2.1.x 官方文档，噪声日志先裁剪并保留行号。本页输入标识 task-brief-lwip-tcp-failure-postmortem，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 2419 示例：帧长 27 B、CRC16=0xE383、RSSI -94 dBm、退避 16 s、输入约 1339 token/输出约 139 token（示例单价折算 USD 0.000568）。
3. **事实参数与口径。** 参数与寄存器以 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 为准，写清单位、位宽与条件（如 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…）；涉及写 1 清除/只读位需回读确认。核验口径 D02-deepen-004：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D02-deepen-004：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D02-deepen-004）：写目标与完成定义（一条可执行验收命令）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D02-deepen-004）：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；次级风险未设置 recv/send 超时导致任务永久阻塞。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2419 示例：帧长 27 B、CRC16=0xE383、RSSI -94 dBm、退避 16 s、输入约 1339 token/输出约 139 token（示例单价折算 USD 0.000568） 记录。边界记录（D02-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D02-deepen-004）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 可执行示例与模板（D02-deepen-004）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与任务书五件套的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-004）（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2419 示例：帧长 27 B、CRC16=0xE383、RSSI -94 dBm、退避 16 s、输入约 1339 token/输出约 139 token（示例单价折算 USD 0.000568）
sha256sum evidence_D02-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-004）

```yaml
task_id: D02-deepen-004
objective: "深化：LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘"
domain: "lwip-tcp"
method: "任务书五件套"
params: "IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "10% 丢包下重连/重试成功"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 判定矩阵与证据（D02-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：LwIP/TCP 协议栈与 Socket…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「深化：LwIP/TCP 协议栈与 Socket…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「深化：LwIP/TCP 协议栈与 Socket…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「深化：LwIP/TCP 协议栈与 Socket…」核对：写目标与完成定义（一条可执行验收命令）。| 是否满足「写目标与完成定义（一条可执行验收命令）。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D02-deepen-004） |
| 检查维度 5 | 「深化：LwIP/TCP 协议栈与 Socket…」核对：列出输入证据路径与版本。| 是否满足「列出输入证据路径与版本。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D02-deepen-004） |

## 预算与权限边界表（D02-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1339 token / 输出约 139 token | 按示例单价折算 USD 0.000568；种子 2419 示例：帧长 27 B、CRC16=0xE383、RSSI -94 dBm、退避 16 s、输入约 1339 token/输出约 139 token（示例单价折算 USD 0.000568） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -94 dBm，帧长 27 B，CRC16=0xE383 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D02-deepen-004）

- **误区 1：** 把「任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-004）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D02-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D02-deepen-004）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D02-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未设置 recv/send 超时导致任务永久阻塞，必须保留失败输出与 diff（D02-deepen-004）。纠正：TCP 未处理部分读/写与 EAGAIN（记录 D02-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2419 示例：帧长 27 B、CRC16=0xE383、RSSI -94 dBm、退避 16 s、输入约 1339 token/输出约 139 token（示例单价折算 USD 0.000568） 仅作口径说明，上板需仪器与环境记录（D02-deepen-004）。纠正：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改（记录 D02-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-004）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D02-deepen-004）。

## 交付前自查（D02-deepen-004）

- [ ] 写目标与完成定义（一条可执行验收命令）。（D02-deepen-004）
- [ ] 列出输入证据路径与版本。（D02-deepen-004）
- [ ] 固定事实参数与来源，标注未知项。（D02-deepen-004）
- [ ] 写清允许修改范围与验收/回滚标准。（D02-deepen-004）
- [ ] 任务书含验收命令与禁止项（D02-deepen-004）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-004）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D02-deepen-004）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D02-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-004）

## 相关页面（D02-deepen-004）

- 基础页：[r05-004-task-brief-lwip-tcp.md](r05-004-task-brief-lwip-tcp.md)
- 同模块关联：[r05-deepen-020-structured-output-packet-capture-egress-offline.md](r05-deepen-020-structured-output-packet-capture-egress-offline.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与访问日期（D02-deepen-004）

以下来源用于「深化：LwIP/TCP 协议栈与 Socket…」 口径核对（记录 D02-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘」）。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-004）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-004）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-004）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-004）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-004）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-004）

---

**上一篇**：[任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单——跨工](./r05-deepen-003-task-brief-mqtt-tls-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[任务书五件套——面向抓包分析的上下文与提示设计——弱网与并发压测](./r05-deepen-005-task-brief-packet-capture-weaknet-stress.md)
