---
title: "深化：面向LwIP/TCP的修复验证与回归防复发全流程——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「面向LwIP/TCP的修复验证与回归防复发全流程」补充 LwIP/TCP 协议栈与 Socket 排错的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-060-fix-regression-lwip-tcp.md"
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向LwIP/TCP的修复验证与回归防复发全流程——抓包/串口命令审批与沙箱

「深化：面向LwIP/TCP的修复验证与回归防复发全流程——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-060）。本页按修复验证与回归防复发组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「保存修复前失败日志与基线指标（补充：见「深化：面向LwIP/TCP的修复验证与回归防复发全流程——抓包/串口命令审批与沙箱」）。」，核验日期 2026-12-16；算例口径种子 905 示例：帧长 73 B、CRC16=0x32B9、RSSI -65 dBm、退避 1 s、输入约 1225 token/输出约 545 token（示例单价折算 USD 0.001021）。

## 工程锚点表：深化：面向LwIP/TCP的修复验证与回…（D05-deepen-060）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D05-deepen-060 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「面向LwIP/TCP的修复验证与回归防复发全流程」补充 LwIP/TCP 协议栈与 Socket 排错的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-060 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D05-deepen-060 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D05-deepen-060 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D05-deepen-060 |
| 验收指标 | 保存修复前失败日志与基线指标。· 记录 D05-deepen-060 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D05-deepen-060 |

## 参数、时序与日志速查：深化：面向LwIP/TCP的修复验证与回归防…（D05-deepen-060）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D05-deepen-060） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 905 示例：帧长 73 B、CRC16=0x32B9、RSSI -65 dBm、退避 1 s、输入约 1225 token/输出约 545 token（示例单价折算 USD 0.001021） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-060 的版本、链接与复查周期 |

## 数据与来源事实（D05-deepen-060）

- **事实 1：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D05-deepen-060）
- **事实 2：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D05-deepen-060）
- **事实 3：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D05-deepen-060）
- **事实 4：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D05-deepen-060）
- **事实 5：** TCP_NODELAY 禁用 Nagle 算法可降低小包延迟；SO_RCVTIMEO 使用 struct timeval 设置接收超时。（D05-deepen-060）
- **事实 6：** 修复前必须先复现失败并保存日志，修复后在同一环境跑同一用例确认由失败变通过。（D05-deepen-060）
- **事实 7：** 改动遵循最小化：只改根因相关代码，不顺手重构无关模块，diff 可逐行解释。（D05-deepen-060）
- **事实 8：** 回归用例应加入自动化测试/CI，覆盖原始故障与至少两个相邻边界。（D05-deepen-060）
- **事实 9：** 验证通过需同时检查错误计数、内存/句柄、功耗或延迟等非功能指标未退化。（D05-deepen-060）
- **事实 10：** 种子 905 示例：帧长 73 B、CRC16=0x32B9、RSSI -65 dBm、退避 1 s、输入约 1225 token/输出约 545 token（示例单价折算 USD 0.001021）（D05-deepen-060）

## 工程边界与上下文：深化：面向LwIP/TCP的修复验证与回…（D05-deepen-060）

本页 D05-deepen-060 处理「深化：面向LwIP/TCP的修复验证与回归防复发全流程——抓包/串口命令审批与沙箱」，对象锁定为 LwIP/TCP 协议栈与 Socket 排错，方法以修复验证与回归防复发为主线，先固定种子 905 示例：帧长 73 B、CRC16=0x32B9、RSSI -65 dBm、退避 1 s、输入约 1225 token/输出约 545 token（示例单价折算 USD 0.001021）。（记录 S0905-0654/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S0905-0654/2）

现场记录要点：种子 905 示例：帧长 73 B、CRC16=0x32B9、RSSI -65 dBm、退避 1 s、输入约 1225 token/输出约 545 token（示例单价折算 USD 0.001021）（D05-deepen-060）；填写时附上 D05-deepen-060 与编号 S0905-0654。把以下内容写入 D05-deepen-060 的复现记录：LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK（S0905-0654）。现场核对项（D05-deepen-060）：串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入，同时保留 S0905-0654 的原始输出。

从风险控制角度，典型故障现象：connect 返回 -1 errno=11/ECONNREFUSED；在 D05-deepen-060 中把它写成失败注入或回归用例（S0905-0654）。面向 LwIP/TCP 协议栈与 Socket 排错的交叉验证：典型故障现象：大包发送卡住/半包解析错，与 S0905-0654 对应的日志/抓包时间窗一并归档（D05-deepen-060）。示例值核对行（D05-deepen-060 / S0905-0654）：73 B、CRC16=0x32B9、-65 dBm、退避 1 s、token 1225/545、费用 USD 0.001021。

操作时先读 lwIP 2.1.x 官方文档的版本与章节，再对照本地 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出；若结果不符，回到 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 检查配置差异（补充：见「深化：面向LwIP/TCP的修复验证与回归防复发全流程——抓包/串口命令审批与沙箱」）。（记录 S0905-0654/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S0905-0654/4）

记录 D05-deepen-060 的关键前提：日志样例：W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3；对应 S0905-0654 的证据文件。执行修复验证与回归防复发时注意：未设置 recv/send 超时导致任务永久阻塞；最终由 D05-deepen-060 的清单核验（S0905-0654）。在 D05-deepen-060 的核查（编号 S0905-0654）中，TCP 未处理部分读/写与 EAGAIN。对 D05-deepen-060 的预算口径（S0905-0654）：输入 1225 token、输出 545 token、折算 USD 0.001021；伴随 0x32B9/73 B/-65 dBm/1 s 的复算参数。

把「深化：面向LwIP/TCP的修复验证与回归防复发全流程——抓包/串口命令审批与沙箱」当作一次可复跑的小工程（D05-deepen-060）：对象 LwIP/TCP 协议栈与 Socket 排错，关键约束 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，并用修复验证与回归防复发固定变量。（记录 S0905-0654/5） 本页 S0905-0654 复算样例：0x32B9（CRC16）、73 B 载荷、-65 dBm、1 s、1225/545 token、USD 0.001021，记录于 D05-deepen-060。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：面向LwIP/TCP的修复验证与回归防复发全流程——抓包/串口命令审批与沙箱」）。（记录 S0905-0654/6）

在 D05-deepen-060 的证据表中补一行：保存修复前失败日志与基线指标（编号 S0905-0654）。在 LwIP/TCP 协议栈与 Socket 排错任务里，运行复现脚本 + 回归套件 + 压力/弱网测试，随后用 D05-deepen-060/S0905-0654 的记录对照预期。将 IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440（补充：见「深化：面向LwIP/TCP的修复验证与回归防复发全流程——抓包/串口命令审批与沙箱」）。（D05-deepen-060） 列为 D05-deepen-060 的必填证据（编号 S0905-0654）。

## 实践要点速览（8 条）（D05-deepen-060）

1. **范围与完成定义。** 处理「深化：面向LwIP/TCP的修复验证与回归防复发全流程——抓包/串口命令审批与沙箱」时先固定完成定义：以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复跑并满足「保存修复前失败日志与基线指标。」，改动范围限定在 LwIP/TCP 协议栈与 Socket 排错，不顺手修改无关模块。记录 D05-deepen-060：对象 LwIP/TCP 协议栈与 Socket 排错，方法修复验证与回归防复发，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 fix-regression-lwip-tcp-capture-perm，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 905 示例：帧长 73 B、CRC16=0x32B9、RSSI -65 dBm、退避 1 s、输入约 1225 token/输出约 545 token（示例单价折算 USD 0.001021）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 905 示例：帧长 73 B、CRC16=0x32B9、RSSI -65 dBm、退避 1 s、输入约 1225 token/输出约 545 token（示例单价折算 USD 0.001021） 仅用于说明计算口径。核验口径 D05-deepen-060：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-deepen-060：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖保存修复前失败日志与基线指标。与异常路径；保留 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-060）：保存修复前失败日志与基线指标。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-deepen-060）：未设置 recv/send 超时导致任务永久阻塞；次级风险 LwIP pbuf/socket 池配置过小或泄漏。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-deepen-060）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-deepen-060）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-deepen-060）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与修复验证与回归防复发的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-060）（补充：见「深化：面向LwIP/TCP的修复验证与回归防复发全流程——抓包/串口命令审批与沙箱」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
idf.py menuconfig  # Component config -> LWIP
# 修复验证与回归防复发 记录：保存修复前失败日志与基线指标。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 905 示例：帧长 73 B、CRC16=0x32B9、RSSI -65 dBm、退避 1 s、输入约 1225 token/输出约 545 token（示例单价折算 USD 0.001021）
sha256sum evidence_D05-deepen-060.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-060）

```text
# 观测点：串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入
# 假设 1：未设置 recv/send 超时导致任务永久阻塞
# 假设 2：LwIP pbuf/socket 池配置过小或泄漏
# 预期日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000
# 注入/回退：tc netem loss 10% → 采集证据 → 恢复环境
# 判定：10% 丢包下重连/重试成功
# 方法要点：保存修复前失败日志与基线指标。；实施最小修复，逐行审查 diff 与副作用。
```

## 风险与证据矩阵（D05-deepen-060）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：面向LwIP/TCP的修复验证与回归防复发全流…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「深化：面向LwIP/TCP的修复验证与回归防复发全流…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「深化：面向LwIP/TCP的修复验证与回归防复发全流…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「深化：面向LwIP/TCP的修复验证与回归防复发全流…」核对：保存修复前失败日志与基线指标。| 是否满足「保存修复前失败日志与基线指标。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D05-deepen-060） |
| 检查维度 5 | 「深化：面向LwIP/TCP的修复验证与回归防复发全流…」核对：实施最小修复，逐行审查 diff 与副作用。| 是否满足「实施最小修复，逐行审查 diff 与副作用。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D05-deepen-060） |

## 预算与权限边界表（D05-deepen-060）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1225 token / 输出约 545 token | 按示例单价折算 USD 0.001021；种子 905 示例：帧长 73 B、CRC16=0x32B9、RSSI -65 dBm、退避 1 s、输入约 1225 token/输出约 545 token（示例单价折算 USD 0.001021） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -65 dBm，帧长 73 B，CRC16=0x32B9 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-060 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-deepen-060）

- **误区 1：** 把「未设置 recv/send 超时导致任务永久阻塞」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-060）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D05-deepen-060）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D05-deepen-060）。纠正：TCP 未处理部分读/写与 EAGAIN（记录 D05-deepen-060）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 LwIP pbuf/socket 池配置过小或泄漏，必须保留失败输出与 diff（D05-deepen-060）。纠正：只验证成功路径不跑回归；改了配置未同步文档；临时绕过未登记导致复发（记录 D05-deepen-060）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 905 示例：帧长 73 B、CRC16=0x32B9、RSSI -65 dBm、退避 1 s、输入约 1225 token/输出约 545 token（示例单价折算 USD 0.001021） 仅作口径说明，上板需仪器与环境记录（D05-deepen-060）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D05-deepen-060）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-060）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D05-deepen-060）。

## 验收核对表（D05-deepen-060）

- [ ] 保存修复前失败日志与基线指标。（D05-deepen-060）
- [ ] 实施最小修复，逐行审查 diff 与副作用。（D05-deepen-060）
- [ ] 运行复现脚本 + 回归套件 + 压力/弱网测试。（D05-deepen-060）
- [ ] 记录根因、修复与复查日期，更新知识库与检查清单。（D05-deepen-060）
- [ ] 10% 丢包下重连/重试成功（D05-deepen-060）
- [ ] 任意分片下协议解析 100% 通过（D05-deepen-060）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-060）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D05-deepen-060）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-060）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-060）

## 延伸阅读（D05-deepen-060）

- 基础页：[r05-060-fix-regression-lwip-tcp.md](r05-060-fix-regression-lwip-tcp.md)
- 同模块关联：[r05-deepen-035-hypothesis-loop-coap-thread-egress-offline.md](r05-deepen-035-hypothesis-loop-coap-thread-egress-offline.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-deepen-060）

以下来源用于「深化：面向LwIP/TCP的修复验证与回归防复发全流程——抓包…」 口径核对（记录 D05-deepen-060），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-060）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-060）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-060）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-060）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-060）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-060）

---

**上一篇**：[LwIP/TCP 协议栈与 Socket 排错寄存器/配置差异对比：证据、命令与回归—](./r05-deepen-059-register-diff-lwip-tcp-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战—](./r05-deepen-061-min-repro-packet-capture-mcp-perm.md)
