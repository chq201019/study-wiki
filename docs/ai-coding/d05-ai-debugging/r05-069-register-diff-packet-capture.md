---
title: "寄存器/配置差异对比：Wireshark/tcpdump 抓包与空口分析场景的操作与验收"
description: "Wireshark/tcpdump 抓包与空口分析场景下的寄存器/配置差异对比：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# 寄存器/配置差异对比：Wireshark/tcpdump 抓包与空口分析场景的操作与验收

「寄存器/配置差异对比：Wireshark/tcpdump 抓包与空口分析场景的操作与验收」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-069）。本页按寄存器/配置差异对比组织：验收命令为 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，通过标准为「保存正常与异常场景下的完整寄存器/配置 dump 及时间点（补充：见「寄存器/配置差异对比：Wireshark/tcpdump 抓包与空口分析场景的操作与验收」）。」，核验日期 2026-12-16；算例口径种子 1765 示例：帧长 93 B、CRC16=0x0155、RSSI -45 dBm、退避 1 s、输入约 685 token/输出约 445 token（示例单价折算 USD 0.000739）。

## 事实速查与参数表：寄存器/配置差异对比：Wireshark…（D05-new-069）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D05-new-069 |
| 主题焦点 | Wireshark/tcpdump 抓包与空口分析场景下的寄存器/配置差异对比：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-069 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D05-new-069 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D05-new-069 |
| 主验证命令 | `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` · 记录 D05-new-069 |
| 验收指标 | 保存正常与异常场景下的完整寄存器/配置 dump 及时间点。· 记录 D05-new-069 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D05-new-069 |

## 现场速查卡：寄存器/配置差异对比：Wireshark…（D05-new-069）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D05-new-069） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1765 示例：帧长 93 B、CRC16=0x0155、RSSI -45 dBm、退避 1 s、输入约 685 token/输出约 445 token（示例单价折算 USD 0.000739） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-069 的版本、链接与复查周期 |

## 数据与来源事实（D05-new-069）

- **事实 1：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D05-new-069）
- **事实 2：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D05-new-069）
- **事实 3：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D05-new-069）
- **事实 4：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D05-new-069）
- **事实 5：** TLS 流量只能看到 SNI（tls.handshake.extensions_server_name）与证书，应用数据需会话密钥（SSLKEYLOGFILE）才能解密。（D05-new-069）
- **事实 6：** 寄存器检查需记录芯片型号、SDK 版本、地址、复位值、当前值与读写属性。（D05-new-069）
- **事实 7：** 只读/写 1 清除（W1C）/自清除位不能按普通读写理解，写回读值可能误清中断。（D05-new-069）
- **事实 8：** 对比两份配置（正常 vs 异常）时按功能块分组：射频、时钟、GPIO、DMA、协议栈选项。（D05-new-069）
- **事实 9：** 读回寄存器后要回读确认，特别是间接寻址/页切换寄存器（如 SPI 屏、射频芯片 bank）。（D05-new-069）
- **事实 10：** 种子 1765 示例：帧长 93 B、CRC16=0x0155、RSSI -45 dBm、退避 1 s、输入约 685 token/输出约 445 token（示例单价折算 USD 0.000739）（D05-new-069）

## 场景说明与限制条件：寄存器/配置差异对比：Wireshark…（D05-new-069）

面向 Wireshark/tcpdump 抓包与空口分析的「寄存器/配置差异对比：Wireshark/tcpdump 抓包与空口分析场景的操作与验收」（D05-new-069）：先列寄存器/配置差异对比的输入/输出与判定阈值，再运行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 对照结果。（记录 S1765-9795/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S1765-9795/2）

对 D05-new-069 而言，Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D05-new-069），这是后续判定与回归的依据（S1765-9795）。复核 D05-new-069 时逐字确认：Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D05-new-069）（S1765-9795）。现场记录要点：寄存器检查需记录芯片型号、SDK 版本、地址、复位值、当前值与读写属性。（D05-new-069）；填写时附上 D05-new-069 与编号 S1765-9795。

把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：只读/写 1 清除（W1C）/自清除位不能按普通读写理解，写回读值可能误清中断。（D05-new-069），最终以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出复核（D05-new-069 / S1765-9795）。在执行记录中补充：读回寄存器后要回读确认，特别是间接寻址/页切换寄存器（如 SPI 屏、射频芯片 bank）。（D05-new-069），并由 D05-new-069 的验收清单核对（S1765-9795）。对 D05-new-069 的预算口径（S1765-9795）：输入 685 token、输出 445 token、折算 USD 0.000739；伴随 0x0155/93 B/-45 dBm/1 s 的复算参数。

团队复用时把本页的检查清单和模板放入 Wireshark/tcpdump 抓包与空口分析的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「寄存器/配置差异对比：Wireshark/tcpdump 抓包与空口分析场景的操作与验收」）。（记录 S1765-9795/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S1765-9795/4）

现场记录要点：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式；填写时附上 D05-new-069 与编号 S1765-9795。从 Wireshark/tcpdump 抓包与空口分析的观测点出发，抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s；D05-new-069 的复跑结果记入 S1765-9795。将典型故障现象：抓不到目标流量（接口/过滤/加密） 列为 D05-new-069 的必填证据（编号 S1765-9795）。编号 S1765-9795（D05-new-069）的算例条件：CRC16=0x0155，帧长 93 B，信号 -45 dBm，重试退避 1 s，预算 685+445 token（USD 0.000739）。

页面 D05-new-069 以 Wireshark/tcpdump 抓包与空口分析为中心，不做范围外改动；主线寄存器/配置差异对比，种子 1765 示例：帧长 93 B、CRC16=0x0155、RSSI -45 dBm、退避 1 s、输入约 685 token/输出约 445 token（示例单价折算 USD 0.000739）。（记录 S1765-9795/5） 对 D05-new-069 的预算口径（S1765-9795）：输入 685 token、输出 445 token、折算 USD 0.000739；伴随 0x0155/93 B/-45 dBm/1 s 的复算参数。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「寄存器/配置差异对比：Wireshark/tcpdump 抓包与空口分析场景的操作与验收」）。（记录 S1765-9795/6）

在 D05-new-069 的核查（编号 S1765-9795）中，典型故障现象：pcap 丢包（ring buffer 不足）。执行寄存器/配置差异对比时注意：日志样例：listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header)；最终由 D05-new-069 的清单核验（S1765-9795）。工作底稿里应保留这一条：未切换到 monitor mode 或信道不匹配（D05-new-069 / S1765-9795）。

## 关键要点（8 条）（D05-new-069）

1. **范围与完成定义。** 处理「寄存器/配置差异对比：Wireshark/tcpdump 抓包与空口分析场景的操作与验收」时先固定完成定义：以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 复跑并满足「保存正常与异常场景下的完整寄存器/配置 dump 及时间点。」，改动范围限定在 Wireshark/tcpdump 抓包与空口分析，不顺手修改无关模块。记录 D05-new-069：对象 Wireshark/tcpdump 抓包与空口分析，方法寄存器/配置差异对比，验收命令 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 tcpdump 手册页，噪声日志先裁剪并保留行号。本页输入标识 register-diff-packet-capture，来源锚点 tcpdump 手册页，算例/预算种子 1765 示例：帧长 93 B、CRC16=0x0155、RSSI -45 dBm、退避 1 s、输入约 685 token/输出约 445 token（示例单价折算 USD 0.000739）。
3. **事实参数与口径。** 参数与寄存器以 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8… 为准，写清单位、位宽与条件（如 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-069：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-new-069：先执行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-new-069）：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：未切换到 monitor mode 或信道不匹配；次级风险：过滤表达式把关键握手过滤掉。两者都应写成反例/失败注入并加入回归集。反例记录（D05-new-069）：未切换到 monitor mode 或信道不匹配；次级风险过滤表达式把关键握手过滤掉。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-069）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-069）：下次重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-new-069）

以下命令按 Wireshark/tcpdump 抓包与空口分析与寄存器/配置差异对比的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-069）（补充：见「寄存器/配置差异对比：Wireshark/tcpdump 抓包与空口分析场景的操作与验收」）。

```bash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
sudo tcpdump -i any -nn -s0 -C 32 -W 8 -w mqtt-%Y%m%d.pcap 'tcp port 8883'
tshark -r mqtt.pcap -q -z io,stat,1,'tcp.analysis.retransmission'
# 寄存器/配置差异对比 记录：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 1765 示例：帧长 93 B、CRC16=0x0155、RSSI -45 dBm、退避 1 s、输入约 685 token/输出约 445 token（示例单价折算 USD 0.000739）
sha256sum evidence_D05-new-069.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-069）

```text
# 观测点：tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐
# 假设 1：未切换到 monitor mode 或信道不匹配
# 假设 2：过滤表达式把关键握手过滤掉
# 预期日志样例：tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
# 注入/回退：清空过滤表达式抓 100 包 → 采集证据 → 恢复环境
# 判定：抓包文件可被 tshark 解析且无丢包提示
# 方法要点：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。；按模块分组 diff，标注地址、字段、期望值与实际值。
```

## 记录与判定表（D05-new-069）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「寄存器/配置差异对比：Wireshark…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「寄存器/配置差异对比：Wireshark…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「寄存器/配置差异对比：Wireshark…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「寄存器/配置差异对比：Wireshark…」核对：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。| 是否满足「保存正常与异常场景下的完整寄存器/配置 dump 及时间点。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-new-069） |
| 检查维度 5 | 「寄存器/配置差异对比：Wireshark…」核对：按模块分组 diff，标注地址、字段、期望值与实际值。| 是否满足「按模块分组 diff，标注地址、字段、期望值与实际值。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-new-069） |

## token/重试预算表（D05-new-069）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 685 token / 输出约 445 token | 按示例单价折算 USD 0.000739；种子 1765 示例：帧长 93 B、CRC16=0x0155、RSSI -45 dBm、退避 1 s、输入约 685 token/输出约 445 token（示例单价折算 USD 0.000739） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -45 dBm，帧长 93 B，CRC16=0x0155 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-069 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-new-069）

- **误区 1：** 把「未切换到 monitor mode 或信道不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-069）。纠正：过滤表达式把关键握手过滤掉（记录 D05-new-069）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D05-new-069）。纠正：snaplen 截断导致应用层字段缺失（记录 D05-new-069）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖过滤表达式把关键握手过滤掉，必须保留失败输出与 diff（D05-new-069）。纠正：页切换寄存器未切页读错地址；未区分复位值与运行值；写 1 清除位误操作（记录 D05-new-069）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1765 示例：帧长 93 B、CRC16=0x0155、RSSI -45 dBm、退避 1 s、输入约 685 token/输出约 445 token（示例单价折算 USD 0.000739） 仅作口径说明，上板需仪器与环境记录（D05-new-069）。纠正：未切换到 monitor mode 或信道不匹配（记录 D05-new-069）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-069）。纠正：过滤表达式把关键握手过滤掉（记录 D05-new-069）。

## 签字前检查（D05-new-069）

- [ ] 保存正常与异常场景下的完整寄存器/配置 dump 及时间点。（D05-new-069）
- [ ] 按模块分组 diff，标注地址、字段、期望值与实际值。（D05-new-069）
- [ ] 对照数据手册/参考手册确认复位值、位域与副作用。（D05-new-069）
- [ ] 修改单个字段验证因果关系并回读确认。（D05-new-069）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D05-new-069）
- [ ] 关键握手/重连序列完整呈现（D05-new-069）
- [ ] 已保存 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的原始输出、退出码与版本/日期（2026-12-16…（D05-new-069）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D05-new-069）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-069）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-069）

## 相关条目（D05-new-069）

- 配套深化页：[r05-deepen-069-register-diff-packet-capture-automation.md](r05-deepen-069-register-diff-packet-capture-automation.md)
- 同模块关联：[r05-058-fault-inject-lwip-tcp.md](r05-058-fault-inject-lwip-tcp.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-new-069）

以下来源用于「寄存器/配置差异对比：Wireshark/tcpdump…」 口径核对（记录 D05-new-069），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-069）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-069）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-069）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-069）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-069）

---

**上一篇**：[Wireshark/tcpdump 抓包与空口分析：故障注入与边界复现排错手册](./r05-068-fault-inject-packet-capture.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×修复验证与回归防复发](./r05-070-fix-regression-packet-capture.md)
