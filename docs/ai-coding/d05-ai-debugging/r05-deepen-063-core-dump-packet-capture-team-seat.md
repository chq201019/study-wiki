---
title: "深化：Core Dump 与回溯分析：Wireshark/tcpdump 抓包与空口分析场景的操作与验收——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「Core Dump 与回溯分析：Wireshark/tcpdump 抓包与空口分析场景的操作与验收」补充 Wireshark/tcpdump 抓包与空口分析的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-063-core-dump-packet-capture.md"
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Core Dump 与回溯分析：Wireshark/tcpdump 抓包与空口分析场景的操作与验收——团队席位、成本与退出迁移

「深化：Core Dump 与回溯分析：Wireshark/tcpdump 抓包与空口分析场景的操作与验收——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-063）。本页按 Core Dump 与回溯分析组织：验收命令为 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，通过标准为「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（补充：见「深化：Core Dump 与回溯分析：Wireshark/tcpdump 抓包与空口分析场景的操作与验收——团队席位、成本与退出迁移」）。」，核验日期 2026-12-16；算例口径种子 1196 示例：帧长 124 B、CRC16=0x86EC、RSSI -81 dBm、退避 2 s、输入约 1516 token/输出约 356 token（示例单价折算 USD 0.000882）。

## 事实与参数锚点：深化：Core Dump 与回溯分析…（D05-deepen-063）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D05-deepen-063 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「Core Dump 与回溯分析：Wireshark/tcpdump 抓包与空口分析场景的操作与验收」补充 Wireshark/tcpdump 抓包与空口分析的失败假设复盘、跨工具对照… · 记录 D05-deepen-063 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D05-deepen-063 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D05-deepen-063 |
| 主验证命令 | `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` · 记录 D05-deepen-063 |
| 验收指标 | 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。· 记录 D05-deepen-063 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D05-deepen-063 |

## 参数、时序与日志速查：深化：Core Dump 与回溯分析…（D05-deepen-063）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D05-deepen-063） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1196 示例：帧长 124 B、CRC16=0x86EC、RSSI -81 dBm、退避 2 s、输入约 1516 token/输出约 356 token（示例单价折算 USD 0.000882） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-063 的版本、链接与复查周期 |

## 本页事实清单（D05-deepen-063）

- **事实 1：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D05-deepen-063）
- **事实 2：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D05-deepen-063）
- **事实 3：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D05-deepen-063）
- **事实 4：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D05-deepen-063）
- **事实 5：** TLS 流量只能看到 SNI（tls.handshake.extensions_server_name）与证书，应用数据需会话密钥（SSLKEYLOGFILE）才能解密。（D05-deepen-063）
- **事实 6：** ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-deepen-063）
- **事实 7：** espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-deepen-063）
- **事实 8：** Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-deepen-063）
- **事实 9：** addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-deepen-063）
- **事实 10：** 种子 1196 示例：帧长 124 B、CRC16=0x86EC、RSSI -81 dBm、退避 2 s、输入约 1516 token/输出约 356 token（示例单价折算 USD 0.000882）（D05-deepen-063）

## 适用场景与风险边界：深化：Core Dump 与回溯分析…（D05-deepen-063）

面向 Wireshark/tcpdump 抓包与空口分析的「深化：Core Dump 与回溯分析：Wireshark/tcpdump…」（D05-deepen-063）：先列 Core Dump 与回溯分析的输入/输出与判定阈值，再运行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 对照结果。（记录 S1196-0894/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 tcpdump 手册页的版本与访问日期。（记录 S1196-0894/2）

现场记录要点：未切换到 monitor mode 或信道不匹配；填写时附上 D05-deepen-063 与编号 S1196-0894。现场记录要点：snaplen 截断导致应用层字段缺失；填写时附上 D05-deepen-063 与编号 S1196-0894。现场记录要点：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）；填写时附上 D05-deepen-063 与编号 S1196-0894。

从风险控制角度，确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯；在 D05-deepen-063 中把它写成失败注入或回归用例（S1196-0894）。执行 Core Dump 与回溯分析时注意：修复后用同一压力用例回归并确认不再产生新的 coredump；最终由 D05-deepen-063 的清单核验（S1196-0894）。本页 D05-deepen-063 的种子算例（S1196-0894）：帧长 124 B、CRC16=0x86EC、RSSI -81 dBm、退避 2 s、输入约 1516 token/输出约 356 token（USD 0.000882）（补充：见「深化：Core Dump 与回溯分析：Wireshark/tcpdump 抓包与空口分析场景的操作与验收——团队席位、成本与退出迁移」）。

把正常与异常现象都转为可判定条目，并保存到 Wireshark/tcpdump 抓包与空口分析的证据目录；参数 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…（补充：见「深化：Core Dump 与回溯分析：Wireshark/tcpdump 抓包与空口分析场景的操作与验收——团队席位、成本与退出迁移」）。（记录 S1196-0894/3） 本页 D05-deepen-063 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S1196-0894/4）

复核 D05-deepen-063 时逐字确认：Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D05-deepen-063）（S1196-0894）。执行 Core Dump 与回溯分析时注意：Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D05-deepen-063）；最终由 D05-deepen-063 的清单核验（S1196-0894）。在 D05-deepen-063 的核查（编号 S1196-0894）中，ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-deepen-063）。本页 D05-deepen-063 的种子算例（S1196-0894）：帧长 124 B、CRC16=0x86EC、RSSI -81 dBm、退避 2 s、输入约 1516 token/输出约 356 token（USD 0.000882）（补充：见「深化：Core Dump 与回溯分析：Wireshark/tcpdump 抓包与空口分析场景的操作与验收——团队席位、成本与退出迁移」）。

阅读「深化：Core Dump 与回溯分析：Wireshark/tcpdump…」（D05-deepen-063）前先确认 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，再按 Core Dump 与回溯分析收集证据并运行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。（记录 S1196-0894/5） 本页 S1196-0894 复算样例：0x86EC（CRC16）、124 B 载荷、-81 dBm、2 s、1516/356 token、USD 0.000882，记录于 D05-deepen-063。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「深化：Core Dump 与回溯分析：Wireshark/tcpdump 抓包与空口分析场景的操作与验收——团队席位、成本与退出迁移」）。（记录 S1196-0894/6）

复核清单第 D05-deepen-063 项：Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-deepen-063）（编号 S1196-0894）。结合 Wireshark/tcpdump 抓包与空口分析的现场条件，种子 1196 示例：帧长 124 B、CRC16=0x86EC、RSSI -81 dBm、退避 2 s、输入约 1516 token/输出约 356 token（示例单价折算 USD 0.000882）（D05-deepen-063）；在 D05-deepen-063 中以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 复验并登记 S1196-0894。在 D05-deepen-063 的核查（编号 S1196-0894）中，802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data。

## 实践要点速览（8 条）（D05-deepen-063）

1. **范围与完成定义。** 「深化：Core Dump 与回溯分析：Wireshark/tcpdump…」的第一约束是边界：对象 Wireshark/tcpdump 抓包与空口分析，方法 Core Dump 与回溯分析，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-063：对象 Wireshark/tcpdump 抓包与空口分析，方法 Core Dump 与回溯分析，验收命令 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。
2. **输入证据与上下文。** 把 tcpdump 手册页的适用版本、章节与本地 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 core-dump-packet-capture-team-seat，来源锚点 tcpdump 手册页，算例/预算种子 1196 示例：帧长 124 B、CRC16=0x86EC、RSSI -81 dBm、退避 2 s、输入约 1516 token/输出约 356 token（示例单价折算 USD 0.000882）。
3. **事实参数与口径。** 引用官方来源 tcpdump 手册页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-063：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-deepen-063：先执行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-deepen-063）：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：未切换到 monitor mode 或信道不匹配；次级风险：过滤表达式把关键握手过滤掉。两者都应写成反例/失败注入并加入回归集。反例记录（D05-deepen-063）：未切换到 monitor mode 或信道不匹配；次级风险过滤表达式把关键握手过滤掉。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-deepen-063）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-deepen-063）：下次重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-deepen-063）

以下命令按 Wireshark/tcpdump 抓包与空口分析与 Core Dump 与回溯分析的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-063）（补充：见「深化：Core Dump 与回溯分析：Wireshark/tcpdump 抓包与空口分析场景的操作与验收——团队席位、成本与退出迁移」）。

```bash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
sudo tcpdump -i any -nn -s0 -C 32 -W 8 -w mqtt-%Y%m%d.pcap 'tcp port 8883'
tshark -r mqtt.pcap -q -z io,stat,1,'tcp.analysis.retransmission'
# Core Dump 与回溯分析 记录：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 1196 示例：帧长 124 B、CRC16=0x86EC、RSSI -81 dBm、退避 2 s、输入约 1516 token/输出约 356 token（示例单价折算 USD 0.000882）
sha256sum evidence_D05-deepen-063.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-063）

```text
# 观测点：tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐
# 假设 1：未切换到 monitor mode 或信道不匹配
# 假设 2：过滤表达式把关键握手过滤掉
# 预期日志样例：tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
# 注入/回退：清空过滤表达式抓 100 包 → 采集证据 → 恢复环境
# 判定：抓包文件可被 tshark 解析且无丢包提示
# 方法要点：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。
```

## 记录与判定表（D05-deepen-063）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Core Dump 与回溯分析…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「深化：Core Dump 与回溯分析…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「深化：Core Dump 与回溯分析…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「深化：Core Dump 与回溯分析…」核对：复现故障并保存完整日志与 coredump（flash 读取或… | 是否满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）… | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-deepen-063） |
| 检查维度 5 | 「深化：Core Dump 与回溯分析…」核对：确认 ELF 与固件版本哈希一致，运行 espcoredump… | 是否满足「确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-deepen-063） |

## 资源与成本口径（D05-deepen-063）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1516 token / 输出约 356 token | 按示例单价折算 USD 0.000882；种子 1196 示例：帧长 124 B、CRC16=0x86EC、RSSI -81 dBm、退避 2 s、输入约 1516 token/输出约 356 token（示例单价折算 USD 0.000882） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -81 dBm，帧长 124 B，CRC16=0x86EC | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-063 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D05-deepen-063）

- **误区 1：** 把「未切换到 monitor mode 或信道不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-063）。纠正：过滤表达式把关键握手过滤掉（记录 D05-deepen-063）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D05-deepen-063）。纠正：snaplen 截断导致应用层字段缺失（记录 D05-deepen-063）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖过滤表达式把关键握手过滤掉，必须保留失败输出与 diff（D05-deepen-063）。纠正：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（记录 D05-deepen-063）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1196 示例：帧长 124 B、CRC16=0x86EC、RSSI -81 dBm、退避 2 s、输入约 1516 token/输出约 356 token（示例单价折算 USD 0.000882） 仅作口径说明，上板需仪器与环境记录（D05-deepen-063）。纠正：未切换到 monitor mode 或信道不匹配（记录 D05-deepen-063）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-063）。纠正：过滤表达式把关键握手过滤掉（记录 D05-deepen-063）。

## 核对清单（D05-deepen-063）

- [ ] 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。（D05-deepen-063）
- [ ] 确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。（D05-deepen-063）
- [ ] 检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问。（D05-deepen-063）
- [ ] 修复后用同一压力用例回归并确认不再产生新的 coredump。（D05-deepen-063）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D05-deepen-063）
- [ ] 关键握手/重连序列完整呈现（D05-deepen-063）
- [ ] 已保存 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的原始输出、退出码与版本/日期（2026-12-16…（D05-deepen-063）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D05-deepen-063）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-063）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-063）

## 相关条目（D05-deepen-063）

- 基础页：[r05-063-core-dump-packet-capture.md](r05-063-core-dump-packet-capture.md)
- 同模块关联：[r05-deepen-044-git-bisect-lorawan-weaknet-stress.md](r05-deepen-044-git-bisect-lorawan-weaknet-stress.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-deepen-063）

以下来源用于「深化：Core Dump 与回溯分析：Wireshark…」 口径核对（记录 D05-deepen-063），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-063）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-063）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-063）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-063）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-063）

---

**上一篇**：[Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册——模型路由](./r05-deepen-062-logs-breakpoints-packet-capture-routing-context.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect](./r05-deepen-064-git-bisect-packet-capture-audit-license.md)
