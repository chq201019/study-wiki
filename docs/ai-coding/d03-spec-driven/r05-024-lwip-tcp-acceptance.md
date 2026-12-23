---
title: "从需求到证据：LwIP/TCP 验收标准"
description: "为 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets）编写验收标准：字段验收项编号与关联需求…（核验日期 2026-12-16）。"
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

# 从需求到证据：LwIP/TCP 验收标准

「从需求到证据：LwIP/TCP 验收标准」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-new-024）。本页按验收标准组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词（补充：见「从需求到证据：LwIP/TCP 验收标准」）。」，核验日期 2026-12-16；算例口径种子 5355 示例：帧长 83 B、CRC16=0x897B、RSSI -60 dBm、退避 1 s、输入约 1475 token/输出约 195 token（示例单价折算 USD 0.000677）。

## 工程锚点表：从需求到证据：LwIP/TCP 验收标准（D03-new-024）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D03-new-024 |
| 主题焦点 | 为 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets… · 记录 D03-new-024 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D03-new-024 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D03-new-024 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D03-new-024 |
| 验收指标 | 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。· 记录 D03-new-024 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D03-new-024 |

## 故障现象与参数对照：从需求到证据：LwIP/TCP 验收标准（D03-new-024）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D03-new-024） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5355 示例：帧长 83 B、CRC16=0x897B、RSSI -60 dBm、退避 1 s、输入约 1475 token/输出约 195 token（示例单价折算 USD 0.000677） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-new-024 的版本、链接与复查周期 |

## 数据与来源事实（D03-new-024）

- **事实 1：** 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。（D03-new-024）
- **事实 2：** 每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则。（D03-new-024）
- **事实 3：** 网络类验收必须包含负面测试：错误密码 CONNACK 0x05、证书过期、断网 30 s 重连。（D03-new-024）
- **事实 4：** 量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。（D03-new-024）
- **事实 5：** 验收证据保存命令、版本、原始输出与时间戳，失败项不勾选。（D03-new-024）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D03-new-024）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D03-new-024）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D03-new-024）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D03-new-024）
- **事实 10：** 种子 5355 示例：帧长 83 B、CRC16=0x897B、RSSI -60 dBm、退避 1 s、输入约 1475 token/输出约 195 token（示例单价折算 USD 0.000677）（D03-new-024）

## 适用场景与风险边界：从需求到证据：LwIP/TCP 验收标准（D03-new-024）

「从需求到证据：LwIP/TCP 验收标准」是 D03-new-024 的核心记录：对象 LwIP/TCP 协议栈与 Socket 排错，方法验收标准，所有数值均标注来源/测试条件，种子 5355 示例：帧长 83 B、CRC16=0x897B、RSSI -60 dBm、退避 1 s、输入约 1475 token/输出约 195 token（示例单价折算 USD 0.000677）。（记录 S5355-8884/1） 把正常与异常现象都转为可判定条目，并保存到 LwIP/TCP 协议栈与 Socket 排错的证据目录；参数 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…。（记录 S5355-8884/2）

记录 D03-new-024 的关键前提：LwIP pbuf/socket 池配置过小或泄漏；对应 S5355-8884 的证据文件。围绕 D03-new-024，每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则；该条对应记录编号 S5355-8884。在 D03-new-024 的核查（编号 S5355-8884）中，量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。

结合验收标准，收集官方手册章节与现有实现；若与预期不符，按 S5355-8884 回到原始证据定位（D03-new-024）。从风险控制角度，评审并映射测试/验收证据；在 D03-new-024 中把它写成失败注入或回归用例（S5355-8884）。本页 S5355-8884 复算样例：0x897B（CRC16）、83 B 载荷、-60 dBm、1 s、1475/195 token、USD 0.000677，记录于 D03-new-024。

执行顺序采用单变量：先记录基线 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「从需求到证据：LwIP/TCP 验收标准」）。（记录 S5355-8884/3） 本页 D03-new-024 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S5355-8884/4）

工作底稿里应保留这一条：每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则。（D03-new-024）（D03-new-024 / S5355-8884）。在 LwIP/TCP 协议栈与 Socket 排错任务里，量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。（D03-new-024），随后用 D03-new-024/S5355-8884 的记录对照预期。工作底稿里应保留这一条：IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D03-new-024）（D03-new-024 / S5355-8884）。记录 D03-new-024/S5355-8884 的示例参数：83 B 帧、0x897B 校验、-60 dBm、1 s 退避、1475/195 token（USD 0.000677）。

把「从需求到证据：LwIP/TCP 验收标准」当作一次可复跑的小工程（D03-new-024）：对象 LwIP/TCP 协议栈与 Socket 排错，关键约束 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，并用验收标准固定变量。（记录 S5355-8884/5） 编号 S5355-8884（D03-new-024）的算例条件：CRC16=0x897B，帧长 83 B，信号 -60 dBm，重试退避 1 s，预算 1475+195 token（USD 0.000677）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「从需求到证据：LwIP/TCP 验收标准」）。（记录 S5355-8884/6）

本页证据要求写明：recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时（补充：见「从需求到证据：LwIP/TCP 验收标准」）。（D03-new-024），并据此记录 S5355-8884。从 LwIP/TCP 协议栈与 Socket 排错的观测点出发，种子 5355 示例：帧长 83 B、CRC16=0x897B、RSSI -60 dBm、退避 1 s、输入约 1475 token/输出约 195 token（示例单价折算 USD 0.000677）（D03-new-024）；D03-new-024 的复跑结果记入 S5355-8884。对 D03-new-024 的验收而言，LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK；核对通过后登记 S5355-8884。

## 交付要点（8 条）（D03-new-024）

1. **范围与完成定义。** 处理「从需求到证据：LwIP/TCP 验收标准」时先固定完成定义：以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复跑并满足「验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。」，改动范围限定在 LwIP/TCP 协议栈与 Socket 排错，不顺手修改无关模块。记录 D03-new-024：对象 LwIP/TCP 协议栈与 Socket 排错，方法验收标准，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 lwip-tcp-acceptance，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 5355 示例：帧长 83 B、CRC16=0x897B、RSSI -60 dBm、退避 1 s、输入约 1475 token/输出约 195 token（示例单价折算 USD 0.000677）。
3. **事实参数与口径。** 参数与寄存器以 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 为准，写清单位、位宽与条件（如 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…）；涉及写 1 清除/只读位需回读确认。核验口径 D03-new-024：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D03-new-024：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。与异常路径；保留 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D03-new-024）：验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：验收标准缺少可测字段或版本引用；次级风险：规格与测试/接口契约不一致。两者都应写成反例/失败注入并加入回归集。反例记录（D03-new-024）：验收标准缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D03-new-024）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D03-new-024）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D03-new-024）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与验收标准的路径改写后执行，输出与版本需保存到证据目录（记录 D03-new-024）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 5355 示例：帧长 83 B、CRC16=0x897B、RSSI -60 dBm、退避 1 s、输入约 1475 token/输出约 195 token（示例单价折算 USD 0.000677）
sha256sum evidence_D03-new-024.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 验收标准字段模板（D03-new-024）

```yaml
- field: "验收项编号与关联需求"
- field: "前置条件与环境"
- field: "操作步骤/命令"
- field: "期望结果（可观测）"
- field: "判定方式（自动/人工）"
- field: "证据与签字"
  source: "LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5…"
  acceptance: "10% 丢包下重连/重试成功"
  status: draft
```

## 记录与判定表（D03-new-024）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「从需求到证据：LwIP/TCP 验收标准」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「从需求到证据：LwIP/TCP 验收标准」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「从需求到证据：LwIP/TCP 验收标准」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「从需求到证据：LwIP/TCP 验收标准」核对：验收标准使用 Given-When-Then… | 是否满足「验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式…」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D03-new-024） |
| 检查维度 5 | 「从需求到证据：LwIP/TCP 验收标准」核对：每条验收项对应一条可执行命令：pytest 用例… | 是否满足「每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言…」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D03-new-024） |

## token/重试预算表（D03-new-024）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1475 token / 输出约 195 token | 按示例单价折算 USD 0.000677；种子 5355 示例：帧长 83 B、CRC16=0x897B、RSSI -60 dBm、退避 1 s、输入约 1475 token/输出约 195 token（示例单价折算 USD 0.000677） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -60 dBm，帧长 83 B，CRC16=0x897B | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-new-024 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D03-new-024）

- **误区 1：** 把「验收标准缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-new-024）。纠正：规格与测试/接口契约不一致（记录 D03-new-024）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D03-new-024）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D03-new-024）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-new-024）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D03-new-024）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5355 示例：帧长 83 B、CRC16=0x897B、RSSI -60 dBm、退避 1 s、输入约 1475 token/输出约 195 token（示例单价折算 USD 0.000677） 仅作口径说明，上板需仪器与环境记录（D03-new-024）。纠正：验收标准缺少可测字段或版本引用（记录 D03-new-024）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-new-024）。纠正：规格与测试/接口契约不一致（记录 D03-new-024）。

## 验收检查清单（D03-new-024）

- [ ] 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。（D03-new-024）
- [ ] 每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则。（D03-new-024）
- [ ] 网络类验收必须包含负面测试：错误密码 CONNACK 0x05、证书过期、断网 30 s 重连。（D03-new-024）
- [ ] 量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。（D03-new-024）
- [ ] 验收证据保存命令、版本、原始输出与时间戳，失败项不勾选。（D03-new-024）
- [ ] 字段带型号/版本/来源章节（D03-new-024）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D03-new-024）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D03-new-024）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-new-024）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-new-024）

## 延伸阅读（D03-new-024）

- 同模块关联：[r05-023-lwip-tcp-contract.md](r05-023-lwip-tcp-contract.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与访问日期（D03-new-024）

以下来源用于「从需求到证据：LwIP/TCP 验收标准」 口径核对（记录 D03-new-024），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-024）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-024）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-024）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-024）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-024）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-024）

---

**上一篇**：[LwIP/TCP 协议栈与 Socket 排错接口契约撰写指南](./r05-023-lwip-tcp-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LwIP/TCP项目测试计划字段与判定表](./r05-025-lwip-tcp-testplan.md)
