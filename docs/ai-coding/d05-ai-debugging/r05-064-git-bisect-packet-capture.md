---
title: "AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect 二分定位"
description: "Wireshark/tcpdump 抓包与空口分析场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect 二分定位

「AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect 二分定位」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-064）。本页按 Git Bisect 二分定位组织：验收命令为 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，通过标准为「找到最近可用的 good 标签/提交与当前 bad 提交（补充：见「AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect 二分定位」）。」，核验日期 2026-12-16；算例口径种子 1280 示例：帧长 88 B、CRC16=0x7500、RSSI -55 dBm、退避 1 s、输入约 1600 token/输出约 440 token（示例单价折算 USD 0.001008）。

## 场景锚点与输入事实：AI 辅助调试——Wireshark…（D05-new-064）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D05-new-064 |
| 主题焦点 | Wireshark/tcpdump 抓包与空口分析场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-064 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D05-new-064 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D05-new-064 |
| 主验证命令 | `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` · 记录 D05-new-064 |
| 验收指标 | 找到最近可用的 good 标签/提交与当前 bad 提交。· 记录 D05-new-064 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D05-new-064 |

## 硬件/网络参数速查：AI 辅助调试——Wireshark…（D05-new-064）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D05-new-064） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1280 示例：帧长 88 B、CRC16=0x7500、RSSI -55 dBm、退避 1 s、输入约 1600 token/输出约 440 token（示例单价折算 USD 0.001008） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-064 的版本、链接与复查周期 |

## 本页事实清单（D05-new-064）

- **事实 1：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D05-new-064）
- **事实 2：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D05-new-064）
- **事实 3：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D05-new-064）
- **事实 4：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D05-new-064）
- **事实 5：** TLS 流量只能看到 SNI（tls.handshake.extensions_server_name）与证书，应用数据需会话密钥（SSLKEYLOGFILE）才能解密。（D05-new-064）
- **事实 6：** git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-new-064）
- **事实 7：** 自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-new-064）
- **事实 8：** 验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-new-064）
- **事实 9：** 二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-new-064）
- **事实 10：** 种子 1280 示例：帧长 88 B、CRC16=0x7500、RSSI -55 dBm、退避 1 s、输入约 1600 token/输出约 440 token（示例单价折算 USD 0.001008）（D05-new-064）

## 场景说明与限制条件：AI 辅助调试——Wireshark…（D05-new-064）

本页 D05-new-064 处理「AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect 二分定位」，对象锁定为 Wireshark/tcpdump 抓包与空口分析，方法以 Git Bisect 二分定位为主线，先固定种子 1280 示例：帧长 88 B、CRC16=0x7500、RSSI -55 dBm、退避 1 s、输入约 1600 token/输出约 440 token（示例单价折算 USD 0.001008）。（记录 S1280-5541/1） 操作时先读 tcpdump 手册页的版本与章节，再对照本地 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出；若结果不符，回到 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8… 检查配置差异。（记录 S1280-5541/2）

现场核对项（D05-new-064）：未切换到 monitor mode 或信道不匹配，同时保留 S1280-5541 的原始输出。现场记录要点：snaplen 截断导致应用层字段缺失；填写时附上 D05-new-064 与编号 S1280-5541。围绕 D05-new-064，找到最近可用的 good 标签/提交与当前 bad 提交；该条对应记录编号 S1280-5541。

面向 Wireshark/tcpdump 抓包与空口分析的交叉验证：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码，与 S1280-5541 对应的日志/抓包时间窗一并归档（D05-new-064）。从风险控制角度，查看该提交 diff 与测试，修复并在同用例上回归；在 D05-new-064 中把它写成失败注入或回归用例（S1280-5541）。编号 S1280-5541（D05-new-064）的算例条件：CRC16=0x7500，帧长 88 B，信号 -55 dBm，重试退避 1 s，预算 1600+440 token（USD 0.001008）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 tcpdump 手册页的版本与访问日期（补充：见「AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect 二分定位」）。（记录 S1280-5541/3） 最终交付包含：证据包、命令记录、种子 1280 示例：帧长 88 B、CRC16=0x7500、RSSI -55 dBm、退避 1 s、输入约 1600 token/输出约 440 token（示例单价折算 USD 0.001008） 的预算说明、风险清单与验收签字。（记录 S1280-5541/4）

本页证据要求写明：Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）（补充：见「AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect 二分定位」）。（D05-new-064），并据此记录 S1280-5541。把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3（补充：见「AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect 二分定位」）。（D05-new-064），最终以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出复核（D05-new-064 / S1280-5541）。把以下内容写入 D05-new-064 的复现记录：git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-new-064）（S1280-5541）。对 D05-new-064 的预算口径（S1280-5541）：输入 1600 token、输出 440 token、折算 USD 0.001008；伴随 0x7500/88 B/-55 dBm/1 s 的复算参数。

面向 Wireshark/tcpdump 抓包与空口分析的「AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect 二分定位」（D05-new-064）：先列 Git Bisect 二分定位的输入/输出与判定阈值，再运行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 对照结果。（记录 S1280-5541/5） 编号 S1280-5541（D05-new-064）的算例条件：CRC16=0x7500，帧长 88 B，信号 -55 dBm，重试退避 1 s，预算 1600+440 token（USD 0.001008）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect 二分定位」）。（记录 S1280-5541/6）

对 D05-new-064 的验收而言，验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-new-064）；核对通过后登记 S1280-5541。从风险控制角度，种子 1280 示例：帧长 88 B、CRC16=0x7500、RSSI -55 dBm、退避 1 s、输入约 1600 token/输出约 440 token（示例单价折算 USD 0.001008）（D05-new-064）；在 D05-new-064 中把它写成失败注入或回归用例（S1280-5541）。将 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data 列为 D05-new-064 的必填证据（编号 S1280-5541）。

## 方法要点（8 条）（D05-new-064）

1. **范围与完成定义。** 处理「AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect 二分定位」时先固定完成定义：以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 复跑并满足「找到最近可用的 good 标签/提交与当前 bad 提交。」，改动范围限定在 Wireshark/tcpdump 抓包与空口分析，不顺手修改无关模块。记录 D05-new-064：对象 Wireshark/tcpdump 抓包与空口分析，方法 Git Bisect 二分定位，验收命令 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。
2. **输入证据与上下文。** 把 tcpdump 手册页的适用版本、章节与本地 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 git-bisect-packet-capture，来源锚点 tcpdump 手册页，算例/预算种子 1280 示例：帧长 88 B、CRC16=0x7500、RSSI -55 dBm、退避 1 s、输入约 1600 token/输出约 440 token（示例单价折算 USD 0.001008）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 1280 示例：帧长 88 B、CRC16=0x7500、RSSI -55 dBm、退避 1 s、输入约 1600 token/输出约 440 token（示例单价折算 USD 0.001008） 仅用于说明计算口径。核验口径 D05-new-064：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-new-064：先执行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖找到最近可用的 good 标签/提交与当前 bad 提交。与异常路径；保留 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-new-064）：找到最近可用的 good 标签/提交与当前 bad 提交。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-new-064）：未切换到 monitor mode 或信道不匹配；次级风险过滤表达式把关键握手过滤掉。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 1280 示例：帧长 88 B、CRC16=0x7500、RSSI -55 dBm、退避 1 s、输入约 1600 token/输出约 440 token（示例单价折算 USD 0.001008） 记录。边界记录（D05-new-064）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-new-064）：下次重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D05-new-064）

以下命令按 Wireshark/tcpdump 抓包与空口分析与 Git Bisect 二分定位的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-064）（补充：见「AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect 二分定位」）。

```bash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
sudo tcpdump -i any -nn -s0 -C 32 -W 8 -w mqtt-%Y%m%d.pcap 'tcp port 8883'
tshark -r mqtt.pcap -q -z io,stat,1,'tcp.analysis.retransmission'
# Git Bisect 二分定位 记录：找到最近可用的 good 标签/提交与当前 bad 提交。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 1280 示例：帧长 88 B、CRC16=0x7500、RSSI -55 dBm、退避 1 s、输入约 1600 token/输出约 440 token（示例单价折算 USD 0.001008）
sha256sum evidence_D05-new-064.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-064）

```text
# 观测点：tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐
# 假设 1：未切换到 monitor mode 或信道不匹配
# 假设 2：过滤表达式把关键握手过滤掉
# 预期日志样例：tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
# 注入/回退：清空过滤表达式抓 100 包 → 采集证据 → 恢复环境
# 判定：抓包文件可被 tshark 解析且无丢包提示
# 方法要点：找到最近可用的 good 标签/提交与当前 bad 提交。；编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。
```

## 风险与证据矩阵（D05-new-064）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「AI 辅助调试——Wireshark/tcpdump…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「AI 辅助调试——Wireshark/tcpdump…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「AI 辅助调试——Wireshark/tcpdump…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「AI 辅助调试——Wireshark/tcpdump…」核对：找到最近可用的 good 标签/提交与当前 bad 提交。| 是否满足「找到最近可用的 good 标签/提交与当前 bad 提交。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-new-064） |
| 检查维度 5 | 「AI 辅助调试——Wireshark/tcpdump…」核对：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本… | 是否满足「编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-new-064） |

## 时间窗口与预算（D05-new-064）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1600 token / 输出约 440 token | 按示例单价折算 USD 0.001008；种子 1280 示例：帧长 88 B、CRC16=0x7500、RSSI -55 dBm、退避 1 s、输入约 1600 token/输出约 440 token（示例单价折算 USD 0.001008） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -55 dBm，帧长 88 B，CRC16=0x7500 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-064 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D05-new-064）

- **误区 1：** 把「未切换到 monitor mode 或信道不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-064）。纠正：过滤表达式把关键握手过滤掉（记录 D05-new-064）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D05-new-064）。纠正：snaplen 截断导致应用层字段缺失（记录 D05-new-064）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖过滤表达式把关键握手过滤掉，必须保留失败输出与 diff（D05-new-064）。纠正：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去（记录 D05-new-064）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1280 示例：帧长 88 B、CRC16=0x7500、RSSI -55 dBm、退避 1 s、输入约 1600 token/输出约 440 token（示例单价折算 USD 0.001008） 仅作口径说明，上板需仪器与环境记录（D05-new-064）。纠正：未切换到 monitor mode 或信道不匹配（记录 D05-new-064）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-064）。纠正：过滤表达式把关键握手过滤掉（记录 D05-new-064）。

## 放行检查（D05-new-064）

- [ ] 找到最近可用的 good 标签/提交与当前 bad 提交。（D05-new-064）
- [ ] 编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。（D05-new-064）
- [ ] 运行 git bisect run 自动定位首个坏提交。（D05-new-064）
- [ ] 查看该提交 diff 与测试，修复并在同用例上回归。（D05-new-064）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D05-new-064）
- [ ] 关键握手/重连序列完整呈现（D05-new-064）
- [ ] 已保存 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的原始输出、退出码与版本/日期（2026-12-16…（D05-new-064）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D05-new-064）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-064）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-064）

## 延伸阅读（D05-new-064）

- 配套深化页：[r05-deepen-064-git-bisect-packet-capture-audit-license.md](r05-deepen-064-git-bisect-packet-capture-audit-license.md)
- 同模块关联：[r05-043-core-dump-lorawan.md](r05-043-core-dump-lorawan.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-new-064）

以下来源用于「AI 辅助调试——Wireshark/tcpdump…」 口径核对（记录 D05-new-064），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「AI 辅助调试——Wireshark/tcpdump 抓包与空口分析×Git Bisect 二分定位」）。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-064）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-064）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-064）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-064）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-064）

---

**上一篇**：[Core Dump 与回溯分析：Wireshark/tcpdump 抓包与空口分析场景的操作与验](./r05-063-core-dump-packet-capture.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wireshark/tcpdump 抓包与空口分析假设清单与单变量实验：证据、命令与回归](./r05-065-hypothesis-loop-packet-capture.md)
