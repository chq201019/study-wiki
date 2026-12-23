---
title: "面向抓包分析的调试上下文打包与脱敏全流程"
description: "Wireshark/tcpdump 抓包与空口分析场景下的调试上下文打包与脱敏：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# 面向抓包分析的调试上下文打包与脱敏全流程

「面向抓包分析的调试上下文打包与脱敏全流程」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-066）。本页按调试上下文打包与脱敏组织：验收命令为 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，通过标准为「按模板整理问题、证据、版本与约束四块内容（补充：见「面向抓包分析的调试上下文打包与脱敏全流程」）。」，核验日期 2026-12-16；算例口径种子 1474 示例：帧长 42 B、CRC16=0xAD22、RSSI -84 dBm、退避 16 s、输入约 394 token/输出约 154 token（示例单价折算 USD 0.000303）。

## 输入与约束锚点：面向抓包分析的调试上下文打包与脱敏全流程（D05-new-066）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D05-new-066 |
| 主题焦点 | Wireshark/tcpdump 抓包与空口分析场景下的调试上下文打包与脱敏：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-066 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D05-new-066 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D05-new-066 |
| 主验证命令 | `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` · 记录 D05-new-066 |
| 验收指标 | 按模板整理问题、证据、版本与约束四块内容。· 记录 D05-new-066 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D05-new-066 |

## 关键字段与命令速查表：面向抓包分析的调试上下文打包与脱敏全流程（D05-new-066）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D05-new-066） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1474 示例：帧长 42 B、CRC16=0xAD22、RSSI -84 dBm、退避 16 s、输入约 394 token/输出约 154 token（示例单价折算 USD 0.000303） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-066 的版本、链接与复查周期 |

## 10 条具体事实（D05-new-066）

- **事实 1：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D05-new-066）
- **事实 2：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D05-new-066）
- **事实 3：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D05-new-066）
- **事实 4：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D05-new-066）
- **事实 5：** TLS 流量只能看到 SNI（tls.handshake.extensions_server_name）与证书，应用数据需会话密钥（SSLKEYLOGFILE）才能解密。（D05-new-066）
- **事实 6：** 上下文包包含：问题描述、复现命令、版本/commit、配置、最小日志、抓包摘要、硬件接线图与期望结果。（D05-new-066）
- **事实 7：** 日志先按时间窗与关键字裁剪，单次提交给模型的证据建议 ≤4–8 k token 并标注文件名/行号。（D05-new-066）
- **事实 8：** 提交前脱敏：Wi-Fi 密码、MQTT 口令、TLS 私钥、设备 MAC 后 3 字节、公网 IP 与客户数据。（D05-new-066）
- **事实 9：** 抓包只提供关键帧摘要（握手、断连、重传、错误码），完整 pcap 仅本地留存。（D05-new-066）
- **事实 10：** 种子 1474 示例：帧长 42 B、CRC16=0xAD22、RSSI -84 dBm、退避 16 s、输入约 394 token/输出约 154 token（示例单价折算 USD 0.000303）（D05-new-066）

## 对象拆解与边界：面向抓包分析的调试上下文打包与脱敏全流程（D05-new-066）

「面向抓包分析的调试上下文打包与脱敏全流程」是 D05-new-066 的核心记录：对象 Wireshark/tcpdump 抓包与空口分析，方法调试上下文打包与脱敏，所有数值均标注来源/测试条件，种子 1474 示例：帧长 42 B、CRC16=0xAD22、RSSI -84 dBm、退避 16 s、输入约 394 token/输出约 154 token（示例单价折算 USD 0.000303）。（记录 S1474-8362/1） 执行顺序采用单变量：先记录基线 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S1474-8362/2）

本页证据要求写明：日志样例：listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header)，并据此记录 S1474-8362。现场核对项（D05-new-066）：未切换到 monitor mode 或信道不匹配，同时保留 S1474-8362 的原始输出。对 D05-new-066 而言，snaplen 截断导致应用层字段缺失，这是后续判定与回归的依据（S1474-8362）。

另一条可核验信息：把含密钥的完整日志/固件直接贴给云端模型；上下文过长淹没关键错误；它决定 Wireshark/tcpdump 抓包与空口分析的排错顺序与回退点（D05-new-066 / S1474-8362）。面向 Wireshark/tcpdump 抓包与空口分析，脱敏脚本扫描 token/password/private key/MAC/IP 并替换为替换标记；若偏差超阈值，按 D05-new-066 的步骤回退（S1474-8362）。本页 S1474-8362 复算样例：0xAD22（CRC16）、42 B 载荷、-84 dBm、16 s、394/154 token、USD 0.000303，记录于 D05-new-066。

事实依据来自 tcpdump 手册页与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…（补充：见「面向抓包分析的调试上下文打包与脱敏全流程」）。（记录 S1474-8362/3） 验收以「按模板整理问题、证据、版本与约束四块内容。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「面向抓包分析的调试上下文打包与脱敏全流程」）。（记录 S1474-8362/4）

在 D05-new-066 的证据表中补一行：归档原始证据与脱敏上下文包的映射关系（哈希）（编号 S1474-8362）。结合 Wireshark/tcpdump 抓包与空口分析的现场条件，Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）（补充：见「面向抓包分析的调试上下文打包与脱敏全流程」）。（D05-new-066）；在 D05-new-066 中以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 复验并登记 S1474-8362。本页证据要求写明：Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3（补充：见「面向抓包分析的调试上下文打包与脱敏全流程」）。（D05-new-066），并据此记录 S1474-8362。编号 S1474-8362（D05-new-066）的算例条件：CRC16=0xAD22，帧长 42 B，信号 -84 dBm，重试退避 16 s，预算 394+154 token（USD 0.000303）。

阅读「面向抓包分析的调试上下文打包与脱敏全流程」（D05-new-066）前先确认 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，再按调试上下文打包与脱敏收集证据并运行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。（记录 S1474-8362/5） 本页 D05-new-066 的种子算例（S1474-8362）：帧长 42 B、CRC16=0xAD22、RSSI -84 dBm、退避 16 s、输入约 394 token/输出约 154 token（USD 0.000303）。本页 D05-new-066 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S1474-8362/6）

现场记录要点：上下文包包含：问题描述、复现命令、版本/commit、配置、最小日志、抓包摘要、硬件接线图与期望结果。（D05-new-066）；填写时附上 D05-new-066 与编号 S1474-8362。面向 Wireshark/tcpdump 抓包与空口分析的交叉验证：提交前脱敏：Wi-Fi 密码、MQTT 口令、TLS 私钥、设备 MAC 后 3 字节、公网 IP 与客户数据。（D05-new-066），与 S1474-8362 对应的日志/抓包时间窗一并归档（D05-new-066）。在 D05-new-066 的核查（编号 S1474-8362）中，种子 1474 示例：帧长 42 B、CRC16=0xAD22、RSSI -84 dBm、退避 16 s、输入约 394 token/输出约 154 token（示例单价折算 USD 0.000303）（D05-new-066）。

## 交付要点（8 条）（D05-new-066）

1. **范围与完成定义。** 「面向抓包分析的调试上下文打包与脱敏全流程」的第一约束是边界：对象 Wireshark/tcpdump 抓包与空口分析，方法调试上下文打包与脱敏，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-066：对象 Wireshark/tcpdump 抓包与空口分析，方法调试上下文打包与脱敏，验收命令 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。
2. **输入证据与上下文。** 把 tcpdump 手册页的适用版本、章节与本地 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 context-pack-packet-capture，来源锚点 tcpdump 手册页，算例/预算种子 1474 示例：帧长 42 B、CRC16=0xAD22、RSSI -84 dBm、退避 16 s、输入约 394 token/输出约 154 token（示例单价折算 USD 0.000303）。
3. **事实参数与口径。** 参数与寄存器以 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8… 为准，写清单位、位宽与条件（如 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-066：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-new-066：先执行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖按模板整理问题、证据、版本与约束四块内容。与异常路径；保留 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-new-066）：按模板整理问题、证据、版本与约束四块内容。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-new-066）：未切换到 monitor mode 或信道不匹配；次级风险过滤表达式把关键握手过滤掉。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-new-066）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-066）：下次重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-new-066）

以下命令按 Wireshark/tcpdump 抓包与空口分析与调试上下文打包与脱敏的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-066）（补充：见「面向抓包分析的调试上下文打包与脱敏全流程」）。

```bash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
sudo tcpdump -i any -nn -s0 -C 32 -W 8 -w mqtt-%Y%m%d.pcap 'tcp port 8883'
tshark -r mqtt.pcap -q -z io,stat,1,'tcp.analysis.retransmission'
# 调试上下文打包与脱敏 记录：按模板整理问题、证据、版本与约束四块内容。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 1474 示例：帧长 42 B、CRC16=0xAD22、RSSI -84 dBm、退避 16 s、输入约 394 token/输出约 154 token（示例单价折算 USD 0.000303）
sha256sum evidence_D05-new-066.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-066）

```text
# 观测点：tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐
# 假设 1：未切换到 monitor mode 或信道不匹配
# 假设 2：过滤表达式把关键握手过滤掉
# 预期日志样例：tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
# 注入/回退：清空过滤表达式抓 100 包 → 采集证据 → 恢复环境
# 判定：抓包文件可被 tshark 解析且无丢包提示
# 方法要点：按模板整理问题、证据、版本与约束四块内容。；脱敏脚本扫描 token/password/private key/MAC/IP 并替换为替换标记。
```

## 证据与判定表（D05-new-066）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「面向抓包分析的调试上下文打包与脱敏全流程」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「面向抓包分析的调试上下文打包与脱敏全流程」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「面向抓包分析的调试上下文打包与脱敏全流程」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「面向抓包分析的调试上下文打包与脱敏全流程」核对：按模板整理问题、证据、版本与约束四块内容。| 是否满足「按模板整理问题、证据、版本与约束四块内容。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-new-066） |
| 检查维度 5 | 「面向抓包分析的调试上下文打包与脱敏全流程」核对：脱敏脚本扫描 token/password/private key… | 是否满足「脱敏脚本扫描 token/password/private key/MAC/IP…」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-new-066） |

## 预算、重试与时间口径（D05-new-066）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 394 token / 输出约 154 token | 按示例单价折算 USD 0.000303；种子 1474 示例：帧长 42 B、CRC16=0xAD22、RSSI -84 dBm、退避 16 s、输入约 394 token/输出约 154 token（示例单价折算 USD 0.000303） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -84 dBm，帧长 42 B，CRC16=0xAD22 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-066 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D05-new-066）

- **误区 1：** 把「未切换到 monitor mode 或信道不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-066）。纠正：过滤表达式把关键握手过滤掉（记录 D05-new-066）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D05-new-066）。纠正：snaplen 截断导致应用层字段缺失（记录 D05-new-066）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖过滤表达式把关键握手过滤掉，必须保留失败输出与 diff（D05-new-066）。纠正：把含密钥的完整日志/固件直接贴给云端模型；上下文过长淹没关键错误（记录 D05-new-066）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1474 示例：帧长 42 B、CRC16=0xAD22、RSSI -84 dBm、退避 16 s、输入约 394 token/输出约 154 token（示例单价折算 USD 0.000303） 仅作口径说明，上板需仪器与环境记录（D05-new-066）。纠正：未切换到 monitor mode 或信道不匹配（记录 D05-new-066）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-066）。纠正：过滤表达式把关键握手过滤掉（记录 D05-new-066）。

## 放行检查（D05-new-066）

- [ ] 按模板整理问题、证据、版本与约束四块内容。（D05-new-066）
- [ ] 脱敏脚本扫描 token/password/private key/MAC/IP 并替换为替换标记。（D05-new-066）
- [ ] 裁剪日志到故障前后 10 s 窗口并按模块分组。（D05-new-066）
- [ ] 归档原始证据与脱敏上下文包的映射关系（哈希）。（D05-new-066）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D05-new-066）
- [ ] 关键握手/重连序列完整呈现（D05-new-066）
- [ ] 已保存 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的原始输出、退出码与版本/日期（2026-12-16…（D05-new-066）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D05-new-066）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-066）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-066）

## 延伸阅读（D05-new-066）

- 配套深化页：[r05-deepen-066-context-pack-packet-capture-cross-tool.md](r05-deepen-066-context-pack-packet-capture-cross-tool.md)
- 同模块关联：[r05-049-register-diff-lorawan.md](r05-049-register-diff-lorawan.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-new-066）

以下来源用于「面向抓包分析的调试上下文打包与脱敏全流程」 口径核对（记录 D05-new-066），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-066）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-066）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-066）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-066）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-066）

---

**上一篇**：[Wireshark/tcpdump 抓包与空口分析假设清单与单变量实验：证据、命令与回归](./r05-065-hypothesis-loop-packet-capture.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wireshark/tcpdump 抓包与空口分析的抓包与仪器协作取证：AI 辅助调试实战](./r05-067-instrument-capture-packet-capture.md)
