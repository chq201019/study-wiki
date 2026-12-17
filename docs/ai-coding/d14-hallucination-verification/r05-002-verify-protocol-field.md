---
title: "LwIP/TCP 协议栈与 Socket 排错场景下的协议字段核验"
description: "核验 MQTT/CoAP/BLE/TCP 等报文字段位置、取值与语义；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) /…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r05", "幻觉与事实核验", "新写", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
round: R05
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

# LwIP/TCP 协议栈与 Socket 排错场景下的协议字段核验

「LwIP/TCP 协议栈与 Socket 排错场景下的协议字段核验」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-new-002）。 本页按 协议字段核验 组织：验收命令为 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1' -V | head -40`，通过标准为「字段定义有规范条款」，核验日期 2026-12-16；算例口径 种子 4347 示例：帧长 35 B、CRC16=0x608B、RSSI -42 dBm、退避 4 s、输入约 467 token/输出约 147 token（示例单价折算 USD 0.000316）。

## 场景事实卡：LwIP/TCP 协议栈与 Socket…（D14-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D14-new-002 |
| 主题焦点 | 核验 MQTT/CoAP/BLE/TCP 等报文字段位置、取值与语义；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) /… · 记录 D14-new-002 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D14-new-002 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D14-new-002 |
| 主验证命令 | `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1' -V \| head -40` · 记录 D14-new-002 |
| 验收指标 | 字段定义有规范条款 · 记录 D14-new-002 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D14-new-002 |

## 关键字段与命令速查表：LwIP/TCP 协议栈与 Socket…（D14-new-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D14-new-002） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4347 示例：帧长 35 B、CRC16=0x608B、RSSI -42 dBm、退避 4 s、输入约 467 token/输出约 147 token（示例单价折算 USD 0.000316） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-new-002 的版本、链接与复查周期 |

## 10 条具体事实（D14-new-002）

- **事实 1：** 核对字段所在层与字节序：位域从 MSB 还是 LSB 编号、网络字节序大端。（D14-new-002）
- **事实 2：** 用规范原文（RFC/OASIS/Core Spec）核对字段长度、合法取值与保留位。（D14-new-002）
- **事实 3：** 用真实抓包/编码脚本验证：构造报文→抓包解码→字段一致。（D14-new-002）
- **事实 4：** 区分版本：MQTT 3.1.1 与 5.0、BLE 4.x 与 5.x、CoAP RFC 7252 与扩展。（D14-new-002）
- **事实 5：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D14-new-002）
- **事实 6：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D14-new-002）
- **事实 7：** recv() 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D14-new-002）
- **事实 8：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D14-new-002）
- **事实 9：** 核验 MQTT/CoAP/BLE/TCP 等报文字段位置、取值与语义：本页采用 LwIP/TCP 协议栈与 Socket 排错 作为落地对象，示例值均标注条件（D14-new-002）
- **事实 10：** 种子 4347 示例：帧长 35 B、CRC16=0x608B、RSSI -42 dBm、退避 4 s、输入约 467 token/输出约 147 token（示例单价折算 USD 0.000316）（D14-new-002）

## 场景拆解与适用边界：LwIP/TCP 协议栈与 Socket…（D14-new-002）

阅读「LwIP/TCP 协议栈与 Socket 排错场景下的协议字段核验」（D14-new-002）前先确认 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，再按 协议字段核验 收集证据并运行 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1' -V | head -40`。（记录 S4347-0542/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S4347-0542/2）

对 D14-new-002 的验收而言，核对字段所在层与字节序：位域从 MSB 还是 LSB 编号、网络字节序大端。（D14-new-002）；核对通过后登记 S4347-0542。 现场核对项（D14-new-002）：用真实抓包/编码脚本验证：构造报文→抓包解码→字段一致。（D14-new-002），同时保留 S4347-0542 的原始输出。 记录 D14-new-002 的关键前提：IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D14-new-002）；对应 S4347-0542 的证据文件。

针对 协议字段核验 的落地：TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D14-new-002）；把 D14-new-002 的判定结果写入 S4347-0542。 从 LwIP/TCP 协议栈与 Socket 排错 的观测点出发，LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D14-new-002）；D14-new-002 的复跑结果记入 S4347-0542。 编号 S4347-0542（D14-new-002）的算例条件：CRC16=0x608B，帧长 35 B，信号 -42 dBm，重试退避 4 s，预算 467+147 token（USD 0.000316）。

操作时先读 lwIP 2.1.x 官方文档 的版本与章节，再对照本地 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1' -V | head -40` 输出；若结果不符，回到 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 检查配置差异（补充：见「LwIP/TCP 协议栈与 Socket 排错场景下的协议字段核验」）。（记录 S4347-0542/3） 本页算例/预算口径：种子 4347 示例：帧长 35 B、CRC16=0x608B、RSSI -42 dBm、退避 4 s、输入约 467 token/输出约 147 token（示例单价折算 USD 0.000316）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S4347-0542/4）

复核清单第 D14-new-002 项：种子 4347 示例：帧长 35 B、CRC16=0x608B、RSSI -42 dBm、退避 4 s、输入约 467 token/输出约 147 token（示例单价折算 USD 0.000316）（D14-new-002）（编号 S4347-0542）。 结合 协议字段核验，LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK；若与预期不符，按 S4347-0542 回到原始证据定位（D14-new-002）。 复核清单第 D14-new-002 项：串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入（编号 S4347-0542）。 本页 S4347-0542 复算样例：0x608B（CRC16）、35 B 载荷、-42 dBm、4 s、467/147 token、USD 0.000316，记录于 D14-new-002。

「LwIP/TCP 协议栈与 Socket 排错场景下的协议字段核验」是 D14-new-002 的核心记录：对象 LwIP/TCP 协议栈与 Socket 排错，方法 协议字段核验，所有数值均标注来源/测试条件，种子 4347 示例：帧长 35 B、CRC16=0x608B、RSSI -42 dBm、退避 4 s、输入约 467 token/输出约 147 token（示例单价折算 USD 0.000316）。（记录 S4347-0542/5） 示例值核对行（D14-new-002 / S4347-0542）：35 B、CRC16=0x608B、-42 dBm、退避 4 s、token 467/147、费用 USD 0.000316。 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「LwIP/TCP 协议栈与 Socket 排错场景下的协议字段核验」）。（记录 S4347-0542/6）

将 典型故障现象：recv 长期返回 0 或 EAGAIN 列为 D14-new-002 的必填证据（编号 S4347-0542）。 针对 协议字段核验 的落地：日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000；把 D14-new-002 的判定结果写入 S4347-0542。 工作底稿里应保留这一条：日志样例：E (16200) lwip: mem_malloc: could not allocate pbuf（D14-new-002 / S4347-0542）（补充：见「LwIP/TCP 协议栈与 Socket 排错场景下的协议字段核验」）。

## 关键要点（8 条）（D14-new-002）

1. **范围与完成定义。** 「LwIP/TCP 协议栈与 Socket 排错场景下的协议字段核验」的第一约束是边界：对象 LwIP/TCP 协议栈与 Socket 排错，方法 协议字段核验，禁止把示例值当实测，任何范围外优化另立任务。 记录 D14-new-002：对象 LwIP/TCP 协议栈与 Socket 排错，方法 协议字段核验，验收命令 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1' -V | head -40`。
2. **输入证据与上下文。** 把 lwIP 2.1.x 官方文档 的适用版本、章节与本地 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1' -V | head -40` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 verify-protocol-field，来源锚点 lwIP 2.1.x 官方文档，算例/预算 种子 4347 示例：帧长 35 B、CRC16=0x608B、RSSI -42 dBm、退避 4 s、输入约 467 token/输出约 147 token（示例单价折算 USD 0.000316）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 4347 示例：帧长 35 B、CRC16=0x608B、RSSI -42 dBm、退避 4 s、输入约 467 token/输出约 147 token（示例单价折算 USD 0.000316） 仅用于说明计算口径。 核验口径 D14-new-002：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D14-new-002：先执行 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1' -V | head -40` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 字段定义有规范条款 与异常路径；保留 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1' -V | head -40` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D14-new-002）：字段定义有规范条款；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D14-new-002）：位编号从 0/1 混淆；次级风险 把 MQTT5 属性用到 3.1.1。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 4347 示例：帧长 35 B、CRC16=0x608B、RSSI -42 dBm、退避 4 s、输入约 467 token/输出约 147 token（示例单价折算 USD 0.000316） 记录。 边界记录（D14-new-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1' -V | head -40` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D14-new-002）：下次重跑 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1' -V | head -40`，更新来源日期与遗留项清单。

## 可执行示例与模板（D14-new-002）

以下命令按 LwIP/TCP 协议栈与 Socket 排错 与 协议字段核验 的路径改写后执行，输出与版本需保存到证据目录（记录 D14-new-002）（补充：见「LwIP/TCP 协议栈与 Socket 排错场景下的协议字段核验」）。

```bash
tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1' -V | head -40
grep -n 'Remaining Length\|DUP\|QoS' mqtt-v3.1.1-os.html | head
python3 tools/mqtt_remlen.py 200
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
# 证据保存与校验：种子 4347 示例：帧长 35 B、CRC16=0x608B、RSSI -42 dBm、退避 4 s、输入约 467 token/输出约 147 token（示例单价折算 USD 0.000316）
sha256sum evidence_D14-new-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-new-002）

```json
{
  "topic": "verify-protocol-field",
  "domain": "lwip-tcp",
  "steps": [
    "让模型给出字段定义与规范条款。",
    "查规范原文核对。"
  ],
  "checks": [
    "字段定义有规范条款",
    "抓包解码一致",
    "版本明确"
  ],
  "source": "lwIP 2.1.x 官方文档",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D14-new-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「LwIP/TCP 协议栈与 Socket…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「LwIP/TCP 协议栈与 Socket…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「LwIP/TCP 协议栈与 Socket…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「LwIP/TCP 协议栈与 Socket…」核对：字段定义有规范条款 | 是否满足「字段定义有规范条款」 | 命令 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1'… | 通过 / 需复核（D14-new-002） |
| 检查维度 5 | 「LwIP/TCP 协议栈与 Socket…」核对：抓包解码一致 | 是否满足「抓包解码一致」 | 命令 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1'… | 通过 / 需复核（D14-new-002） |

## 资源与成本口径（D14-new-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 467 token / 输出约 147 token | 按示例单价折算 USD 0.000316；种子 4347 示例：帧长 35 B、CRC16=0x608B、RSSI -42 dBm、退避 4 s、输入约 467 token/输出约 147 token（示例单价折算 USD 0.000316） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -42 dBm，帧长 35 B，CRC16=0x608B | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-new-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D14-new-002）

- **误区 1：** 把「位编号从 0/1 混淆」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-new-002）。 纠正：把 MQTT5 属性用到 3.1.1（记录 D14-new-002）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档 的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错 匹配（D14-new-002）。 纠正：字段长度/字节序错误（记录 D14-new-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 把 MQTT5 属性用到 3.1.1，必须保留失败输出与 diff（D14-new-002）。 纠正：抓包与代码不一致未核对（记录 D14-new-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4347 示例：帧长 35 B、CRC16=0x608B、RSSI -42 dBm、退避 4 s、输入约 467 token/输出约 147 token（示例单价折算 USD 0.000316） 仅作口径说明，上板需仪器与环境记录（D14-new-002）。 纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D14-new-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-new-002）。 纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D14-new-002）。

## 交付前自查（D14-new-002）

- [ ] 字段定义有规范条款（D14-new-002）
- [ ] 抓包解码一致（D14-new-002）
- [ ] 版本明确（D14-new-002）
- [ ] 反例（错误编码）被识别（D14-new-002）
- [ ] 10% 丢包下重连/重试成功（D14-new-002）
- [ ] 任意分片下协议解析 100% 通过（D14-new-002）
- [ ] 已保存 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1' -V | head -40` 的原始输出、退出码与版本/日期（2026-12-16）（D14-new-002）
- [ ] 已核对 lwIP 2.1.x 官方文档 的适用版本/章节并标注来源（D14-new-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-new-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-new-002）

## 相关页面（D14-new-002）

- R05 配套深化页：[r05-deepen-002-verify-protocol-field-routing-context.md](r05-deepen-002-verify-protocol-field-routing-context.md)
- R05 原位补强原页：[r01-007-verification-version.md](r01-007-verification-version.md)
- 同模块关联：[r05-006-verify-datasheet-citation.md](r05-006-verify-datasheet-citation.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 来源与核验日期（D14-new-002）

以下来源用于「LwIP/TCP 协议栈与 Socket…」R05 口径核对（记录 D14-new-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「LwIP/TCP 协议栈与 Socket 排错场景下的协议字段核验」）。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-002）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-002）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-002）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-002）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-002）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-002）
