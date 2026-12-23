---
title: "LwIP/TCP项目测试计划字段与判定表"
description: "为 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets）编写测试计划：字段测试范围与不在范围…（核验日期 2026-12-16）。"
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

# LwIP/TCP项目测试计划字段与判定表

「LwIP/TCP项目测试计划字段与判定表」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-new-025）。本页按测试计划组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值（补充：见「LwIP/TCP项目测试计划字段与判定表」）。」，核验日期 2026-12-16；算例口径种子 5452 示例：帧长 60 B、CRC16=0xA58C、RSSI -47 dBm、退避 4 s、输入约 1572 token/输出约 292 token（示例单价折算 USD 0.000822）。

## 输入与约束锚点：LwIP/TCP项目测试计划…（D03-new-025）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D03-new-025 |
| 主题焦点 | 为 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets… · 记录 D03-new-025 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D03-new-025 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D03-new-025 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D03-new-025 |
| 验收指标 | 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。· 记录 D03-new-025 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D03-new-025 |

## 现场速查卡：LwIP/TCP项目测试计划字段与判定表（D03-new-025）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D03-new-025） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5452 示例：帧长 60 B、CRC16=0xA58C、RSSI -47 dBm、退避 4 s、输入约 1572 token/输出约 292 token（示例单价折算 USD 0.000822） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-new-025 的版本、链接与复查周期 |

## 可核验事实清单（D03-new-025）

- **事实 1：** 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-new-025）
- **事实 2：** 弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss 5%、duplicate 1%、reorder 10%。（D03-new-025）
- **事实 3：** 网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-new-025）
- **事实 4：** 硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-new-025）
- **事实 5：** 退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-new-025）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D03-new-025）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D03-new-025）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D03-new-025）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D03-new-025）
- **事实 10：** 种子 5452 示例：帧长 60 B、CRC16=0xA58C、RSSI -47 dBm、退避 4 s、输入约 1572 token/输出约 292 token（示例单价折算 USD 0.000822）（D03-new-025）

## 对象拆解与边界：LwIP/TCP项目测试计划…（D03-new-025）

D03-new-025 把「LwIP/TCP项目测试计划字段与判定表」当作可验证工程：对象 LwIP/TCP 协议栈与 Socket 排错，方法测试计划，预算口径种子 5452 示例：帧长 60 B、CRC16=0xA58C、RSSI -47 dBm、退避 4 s、输入约 1572 token/输出约 292 token（示例单价折算 USD 0.000822）。（记录 S5452-1848/1） 若日志或抓包与预期不符，先复核 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 与版本信息，再调整假设（D03-new-025）。（记录 S5452-1848/2）

复核清单第 D03-new-025 项：硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现（编号 S5452-1848）。将填写测试计划字段并标注来源列为 D03-new-025 的必填证据（编号 S5452-1848）。围绕 D03-new-025，测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-new-025）；该条对应记录编号 S5452-1848。

在 LwIP/TCP 协议栈与 Socket 排错任务里，弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss 5%、duplicate 1%、reorder 10%。（D03-new-025），随后用 D03-new-025/S5452-1848 的记录对照预期。结合 LwIP/TCP 协议栈与 Socket 排错的现场条件，硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-new-025）；在 D03-new-025 中以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复验并登记 S5452-1848。本页 S5452-1848 复算样例：0xA58C（CRC16）、60 B 载荷、-47 dBm、4 s、1572/292 token、USD 0.000822，记录于 D03-new-025（补充：见「LwIP/TCP项目测试计划字段与判定表」）。

每条结论都对应 lwIP 2.1.x 官方文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D03-new-025）（补充：见「LwIP/TCP项目测试计划字段与判定表」）。（记录 S5452-1848/3） 最终交付包含：证据包、命令记录、种子 5452 示例：帧长 60 B、CRC16=0xA58C、RSSI -47 dBm、退避 4 s、输入约 1572 token/输出约 292 token（示例单价折算 USD 0.000822） 的预算说明、风险清单与验收签字。（记录 S5452-1848/4）

把以下内容写入 D03-new-025 的复现记录：IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D03-new-025）（S5452-1848）。把上述事实落到 LwIP/TCP 协议栈与 Socket 排错场景：recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时（补充：见「LwIP/TCP项目测试计划字段与判定表」）。（D03-new-025），最终以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出复核（D03-new-025 / S5452-1848）。现场记录要点：种子 5452 示例：帧长 60 B、CRC16=0xA58C、RSSI -47 dBm、退避 4 s、输入约 1572 token/输出约 292 token（示例单价折算 USD 0.000822）（D03-new-025）；填写时附上 D03-new-025 与编号 S5452-1848。本页 S5452-1848 复算样例：0xA58C（CRC16）、60 B 载荷、-47 dBm、4 s、1572/292 token、USD 0.000822，记录于 D03-new-025（补充：见「LwIP/TCP项目测试计划字段与判定表」）。

「LwIP/TCP项目测试计划字段与判定表」是 D03-new-025 的核心记录：对象 LwIP/TCP 协议栈与 Socket 排错，方法测试计划，所有数值均标注来源/测试条件，种子 5452 示例：帧长 60 B、CRC16=0xA58C、RSSI -47 dBm、退避 4 s、输入约 1572 token/输出约 292 token（示例单价折算 USD 0.000822）。（记录 S5452-1848/5） 对 D03-new-025 的预算口径（S5452-1848）：输入 1572 token、输出 292 token、折算 USD 0.000822；伴随 0xA58C/60 B/-47 dBm/4 s 的复算参数。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「LwIP/TCP项目测试计划字段与判定表」）。（记录 S5452-1848/6）

在 D03-new-025 的证据表中补一行：LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK（编号 S5452-1848）。另一条可核验信息：串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入；它决定 LwIP/TCP 协议栈与 Socket 排错的排错顺序与回退点（D03-new-025 / S5452-1848）。对 D03-new-025 的验收而言，典型故障现象：recv 长期返回 0 或 EAGAIN；核对通过后登记 S5452-1848。

## 关键结论与口径（8 条）（D03-new-025）

1. **范围与完成定义。** 「LwIP/TCP项目测试计划字段与判定表」的第一约束是边界：对象 LwIP/TCP 协议栈与 Socket 排错，方法测试计划，禁止把示例值当实测，任何范围外优化另立任务。记录 D03-new-025：对象 LwIP/TCP 协议栈与 Socket 排错，方法测试计划，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 把 lwIP 2.1.x 官方文档的适用版本、章节与本地 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 lwip-tcp-testplan，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 5452 示例：帧长 60 B、CRC16=0xA58C、RSSI -47 dBm、退避 4 s、输入约 1572 token/输出约 292 token（示例单价折算 USD 0.000822）。
3. **事实参数与口径。** 引用官方来源 lwIP 2.1.x 官方文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D03-new-025：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D03-new-025：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D03-new-025）：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：测试计划缺少可测字段或版本引用；次级风险：规格与测试/接口契约不一致。两者都应写成反例/失败注入并加入回归集。反例记录（D03-new-025）：测试计划缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D03-new-025）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D03-new-025）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D03-new-025）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与测试计划的路径改写后执行，输出与版本需保存到证据目录（记录 D03-new-025）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 5452 示例：帧长 60 B、CRC16=0xA58C、RSSI -47 dBm、退避 4 s、输入约 1572 token/输出约 292 token（示例单价折算 USD 0.000822）
sha256sum evidence_D03-new-025.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 测试计划字段模板（D03-new-025）

```yaml
- field: "测试范围与不在范围"
- field: "测试环境/硬件/仪器/版本"
- field: "测试类型（单元/集成/弱网/压力/安全）"
- field: "用例矩阵与优先级"
- field: "通过/退出标准"
- field: "缺陷跟踪与回归策略"
  source: "LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5…"
  acceptance: "10% 丢包下重连/重试成功"
  status: draft
```

## 检查维度对照（D03-new-025）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「LwIP/TCP项目测试计划字段与判定表」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「LwIP/TCP项目测试计划字段与判定表」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「LwIP/TCP项目测试计划字段与判定表」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「LwIP/TCP项目测试计划字段与判定表」核对：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈… | 是否满足「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D03-new-025） |
| 检查维度 5 | 「LwIP/TCP项目测试计划字段与判定表」核对：弱网测试用 tc netem 或衰减器设定明确参数：delay… | 是否满足「弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss… | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D03-new-025） |

## 资源与成本口径（D03-new-025）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1572 token / 输出约 292 token | 按示例单价折算 USD 0.000822；种子 5452 示例：帧长 60 B、CRC16=0xA58C、RSSI -47 dBm、退避 4 s、输入约 1572 token/输出约 292 token（示例单价折算 USD 0.000822） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -47 dBm，帧长 60 B，CRC16=0xA58C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-new-025 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D03-new-025）

- **误区 1：** 把「测试计划缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-new-025）。纠正：规格与测试/接口契约不一致（记录 D03-new-025）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D03-new-025）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D03-new-025）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-new-025）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D03-new-025）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5452 示例：帧长 60 B、CRC16=0xA58C、RSSI -47 dBm、退避 4 s、输入约 1572 token/输出约 292 token（示例单价折算 USD 0.000822） 仅作口径说明，上板需仪器与环境记录（D03-new-025）。纠正：测试计划缺少可测字段或版本引用（记录 D03-new-025）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-new-025）。纠正：规格与测试/接口契约不一致（记录 D03-new-025）。

## 交付前自查（D03-new-025）

- [ ] 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-new-025）
- [ ] 弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss 5%、duplicate 1%、reorder 10%。（D03-new-025）
- [ ] 网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-new-025）
- [ ] 硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-new-025）
- [ ] 退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-new-025）
- [ ] 字段带型号/版本/来源章节（D03-new-025）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D03-new-025）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D03-new-025）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-new-025）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-new-025）

## 相关页面（D03-new-025）

- 同模块关联：[r05-002-wifi-provision-adr.md](r05-002-wifi-provision-adr.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与访问日期（D03-new-025）

以下来源用于「LwIP/TCP项目测试计划字段与判定表」 口径核对（记录 D03-new-025），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-025）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-025）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-025）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-025）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-025）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-025）

---

**上一篇**：[从需求到证据：LwIP/TCP 验收标准](./r05-024-lwip-tcp-acceptance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi STA/AP 配网与断连产品需求文档 PRD：规格与验收——跨工具同](./r05-deepen-001-wifi-provision-prd-cross-tool.md)
