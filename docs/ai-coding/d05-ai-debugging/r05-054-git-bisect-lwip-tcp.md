---
title: "面向LwIP/TCP的Git Bisect 二分定位全流程"
description: "LwIP/TCP 协议栈与 Socket 排错场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "lwip-tcp", "topic/tcp", "topic/network"]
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

# 面向LwIP/TCP的Git Bisect 二分定位全流程

「面向LwIP/TCP的Git Bisect 二分定位全流程」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-054）。本页按 Git Bisect 二分定位组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「找到最近可用的 good 标签/提交与当前 bad 提交（补充：见「面向LwIP/TCP的Git Bisect 二分定位全流程」）。」，核验日期 2026-12-16；算例口径种子 310 示例：帧长 78 B、CRC16=0x5C56、RSSI -75 dBm、退避 1 s、输入约 630 token/输出约 430 token（示例单价折算 USD 0.000705）。

## 场景锚点与输入事实：面向LwIP/TCP的Git…（D05-new-054）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D05-new-054 |
| 主题焦点 | LwIP/TCP 协议栈与 Socket 排错场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-054 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D05-new-054 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D05-new-054 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D05-new-054 |
| 验收指标 | 找到最近可用的 good 标签/提交与当前 bad 提交。· 记录 D05-new-054 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D05-new-054 |

## 协议参数与错误码速查：面向LwIP/TCP的Git Bisect…（D05-new-054）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D05-new-054） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 310 示例：帧长 78 B、CRC16=0x5C56、RSSI -75 dBm、退避 1 s、输入约 630 token/输出约 430 token（示例单价折算 USD 0.000705） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-054 的版本、链接与复查周期 |

## 具体事实（10 项）（D05-new-054）

- **事实 1：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D05-new-054）
- **事实 2：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D05-new-054）
- **事实 3：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D05-new-054）
- **事实 4：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D05-new-054）
- **事实 5：** TCP_NODELAY 禁用 Nagle 算法可降低小包延迟；SO_RCVTIMEO 使用 struct timeval 设置接收超时。（D05-new-054）
- **事实 6：** git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-new-054）
- **事实 7：** 自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-new-054）
- **事实 8：** 验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-new-054）
- **事实 9：** 二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-new-054）
- **事实 10：** 种子 310 示例：帧长 78 B、CRC16=0x5C56、RSSI -75 dBm、退避 1 s、输入约 630 token/输出约 430 token（示例单价折算 USD 0.000705）（D05-new-054）

## 工程场景与边界条件：面向LwIP/TCP的Git…（D05-new-054）

页面 D05-new-054 面向需要交付结果的读者：核心是 LwIP/TCP 协议栈与 Socket 排错的 Git Bisect 二分定位，参数按 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 核对，种子 310 示例：帧长 78 B、CRC16=0x5C56、RSSI -75 dBm、退避 1 s、输入约 630 token/输出约 430 token（示例单价折算 USD 0.000705）。（记录 S0310-9802/1） 风险前置检查：未设置 recv/send 超时导致任务永久阻塞；同时避免 LwIP pbuf/socket 池配置过小或泄漏。两项都要写成失败注入或回归用例（补充：见「面向LwIP/TCP的Git Bisect 二分定位全流程」）。（记录 S0310-9802/2）

把以下内容写入 D05-new-054 的复现记录：recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D05-new-054）（S0310-9802）。检查 D05-new-054 时不要漏掉：TCP_NODELAY 禁用 Nagle 算法可降低小包延迟；SO_RCVTIMEO 使用 struct timeval 设置接收超时。（D05-new-054）；把它对应到编号 S0310-9802 的命令输出。现场记录要点：自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-new-054）；填写时附上 D05-new-054 与编号 S0310-9802。

执行 Git Bisect 二分定位时注意：验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判（补充：见「面向LwIP/TCP的Git Bisect 二分定位全流程」）。（D05-new-054）；最终由 D05-new-054 的清单核验（S0310-9802）。执行 Git Bisect 二分定位时注意：种子 310 示例：帧长 78 B、CRC16=0x5C56、RSSI -75 dBm、退避 1 s、输入约 630 token/输出约 430 token（示例单价折算 USD 0.000705）（D05-new-054）；最终由 D05-new-054 的清单核验（S0310-9802）。本页 D05-new-054 的种子算例（S0310-9802）：帧长 78 B、CRC16=0x5C56、RSSI -75 dBm、退避 1 s、输入约 630 token/输出约 430 token（USD 0.000705）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 lwIP 2.1.x 官方文档的版本与访问日期（补充：见「面向LwIP/TCP的Git Bisect 二分定位全流程」）。（记录 S0310-9802/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S0310-9802/4）

将 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK 列为 D05-new-054 的必填证据（编号 S0310-9802）。在 LwIP/TCP 协议栈与 Socket 排错任务里，串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入，随后用 D05-new-054/S0310-9802 的记录对照预期。工作底稿里应保留这一条：典型故障现象：recv 长期返回 0 或 EAGAIN（D05-new-054 / S0310-9802）（补充：见「面向LwIP/TCP的Git Bisect 二分定位全流程」）。记录 D05-new-054/S0310-9802 的示例参数：78 B 帧、0x5C56 校验、-75 dBm、1 s 退避、630/430 token（USD 0.000705）。

阅读「面向LwIP/TCP的Git Bisect 二分定位全流程」（D05-new-054）前先确认 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，再按 Git Bisect 二分定位收集证据并运行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。（记录 S0310-9802/5） 示例值核对行（D05-new-054 / S0310-9802）：78 B、CRC16=0x5C56、-75 dBm、退避 1 s、token 630/430、费用 USD 0.000705。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「面向LwIP/TCP的Git Bisect 二分定位全流程」）。（记录 S0310-9802/6）

具体到 D05-new-054：日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000。在 LwIP/TCP 协议栈与 Socket 排错任务里，日志样例：E (16200) lwip: mem_malloc: could not allocate pbuf，随后用 D05-new-054/S0310-9802 的记录对照预期。对 D05-new-054 的验收而言，LwIP pbuf/socket 池配置过小或泄漏；核对通过后登记 S0310-9802。

## 核心操作要点（8 条）（D05-new-054）

1. **范围与完成定义。** 「面向LwIP/TCP的Git Bisect 二分定位全流程」的第一约束是边界：对象 LwIP/TCP 协议栈与 Socket 排错，方法 Git Bisect 二分定位，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-054：对象 LwIP/TCP 协议栈与 Socket 排错，方法 Git Bisect 二分定位，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 git-bisect-lwip-tcp，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 310 示例：帧长 78 B、CRC16=0x5C56、RSSI -75 dBm、退避 1 s、输入约 630 token/输出约 430 token（示例单价折算 USD 0.000705）。
3. **事实参数与口径。** 引用官方来源 lwIP 2.1.x 官方文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-new-054：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-new-054：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-new-054）：找到最近可用的 good 标签/提交与当前 bad 提交。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-new-054）：未设置 recv/send 超时导致任务永久阻塞；次级风险 LwIP pbuf/socket 池配置过小或泄漏。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 310 示例：帧长 78 B、CRC16=0x5C56、RSSI -75 dBm、退避 1 s、输入约 630 token/输出约 430 token（示例单价折算 USD 0.000705） 记录。边界记录（D05-new-054）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-new-054）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-new-054）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与 Git Bisect 二分定位的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-054）（补充：见「面向LwIP/TCP的Git Bisect 二分定位全流程」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
idf.py menuconfig  # Component config -> LWIP
# Git Bisect 二分定位 记录：找到最近可用的 good 标签/提交与当前 bad 提交。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 310 示例：帧长 78 B、CRC16=0x5C56、RSSI -75 dBm、退避 1 s、输入约 630 token/输出约 430 token（示例单价折算 USD 0.000705）
sha256sum evidence_D05-new-054.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-054）

```text
# 观测点：串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入
# 假设 1：未设置 recv/send 超时导致任务永久阻塞
# 假设 2：LwIP pbuf/socket 池配置过小或泄漏
# 预期日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000
# 注入/回退：tc netem loss 10% → 采集证据 → 恢复环境
# 判定：10% 丢包下重连/重试成功
# 方法要点：找到最近可用的 good 标签/提交与当前 bad 提交。；编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。
```

## 检查维度对照（D05-new-054）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「面向LwIP/TCP的Git Bisect…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「面向LwIP/TCP的Git Bisect…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「面向LwIP/TCP的Git Bisect…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「面向LwIP/TCP的Git Bisect…」核对：找到最近可用的 good 标签/提交与当前 bad 提交。| 是否满足「找到最近可用的 good 标签/提交与当前 bad 提交。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D05-new-054） |
| 检查维度 5 | 「面向LwIP/TCP的Git Bisect…」核对：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本… | 是否满足「编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D05-new-054） |

## 资源与成本口径（D05-new-054）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 630 token / 输出约 430 token | 按示例单价折算 USD 0.000705；种子 310 示例：帧长 78 B、CRC16=0x5C56、RSSI -75 dBm、退避 1 s、输入约 630 token/输出约 430 token（示例单价折算 USD 0.000705） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -75 dBm，帧长 78 B，CRC16=0x5C56 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-054 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-new-054）

- **误区 1：** 把「未设置 recv/send 超时导致任务永久阻塞」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-054）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D05-new-054）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D05-new-054）。纠正：TCP 未处理部分读/写与 EAGAIN（记录 D05-new-054）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 LwIP pbuf/socket 池配置过小或泄漏，必须保留失败输出与 diff（D05-new-054）。纠正：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去（记录 D05-new-054）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 310 示例：帧长 78 B、CRC16=0x5C56、RSSI -75 dBm、退避 1 s、输入约 630 token/输出约 430 token（示例单价折算 USD 0.000705） 仅作口径说明，上板需仪器与环境记录（D05-new-054）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D05-new-054）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-054）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D05-new-054）。

## 签字前检查（D05-new-054）

- [ ] 找到最近可用的 good 标签/提交与当前 bad 提交。（D05-new-054）
- [ ] 编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。（D05-new-054）
- [ ] 运行 git bisect run 自动定位首个坏提交。（D05-new-054）
- [ ] 查看该提交 diff 与测试，修复并在同用例上回归。（D05-new-054）
- [ ] 10% 丢包下重连/重试成功（D05-new-054）
- [ ] 任意分片下协议解析 100% 通过（D05-new-054）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-054）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D05-new-054）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-054）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-054）

## 相关条目（D05-new-054）

- 配套深化页：[r05-deepen-054-git-bisect-lwip-tcp-cross-tool.md](r05-deepen-054-git-bisect-lwip-tcp-cross-tool.md)
- 同模块关联：[r05-013-core-dump-ble-gatt.md](r05-013-core-dump-ble-gatt.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-new-054）

以下来源用于「面向LwIP/TCP的Git Bisect 二分定位全流程」 口径核对（记录 D05-new-054），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-054）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-054）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-054）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-054）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-054）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-054）

---

**上一篇**：[LwIP/TCP 协议栈与 Socket 排错 Core Dump 与回溯分析：证据、命令与回归](./r05-053-core-dump-lwip-tcp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LwIP/TCP 协议栈与 Socket 排错的假设清单与单变量实验：AI 辅助调试实战](./r05-055-hypothesis-loop-lwip-tcp.md)
