---
title: "深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测"
description: "弱网与并发压测：围绕「LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战」补边界/变异/弱网用例、稳定性复跑与证据归档（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r05-018-lwip-tcp-property-mutation.md"
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测

「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-deepen-018）。本页按属性测试与变异测试组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」）。」，核验日期 2026-12-16；算例口径种子 7813 示例：帧长 21 B、CRC16=0xF6F5、RSSI -43 dBm、退避 8 s、输入约 1133 token/输出约 253 token（示例单价折算 USD 0.000643）。

## 工程锚点表：深化：LwIP/TCP 协议栈与…（D06-deepen-018）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D06-deepen-018 |
| 主题焦点 | 弱网与并发压测：围绕「LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战」补边界/变异/弱网用例、稳定性复跑与证据归档 · 记录 D06-deepen-018 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D06-deepen-018 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D06-deepen-018 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D06-deepen-018 |
| 验收指标 | 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。· 记录 D06-deepen-018 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D06-deepen-018 |

## 故障现象与参数对照：深化：LwIP/TCP 协议栈与…（D06-deepen-018）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D06-deepen-018） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7813 示例：帧长 21 B、CRC16=0xF6F5、RSSI -43 dBm、退避 8 s、输入约 1133 token/输出约 253 token（示例单价折算 USD 0.000643） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-deepen-018 的版本、链接与复查周期 |

## 10 条具体事实（D06-deepen-018）

- **事实 1：** 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。（D06-deepen-018）
- **事实 2：** 变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-deepen-018）
- **事实 3：** 随机种子固定并记录，失败时输出最小反例（shrinking）便于复现。（D06-deepen-018）
- **事实 4：** 属性测试适合字节编解码、CRC、地址压缩、分片重组与 topic 匹配等纯逻辑。（D06-deepen-018）
- **事实 5：** 变异存活说明断言不足或缺少边界用例，应补测试而非忽略。（D06-deepen-018）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D06-deepen-018）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D06-deepen-018）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D06-deepen-018）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D06-deepen-018）
- **事实 10：** 种子 7813 示例：帧长 21 B、CRC16=0xF6F5、RSSI -43 dBm、退避 8 s、输入约 1133 token/输出约 253 token（示例单价折算 USD 0.000643）（D06-deepen-018）

## 场景拆解与适用边界：深化：LwIP/TCP 协议栈与…（D06-deepen-018）

D06-deepen-018 把「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」当作可验证工程：对象 LwIP/TCP 协议栈与 Socket 排错，方法属性测试与变异测试，预算口径种子 7813 示例：帧长 21 B、CRC16=0xF6F5、RSSI -43 dBm、退避 8 s、输入约 1133 token/输出约 253 token（示例单价折算 USD 0.000643）（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」）。（记录 S7813-0058/1） 关键参数包括 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，寄存器/协议字段涉及 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S7813-0058/2）

在 D06-deepen-018 的核查（编号 S7813-0058）中，变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-deepen-018）。工作底稿里应保留这一条：属性测试适合字节编解码、CRC、地址压缩、分片重组与 topic 匹配等纯逻辑（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」）。（D06-deepen-018）（D06-deepen-018 / S7813-0058）。现场记录要点：IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」）。（D06-deepen-018）；填写时附上 D06-deepen-018 与编号 S7813-0058。

面向 LwIP/TCP 协议栈与 Socket 排错的交叉验证：TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D06-deepen-018），与 S7813-0058 对应的日志/抓包时间窗一并归档（D06-deepen-018）。面向 LwIP/TCP 协议栈与 Socket 排错，LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D06-deepen-018）；若偏差超阈值，按 D06-deepen-018 的步骤回退（S7813-0058）。本页 S7813-0058 复算样例：0xF6F5（CRC16）、21 B 载荷、-43 dBm、8 s、1133/253 token、USD 0.000643，记录于 D06-deepen-018（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」）。

若日志或抓包与预期不符，先复核 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 与版本信息，再调整假设（D06-deepen-018）（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」）。（记录 S7813-0058/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D06-deepen-018 记录不得只留结论。（记录 S7813-0058/4）

对 D06-deepen-018 而言，IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B，这是后续判定与回归的依据（S7813-0058）。执行属性测试与变异测试时注意：握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms；最终由 D06-deepen-018 的清单核验（S7813-0058）。现场核对项（D06-deepen-018）：典型故障现象：connect 返回 -1 errno=11/ECONNREFUSED，同时保留 S7813-0058 的原始输出。本页 S7813-0058 复算样例：0xF6F5（CRC16）、21 B 载荷、-43 dBm、8 s、1133/253 token、USD 0.000643，记录于 D06-deepen-018（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」）。

D06-deepen-018 把「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」当作可验证工程：对象 LwIP/TCP 协议栈与 Socket 排错，方法属性测试与变异测试，预算口径种子 7813 示例：帧长 21 B、CRC16=0xF6F5、RSSI -43 dBm、退避 8 s、输入约 1133 token/输出约 253 token（示例单价折算 USD 0.000643）（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」）。（记录 S7813-0058/5） 示例值核对行（D06-deepen-018 / S7813-0058）：21 B、CRC16=0xF6F5、-43 dBm、退避 8 s、token 1133/253、费用 USD 0.000643。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 LwIP/TCP 协议栈与 Socket 排错故障先读本页清单避免重复踩坑（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」）。（记录 S7813-0058/6）

对 D06-deepen-018 而言，典型故障现象：大包发送卡住/半包解析错，这是后续判定与回归的依据（S7813-0058）。在执行记录中补充：日志样例：W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3，并由 D06-deepen-018 的验收清单核对（S7813-0058）。记录 D06-deepen-018 的关键前提：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率；对应 S7813-0058 的证据文件。

## 方法要点（8 条）（D06-deepen-018）

1. **范围与完成定义。** 「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」的第一约束是边界：对象 LwIP/TCP 协议栈与 Socket 排错，方法属性测试与变异测试，禁止把示例值当实测，任何范围外优化另立任务。记录 D06-deepen-018：对象 LwIP/TCP 协议栈与 Socket 排错，方法属性测试与变异测试，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 lwIP 2.1.x 官方文档，噪声日志先裁剪并保留行号。本页输入标识 lwip-tcp-property-mutation-weaknet-stress，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 7813 示例：帧长 21 B、CRC16=0xF6F5、RSSI -43 dBm、退避 8 s、输入约 1133 token/输出约 253 token（示例单价折算 USD 0.000643）。
3. **事实参数与口径。** 引用官方来源 lwIP 2.1.x 官方文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D06-deepen-018：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D06-deepen-018：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。与异常路径；保留 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D06-deepen-018）：属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D06-deepen-018）：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率；次级风险未设置 recv/send 超时导致任务永久阻塞。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 7813 示例：帧长 21 B、CRC16=0xF6F5、RSSI -43 dBm、退避 8 s、输入约 1133 token/输出约 253 token（示例单价折算 USD 0.000643） 记录。边界记录（D06-deepen-018）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D06-deepen-018）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D06-deepen-018）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与属性测试与变异测试的路径改写后执行，输出与版本需保存到证据目录（记录 D06-deepen-018）（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 7813 示例：帧长 21 B、CRC16=0xF6F5、RSSI -43 dBm、退避 8 s、输入约 1133 token/输出约 253 token（示例单价折算 USD 0.000643）
sha256sum evidence_D06-deepen-018.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-deepen-018）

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

## 判定矩阵与证据（D06-deepen-018）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：LwIP/TCP 协议栈与 Socket…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「深化：LwIP/TCP 协议栈与 Socket…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「深化：LwIP/TCP 协议栈与 Socket…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「深化：LwIP/TCP 协议栈与 Socket…」核对：属性测试用随机输入验证不变量：如 decode(encode(x)… | 是否满足「属性测试用随机输入验证不变量：如 decode(encode(x))==x… | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D06-deepen-018） |
| 检查维度 5 | 「深化：LwIP/TCP 协议栈与 Socket…」核对：变异测试通过故意改错代码（运算符/边界/常量… | 是否满足「变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率…」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D06-deepen-018） |

## 成本与时间口径（D06-deepen-018）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1133 token / 输出约 253 token | 按示例单价折算 USD 0.000643；种子 7813 示例：帧长 21 B、CRC16=0xF6F5、RSSI -43 dBm、退避 8 s、输入约 1133 token/输出约 253 token（示例单价折算 USD 0.000643） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -43 dBm，帧长 21 B，CRC16=0xF6F5 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-deepen-018 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D06-deepen-018）

- **误区 1：** 把「随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-deepen-018）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D06-deepen-018）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D06-deepen-018）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D06-deepen-018）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未设置 recv/send 超时导致任务永久阻塞，必须保留失败输出与 diff（D06-deepen-018）。纠正：TCP 未处理部分读/写与 EAGAIN（记录 D06-deepen-018）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7813 示例：帧长 21 B、CRC16=0xF6F5、RSSI -43 dBm、退避 8 s、输入约 1133 token/输出约 253 token（示例单价折算 USD 0.000643） 仅作口径说明，上板需仪器与环境记录（D06-deepen-018）。纠正：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率（记录 D06-deepen-018）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-deepen-018）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D06-deepen-018）。

## 放行检查（D06-deepen-018）

- [ ] 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。（D06-deepen-018）
- [ ] 变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-deepen-018）
- [ ] 10% 丢包下重连/重试成功（D06-deepen-018）
- [ ] 任意分片下协议解析 100% 通过（D06-deepen-018）
- [ ] 1000 次请求后 fd 数与 heap 稳定（D06-deepen-018）
- [ ] 拔网线后 60 s 内自动恢复（D06-deepen-018）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D06-deepen-018）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D06-deepen-018）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-deepen-018）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-deepen-018）

## 关联阅读（D06-deepen-018）

- 基础页：[r05-018-lwip-tcp-property-mutation.md](r05-018-lwip-tcp-property-mutation.md)
- 同模块关联：[r05-deepen-009-ble-gatt-integration-replay-egress-offline.md](r05-deepen-009-ble-gatt-integration-replay-egress-offline.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与口径核对（D06-deepen-018）

以下来源用于「深化：LwIP/TCP 协议栈与 Socket…」 口径核对（记录 D06-deepen-018），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错的属性测试与变异测试实战——弱网与并发压测」）。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-018）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-018）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-018）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-018）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-018）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-018）

---

**上一篇**：[TDD 红绿重构循环模板：LwIP/TCP验证矩阵——失败案例复盘](./r05-deepen-017-lwip-tcp-tdd-red-green-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从用例到证据：LwIP/TCP 集成测试与抓包回放——自动化脚本与批处理](./r05-deepen-019-lwip-tcp-integration-replay-automation.md)
