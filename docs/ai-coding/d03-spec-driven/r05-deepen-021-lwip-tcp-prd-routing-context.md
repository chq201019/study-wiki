---
title: "深化：LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收——模型路由、上下文窗口与长日志"
description: "模型路由、上下文窗口与长日志：围绕「LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收」补充规格变更影响、证据链审计、反例与跨平台迁移检查表（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r05-021-lwip-tcp-prd.md"
manual_ref: "LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK"
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收——模型路由、上下文窗口与长日志

「深化：LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收——模型路由、上下文窗口与长日志」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-deepen-021）。本页按产品需求文档 PRD 组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收——模型路由、上下文窗口与长日志」）。」，核验日期 2026-12-16；算例口径种子 5077 示例：帧长 45 B、CRC16=0x6345、RSSI -57 dBm、退避 4 s、输入约 1197 token/输出约 397 token（示例单价折算 USD 0.000835）。

## 工程锚点表：深化：LwIP/TCP 协议栈与…（D03-deepen-021）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D03-deepen-021 |
| 主题焦点 | 模型路由、上下文窗口与长日志：围绕「LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收」补充规格变更影响、证据链审计、反例与跨平台迁移检查表 · 记录 D03-deepen-021 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D03-deepen-021 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D03-deepen-021 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D03-deepen-021 |
| 验收指标 | PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。· 记录 D03-deepen-021 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D03-deepen-021 |

## 关键字段与命令速查表：深化：LwIP/TCP 协议栈与…（D03-deepen-021）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D03-deepen-021） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5077 示例：帧长 45 B、CRC16=0x6345、RSSI -57 dBm、退避 4 s、输入约 1197 token/输出约 397 token（示例单价折算 USD 0.000835） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-deepen-021 的版本、链接与复查周期 |

## 可核验事实清单（D03-deepen-021）

- **事实 1：** PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。（D03-deepen-021）
- **事实 2：** 非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s、MQTT 断线重连 <30 s、休眠电流 <50 µA（按场景）。（D03-deepen-021）
- **事实 3：** PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3。（D03-deepen-021）
- **事实 4：** 硬件约束写明芯片型号/外设数量/引脚冲突，避免需求超出资源（如 ESP32-S3 无 802.15.4）。（D03-deepen-021）
- **事实 5：** 不在范围（Out of Scope）单列，避免开发把 5 GHz Wi-Fi 等未支持能力当默认要求。（D03-deepen-021）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D03-deepen-021）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D03-deepen-021）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D03-deepen-021）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D03-deepen-021）
- **事实 10：** 种子 5077 示例：帧长 45 B、CRC16=0x6345、RSSI -57 dBm、退避 4 s、输入约 1197 token/输出约 397 token（示例单价折算 USD 0.000835）（D03-deepen-021）

## 场景说明与限制条件：深化：LwIP/TCP 协议栈与…（D03-deepen-021）

「深化：LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：…」（D03-deepen-021）不假设读者记住手册细节，先把 LwIP/TCP 协议栈与 Socket 排错的寄存器/协议字段与产品需求文档 PRD 的观测点放到同一证据目录。（记录 S5077-6409/1） 关键参数包括 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，寄存器/协议字段涉及 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S5077-6409/2）

复核清单第 D03-deepen-021 项：PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用（编号 S5077-6409）。记录 D03-deepen-021 的关键前提：PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3；对应 S5077-6409 的证据文件。复核 D03-deepen-021 时逐字确认：收集官方手册章节与现有实现（S5077-6409）。

结合 LwIP/TCP 协议栈与 Socket 排错的现场条件，填写产品需求文档 PRD字段并标注来源；在 D03-deepen-021 中以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复验并登记 S5077-6409。把上述事实落到 LwIP/TCP 协议栈与 Socket 排错场景：PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。（D03-deepen-021），最终以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出复核（D03-deepen-021 / S5077-6409）。编号 S5077-6409（D03-deepen-021）的算例条件：CRC16=0x6345，帧长 45 B，信号 -57 dBm，重试退避 4 s，预算 1197+397 token（USD 0.000835）。

如果 lwIP 2.1.x 官方文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收——模型路由、上下文窗口与长日志」）。（记录 S5077-6409/3） 验收以「PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收——模型路由、上下文窗口与长日志」）。（记录 S5077-6409/4）

复核清单第 D03-deepen-021 项：PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3。（D03-deepen-021）（编号 S5077-6409）（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收——模型路由、上下文窗口与长日志」）。把上述事实落到 LwIP/TCP 协议栈与 Socket 排错场景：不在范围（Out of Scope）单列，避免开发把 5 GHz Wi-Fi 等未支持能力当默认要求。（D03-deepen-021），最终以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出复核（D03-deepen-021 / S5077-6409）。复核清单第 D03-deepen-021 项：TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D03-deepen-021）（编号 S5077-6409）（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收——模型路由、上下文窗口与长日志」）。对 D03-deepen-021 的预算口径（S5077-6409）：输入 1197 token、输出 397 token、折算 USD 0.000835；伴随 0x6345/45 B/-57 dBm/4 s 的复算参数。

阅读「深化：LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：…」（D03-deepen-021）前先确认 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，再按产品需求文档 PRD 收集证据并运行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。（记录 S5077-6409/5） 编号 S5077-6409（D03-deepen-021）的算例条件：CRC16=0x6345，帧长 45 B，信号 -57 dBm，重试退避 4 s，预算 1197+397 token（USD 0.000835）。最终交付包含：证据包、命令记录、种子 5077 示例：帧长 45 B、CRC16=0x6345、RSSI -57 dBm、退避 4 s、输入约 1197 token/输出约 397 token（示例单价折算 USD 0.000835） 的预算说明、风险清单与验收签字。（记录 S5077-6409/6）

本页证据要求写明：LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收——模型路由、上下文窗口与长日志」）。（D03-deepen-021），并据此记录 S5077-6409。针对产品需求文档 PRD 的落地：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B；把 D03-deepen-021 的判定结果写入 S5077-6409。检查 D03-deepen-021 时不要漏掉：握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms；把它对应到编号 S5077-6409 的命令输出。

## 操作要点（8 条）（D03-deepen-021）

1. **范围与完成定义。** 处理「深化：LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：…」时先固定完成定义：以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复跑并满足「PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。」，改动范围限定在 LwIP/TCP 协议栈与 Socket 排错，不顺手修改无关模块。记录 D03-deepen-021：对象 LwIP/TCP 协议栈与 Socket 排错，方法产品需求文档 PRD，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 lwIP 2.1.x 官方文档，噪声日志先裁剪并保留行号。本页输入标识 lwip-tcp-prd-routing-context，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 5077 示例：帧长 45 B、CRC16=0x6345、RSSI -57 dBm、退避 4 s、输入约 1197 token/输出约 397 token（示例单价折算 USD 0.000835）。
3. **事实参数与口径。** 参数与寄存器以 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 为准，写清单位、位宽与条件（如 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…）；涉及写 1 清除/只读位需回读确认。核验口径 D03-deepen-021：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D03-deepen-021：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。与异常路径；保留 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D03-deepen-021）：PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D03-deepen-021）：PRD 缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D03-deepen-021）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D03-deepen-021）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D03-deepen-021）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与产品需求文档 PRD 的路径改写后执行，输出与版本需保存到证据目录（记录 D03-deepen-021）（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收——模型路由、上下文窗口与长日志」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 5077 示例：帧长 45 B、CRC16=0x6345、RSSI -57 dBm、退避 4 s、输入约 1197 token/输出约 397 token（示例单价折算 USD 0.000835）
sha256sum evidence_D03-deepen-021.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 产品需求文档 PRD 字段模板（D03-deepen-021）

```yaml
- field: "背景与问题陈述"
- field: "目标用户/使用场景"
- field: "功能需求（编号 FR-01…）"
- field: "非功能需求（吞吐/延迟/功耗/安全）"
- field: "硬件/协议约束与型号"
- field: "验收指标与不在范围"
  source: "LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5…"
  acceptance: "10% 丢包下重连/重试成功"
  status: draft
```

## 检查维度对照（D03-deepen-021）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：LwIP/TCP 协议栈与 Socket 排错…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「深化：LwIP/TCP 协议栈与 Socket 排错…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「深化：LwIP/TCP 协议栈与 Socket 排错…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「深化：LwIP/TCP 协议栈与 Socket 排错…」核对：PRD 每条需求有唯一编号（FR-01），可被后续接口契约… | 是否满足「PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D03-deepen-021） |
| 检查维度 5 | 「深化：LwIP/TCP 协议栈与 Socket 排错…」核对：非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s… | 是否满足「非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s、MQTT 断线重连… | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D03-deepen-021） |

## 成本与时间口径（D03-deepen-021）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1197 token / 输出约 397 token | 按示例单价折算 USD 0.000835；种子 5077 示例：帧长 45 B、CRC16=0x6345、RSSI -57 dBm、退避 4 s、输入约 1197 token/输出约 397 token（示例单价折算 USD 0.000835） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -57 dBm，帧长 45 B，CRC16=0x6345 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-deepen-021 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D03-deepen-021）

- **误区 1：** 把「PRD 缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-deepen-021）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-021）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D03-deepen-021）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D03-deepen-021）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-deepen-021）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D03-deepen-021）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5077 示例：帧长 45 B、CRC16=0x6345、RSSI -57 dBm、退避 4 s、输入约 1197 token/输出约 397 token（示例单价折算 USD 0.000835） 仅作口径说明，上板需仪器与环境记录（D03-deepen-021）。纠正：PRD 缺少可测字段或版本引用（记录 D03-deepen-021）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-deepen-021）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-021）。

## 签字前检查（D03-deepen-021）

- [ ] PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。（D03-deepen-021）
- [ ] 非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s、MQTT 断线重连 <30 s、休眠电流 <50 µA（按场景）。（D03-deepen-021）
- [ ] PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3。（D03-deepen-021）
- [ ] 硬件约束写明芯片型号/外设数量/引脚冲突，避免需求超出资源（如 ESP32-S3 无 802.15.4）。（D03-deepen-021）
- [ ] 不在范围（Out of Scope）单列，避免开发把 5 GHz Wi-Fi 等未支持能力当默认要求。（D03-deepen-021）
- [ ] 字段带型号/版本/来源章节（D03-deepen-021）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D03-deepen-021）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D03-deepen-021）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-deepen-021）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-deepen-021）

## 关联阅读（D03-deepen-021）

- 基础页：[r05-021-lwip-tcp-prd.md](r05-021-lwip-tcp-prd.md)
- 同模块关联：[r05-deepen-011-mqtt-tls-prd-audit-license.md](r05-deepen-011-mqtt-tls-prd-audit-license.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 引用来源与核验（D03-deepen-021）

以下来源用于「深化：LwIP/TCP 协议栈与 Socket 排错…」 口径核对（记录 D03-deepen-021），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收——模型路由、上下文窗口与长日志」）。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-021）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-021）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-021）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-021）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-021）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-021）

---

**上一篇**：[r05-deepen-020-coap-thread-testplan-mcp-perm](./r05-deepen-020-coap-thread-testplan-mcp-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[架构决策记录 ADR模板：LwIP/TCP协议栈规格包——团队席位、成本与退出迁移](./r05-deepen-022-lwip-tcp-adr-team-seat.md)
