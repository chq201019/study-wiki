---
title: "LwIP/TCP 协议栈与 Socket 排错接口契约撰写指南"
description: "为 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets）编写接口契约：字段接口/协议名称与版本…（核验日期 2026-12-16）。"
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

# LwIP/TCP 协议栈与 Socket 排错接口契约撰写指南

「LwIP/TCP 协议栈与 Socket 排错接口契约撰写指南」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-new-023）。本页按接口契约组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON…」，核验日期 2026-12-16；算例口径种子 5258 示例：帧长 106 B、CRC16=0x6D6A、RSSI -73 dBm、退避 8 s、输入约 1378 token/输出约 578 token（示例单价折算 USD 0.001107）。

## 场景锚点与输入事实：LwIP/TCP 协议栈与 Socket…（D03-new-023）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D03-new-023 |
| 主题焦点 | 为 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets… · 记录 D03-new-023 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D03-new-023 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D03-new-023 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D03-new-023 |
| 验收指标 | 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON… · 记录 D03-new-023 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D03-new-023 |

## 寄存器与命令速查：LwIP/TCP 协议栈与 Socket…（D03-new-023）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D03-new-023） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5258 示例：帧长 106 B、CRC16=0x6D6A、RSSI -73 dBm、退避 8 s、输入约 1378 token/输出约 578 token（示例单价折算 USD 0.001107） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-new-023 的版本、链接与复查周期 |

## 本页事实清单（D03-new-023）

- **事实 1：** 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON schema 字段与类型。（D03-new-023）
- **事实 2：** 错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理。（D03-new-023）
- **事实 3：** 契约声明超时与重试：如连接 10 s、请求 5 s、重试最多 3 次、退避 1/2/4 s，幂等键为 packet_id。（D03-new-023）
- **事实 4：** 寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-new-023）
- **事实 5：** 版本变更遵循兼容原则：新增字段可选，删除/改名需升版本并保留过渡期。（D03-new-023）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D03-new-023）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D03-new-023）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D03-new-023）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D03-new-023）
- **事实 10：** 种子 5258 示例：帧长 106 B、CRC16=0x6D6A、RSSI -73 dBm、退避 8 s、输入约 1378 token/输出约 578 token（示例单价折算 USD 0.001107）（D03-new-023）

## 对象拆解与边界：LwIP/TCP 协议栈与 Socket…（D03-new-023）

页面 D03-new-023 以 LwIP/TCP 协议栈与 Socket 排错为中心，不做范围外改动；主线接口契约，种子 5258 示例：帧长 106 B、CRC16=0x6D6A、RSSI -73 dBm、退避 8 s、输入约 1378 token/输出约 578 token（示例单价折算 USD 0.001107）。（记录 S5258-9043/1） 把正常与异常现象都转为可判定条目，并保存到 LwIP/TCP 协议栈与 Socket 排错的证据目录；参数 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…。（记录 S5258-9043/2）

复核 D03-new-023 时逐字确认：日志样例：E (16200) lwip: mem_malloc: could not allocate pbuf（S5258-9043）。复核 D03-new-023 时逐字确认：规格与测试/接口契约不一致（S5258-9043）。在 D03-new-023 的证据表中补一行：LwIP pbuf/socket 池配置过小或泄漏（编号 S5258-9043）。

从 LwIP/TCP 协议栈与 Socket 排错的观测点出发，接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON schema 字段与类型；D03-new-023 的复跑结果记入 S5258-9043。面向 LwIP/TCP 协议栈与 Socket 排错的交叉验证：契约声明超时与重试：如连接 10 s、请求 5 s、重试最多 3 次、退避 1/2/4 s，幂等键为 packet_id，与 S5258-9043 对应的日志/抓包时间窗一并归档（D03-new-023）。示例值核对行（D03-new-023 / S5258-9043）：106 B、CRC16=0x6D6A、-73 dBm、退避 8 s、token 1378/578、费用 USD 0.001107。

若日志或抓包与预期不符，先复核 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 与版本信息，再调整假设（D03-new-023）（补充：见「LwIP/TCP 协议栈与 Socket 排错接口契约撰写指南」）。（记录 S5258-9043/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D03-new-023 记录不得只留结论。（记录 S5258-9043/4）

复核 D03-new-023 时逐字确认：收集官方手册章节与现有实现（S5258-9043）。面向 LwIP/TCP 协议栈与 Socket 排错，评审并映射测试/验收证据；若偏差超阈值，按 D03-new-023 的步骤回退（S5258-9043）。复核 D03-new-023 时逐字确认：错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理。（D03-new-023）（S5258-9043）。本页 D03-new-023 的种子算例（S5258-9043）：帧长 106 B、CRC16=0x6D6A、RSSI -73 dBm、退避 8 s、输入约 1378 token/输出约 578 token（USD 0.001107）。

面向 LwIP/TCP 协议栈与 Socket 排错的「LwIP/TCP 协议栈与 Socket 排错接口契约撰写指南」（D03-new-023）：先列接口契约的输入/输出与判定阈值，再运行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 对照结果。（记录 S5258-9043/5） 示例值核对行（D03-new-023 / S5258-9043）：106 B、CRC16=0x6D6A、-73 dBm、退避 8 s、token 1378/578、费用 USD 0.001107。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「LwIP/TCP 协议栈与 Socket 排错接口契约撰写指南」）。（记录 S5258-9043/6）

对 D03-new-023 而言，寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-new-023），这是后续判定与回归的依据（S5258-9043）。从风险控制角度，IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440（补充：见「LwIP/TCP 协议栈与 Socket 排错接口契约撰写指南」）。（D03-new-023）；在 D03-new-023 中把它写成失败注入或回归用例（S5258-9043）。记录 D03-new-023 的关键前提：recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D03-new-023）；对应 S5258-9043 的证据文件。

## 核心操作要点（8 条）（D03-new-023）

1. **范围与完成定义。** 「LwIP/TCP 协议栈与 Socket 排错接口契约撰写指南」的第一约束是边界：对象 LwIP/TCP 协议栈与 Socket 排错，方法接口契约，禁止把示例值当实测，任何范围外优化另立任务。记录 D03-new-023：对象 LwIP/TCP 协议栈与 Socket 排错，方法接口契约，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 lwip-tcp-contract，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 5258 示例：帧长 106 B、CRC16=0x6D6A、RSSI -73 dBm、退避 8 s、输入约 1378 token/输出约 578 token（示例单价折算 USD 0.001107）。
3. **事实参数与口径。** 引用官方来源 lwIP 2.1.x 官方文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D03-new-023：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D03-new-023：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D03-new-023）：接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON…；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D03-new-023）：接口契约缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D03-new-023）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D03-new-023）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 可执行示例与模板（D03-new-023）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与接口契约的路径改写后执行，输出与版本需保存到证据目录（记录 D03-new-023）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 5258 示例：帧长 106 B、CRC16=0x6D6A、RSSI -73 dBm、退避 8 s、输入约 1378 token/输出约 578 token（示例单价折算 USD 0.001107）
sha256sum evidence_D03-new-023.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 接口契约字段模板（D03-new-023）

```yaml
- field: "接口/协议名称与版本"
- field: "端点/主题/资源/寄存器地址"
- field: "字段/参数/单位/范围"
- field: "错误码与重试语义"
- field: "超时/重连/QoS/幂等"
- field: "示例请求与响应"
  source: "LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5…"
  acceptance: "10% 丢包下重连/重试成功"
  status: draft
```

## 判定矩阵与证据（D03-new-023）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「LwIP/TCP 协议栈与 Socket 排错…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「LwIP/TCP 协议栈与 Socket 排错…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「LwIP/TCP 协议栈与 Socket 排错…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「LwIP/TCP 协议栈与 Socket 排错…」核对：接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS… | 是否满足「接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain…」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D03-new-023） |
| 检查维度 5 | 「LwIP/TCP 协议栈与 Socket 排错…」核对：错误语义必须列全：CONNACK 0x04/0x05、ATT… | 是否满足「错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP… | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D03-new-023） |

## 资源与成本口径（D03-new-023）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1378 token / 输出约 578 token | 按示例单价折算 USD 0.001107；种子 5258 示例：帧长 106 B、CRC16=0x6D6A、RSSI -73 dBm、退避 8 s、输入约 1378 token/输出约 578 token（示例单价折算 USD 0.001107） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -73 dBm，帧长 106 B，CRC16=0x6D6A | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-new-023 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D03-new-023）

- **误区 1：** 把「接口契约缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-new-023）。纠正：规格与测试/接口契约不一致（记录 D03-new-023）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D03-new-023）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D03-new-023）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-new-023）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D03-new-023）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5258 示例：帧长 106 B、CRC16=0x6D6A、RSSI -73 dBm、退避 8 s、输入约 1378 token/输出约 578 token（示例单价折算 USD 0.001107） 仅作口径说明，上板需仪器与环境记录（D03-new-023）。纠正：接口契约缺少可测字段或版本引用（记录 D03-new-023）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-new-023）。纠正：规格与测试/接口契约不一致（记录 D03-new-023）。

## 验收检查清单（D03-new-023）

- [ ] 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON schema 字段与类型。（D03-new-023）
- [ ] 错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理。（D03-new-023）
- [ ] 契约声明超时与重试：如连接 10 s、请求 5 s、重试最多 3 次、退避 1/2/4 s，幂等键为 packet_id。（D03-new-023）
- [ ] 寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-new-023）
- [ ] 版本变更遵循兼容原则：新增字段可选，删除/改名需升版本并保留过渡期。（D03-new-023）
- [ ] 字段带型号/版本/来源章节（D03-new-023）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D03-new-023）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D03-new-023）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-new-023）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-new-023）

## 关联页面（D03-new-023）

- 同模块关联：[r05-020-coap-thread-testplan.md](r05-020-coap-thread-testplan.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 引用来源与核验（D03-new-023）

以下来源用于「LwIP/TCP 协议栈与 Socket 排错接口契约撰写指南」 口径核对（记录 D03-new-023），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-023）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-023）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-023）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-023）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-023）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-023）

---

**上一篇**：[架构决策记录 ADR模板：LwIP/TCP协议栈规格包](./r05-022-lwip-tcp-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从需求到证据：LwIP/TCP 验收标准](./r05-024-lwip-tcp-acceptance.md)
