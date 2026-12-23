---
title: "深化：LwIP/TCP 协议栈与 Socket 排错 Core Dump 与回溯分析：证据、命令与回归——版本升级回归"
description: "版本升级回归：围绕「LwIP/TCP 协议栈与 Socket 排错 Core Dump 与回溯分析：证据、命令与回归」补充 LwIP/TCP 协议栈与 Socket 排错的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-053-core-dump-lwip-tcp.md"
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LwIP/TCP 协议栈与 Socket 排错 Core Dump 与回溯分析：证据、命令与回归——版本升级回归

「深化：LwIP/TCP 协议栈与 Socket 排错 Core Dump 与回溯分析：证据、命令与回归——版本升级回归」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-053）。本页按 Core Dump 与回溯分析组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错 Core Dump 与回溯分析：证据、命令与回归——版本升级回归」）。」，核验日期 2026-12-16；算例口径种子 226 示例：帧长 114 B、CRC16=0x6E42、RSSI -46 dBm、退避 2 s、输入约 546 token/输出约 346 token（示例单价折算 USD 0.000579）。

## 本页信息卡：深化：LwIP/TCP 协议栈与…（D05-deepen-053）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D05-deepen-053 |
| 主题焦点 | 版本升级回归：围绕「LwIP/TCP 协议栈与 Socket 排错 Core Dump 与回溯分析：证据、命令与回归」补充 LwIP/TCP 协议栈与 Socket 排错的失败假设复盘、跨工具对照、弱网… · 记录 D05-deepen-053 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D05-deepen-053 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D05-deepen-053 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D05-deepen-053 |
| 验收指标 | 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。· 记录 D05-deepen-053 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D05-deepen-053 |

## 寄存器与命令速查：深化：LwIP/TCP 协议栈与…（D05-deepen-053）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D05-deepen-053） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 226 示例：帧长 114 B、CRC16=0x6E42、RSSI -46 dBm、退避 2 s、输入约 546 token/输出约 346 token（示例单价折算 USD 0.000579） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-053 的版本、链接与复查周期 |

## 事实与参数记录（D05-deepen-053）

- **事实 1：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D05-deepen-053）
- **事实 2：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D05-deepen-053）
- **事实 3：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D05-deepen-053）
- **事实 4：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D05-deepen-053）
- **事实 5：** TCP_NODELAY 禁用 Nagle 算法可降低小包延迟；SO_RCVTIMEO 使用 struct timeval 设置接收超时。（D05-deepen-053）
- **事实 6：** ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-deepen-053）
- **事实 7：** espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-deepen-053）
- **事实 8：** Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-deepen-053）
- **事实 9：** addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-deepen-053）
- **事实 10：** 种子 226 示例：帧长 114 B、CRC16=0x6E42、RSSI -46 dBm、退避 2 s、输入约 546 token/输出约 346 token（示例单价折算 USD 0.000579）（D05-deepen-053）

## 工程边界与上下文：深化：LwIP/TCP 协议栈与…（D05-deepen-053）

「深化：LwIP/TCP 协议栈与 Socket 排错 Core Dump 与回溯分析：证据…」是 D05-deepen-053 的核心记录：对象 LwIP/TCP 协议栈与 Socket 排错，方法 Core Dump 与回溯分析，所有数值均标注来源/测试条件，种子 226 示例：帧长 114 B、CRC16=0x6E42、RSSI -46 dBm、退避 2 s、输入约 546 token/输出约 346 token（示例单价折算 USD 0.000579）。（记录 S0226-6872/1） 事实依据来自 lwIP 2.1.x 官方文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…。（记录 S0226-6872/2）

把以下内容写入 D05-deepen-053 的复现记录：recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D05-deepen-053）（S0226-6872）。记录 D05-deepen-053 的关键前提：TCP_NODELAY 禁用 Nagle 算法可降低小包延迟；SO_RCVTIMEO 使用 struct timeval 设置接收超时。（D05-deepen-053）；对应 S0226-6872 的证据文件。具体到 D05-deepen-053：espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-deepen-053）。

在执行记录中补充：Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-deepen-053），并由 D05-deepen-053 的验收清单核对（S0226-6872）。从风险控制角度，种子 226 示例：帧长 114 B、CRC16=0x6E42、RSSI -46 dBm、退避 2 s、输入约 546 token/输出约 346 token（示例单价折算 USD 0.000579）（D05-deepen-053）；在 D05-deepen-053 中把它写成失败注入或回归用例（S0226-6872）。对 D05-deepen-053 的预算口径（S0226-6872）：输入 546 token、输出 346 token、折算 USD 0.000579；伴随 0x6E42/114 B/-46 dBm/2 s 的复算参数。

如果 lwIP 2.1.x 官方文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错 Core Dump 与回溯分析：证据、命令与回归——版本升级回归」）。（记录 S0226-6872/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S0226-6872/4）

围绕 D05-deepen-053，LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK；该条对应记录编号 S0226-6872。结合 Core Dump 与回溯分析，串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入；若与预期不符，按 S0226-6872 回到原始证据定位（D05-deepen-053）。对 D05-deepen-053 的验收而言，典型故障现象：recv 长期返回 0 或 EAGAIN；核对通过后登记 S0226-6872。本页 S0226-6872 复算样例：0x6E42（CRC16）、114 B 载荷、-46 dBm、2 s、546/346 token、USD 0.000579，记录于 D05-deepen-053。

本页 D05-deepen-053 处理「深化：LwIP/TCP 协议栈与 Socket 排错 Core Dump 与回溯分析：证据…」，对象锁定为 LwIP/TCP 协议栈与 Socket 排错，方法以 Core Dump 与回溯分析为主线，先固定种子 226 示例：帧长 114 B、CRC16=0x6E42、RSSI -46 dBm、退避 2 s、输入约 546 token/输出约 346 token（示例单价折算 USD 0.000579）。（记录 S0226-6872/5） 本页 S0226-6872 复算样例：0x6E42（CRC16）、114 B 载荷、-46 dBm、2 s、546/346 token、USD 0.000579，记录于 D05-deepen-053。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错 Core Dump 与回溯分析：证据、命令与回归——版本升级回归」）。（记录 S0226-6872/6）

检查 D05-deepen-053 时不要漏掉：日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000；把它对应到编号 S0226-6872 的命令输出。面向 LwIP/TCP 协议栈与 Socket 排错，日志样例：E (16200) lwip: mem_malloc: could not allocate pbuf；若偏差超阈值，按 D05-deepen-053 的步骤回退（S0226-6872）。记录 D05-deepen-053 的关键前提：LwIP pbuf/socket 池配置过小或泄漏；对应 S0226-6872 的证据文件。

## 关键要点（8 条）（D05-deepen-053）

1. **范围与完成定义。** 「深化：LwIP/TCP 协议栈与 Socket 排错 Core Dump 与回溯分析：证据…」的第一约束是边界：对象 LwIP/TCP 协议栈与 Socket 排错，方法 Core Dump 与回溯分析，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-053：对象 LwIP/TCP 协议栈与 Socket 排错，方法 Core Dump 与回溯分析，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 core-dump-lwip-tcp-upgrade-regression，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 226 示例：帧长 114 B、CRC16=0x6E42、RSSI -46 dBm、退避 2 s、输入约 546 token/输出约 346 token（示例单价折算 USD 0.000579）。
3. **事实参数与口径。** 引用官方来源 lwIP 2.1.x 官方文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-053：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-deepen-053：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。与异常路径；保留 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-053）：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-deepen-053）：未设置 recv/send 超时导致任务永久阻塞；次级风险 LwIP pbuf/socket 池配置过小或泄漏。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 226 示例：帧长 114 B、CRC16=0x6E42、RSSI -46 dBm、退避 2 s、输入约 546 token/输出约 346 token（示例单价折算 USD 0.000579） 记录。边界记录（D05-deepen-053）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-053）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D05-deepen-053）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与 Core Dump 与回溯分析的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-053）（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错 Core Dump 与回溯分析：证据、命令与回归——版本升级回归」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
idf.py menuconfig  # Component config -> LWIP
# Core Dump 与回溯分析 记录：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 226 示例：帧长 114 B、CRC16=0x6E42、RSSI -46 dBm、退避 2 s、输入约 546 token/输出约 346 token（示例单价折算 USD 0.000579）
sha256sum evidence_D05-deepen-053.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-053）

```text
# 观测点：串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入
# 假设 1：未设置 recv/send 超时导致任务永久阻塞
# 假设 2：LwIP pbuf/socket 池配置过小或泄漏
# 预期日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000
# 注入/回退：tc netem loss 10% → 采集证据 → 恢复环境
# 判定：10% 丢包下重连/重试成功
# 方法要点：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。
```

## 判定矩阵与证据（D05-deepen-053）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：LwIP/TCP 协议栈与 Socket 排错…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「深化：LwIP/TCP 协议栈与 Socket 排错…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「深化：LwIP/TCP 协议栈与 Socket 排错…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「深化：LwIP/TCP 协议栈与 Socket 排错…」核对：复现故障并保存完整日志与 coredump（flash 读取或… | 是否满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）… | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D05-deepen-053） |
| 检查维度 5 | 「深化：LwIP/TCP 协议栈与 Socket 排错…」核对：确认 ELF 与固件版本哈希一致，运行 espcoredump… | 是否满足「确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D05-deepen-053） |

## 成本与时间口径（D05-deepen-053）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 546 token / 输出约 346 token | 按示例单价折算 USD 0.000579；种子 226 示例：帧长 114 B、CRC16=0x6E42、RSSI -46 dBm、退避 2 s、输入约 546 token/输出约 346 token（示例单价折算 USD 0.000579） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -46 dBm，帧长 114 B，CRC16=0x6E42 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-053 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-deepen-053）

- **误区 1：** 把「未设置 recv/send 超时导致任务永久阻塞」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-053）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D05-deepen-053）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D05-deepen-053）。纠正：TCP 未处理部分读/写与 EAGAIN（记录 D05-deepen-053）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 LwIP pbuf/socket 池配置过小或泄漏，必须保留失败输出与 diff（D05-deepen-053）。纠正：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（记录 D05-deepen-053）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 226 示例：帧长 114 B、CRC16=0x6E42、RSSI -46 dBm、退避 2 s、输入约 546 token/输出约 346 token（示例单价折算 USD 0.000579） 仅作口径说明，上板需仪器与环境记录（D05-deepen-053）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D05-deepen-053）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-053）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D05-deepen-053）。

## 核对清单（D05-deepen-053）

- [ ] 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。（D05-deepen-053）
- [ ] 确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。（D05-deepen-053）
- [ ] 检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问。（D05-deepen-053）
- [ ] 修复后用同一压力用例回归并确认不再产生新的 coredump。（D05-deepen-053）
- [ ] 10% 丢包下重连/重试成功（D05-deepen-053）
- [ ] 任意分片下协议解析 100% 通过（D05-deepen-053）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-053）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D05-deepen-053）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-053）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-053）

## 相关页面（D05-deepen-053）

- 基础页：[r05-053-core-dump-lwip-tcp.md](r05-053-core-dump-lwip-tcp.md)
- 同模块关联：[r05-deepen-014-git-bisect-ble-gatt-routing-context.md](r05-deepen-014-git-bisect-ble-gatt-routing-context.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-deepen-053）

以下来源用于「深化：LwIP/TCP 协议栈与 Socket 排错 Core…」 口径核对（记录 D05-deepen-053），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-053）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-053）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-053）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-053）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-053）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-053）

---

**上一篇**：[AI 辅助调试——LwIP/TCP 协议栈与 Socket 排错×日志分级与断点调试——审](./r05-deepen-052-logs-breakpoints-lwip-tcp-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向LwIP/TCP的Git Bisect 二分定位全流程——跨工具同任务对照](./r05-deepen-054-git-bisect-lwip-tcp-cross-tool.md)
