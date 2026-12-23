---
title: "LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战"
description: "LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets）的属性测试与变异测试：测试边界、参数化用例…（核验日期 2026-12-16）。"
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

# LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战

「LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-new-018）。本页按属性测试与变异测试组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态（补充：见「LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战」）。」，核验日期 2026-12-16；算例口径种子 7800 示例：帧长 8 B、CRC16=0xC8F8、RSSI -85 dBm、退避 1 s、输入约 1120 token/输出约 240 token（示例单价折算 USD 0.000624）。

## 场景锚点与输入事实：LwIP/TCP 协议栈与 Socket…（D06-new-018）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D06-new-018 |
| 主题焦点 | LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets… · 记录 D06-new-018 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D06-new-018 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D06-new-018 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D06-new-018 |
| 验收指标 | 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。· 记录 D06-new-018 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D06-new-018 |

## 协议字段与现象速查：LwIP/TCP 协议栈与 Socket…（D06-new-018）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D06-new-018） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7800 示例：帧长 8 B、CRC16=0xC8F8、RSSI -85 dBm、退避 1 s、输入约 1120 token/输出约 240 token（示例单价折算 USD 0.000624） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-new-018 的版本、链接与复查周期 |

## 核验事实列表（D06-new-018）

- **事实 1：** 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。（D06-new-018）
- **事实 2：** 变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-new-018）
- **事实 3：** 随机种子固定并记录，失败时输出最小反例（shrinking）便于复现。（D06-new-018）
- **事实 4：** 属性测试适合字节编解码、CRC、地址压缩、分片重组与 topic 匹配等纯逻辑。（D06-new-018）
- **事实 5：** 变异存活说明断言不足或缺少边界用例，应补测试而非忽略。（D06-new-018）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D06-new-018）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D06-new-018）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D06-new-018）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D06-new-018）
- **事实 10：** 种子 7800 示例：帧长 8 B、CRC16=0xC8F8、RSSI -85 dBm、退避 1 s、输入约 1120 token/输出约 240 token（示例单价折算 USD 0.000624）（D06-new-018）

## 问题背景与适用边界：LwIP/TCP 协议栈与 Socket…（D06-new-018）

把「LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战」当作一次可复跑的小工程（D06-new-018）：对象 LwIP/TCP 协议栈与 Socket 排错，关键约束 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，并用属性测试与变异测试固定变量。（记录 S7800-9978/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 lwIP 2.1.x 官方文档的版本与访问日期。（记录 S7800-9978/2）

围绕 D06-new-018，日志样例：E (16200) lwip: mem_malloc: could not allocate pbuf；该条对应记录编号 S7800-9978。复核清单第 D06-new-018 项：未设置 recv/send 超时导致任务永久阻塞（编号 S7800-9978）。现场记录要点：TCP 未处理部分读/写与 EAGAIN；填写时附上 D06-new-018 与编号 S7800-9978。

在 LwIP/TCP 协议栈与 Socket 排错任务里，属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态，随后用 D06-new-018/S7800-9978 的记录对照预期。面向 LwIP/TCP 协议栈与 Socket 排错，10% 丢包下重连/重试成功；若偏差超阈值，按 D06-new-018 的步骤回退（S7800-9978）。示例值核对行（D06-new-018 / S7800-9978）：8 B、CRC16=0xC8F8、-85 dBm、退避 1 s、token 1120/240、费用 USD 0.000624。

如果 lwIP 2.1.x 官方文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战」）。（记录 S7800-9978/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S7800-9978/4）

把以下内容写入 D06-new-018 的复现记录：列出模块不变量与输入生成器（S7800-9978）。从风险控制角度，注入变异体运行测试套件统计杀死率；在 D06-new-018 中把它写成失败注入或回归用例（S7800-9978）。本页证据要求写明：变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-new-018），并据此记录 S7800-9978（补充：见「LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战」）。编号 S7800-9978（D06-new-018）的算例条件：CRC16=0xC8F8，帧长 8 B，信号 -85 dBm，重试退避 1 s，预算 1120+240 token（USD 0.000624）。

面向 LwIP/TCP 协议栈与 Socket 排错的「LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战」（D06-new-018）：先列属性测试与变异测试的输入/输出与判定阈值，再运行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 对照结果。（记录 S7800-9978/5） 示例值核对行（D06-new-018 / S7800-9978）：8 B、CRC16=0xC8F8、-85 dBm、退避 1 s、token 1120/240、费用 USD 0.000624。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战」）。（记录 S7800-9978/6）

本页证据要求写明：属性测试适合字节编解码、CRC、地址压缩、分片重组与 topic 匹配等纯逻辑。（D06-new-018），并据此记录 S7800-9978（补充：见「LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战」）。结合 LwIP/TCP 协议栈与 Socket 排错的现场条件，IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D06-new-018）；在 D06-new-018 中以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复验并登记 S7800-9978。围绕 D06-new-018，recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D06-new-018）；该条对应记录编号 S7800-9978。

## 落地步骤要点（8 条）（D06-new-018）

1. **范围与完成定义。** 处理「LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战」时先固定完成定义：以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复跑并满足「属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。」，改动范围限定在 LwIP/TCP 协议栈与 Socket 排错，不顺手修改无关模块。记录 D06-new-018：对象 LwIP/TCP 协议栈与 Socket 排错，方法属性测试与变异测试，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 把 lwIP 2.1.x 官方文档的适用版本、章节与本地 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 lwip-tcp-property-mutation，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 7800 示例：帧长 8 B、CRC16=0xC8F8、RSSI -85 dBm、退避 1 s、输入约 1120 token/输出约 240 token（示例单价折算 USD 0.000624）。
3. **事实参数与口径。** 参数与寄存器以 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 为准，写清单位、位宽与条件（如 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…）；涉及写 1 清除/只读位需回读确认。核验口径 D06-new-018：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D06-new-018：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D06-new-018）：属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D06-new-018）：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率；次级风险未设置 recv/send 超时导致任务永久阻塞。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D06-new-018）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D06-new-018）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D06-new-018）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与属性测试与变异测试的路径改写后执行，输出与版本需保存到证据目录（记录 D06-new-018）（补充：见「LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 7800 示例：帧长 8 B、CRC16=0xC8F8、RSSI -85 dBm、退避 1 s、输入约 1120 token/输出约 240 token（示例单价折算 USD 0.000624）
sha256sum evidence_D06-new-018.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-new-018）

```python
# 测试方法：属性测试与变异测试；对象：LwIP/TCP 协议栈与 Socket 排错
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

## 证据与判定表（D06-new-018）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「LwIP/TCP 协议栈与 Socket…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「LwIP/TCP 协议栈与 Socket…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「LwIP/TCP 协议栈与 Socket…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「LwIP/TCP 协议栈与 Socket…」核对：属性测试用随机输入验证不变量：如 decode(encode(x)… | 是否满足「属性测试用随机输入验证不变量：如 decode(encode(x))==x… | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D06-new-018） |
| 检查维度 5 | 「LwIP/TCP 协议栈与 Socket…」核对：变异测试通过故意改错代码（运算符/边界/常量… | 是否满足「变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率…」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D06-new-018） |

## 资源与成本口径（D06-new-018）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1120 token / 输出约 240 token | 按示例单价折算 USD 0.000624；种子 7800 示例：帧长 8 B、CRC16=0xC8F8、RSSI -85 dBm、退避 1 s、输入约 1120 token/输出约 240 token（示例单价折算 USD 0.000624） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -85 dBm，帧长 8 B，CRC16=0xC8F8 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-new-018 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D06-new-018）

- **误区 1：** 把「随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-new-018）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D06-new-018）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D06-new-018）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D06-new-018）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未设置 recv/send 超时导致任务永久阻塞，必须保留失败输出与 diff（D06-new-018）。纠正：TCP 未处理部分读/写与 EAGAIN（记录 D06-new-018）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7800 示例：帧长 8 B、CRC16=0xC8F8、RSSI -85 dBm、退避 1 s、输入约 1120 token/输出约 240 token（示例单价折算 USD 0.000624） 仅作口径说明，上板需仪器与环境记录（D06-new-018）。纠正：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率（记录 D06-new-018）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-new-018）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D06-new-018）。

## 验收核对表（D06-new-018）

- [ ] 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。（D06-new-018）
- [ ] 变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-new-018）
- [ ] 10% 丢包下重连/重试成功（D06-new-018）
- [ ] 任意分片下协议解析 100% 通过（D06-new-018）
- [ ] 1000 次请求后 fd 数与 heap 稳定（D06-new-018）
- [ ] 拔网线后 60 s 内自动恢复（D06-new-018）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D06-new-018）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D06-new-018）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-new-018）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-new-018）

## 参考与互链（D06-new-018）

- 配套深化页：[r05-deepen-018-lwip-tcp-property-mutation-weaknet-stress.md](r05-deepen-018-lwip-tcp-property-mutation-weaknet-stress.md)
- 同模块关联：[r05-002-wifi-provision-tdd-red-green.md](r05-002-wifi-provision-tdd-red-green.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 引用来源与核验（D06-new-018）

以下来源用于「LwIP/TCP 协议栈与 Socket…」 口径核对（记录 D06-new-018），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战」）。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-018）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-018）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-018）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-018）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-018）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-018）

---

**上一篇**：[TDD 红绿重构循环模板：LwIP/TCP验证矩阵](./r05-017-lwip-tcp-tdd-red-green.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从用例到证据：LwIP/TCP 集成测试与抓包回放](./r05-019-lwip-tcp-integration-replay.md)
