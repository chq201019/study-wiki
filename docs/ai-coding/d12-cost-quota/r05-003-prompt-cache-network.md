---
title: "提示缓存与重复任务复用——面向抓包分析的操作与验收"
description: "利用服务端/本地提示缓存降低重复调试问答成本与延迟；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d12", "成本与配额管理", "packet-capture", "topic/network", "topic/capture"]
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

# 提示缓存与重复任务复用——面向抓包分析的操作与验收

「提示缓存与重复任务复用——面向抓包分析的操作与验收」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D12-new-003）。本页按提示缓存与重复任务复用组织：验收命令为 `python3 tools/prompt_cache_stats.py --since 2026-12-01`，通过标准为「缓存命中率可测」，核验日期 2026-12-16；算例口径种子 2426 示例：帧长 34 B、CRC16=0x375A、RSSI -46 dBm、退避 2 s、输入约 1346 token/输出约 146 token（示例单价折算 USD 0.000579）。

## 输入与约束锚点：提示缓存与重复任务复用——面向抓包分析的…（D12-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D12-new-003 |
| 主题焦点 | 利用服务端/本地提示缓存降低重复调试问答成本与延迟；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/… · 记录 D12-new-003 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D12-new-003 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D12-new-003 |
| 主验证命令 | `python3 tools/prompt_cache_stats.py --since 2026-12-01` · 记录 D12-new-003 |
| 验收指标 | 缓存命中率可测 · 记录 D12-new-003 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D12-new-003 |

## 寄存器与命令速查：提示缓存与重复任务复用——面向抓包分析的操作…（D12-new-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D12-new-003） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2426 示例：帧长 34 B、CRC16=0x375A、RSSI -46 dBm、退避 2 s、输入约 1346 token/输出约 146 token（示例单价折算 USD 0.000579） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D12-new-003 的版本、链接与复查周期 |

## 核验事实列表（D12-new-003）

- **事实 1：** 稳定前缀（系统规则、工具 schema、项目约定）放最前，变化证据放后面，提升缓存命中。（D12-new-003）
- **事实 2：** 记录缓存命中 token 与未命中 token 比例，核对供应商缓存计价规则。（D12-new-003）
- **事实 3：** 对重复问题建本地 FAQ/模板缓存，避免每次重算。（D12-new-003）
- **事实 4：** 缓存键包含模型版本与规则版本，变更时失效防止旧答案。（D12-new-003）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D12-new-003）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D12-new-003）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D12-new-003）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D12-new-003）
- **事实 9：** 利用服务端/本地提示缓存降低重复调试问答成本与延迟：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D12-new-003）
- **事实 10：** 种子 2426 示例：帧长 34 B、CRC16=0x375A、RSSI -46 dBm、退避 2 s、输入约 1346 token/输出约 146 token（示例单价折算 USD 0.000579）（D12-new-003）

## 适用场景与风险边界：提示缓存与重复任务复用——面向抓包分析的…（D12-new-003）

围绕「提示缓存与重复任务复用——面向抓包分析的操作与验收」（记录 D12-new-003），工程对象是 Wireshark/tcpdump 抓包与空口分析，本轮用提示缓存与重复任务复用把现象、证据与验收拆成可复跑步骤，种子 2426 示例：帧长 34 B、CRC16=0x375A、RSSI -46 dBm、退避 2 s、输入约 1346 token/输出约 146 token（示例单价折算 USD 0.000579）。（记录 S2426-4801/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S2426-4801/2）

复核 D12-new-003 时逐字确认：802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data（S2426-4801）。对 D12-new-003 的验收而言，tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐；核对通过后登记 S2426-4801。现场记录要点：典型故障现象：802.11 管理帧缺失（未开 monitor）；填写时附上 D12-new-003 与编号 S2426-4801。

面向 Wireshark/tcpdump 抓包与空口分析，典型故障现象：pcap 丢包（ring buffer 不足）；若偏差超阈值，按 D12-new-003 的步骤回退（S2426-4801）。执行提示缓存与重复任务复用时注意：日志样例：listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header)；最终由 D12-new-003 的清单核验（S2426-4801）。编号 S2426-4801（D12-new-003）的算例条件：CRC16=0x375A，帧长 34 B，信号 -46 dBm，重试退避 2 s，预算 1346+146 token（USD 0.000579）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「提示缓存与重复任务复用——面向抓包分析的操作与验收」）。（记录 S2426-4801/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S2426-4801/4）

对 D12-new-003 而言，前缀频繁变化导致 0 命中，这是后续判定与回归的依据（S2426-4801）。执行提示缓存与重复任务复用时注意：记录缓存命中 token 与未命中 token 比例，核对供应商缓存计价规则。（D12-new-003）；最终由 D12-new-003 的清单核验（S2426-4801）（补充：见「提示缓存与重复任务复用——面向抓包分析的操作与验收」）。具体到 D12-new-003：缓存键包含模型版本与规则版本，变更时失效防止旧答案。（D12-new-003）。示例值核对行（D12-new-003 / S2426-4801）：34 B、CRC16=0x375A、-46 dBm、退避 2 s、token 1346/146、费用 USD 0.000579。

页面 D12-new-003 以 Wireshark/tcpdump 抓包与空口分析为中心，不做范围外改动；主线提示缓存与重复任务复用，种子 2426 示例：帧长 34 B、CRC16=0x375A、RSSI -46 dBm、退避 2 s、输入约 1346 token/输出约 146 token（示例单价折算 USD 0.000579）。（记录 S2426-4801/5） 编号 S2426-4801（D12-new-003）的算例条件：CRC16=0x375A，帧长 34 B，信号 -46 dBm，重试退避 2 s，预算 1346+146 token（USD 0.000579）。最终交付包含：证据包、命令记录、种子 2426 示例：帧长 34 B、CRC16=0x375A、RSSI -46 dBm、退避 2 s、输入约 1346 token/输出约 146 token（示例单价折算 USD 0.000579） 的预算说明、风险清单与验收签字。（记录 S2426-4801/6）

围绕 D12-new-003，Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D12-new-003）；该条对应记录编号 S2426-4801。执行提示缓存与重复任务复用时注意：Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D12-new-003）；最终由 D12-new-003 的清单核验（S2426-4801）（补充：见「提示缓存与重复任务复用——面向抓包分析的操作与验收」）。现场核对项（D12-new-003）：种子 2426 示例：帧长 34 B、CRC16=0x375A、RSSI -46 dBm、退避 2 s、输入约 1346 token/输出约 146 token（示例单价折算 USD 0.000579）（D12-new-003），同时保留 S2426-4801 的原始输出。

## 核心操作要点（8 条）（D12-new-003）

1. **范围与完成定义。** 「提示缓存与重复任务复用——面向抓包分析的操作与验收」的第一约束是边界：对象 Wireshark/tcpdump 抓包与空口分析，方法提示缓存与重复任务复用，禁止把示例值当实测，任何范围外优化另立任务。记录 D12-new-003：对象 Wireshark/tcpdump 抓包与空口分析，方法提示缓存与重复任务复用，验收命令 `python3 tools/prompt_cache_stats.py --since 2026-12-01`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 tcpdump 手册页，噪声日志先裁剪并保留行号。本页输入标识 prompt-cache-network，来源锚点 tcpdump 手册页，算例/预算种子 2426 示例：帧长 34 B、CRC16=0x375A、RSSI -46 dBm、退避 2 s、输入约 1346 token/输出约 146 token（示例单价折算 USD 0.000579）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 2426 示例：帧长 34 B、CRC16=0x375A、RSSI -46 dBm、退避 2 s、输入约 1346 token/输出约 146 token（示例单价折算 USD 0.000579） 仅用于说明计算口径。核验口径 D12-new-003：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D12-new-003：先执行 `python3 tools/prompt_cache_stats.py --since 2026-12-01` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D12-new-003）：缓存命中率可测；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D12-new-003）：前缀频繁变化导致 0 命中；次级风险缓存旧规则答案未失效。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D12-new-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D12-new-003）：下次重跑 `python3 tools/prompt_cache_stats.py --since 2026-12-01`，更新来源日期与遗留项清单。

## 可执行示例与模板（D12-new-003）

以下命令按 Wireshark/tcpdump 抓包与空口分析与提示缓存与重复任务复用的路径改写后执行，输出与版本需保存到证据目录（记录 D12-new-003）。

```bash
python3 tools/prompt_cache_stats.py --since 2026-12-01
grep -n 'cache_control\|cache' config.json
python3 tools/bench_cache.py --repeat 20
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 2426 示例：帧长 34 B、CRC16=0x375A、RSSI -46 dBm、退避 2 s、输入约 1346 token/输出约 146 token（示例单价折算 USD 0.000579）
sha256sum evidence_D12-new-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D12-new-003）

```json
{
  "topic": "prompt-cache-network",
  "domain": "packet-capture",
  "steps": [
    "整理稳定前缀与可变部分。",
    "开启缓存并记录命中率。"
  ],
  "checks": [
    "缓存命中率可测",
    "成本/延迟下降",
    "版本变更自动失效"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D12-new-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「提示缓存与重复任务复用——面向抓包分析的操作与验收」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「提示缓存与重复任务复用——面向抓包分析的操作与验收」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「提示缓存与重复任务复用——面向抓包分析的操作与验收」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「提示缓存与重复任务复用——面向抓包分析的操作与验收」核对：缓存命中率可测 | 是否满足「缓存命中率可测」 | 命令 `python3 tools/prompt_cache_stats.py --since… | 通过 / 需复核（D12-new-003） |
| 检查维度 5 | 「提示缓存与重复任务复用——面向抓包分析的操作与验收」核对：成本/延迟下降 | 是否满足「成本/延迟下降」 | 命令 `python3 tools/prompt_cache_stats.py --since… | 通过 / 需复核（D12-new-003） |

## 资源与成本口径（D12-new-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1346 token / 输出约 146 token | 按示例单价折算 USD 0.000579；种子 2426 示例：帧长 34 B、CRC16=0x375A、RSSI -46 dBm、退避 2 s、输入约 1346 token/输出约 146 token（示例单价折算 USD 0.000579） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -46 dBm，帧长 34 B，CRC16=0x375A | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D12-new-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D12-new-003）

- **误区 1：** 把「前缀频繁变化导致 0 命中」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D12-new-003）。纠正：缓存旧规则答案未失效（记录 D12-new-003）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D12-new-003）。纠正：缓存计价理解错误（记录 D12-new-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖缓存旧规则答案未失效，必须保留失败输出与 diff（D12-new-003）。纠正：缓存含敏感数据未隔离（记录 D12-new-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2426 示例：帧长 34 B、CRC16=0x375A、RSSI -46 dBm、退避 2 s、输入约 1346 token/输出约 146 token（示例单价折算 USD 0.000579） 仅作口径说明，上板需仪器与环境记录（D12-new-003）。纠正：未切换到 monitor mode 或信道不匹配（记录 D12-new-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D12-new-003）。纠正：过滤表达式把关键握手过滤掉（记录 D12-new-003）。

## 核对清单（D12-new-003）

- [ ] 缓存命中率可测（D12-new-003）
- [ ] 成本/延迟下降（D12-new-003）
- [ ] 版本变更自动失效（D12-new-003）
- [ ] 敏感数据不跨租户（D12-new-003）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D12-new-003）
- [ ] 关键握手/重连序列完整呈现（D12-new-003）
- [ ] 已保存 `python3 tools/prompt_cache_stats.py --since 2026-12-01` 的原始输出、退出码与版本/日期（2026-12-16）（D12-new-003）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D12-new-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D12-new-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D12-new-003）

## 关联页面（D12-new-003）

- 配套深化页：[r05-deepen-003-prompt-cache-network-mcp-perm.md](r05-deepen-003-prompt-cache-network-mcp-perm.md)
- 同模块关联：[r05-002-log-compression-budget.md](r05-002-log-compression-budget.md)
- 跨模块阅读 D15：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)

## 来源与口径核对（D12-new-003）

以下来源用于「提示缓存与重复任务复用——面向抓包分析的操作与验收」 口径核对（记录 D12-new-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-003）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-003）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-003）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-003）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-003）

---

**上一篇**：[CoAP 与 Thread/Matter 入网场景下的长日志压缩与预算](./r05-002-log-compression-budget.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：批量调试任务成本（AT/UART）](./r05-004-batch-debug-jobs.md)
