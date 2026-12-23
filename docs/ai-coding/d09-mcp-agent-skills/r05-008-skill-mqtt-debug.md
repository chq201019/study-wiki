---
title: "Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收"
description: "固化 MQTT 连接/断连/QoS 重传/证书错误排错流程；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "packet-capture", "topic/network", "topic/capture"]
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

# Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收

「Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D09-new-008）。本页按 Skill：MQTT/TLS 断连排错组织：验收命令为 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d`，通过标准为「分层排查表完整」，核验日期 2026-12-16；算例口径种子 9857 示例：帧长 25 B、CRC16=0x9831、RSSI -52 dBm、退避 4 s、输入约 377 token/输出约 377 token（示例单价折算 USD 0.000566）。

## 输入与约束锚点：Skill：MQTT/TLS…（D09-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D09-new-008 |
| 主题焦点 | 固化 MQTT 连接/断连/QoS 重传/证书错误排错流程；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/… · 记录 D09-new-008 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D09-new-008 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D09-new-008 |
| 主验证命令 | `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` · 记录 D09-new-008 |
| 验收指标 | 分层排查表完整 · 记录 D09-new-008 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D09-new-008 |

## 故障现象与参数对照：Skill：MQTT/TLS…（D09-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D09-new-008） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9857 示例：帧长 25 B、CRC16=0x9831、RSSI -52 dBm、退避 4 s、输入约 377 token/输出约 377 token（示例单价折算 USD 0.000566） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D09-new-008 的版本、链接与复查周期 |

## 可核验事实（10 条）（D09-new-008）

- **事实 1：** Skill 覆盖 CONNACK 返回码、keepalive/PINGREQ、TLS 证书/时间、QoS 幂等、client_id 冲突。（D09-new-008）
- **事实 2：** 要求采集 broker 日志、客户端日志与 8883 抓包（至少握手+断开时刻）。（D09-new-008）
- **事实 3：** 先区分网络层（TCP/TLS）与应用层（CONNACK/ACL），避免盲目改 QoS。（D09-new-008）
- **事实 4：** 输出验收：重连时间、在线时长、消息幂等与证书校验均通过。（D09-new-008）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D09-new-008）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D09-new-008）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D09-new-008）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D09-new-008）
- **事实 9：** 固化 MQTT 连接/断连/QoS 重传/证书错误排错流程：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D09-new-008）
- **事实 10：** 种子 9857 示例：帧长 25 B、CRC16=0x9831、RSSI -52 dBm、退避 4 s、输入约 377 token/输出约 377 token（示例单价折算 USD 0.000566）（D09-new-008）

## 问题背景与适用边界：Skill：MQTT/TLS…（D09-new-008）

本页 D09-new-008 处理「Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收」，对象锁定为 Wireshark/tcpdump 抓包与空口分析，方法以 Skill：MQTT/TLS 断连排错为主线，先固定种子 9857 示例：帧长 25 B、CRC16=0x9831、RSSI -52 dBm、退避 4 s、输入约 377 token/输出约 377 token（示例单价折算 USD 0.000566）。（记录 S9857-9775/1） 把正常与异常现象都转为可判定条目，并保存到 Wireshark/tcpdump 抓包与空口分析的证据目录；参数 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…。（记录 S9857-9775/2）

检查 D09-new-008 时不要漏掉：输出验收：重连时间、在线时长、消息幂等与证书校验均通过。（D09-new-008）；把它对应到编号 S9857-9775 的命令输出（补充：见「Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收」）。复核 D09-new-008 时逐字确认：Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D09-new-008）（S9857-9775）。检查 D09-new-008 时不要漏掉：Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D09-new-008）；把它对应到编号 S9857-9775 的命令输出（补充：见「Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收」）。

在执行记录中补充：固化 MQTT 连接/断连/QoS 重传/证书错误排错流程：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D09-new-008），并由 D09-new-008 的验收清单核对（S9857-9775）。把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式，最终以 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 输出复核（D09-new-008 / S9857-9775）（补充：见「Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收」）。对 D09-new-008 的预算口径（S9857-9775）：输入 377 token、输出 377 token、折算 USD 0.000566；伴随 0x9831/25 B/-52 dBm/4 s 的复算参数。

团队复用时把本页的检查清单和模板放入 Wireshark/tcpdump 抓包与空口分析的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收」）。（记录 S9857-9775/3） 本页 D09-new-008 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S9857-9775/4）

记录 D09-new-008 的关键前提：抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s；对应 S9857-9775 的证据文件。结合 Wireshark/tcpdump 抓包与空口分析的现场条件，典型故障现象：抓不到目标流量（接口/过滤/加密）；在 D09-new-008 中以 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 复验并登记 S9857-9775。检查 D09-new-008 时不要漏掉：典型故障现象：pcap 丢包（ring buffer 不足）；把它对应到编号 S9857-9775 的命令输出。示例值核对行（D09-new-008 / S9857-9775）：25 B、CRC16=0x9831、-52 dBm、退避 4 s、token 377/377、费用 USD 0.000566。

对「Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收」而言（D09-new-008），最省时间的顺序是先核对 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，再按 Skill：MQTT/TLS 断连排错执行并保留 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 的原始输出。（记录 S9857-9775/5） 示例值核对行（D09-new-008 / S9857-9775）：25 B、CRC16=0x9831、-52 dBm、退避 4 s、token 377/377、费用 USD 0.000566。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收」）。（记录 S9857-9775/6）

工作底稿里应保留这一条：日志样例：listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header)（D09-new-008 / S9857-9775）（补充：见「Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收」）。从风险控制角度，把 ACL 拒绝当网络故障；在 D09-new-008 中把它写成失败注入或回归用例（S9857-9775）。记录 D09-new-008 的关键前提：CONNACK/TLS 错误码有对应动作；对应 S9857-9775 的证据文件。

## 交付要点（8 条）（D09-new-008）

1. **范围与完成定义。** 处理「Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收」时先固定完成定义：以 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 复跑并满足「分层排查表完整」，改动范围限定在 Wireshark/tcpdump 抓包与空口分析，不顺手修改无关模块。记录 D09-new-008：对象 Wireshark/tcpdump 抓包与空口分析，方法 Skill：MQTT/TLS 断连排错，验收命令 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 skill-mqtt-debug，来源锚点 tcpdump 手册页，算例/预算种子 9857 示例：帧长 25 B、CRC16=0x9831、RSSI -52 dBm、退避 4 s、输入约 377 token/输出约 377 token（示例单价折算 USD 0.000566）。
3. **事实参数与口径。** 引用官方来源 tcpdump 手册页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D09-new-008：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D09-new-008：先执行 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D09-new-008）：分层排查表完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D09-new-008）：把 ACL 拒绝当网络故障；次级风险忽略设备时间未同步。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D09-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D09-new-008）：下次重跑 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D09-new-008）

以下命令按 Wireshark/tcpdump 抓包与空口分析与 Skill：MQTT/TLS 断连排错的路径改写后执行，输出与版本需保存到证据目录（记录 D09-new-008）。

```bash
mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d
openssl s_client -connect broker:8883 -servername broker -showcerts -tls1_2
tshark -r mqtt.pcap -Y 'mqtt.msgtype == 1 || mqtt.msgtype == 2' -V | head -60
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 9857 示例：帧长 25 B、CRC16=0x9831、RSSI -52 dBm、退避 4 s、输入约 377 token/输出约 377 token（示例单价折算 USD 0.000566）
sha256sum evidence_D09-new-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D09-new-008）

```json
{
  "topic": "skill-mqtt-debug",
  "domain": "packet-capture",
  "steps": [
    "输入现象/client_id/时间窗/日志与抓包。",
    "按层排查并输出证据逐项表。"
  ],
  "checks": [
    "分层排查表完整",
    "CONNACK/TLS 错误码有对应动作",
    "修复后 24 h 在线"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D09-new-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Skill：MQTT/TLS 断连排错——面向抓包分…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「Skill：MQTT/TLS 断连排错——面向抓包分…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「Skill：MQTT/TLS 断连排错——面向抓包分…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「Skill：MQTT/TLS 断连排错——面向抓包分…」核对：分层排查表完整 | 是否满足「分层排查表完整」 | 命令 `mosquitto_sub -h broker -p 8883 --cafile… | 通过 / 需复核（D09-new-008） |
| 检查维度 5 | 「Skill：MQTT/TLS 断连排错——面向抓包分…」核对：CONNACK/TLS 错误码有对应动作 | 是否满足「CONNACK/TLS 错误码有对应动作」 | 命令 `mosquitto_sub -h broker -p 8883 --cafile… | 通过 / 需复核（D09-new-008） |

## 时间窗口与预算（D09-new-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 377 token / 输出约 377 token | 按示例单价折算 USD 0.000566；种子 9857 示例：帧长 25 B、CRC16=0x9831、RSSI -52 dBm、退避 4 s、输入约 377 token/输出约 377 token（示例单价折算 USD 0.000566） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -52 dBm，帧长 25 B，CRC16=0x9831 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D09-new-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D09-new-008）

- **误区 1：** 把「把 ACL 拒绝当网络故障」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D09-new-008）。纠正：忽略设备时间未同步（记录 D09-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D09-new-008）。纠正：建议关闭证书校验（记录 D09-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖忽略设备时间未同步，必须保留失败输出与 diff（D09-new-008）。纠正：未区分 QoS1 重传与业务重复（记录 D09-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9857 示例：帧长 25 B、CRC16=0x9831、RSSI -52 dBm、退避 4 s、输入约 377 token/输出约 377 token（示例单价折算 USD 0.000566） 仅作口径说明，上板需仪器与环境记录（D09-new-008）。纠正：未切换到 monitor mode 或信道不匹配（记录 D09-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D09-new-008）。纠正：过滤表达式把关键握手过滤掉（记录 D09-new-008）。

## 签字前检查（D09-new-008）

- [ ] 分层排查表完整（D09-new-008）
- [ ] CONNACK/TLS 错误码有对应动作（D09-new-008）
- [ ] 修复后 24 h 在线（D09-new-008）
- [ ] QoS 幂等验证通过（D09-new-008）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D09-new-008）
- [ ] 关键握手/重连序列完整呈现（D09-new-008）
- [ ] 已保存 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 的原始输出、退出码与版本/日期（2026-12-16）（D09-new-008）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D09-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D09-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D09-new-008）

## 关联页面（D09-new-008）

- 配套深化页：[r05-deepen-008-skill-mqtt-debug-team-seat.md](r05-deepen-008-skill-mqtt-debug-team-seat.md)
- 同模块关联：[r05-002-mcp-serial-monitor.md](r05-002-mcp-serial-monitor.md)
- 跨模块阅读 D12：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)

## 引用来源与核验（D09-new-008）

以下来源用于「Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验…」 口径核对（记录 D09-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-008）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-008）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-008）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-008）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-008）

---

**上一篇**：[CoAP 与 Thread/Matter 入网场景下的Skill：BLE 连接故障分诊](./r05-007-skill-ble-triage.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：Skill：Wi-Fi 配网失败分诊（AT/UART）](./r05-009-skill-wifi-provision.md)
