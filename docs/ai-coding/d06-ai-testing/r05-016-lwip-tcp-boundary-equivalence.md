---
title: "LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计"
description: "LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets）的边界值与等价类测试：测试边界、参数化用例…（核验日期 2026-12-16）。"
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

# LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计

「LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-new-016）。本页按边界值与等价类测试组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值（补充：见「LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计」）。」，核验日期 2026-12-16；算例口径种子 7606 示例：帧长 54 B、CRC16=0x90D6、RSSI -56 dBm、退避 2 s、输入约 926 token/输出约 526 token（示例单价折算 USD 0.000909）。

## 输入与约束锚点：LwIP/TCP 协议栈与 Socket…（D06-new-016）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D06-new-016 |
| 主题焦点 | LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets… · 记录 D06-new-016 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D06-new-016 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D06-new-016 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D06-new-016 |
| 验收指标 | 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。· 记录 D06-new-016 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D06-new-016 |

## 硬件/网络参数速查：LwIP/TCP 协议栈与 Socket…（D06-new-016）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D06-new-016） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7606 示例：帧长 54 B、CRC16=0x90D6、RSSI -56 dBm、退避 2 s、输入约 926 token/输出约 526 token（示例单价折算 USD 0.000909） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-new-016 的版本、链接与复查周期 |

## 事实与参数记录（D06-new-016）

- **事实 1：** 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-new-016）
- **事实 2：** 协议边界示例：MQTT Remaining Length 127/128/16383/16384 的 1/2/3 字节编码；ATT MTU 23 与 517。（D06-new-016）
- **事实 3：** 数值边界测试需包含 0、1、最大值、最大值+1、负数与类型上下界（int8/int16/uint32）。（D06-new-016）
- **事实 4：** 每个边界用例写明输入、期望输出/错误码与来源（规范条款或手册章节）。（D06-new-016）
- **事实 5：** 用参数化测试表驱动（pytest.mark.parametrize），失败信息打印具体参数与期望。（D06-new-016）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D06-new-016）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D06-new-016）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D06-new-016）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D06-new-016）
- **事实 10：** 种子 7606 示例：帧长 54 B、CRC16=0x90D6、RSSI -56 dBm、退避 2 s、输入约 926 token/输出约 526 token（示例单价折算 USD 0.000909）（D06-new-016）

## 场景拆解与适用边界：LwIP/TCP 协议栈与 Socket…（D06-new-016）

D06-new-016 把「LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计」当作可验证工程：对象 LwIP/TCP 协议栈与 Socket 排错，方法边界值与等价类测试，预算口径种子 7606 示例：帧长 54 B、CRC16=0x90D6、RSSI -56 dBm、退避 2 s、输入约 926 token/输出约 526 token（示例单价折算 USD 0.000909）（补充：见「LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计」）。（记录 S7606-0970/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S7606-0970/2）

工作底稿里应保留这一条：LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK（D06-new-016 / S7606-0970）（补充：见「LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计」）。具体到 D06-new-016：串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入。复核清单第 D06-new-016 项：典型故障现象：recv 长期返回 0 或 EAGAIN（编号 S7606-0970）。

面向 LwIP/TCP 协议栈与 Socket 排错的交叉验证：典型故障现象：大包发送卡住/半包解析错，与 S7606-0970 对应的日志/抓包时间窗一并归档（D06-new-016）。结合边界值与等价类测试，日志样例：W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3；若与预期不符，按 S7606-0970 回到原始证据定位（D06-new-016）。本页 D06-new-016 的种子算例（S7606-0970）：帧长 54 B、CRC16=0x90D6、RSSI -56 dBm、退避 2 s、输入约 926 token/输出约 526 token（USD 0.000909）。

事实依据来自 lwIP 2.1.x 官方文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…（补充：见「LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计」）。（记录 S7606-0970/3） 最终交付包含：证据包、命令记录、种子 7606 示例：帧长 54 B、CRC16=0x90D6、RSSI -56 dBm、退避 2 s、输入约 926 token/输出约 526 token（示例单价折算 USD 0.000909） 的预算说明、风险清单与验收签字。（记录 S7606-0970/4）

检查 D06-new-016 时不要漏掉：只测正常值不测最大/超长/非法；期望值照抄实现而非规范；把它对应到编号 S7606-0970 的命令输出。结合 LwIP/TCP 协议栈与 Socket 排错的现场条件，LwIP pbuf/socket 池配置过小或泄漏；在 D06-new-016 中以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复验并登记 S7606-0970。复核 D06-new-016 时逐字确认：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值（S7606-0970）。记录 D06-new-016/S7606-0970 的示例参数：54 B 帧、0x90D6 校验、-56 dBm、2 s 退避、926/526 token（USD 0.000909）。

D06-new-016 把「LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计」当作可验证工程：对象 LwIP/TCP 协议栈与 Socket 排错，方法边界值与等价类测试，预算口径种子 7606 示例：帧长 54 B、CRC16=0x90D6、RSSI -56 dBm、退避 2 s、输入约 926 token/输出约 526 token（示例单价折算 USD 0.000909）（补充：见「LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计」）。（记录 S7606-0970/5） 示例值核对行（D06-new-016 / S7606-0970）：54 B、CRC16=0x90D6、-56 dBm、退避 2 s、token 926/526、费用 USD 0.000909。验收以「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值（补充：见「LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计」）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计」）。（记录 S7606-0970/6）

记录 D06-new-016 的关键前提：10% 丢包下重连/重试成功；对应 S7606-0970 的证据文件。针对边界值与等价类测试的落地：从规范提取输入域与边界点；把 D06-new-016 的判定结果写入 S7606-0970。检查 D06-new-016 时不要漏掉：运行并将失败用例转为回归测试；把它对应到编号 S7606-0970 的命令输出。

## 关键要点（8 条）（D06-new-016）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的退出码/摘要，再决定是否修改配置或代码。记录 D06-new-016：对象 LwIP/TCP 协议栈与 Socket 排错，方法边界值与等价类测试，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 把 lwIP 2.1.x 官方文档的适用版本、章节与本地 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 lwip-tcp-boundary-equivalence，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 7606 示例：帧长 54 B、CRC16=0x90D6、RSSI -56 dBm、退避 2 s、输入约 926 token/输出约 526 token（示例单价折算 USD 0.000909）。
3. **事实参数与口径。** 引用官方来源 lwIP 2.1.x 官方文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D06-new-016：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D06-new-016：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D06-new-016）：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D06-new-016）：只测正常值不测最大/超长/非法；期望值照抄实现而非规范；次级风险未设置 recv/send 超时导致任务永久阻塞。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 7606 示例：帧长 54 B、CRC16=0x90D6、RSSI -56 dBm、退避 2 s、输入约 926 token/输出约 526 token（示例单价折算 USD 0.000909） 记录。边界记录（D06-new-016）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D06-new-016）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D06-new-016）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与边界值与等价类测试的路径改写后执行，输出与版本需保存到证据目录（记录 D06-new-016）（补充：见「LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 7606 示例：帧长 54 B、CRC16=0x90D6、RSSI -56 dBm、退避 2 s、输入约 926 token/输出约 526 token（示例单价折算 USD 0.000909）
sha256sum evidence_D06-new-016.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-new-016）

```python
# 测试方法：边界值与等价类测试；对象：LwIP/TCP 协议栈与 Socket 排错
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

## 判定矩阵与证据（D06-new-016）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「LwIP/TCP 协议栈与 Socket 排错…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「LwIP/TCP 协议栈与 Socket 排错…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「LwIP/TCP 协议栈与 Socket 排错…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「LwIP/TCP 协议栈与 Socket 排错…」核对：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节… | 是否满足「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值… | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D06-new-016） |
| 检查维度 5 | 「LwIP/TCP 协议栈与 Socket 排错…」核对：协议边界示例：MQTT Remaining Length 127… | 是否满足「协议边界示例：MQTT Remaining Length 127/128/16383…」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D06-new-016） |

## 预算、重试与时间口径（D06-new-016）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 926 token / 输出约 526 token | 按示例单价折算 USD 0.000909；种子 7606 示例：帧长 54 B、CRC16=0x90D6、RSSI -56 dBm、退避 2 s、输入约 926 token/输出约 526 token（示例单价折算 USD 0.000909） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -56 dBm，帧长 54 B，CRC16=0x90D6 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-new-016 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D06-new-016）

- **误区 1：** 把「只测正常值不测最大/超长/非法；期望值照抄实现而非规范」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-new-016）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D06-new-016）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D06-new-016）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D06-new-016）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未设置 recv/send 超时导致任务永久阻塞，必须保留失败输出与 diff（D06-new-016）。纠正：TCP 未处理部分读/写与 EAGAIN（记录 D06-new-016）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7606 示例：帧长 54 B、CRC16=0x90D6、RSSI -56 dBm、退避 2 s、输入约 926 token/输出约 526 token（示例单价折算 USD 0.000909） 仅作口径说明，上板需仪器与环境记录（D06-new-016）。纠正：只测正常值不测最大/超长/非法；期望值照抄实现而非规范（记录 D06-new-016）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-new-016）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D06-new-016）。

## 核对清单（D06-new-016）

- [ ] 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-new-016）
- [ ] 协议边界示例：MQTT Remaining Length 127/128/16383/16384 的 1/2/3 字节编码；ATT MTU 23 与 517。（D06-new-016）
- [ ] 10% 丢包下重连/重试成功（D06-new-016）
- [ ] 任意分片下协议解析 100% 通过（D06-new-016）
- [ ] 1000 次请求后 fd 数与 heap 稳定（D06-new-016）
- [ ] 拔网线后 60 s 内自动恢复（D06-new-016）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D06-new-016）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D06-new-016）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-new-016）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-new-016）

## 相关条目（D06-new-016）

- 配套深化页：[r05-deepen-016-lwip-tcp-boundary-equivalence-cross-tool.md](r05-deepen-016-lwip-tcp-boundary-equivalence-cross-tool.md)
- 同模块关联：[r05-021-ota-update-boundary-equivalence.md](r05-021-ota-update-boundary-equivalence.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与访问日期（D06-new-016）

以下来源用于「LwIP/TCP 协议栈与 Socket 排错…」 口径核对（记录 D06-new-016），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计」）。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-016）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-016）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-016）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-016）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-016）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-016）

---

**上一篇**：[MQTT/TLS项目弱网与 Flaky 治理清单](./r05-015-mqtt-tls-weaknet-flaky.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[TDD 红绿重构循环模板：LwIP/TCP验证矩阵](./r05-017-lwip-tcp-tdd-red-green.md)
