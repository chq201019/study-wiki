---
title: "从用例到证据：LwIP/TCP 集成测试与抓包回放"
description: "LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets）的集成测试与抓包回放：测试边界、参数化用例…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "lwip-tcp", "topic/tcp", "topic/network"]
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

# 从用例到证据：LwIP/TCP 集成测试与抓包回放

「从用例到证据：LwIP/TCP 集成测试与抓包回放」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-new-019）。本页按集成测试与抓包回放组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚（补充：见「从用例到证据：LwIP/TCP 集成测试与抓包回放」）。」，核验日期 2026-12-16；算例口径种子 7897 示例：帧长 105 B、CRC16=0xE509、RSSI -72 dBm、退避 4 s、输入约 1217 token/输出约 337 token（示例单价折算 USD 0.00077）。

## 工程锚点表：从用例到证据：LwIP/TCP…（D06-new-019）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D06-new-019 |
| 主题焦点 | LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets… · 记录 D06-new-019 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D06-new-019 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D06-new-019 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D06-new-019 |
| 验收指标 | 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。· 记录 D06-new-019 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D06-new-019 |

## 故障现象与参数对照：从用例到证据：LwIP/TCP…（D06-new-019）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D06-new-019） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7897 示例：帧长 105 B、CRC16=0xE509、RSSI -72 dBm、退避 4 s、输入约 1217 token/输出约 337 token（示例单价折算 USD 0.00077） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-new-019 的版本、链接与复查周期 |

## 可核验事实清单（D06-new-019）

- **事实 1：** 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-new-019）
- **事实 2：** 抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-new-019）
- **事实 3：** 集成环境用容器跑 Mosquitto/CoAP 服务器与 tc netem 弱网，减少对真实 AP/broker 的依赖。（D06-new-019）
- **事实 4：** 断言不仅看最终结果，还检查抓包字段：MQTT 报文类型、ACK 匹配、TLS SNI、TCP 重传次数。（D06-new-019）
- **事实 5：** 每个集成用例记录环境版本（broker/openssl/SDK）与随机种子，保证可重复。（D06-new-019）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D06-new-019）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D06-new-019）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D06-new-019）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D06-new-019）
- **事实 10：** 种子 7897 示例：帧长 105 B、CRC16=0xE509、RSSI -72 dBm、退避 4 s、输入约 1217 token/输出约 337 token（示例单价折算 USD 0.00077）（D06-new-019）

## 工程边界与上下文：从用例到证据：LwIP/TCP…（D06-new-019）

D06-new-019 记录的对象为 LwIP/TCP 协议栈与 Socket 排错，主验证命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`；本文用集成测试与抓包回放组织事实、操作与反例，种子 7897 示例：帧长 105 B、CRC16=0xE509、RSSI -72 dBm、退避 4 s、输入约 1217 token/输出约 337 token（示例单价折算 USD 0.00077）。（记录 S7897-6509/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S7897-6509/2）

记录 D06-new-019 的关键前提：TCP 未处理部分读/写与 EAGAIN；对应 S7897-6509 的证据文件。复核清单第 D06-new-019 项：抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出（编号 S7897-6509）。工作底稿里应保留这一条：任意分片下协议解析 100% 通过（D06-new-019 / S7897-6509）。

结合 LwIP/TCP 协议栈与 Socket 排错的现场条件，搭建最小集成环境（容器 broker + 弱网）；在 D06-new-019 中以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复验并登记 S7897-6509。在执行记录中补充：编写端到端测试断言应用日志与抓包字段，并由 D06-new-019 的验收清单核对（S7897-6509）。编号 S7897-6509（D06-new-019）的算例条件：CRC16=0xE509，帧长 105 B，信号 -72 dBm，重试退避 4 s，预算 1217+337 token（USD 0.00077）。

关键参数包括 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，寄存器/协议字段涉及 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「从用例到证据：LwIP/TCP 集成测试与抓包回放」）。（记录 S7897-6509/3） 本页算例/预算口径：种子 7897 示例：帧长 105 B、CRC16=0xE509、RSSI -72 dBm、退避 4 s、输入约 1217 token/输出约 337 token（示例单价折算 USD 0.00077）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S7897-6509/4）

将抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-new-019） 列为 D06-new-019 的必填证据（编号 S7897-6509）。在 LwIP/TCP 协议栈与 Socket 排错任务里，断言不仅看最终结果，还检查抓包字段：MQTT 报文类型、ACK 匹配、TLS SNI、TCP 重传次数。（D06-new-019），随后用 D06-new-019/S7897-6509 的记录对照预期。本页证据要求写明：IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440（补充：见「从用例到证据：LwIP/TCP 集成测试与抓包回放」）。（D06-new-019），并据此记录 S7897-6509。示例值核对行（D06-new-019 / S7897-6509）：105 B、CRC16=0xE509、-72 dBm、退避 4 s、token 1217/337、费用 USD 0.00077。

页面 D06-new-019 以 LwIP/TCP 协议栈与 Socket 排错为中心，不做范围外改动；主线集成测试与抓包回放，种子 7897 示例：帧长 105 B、CRC16=0xE509、RSSI -72 dBm、退避 4 s、输入约 1217 token/输出约 337 token（示例单价折算 USD 0.00077）。（记录 S7897-6509/5） 编号 S7897-6509（D06-new-019）的算例条件：CRC16=0xE509，帧长 105 B，信号 -72 dBm，重试退避 4 s，预算 1217+337 token（USD 0.00077）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「从用例到证据：LwIP/TCP 集成测试与抓包回放」）。（记录 S7897-6509/6）

对 D06-new-019 的验收而言，recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D06-new-019）；核对通过后登记 S7897-6509。面向 LwIP/TCP 协议栈与 Socket 排错，种子 7897 示例：帧长 105 B、CRC16=0xE509、RSSI -72 dBm、退避 4 s、输入约 1217 token/输出约 337 token（示例单价折算 USD 0.00077）（D06-new-019）；若偏差超阈值，按 D06-new-019 的步骤回退（S7897-6509）。对 D06-new-019 的验收而言，LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK；核对通过后登记 S7897-6509。

## 实践要点速览（8 条）（D06-new-019）

1. **范围与完成定义。** 处理「从用例到证据：LwIP/TCP 集成测试与抓包回放」时先固定完成定义：以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复跑并满足「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。」，改动范围限定在 LwIP/TCP 协议栈与 Socket 排错，不顺手修改无关模块。记录 D06-new-019：对象 LwIP/TCP 协议栈与 Socket 排错，方法集成测试与抓包回放，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 把 lwIP 2.1.x 官方文档的适用版本、章节与本地 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 lwip-tcp-integration-replay，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 7897 示例：帧长 105 B、CRC16=0xE509、RSSI -72 dBm、退避 4 s、输入约 1217 token/输出约 337 token（示例单价折算 USD 0.00077）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 7897 示例：帧长 105 B、CRC16=0xE509、RSSI -72 dBm、退避 4 s、输入约 1217 token/输出约 337 token（示例单价折算 USD 0.00077） 仅用于说明计算口径。核验口径 D06-new-019：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D06-new-019：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。与异常路径；保留 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D06-new-019）：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互；次级风险：未设置 recv/send 超时导致任务永久阻塞。两者都应写成反例/失败注入并加入回归集。反例记录（D06-new-019）：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互；次级风险未设置 recv/send 超时导致任务永久阻塞。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D06-new-019）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D06-new-019）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D06-new-019）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与集成测试与抓包回放的路径改写后执行，输出与版本需保存到证据目录（记录 D06-new-019）（补充：见「从用例到证据：LwIP/TCP 集成测试与抓包回放」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 7897 示例：帧长 105 B、CRC16=0xE509、RSSI -72 dBm、退避 4 s、输入约 1217 token/输出约 337 token（示例单价折算 USD 0.00077）
sha256sum evidence_D06-new-019.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-new-019）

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

## 风险与证据矩阵（D06-new-019）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「从用例到证据：LwIP/TCP 集成测试与抓包回放」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「从用例到证据：LwIP/TCP 集成测试与抓包回放」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「从用例到证据：LwIP/TCP 集成测试与抓包回放」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「从用例到证据：LwIP/TCP 集成测试与抓包回放」核对：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS… | 是否满足「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA…」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D06-new-019） |
| 检查维度 5 | 「从用例到证据：LwIP/TCP 集成测试与抓包回放」核对：抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序… | 是否满足「抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D06-new-019） |

## 预算、重试与时间口径（D06-new-019）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1217 token / 输出约 337 token | 按示例单价折算 USD 0.00077；种子 7897 示例：帧长 105 B、CRC16=0xE509、RSSI -72 dBm、退避 4 s、输入约 1217 token/输出约 337 token（示例单价折算 USD 0.00077） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -72 dBm，帧长 105 B，CRC16=0xE509 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-new-019 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D06-new-019）

- **误区 1：** 把「集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-new-019）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D06-new-019）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D06-new-019）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D06-new-019）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未设置 recv/send 超时导致任务永久阻塞，必须保留失败输出与 diff（D06-new-019）。纠正：TCP 未处理部分读/写与 EAGAIN（记录 D06-new-019）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7897 示例：帧长 105 B、CRC16=0xE509、RSSI -72 dBm、退避 4 s、输入约 1217 token/输出约 337 token（示例单价折算 USD 0.00077） 仅作口径说明，上板需仪器与环境记录（D06-new-019）。纠正：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互（记录 D06-new-019）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-new-019）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D06-new-019）。

## 签字前检查（D06-new-019）

- [ ] 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-new-019）
- [ ] 抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-new-019）
- [ ] 10% 丢包下重连/重试成功（D06-new-019）
- [ ] 任意分片下协议解析 100% 通过（D06-new-019）
- [ ] 1000 次请求后 fd 数与 heap 稳定（D06-new-019）
- [ ] 拔网线后 60 s 内自动恢复（D06-new-019）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D06-new-019）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D06-new-019）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-new-019）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-new-019）

## 相关页面（D06-new-019）

- 配套深化页：[r05-deepen-019-lwip-tcp-integration-replay-automation.md](r05-deepen-019-lwip-tcp-integration-replay-automation.md)
- 同模块关联：[r05-005-wifi-provision-weaknet-flaky.md](r05-005-wifi-provision-weaknet-flaky.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 引用来源与核验（D06-new-019）

以下来源用于「从用例到证据：LwIP/TCP 集成测试与抓包回放」 口径核对（记录 D06-new-019），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-019）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-019）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-019）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-019）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-019）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-019）

---

**上一篇**：[LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战](./r05-018-lwip-tcp-property-mutation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LwIP/TCP项目弱网与 Flaky 治理清单](./r05-020-lwip-tcp-weaknet-flaky.md)
