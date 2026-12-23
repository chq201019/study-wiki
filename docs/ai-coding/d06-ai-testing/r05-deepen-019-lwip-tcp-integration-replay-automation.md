---
title: "深化：从用例到证据：LwIP/TCP 集成测试与抓包回放——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「从用例到证据：LwIP/TCP 集成测试与抓包回放」补边界/变异/弱网用例、稳定性复跑与证据归档（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r05-019-lwip-tcp-integration-replay.md"
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从用例到证据：LwIP/TCP 集成测试与抓包回放——自动化脚本与批处理

「深化：从用例到证据：LwIP/TCP 集成测试与抓包回放——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-deepen-019）。本页按集成测试与抓包回放组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚（补充：见「深化：从用例到证据：LwIP/TCP 集成测试与抓包回放——自动化脚本与批处理」）。」，核验日期 2026-12-16；算例口径种子 7910 示例：帧长 118 B、CRC16=0x1306、RSSI -85 dBm、退避 1 s、输入约 1230 token/输出约 350 token（示例单价折算 USD 0.000789）。

## 工程锚点表：深化：从用例到证据：LwIP/TCP…（D06-deepen-019）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D06-deepen-019 |
| 主题焦点 | 自动化脚本与批处理：围绕「从用例到证据：LwIP/TCP 集成测试与抓包回放」补边界/变异/弱网用例、稳定性复跑与证据归档 · 记录 D06-deepen-019 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D06-deepen-019 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D06-deepen-019 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D06-deepen-019 |
| 验收指标 | 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。· 记录 D06-deepen-019 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D06-deepen-019 |

## 故障现象与参数对照：深化：从用例到证据：LwIP/TCP…（D06-deepen-019）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D06-deepen-019） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7910 示例：帧长 118 B、CRC16=0x1306、RSSI -85 dBm、退避 1 s、输入约 1230 token/输出约 350 token（示例单价折算 USD 0.000789） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-deepen-019 的版本、链接与复查周期 |

## 具体事实（10 项）（D06-deepen-019）

- **事实 1：** 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-deepen-019）
- **事实 2：** 抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-deepen-019）
- **事实 3：** 集成环境用容器跑 Mosquitto/CoAP 服务器与 tc netem 弱网，减少对真实 AP/broker 的依赖。（D06-deepen-019）
- **事实 4：** 断言不仅看最终结果，还检查抓包字段：MQTT 报文类型、ACK 匹配、TLS SNI、TCP 重传次数。（D06-deepen-019）
- **事实 5：** 每个集成用例记录环境版本（broker/openssl/SDK）与随机种子，保证可重复。（D06-deepen-019）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D06-deepen-019）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D06-deepen-019）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D06-deepen-019）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D06-deepen-019）
- **事实 10：** 种子 7910 示例：帧长 118 B、CRC16=0x1306、RSSI -85 dBm、退避 1 s、输入约 1230 token/输出约 350 token（示例单价折算 USD 0.000789）（D06-deepen-019）

## 问题背景与适用边界：深化：从用例到证据：LwIP/TCP…（D06-deepen-019）

页面 D06-deepen-019 面向需要交付结果的读者：核心是 LwIP/TCP 协议栈与 Socket 排错的集成测试与抓包回放，参数按 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 核对，种子 7910 示例：帧长 118 B、CRC16=0x1306、RSSI -85 dBm、退避 1 s、输入约 1230 token/输出约 350 token（示例单价折算 USD 0.000789）。（记录 S7910-3808/1） 风险前置检查：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互；同时避免未设置 recv/send 超时导致任务永久阻塞。两项都要写成失败注入或回归用例（补充：见「深化：从用例到证据：LwIP/TCP 集成测试与抓包回放——自动化脚本与批处理」）。（记录 S7910-3808/2）

在 D06-deepen-019 的证据表中补一行：IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D06-deepen-019）（编号 S7910-3808）。检查 D06-deepen-019 时不要漏掉：recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D06-deepen-019）；把它对应到编号 S7910-3808 的命令输出。将种子 7910 示例：帧长 118 B、CRC16=0x1306、RSSI -85 dBm、退避 1 s、输入约 1230 token/输出约 350 token（示例单价折算 USD 0.000789）（D06-deepen-019） 列为 D06-deepen-019 的必填证据（编号 S7910-3808）。

从 LwIP/TCP 协议栈与 Socket 排错的观测点出发，IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B；D06-deepen-019 的复跑结果记入 S7910-3808。面向 LwIP/TCP 协议栈与 Socket 排错，握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms；若偏差超阈值，按 D06-deepen-019 的步骤回退（S7910-3808）。记录 D06-deepen-019/S7910-3808 的示例参数：118 B 帧、0x1306 校验、-85 dBm、1 s 退避、1230/350 token（USD 0.000789）。

若日志或抓包与预期不符，先复核 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 与版本信息，再调整假设（D06-deepen-019）（补充：见「深化：从用例到证据：LwIP/TCP 集成测试与抓包回放——自动化脚本与批处理」）。（记录 S7910-3808/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S7910-3808/4）

现场核对项（D06-deepen-019）：典型故障现象：connect 返回 -1 errno=11/ECONNREFUSED，同时保留 S7910-3808 的原始输出。面向 LwIP/TCP 协议栈与 Socket 排错，典型故障现象：大包发送卡住/半包解析错；若偏差超阈值，按 D06-deepen-019 的步骤回退（S7910-3808）。复核清单第 D06-deepen-019 项：日志样例：W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3（编号 S7910-3808）。本页 S7910-3808 复算样例：0x1306（CRC16）、118 B 载荷、-85 dBm、1 s、1230/350 token、USD 0.000789，记录于 D06-deepen-019。

页面 D06-deepen-019 以 LwIP/TCP 协议栈与 Socket 排错为中心，不做范围外改动；主线集成测试与抓包回放，种子 7910 示例：帧长 118 B、CRC16=0x1306、RSSI -85 dBm、退避 1 s、输入约 1230 token/输出约 350 token（示例单价折算 USD 0.000789）。（记录 S7910-3808/5） 本页 D06-deepen-019 的种子算例（S7910-3808）：帧长 118 B、CRC16=0x1306、RSSI -85 dBm、退避 1 s、输入约 1230 token/输出约 350 token（USD 0.000789）。完成后把本页 D06-deepen-019 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S7910-3808/6）

检查 D06-deepen-019 时不要漏掉：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互；把它对应到编号 S7910-3808 的命令输出。从 LwIP/TCP 协议栈与 Socket 排错的观测点出发，LwIP pbuf/socket 池配置过小或泄漏；D06-deepen-019 的复跑结果记入 S7910-3808。工作底稿里应保留这一条：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚（D06-deepen-019 / S7910-3808）。

## 操作要点（8 条）（D06-deepen-019）

1. **范围与完成定义。** 「深化：从用例到证据：LwIP/TCP 集成测试与抓包回放——自动化脚本与批处理」的第一约束是边界：对象 LwIP/TCP 协议栈与 Socket 排错，方法集成测试与抓包回放，禁止把示例值当实测，任何范围外优化另立任务。记录 D06-deepen-019：对象 LwIP/TCP 协议栈与 Socket 排错，方法集成测试与抓包回放，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 lwip-tcp-integration-replay-automation，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 7910 示例：帧长 118 B、CRC16=0x1306、RSSI -85 dBm、退避 1 s、输入约 1230 token/输出约 350 token（示例单价折算 USD 0.000789）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 7910 示例：帧长 118 B、CRC16=0x1306、RSSI -85 dBm、退避 1 s、输入约 1230 token/输出约 350 token（示例单价折算 USD 0.000789） 仅用于说明计算口径。核验口径 D06-deepen-019：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D06-deepen-019：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D06-deepen-019）：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D06-deepen-019）：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互；次级风险未设置 recv/send 超时导致任务永久阻塞。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D06-deepen-019）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D06-deepen-019）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D06-deepen-019）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与集成测试与抓包回放的路径改写后执行，输出与版本需保存到证据目录（记录 D06-deepen-019）（补充：见「深化：从用例到证据：LwIP/TCP 集成测试与抓包回放——自动化脚本与批处理」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 7910 示例：帧长 118 B、CRC16=0x1306、RSSI -85 dBm、退避 1 s、输入约 1230 token/输出约 350 token（示例单价折算 USD 0.000789）
sha256sum evidence_D06-deepen-019.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-deepen-019）

```python
# 测试方法：集成测试与抓包回放；对象：LwIP/TCP 协议栈与 Socket 排错
CASES = [
    ("happy_path", "10% 丢包下重连/重试成功", True),
    ("boundary_max", "任意分片下协议解析 100% 通过", True),
    ("bad_input", "1000 次请求后 fd 数与 heap 稳定", False),
    ("weak_net", "tc netem loss 10% → 可恢复", True),
]
for name, expected, ok in CASES:
    assert run_case(name) == ok, f"{name}: expected {expected}"
print(f"PASS {len(CASES)}/{len(CASES)}")
```

## 记录与判定表（D06-deepen-019）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：从用例到证据：LwIP/TCP…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「深化：从用例到证据：LwIP/TCP…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「深化：从用例到证据：LwIP/TCP…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「深化：从用例到证据：LwIP/TCP…」核对：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS… | 是否满足「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA…」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D06-deepen-019） |
| 检查维度 5 | 「深化：从用例到证据：LwIP/TCP…」核对：抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序… | 是否满足「抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D06-deepen-019） |

## 成本与时间口径（D06-deepen-019）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1230 token / 输出约 350 token | 按示例单价折算 USD 0.000789；种子 7910 示例：帧长 118 B、CRC16=0x1306、RSSI -85 dBm、退避 1 s、输入约 1230 token/输出约 350 token（示例单价折算 USD 0.000789） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -85 dBm，帧长 118 B，CRC16=0x1306 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-deepen-019 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D06-deepen-019）

- **误区 1：** 把「集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-deepen-019）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D06-deepen-019）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D06-deepen-019）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D06-deepen-019）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未设置 recv/send 超时导致任务永久阻塞，必须保留失败输出与 diff（D06-deepen-019）。纠正：TCP 未处理部分读/写与 EAGAIN（记录 D06-deepen-019）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7910 示例：帧长 118 B、CRC16=0x1306、RSSI -85 dBm、退避 1 s、输入约 1230 token/输出约 350 token（示例单价折算 USD 0.000789） 仅作口径说明，上板需仪器与环境记录（D06-deepen-019）。纠正：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互（记录 D06-deepen-019）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-deepen-019）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D06-deepen-019）。

## 交付前自查（D06-deepen-019）

- [ ] 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-deepen-019）
- [ ] 抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-deepen-019）
- [ ] 10% 丢包下重连/重试成功（D06-deepen-019）
- [ ] 任意分片下协议解析 100% 通过（D06-deepen-019）
- [ ] 1000 次请求后 fd 数与 heap 稳定（D06-deepen-019）
- [ ] 拔网线后 60 s 内自动恢复（D06-deepen-019）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D06-deepen-019）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D06-deepen-019）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-deepen-019）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-deepen-019）

## 延伸阅读（D06-deepen-019）

- 基础页：[r05-019-lwip-tcp-integration-replay.md](r05-019-lwip-tcp-integration-replay.md)
- 同模块关联：[r05-deepen-012-mqtt-tls-tdd-red-green-routing-context.md](r05-deepen-012-mqtt-tls-tdd-red-green-routing-context.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 引用来源与核验（D06-deepen-019）

以下来源用于「深化：从用例到证据：LwIP/TCP 集成测试与抓包回放——自动…」 口径核对（记录 D06-deepen-019），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-019）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-019）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-019）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-019）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-019）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-019）

---

**上一篇**：[LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测](./r05-deepen-018-lwip-tcp-property-mutation-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LwIP/TCP项目弱网与 Flaky 治理清单——团队交接与知识沉淀](./r05-deepen-020-lwip-tcp-weaknet-flaky-handoff.md)
