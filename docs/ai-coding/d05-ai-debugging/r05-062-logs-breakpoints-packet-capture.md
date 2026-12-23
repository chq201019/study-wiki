---
title: "Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册"
description: "Wireshark/tcpdump 抓包与空口分析场景下的日志分级与断点调试：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册

「Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-062）。本页按日志分级与断点调试组织：验收命令为 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，通过标准为「在状态入口/出口、错误分支与超时点加结构化日志（键=值）（补充：见「Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册」）。」，核验日期 2026-12-16；算例口径种子 1086 示例：帧长 14 B、CRC16=0x3CDE、RSSI -81 dBm、退避 2 s、输入约 1406 token/输出约 246 token（示例单价折算 USD 0.000717）。

## 对象、参数与验收锚点：Wireshark/tcpdump…（D05-new-062）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D05-new-062 |
| 主题焦点 | Wireshark/tcpdump 抓包与空口分析场景下的日志分级与断点调试：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-062 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D05-new-062 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D05-new-062 |
| 主验证命令 | `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` · 记录 D05-new-062 |
| 验收指标 | 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。· 记录 D05-new-062 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D05-new-062 |

## 寄存器与命令速查：Wireshark/tcpdump…（D05-new-062）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D05-new-062） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1086 示例：帧长 14 B、CRC16=0x3CDE、RSSI -81 dBm、退避 2 s、输入约 1406 token/输出约 246 token（示例单价折算 USD 0.000717） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-062 的版本、链接与复查周期 |

## 可核验事实清单（D05-new-062）

- **事实 1：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D05-new-062）
- **事实 2：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D05-new-062）
- **事实 3：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D05-new-062）
- **事实 4：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D05-new-062）
- **事实 5：** TLS 流量只能看到 SNI（tls.handshake.extensions_server_name）与证书，应用数据需会话密钥（SSLKEYLOGFILE）才能解密。（D05-new-062）
- **事实 6：** 日志级别按 ERR/WARN/INFO/DEBUG 输出，网络故障定位至少保留 ERR/WARN/INFO 且默认不输出每包 DEBUG。（D05-new-062）
- **事实 7：** 日志必须带单调时间戳（ms）、模块名、任务名与上下文键（如 conn_id/client_id），否则无法对齐多任务。（D05-new-062）
- **事实 8：** 断点优先下在状态转换函数（如 wifi_event_handler、mqtt_event_handler、tcp_err）而不是循环体。（D05-new-062）
- **事实 9：** gdb/lldb 条件断点可按 errno、len 或句柄过滤；嵌入式用 J-Link/ST-Link 或 idf.py monitor 加 backtrace。（D05-new-062）
- **事实 10：** 种子 1086 示例：帧长 14 B、CRC16=0x3CDE、RSSI -81 dBm、退避 2 s、输入约 1406 token/输出约 246 token（示例单价折算 USD 0.000717）（D05-new-062）

## 工程场景与边界条件：Wireshark/tcpdump…（D05-new-062）

「Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册」是 D05-new-062 的核心记录：对象 Wireshark/tcpdump 抓包与空口分析，方法日志分级与断点调试，所有数值均标注来源/测试条件，种子 1086 示例：帧长 14 B、CRC16=0x3CDE、RSSI -81 dBm、退避 2 s、输入约 1406 token/输出约 246 token（示例单价折算 USD 0.000717）。（记录 S1086-2144/1） 执行顺序采用单变量：先记录基线 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S1086-2144/2）

记录 D05-new-062 的关键前提：snaplen 截断导致应用层字段缺失；对应 S1086-2144 的证据文件。工作底稿里应保留这一条：在状态入口/出口、错误分支与超时点加结构化日志（键=值）（D05-new-062 / S1086-2144）。对 D05-new-062 的验收而言，用 idf.py monitor / gdb-multiarch / J-Link RTT 实时查看，必要时设置条件断点；核对通过后登记 S1086-2144。

在 Wireshark/tcpdump 抓包与空口分析任务里，把日志、抓包时间线和寄存器快照合并到同一时间轴，标注假设与差异，随后用 D05-new-062/S1086-2144 的记录对照预期。结合 Wireshark/tcpdump 抓包与空口分析的现场条件，Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）（补充：见「Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册」）。（D05-new-062）；在 D05-new-062 中以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 复验并登记 S1086-2144。示例值核对行（D05-new-062 / S1086-2144）：14 B、CRC16=0x3CDE、-81 dBm、退避 2 s、token 1406/246、费用 USD 0.000717。

若日志或抓包与预期不符，先复核 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8… 与版本信息，再调整假设（D05-new-062）（补充：见「Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册」）。（记录 S1086-2144/3） 记录 D05-new-062 的下一步：按 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 复跑并保存输出；若仍失败，把未切换到 monitor mode 或信道不匹配写成最小反例。（记录 S1086-2144/4）

对 D05-new-062 的验收而言，Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D05-new-062）；核对通过后登记 S1086-2144（补充：见「Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册」）。在执行记录中补充：日志级别按 ERR/WARN/INFO/DEBUG 输出，网络故障定位至少保留 ERR/WARN/INFO 且默认不输出每包 DEBUG。（D05-new-062），并由 D05-new-062 的验收清单核对（S1086-2144）。对 D05-new-062 的验收而言，断点优先下在状态转换函数（如 wifi_event_handler、mqtt_event_handler、tcp_err）而不是循环体。（D05-new-062）；核对通过后登记 S1086-2144（补充：见「Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册」）。编号 S1086-2144（D05-new-062）的算例条件：CRC16=0x3CDE，帧长 14 B，信号 -81 dBm，重试退避 2 s，预算 1406+246 token（USD 0.000717）。

把「Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册」当作一次可复跑的小工程（D05-new-062）：对象 Wireshark/tcpdump 抓包与空口分析，关键约束 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，并用日志分级与断点调试固定变量。（记录 S1086-2144/5） 对 D05-new-062 的预算口径（S1086-2144）：输入 1406 token、输出 246 token、折算 USD 0.000717；伴随 0x3CDE/14 B/-81 dBm/2 s 的复算参数。验收以「在状态入口/出口、错误分支与超时点加结构化日志（键=值）（补充：见「Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册」）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册」）。（记录 S1086-2144/6）

现场记录要点：种子 1086 示例：帧长 14 B、CRC16=0x3CDE、RSSI -81 dBm、退避 2 s、输入约 1406 token/输出约 246 token（示例单价折算 USD 0.000717）（D05-new-062）；填写时附上 D05-new-062 与编号 S1086-2144。结合日志分级与断点调试，802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data；若与预期不符，按 S1086-2144 回到原始证据定位（D05-new-062）。把以下内容写入 D05-new-062 的复现记录：tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐（S1086-2144）。

## 操作要点（8 条）（D05-new-062）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-new-062：对象 Wireshark/tcpdump 抓包与空口分析，方法日志分级与断点调试，验收命令 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 logs-breakpoints-packet-capture，来源锚点 tcpdump 手册页，算例/预算种子 1086 示例：帧长 14 B、CRC16=0x3CDE、RSSI -81 dBm、退避 2 s、输入约 1406 token/输出约 246 token（示例单价折算 USD 0.000717）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 1086 示例：帧长 14 B、CRC16=0x3CDE、RSSI -81 dBm、退避 2 s、输入约 1406 token/输出约 246 token（示例单价折算 USD 0.000717） 仅用于说明计算口径。核验口径 D05-new-062：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-new-062：先执行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖在状态入口/出口、错误分支与超时点加结构化日志（键=值）。与异常路径；保留 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-new-062）：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：未切换到 monitor mode 或信道不匹配；次级风险：过滤表达式把关键握手过滤掉。两者都应写成反例/失败注入并加入回归集。反例记录（D05-new-062）：未切换到 monitor mode 或信道不匹配；次级风险过滤表达式把关键握手过滤掉。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-062）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-062）：下次重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D05-new-062）

以下命令按 Wireshark/tcpdump 抓包与空口分析与日志分级与断点调试的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-062）（补充：见「Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册」）。

```bash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
sudo tcpdump -i any -nn -s0 -C 32 -W 8 -w mqtt-%Y%m%d.pcap 'tcp port 8883'
tshark -r mqtt.pcap -q -z io,stat,1,'tcp.analysis.retransmission'
# 日志分级与断点调试 记录：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 1086 示例：帧长 14 B、CRC16=0x3CDE、RSSI -81 dBm、退避 2 s、输入约 1406 token/输出约 246 token（示例单价折算 USD 0.000717）
sha256sum evidence_D05-new-062.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-062）

```text
# 观测点：tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐
# 假设 1：未切换到 monitor mode 或信道不匹配
# 假设 2：过滤表达式把关键握手过滤掉
# 预期日志样例：tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
# 注入/回退：清空过滤表达式抓 100 包 → 采集证据 → 恢复环境
# 判定：抓包文件可被 tshark 解析且无丢包提示
# 方法要点：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。
```

## 检查维度对照（D05-new-062）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Wireshark/tcpdump 抓包与空口分析…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「Wireshark/tcpdump 抓包与空口分析…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「Wireshark/tcpdump 抓包与空口分析…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「Wireshark/tcpdump 抓包与空口分析…」核对：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。| 是否满足「在状态入口/出口、错误分支与超时点加结构化日志（键=值）。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-new-062） |
| 检查维度 5 | 「Wireshark/tcpdump 抓包与空口分析…」核对：编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。| 是否满足「编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-new-062） |

## 成本与时间口径（D05-new-062）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1406 token / 输出约 246 token | 按示例单价折算 USD 0.000717；种子 1086 示例：帧长 14 B、CRC16=0x3CDE、RSSI -81 dBm、退避 2 s、输入约 1406 token/输出约 246 token（示例单价折算 USD 0.000717） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -81 dBm，帧长 14 B，CRC16=0x3CDE | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-062 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D05-new-062）

- **误区 1：** 把「未切换到 monitor mode 或信道不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-062）。纠正：过滤表达式把关键握手过滤掉（记录 D05-new-062）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D05-new-062）。纠正：snaplen 截断导致应用层字段缺失（记录 D05-new-062）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖过滤表达式把关键握手过滤掉，必须保留失败输出与 diff（D05-new-062）。纠正：日志级别过低丢失关键错误，或无时间戳/任务名导致无法关联（记录 D05-new-062）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1086 示例：帧长 14 B、CRC16=0x3CDE、RSSI -81 dBm、退避 2 s、输入约 1406 token/输出约 246 token（示例单价折算 USD 0.000717） 仅作口径说明，上板需仪器与环境记录（D05-new-062）。纠正：未切换到 monitor mode 或信道不匹配（记录 D05-new-062）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-062）。纠正：过滤表达式把关键握手过滤掉（记录 D05-new-062）。

## 验收核对表（D05-new-062）

- [ ] 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。（D05-new-062）
- [ ] 编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。（D05-new-062）
- [ ] 用 idf.py monitor / gdb-multiarch / J-Link RTT 实时查看，必要时设置条件断点。（D05-new-062）
- [ ] 把日志、抓包时间线和寄存器快照合并到同一时间轴，标注假设与差异。（D05-new-062）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D05-new-062）
- [ ] 关键握手/重连序列完整呈现（D05-new-062）
- [ ] 已保存 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的原始输出、退出码与版本/日期（2026-12-16…（D05-new-062）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D05-new-062）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-062）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-062）

## 延伸阅读（D05-new-062）

- 配套深化页：[r05-deepen-062-logs-breakpoints-packet-capture-routing-context.md](r05-deepen-062-logs-breakpoints-packet-capture-routing-context.md)
- 同模块关联：[r05-037-instrument-capture-coap-thread.md](r05-037-instrument-capture-coap-thread.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-new-062）

以下来源用于「Wireshark/tcpdump 抓包与空口分析…」 口径核对（记录 D05-new-062），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册」）。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-062）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-062）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-062）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-062）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-062）

---

**上一篇**：[Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战](./r05-061-min-repro-packet-capture.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Core Dump 与回溯分析：Wireshark/tcpdump 抓包与空口分析场景的操作与验](./r05-063-core-dump-packet-capture.md)
