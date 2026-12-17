---
title: "成本核算口径与公式：抓包分析 R05 实战"
description: "统一 token、缓存、重试与工具调用的成本公式，避免口径混乱；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer /…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r05", "成本与配额管理", "新写", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 成本核算口径与公式：抓包分析 R05 实战

「成本核算口径与公式：抓包分析 R05 实战」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D12-new-011）。 本页按 成本核算口径与公式 组织：验收命令为 `python3 tools/cost_formula.py --in 12000 --out 800 --cache-rea…`，通过标准为「公式有单测覆盖」，核验日期 2026-12-16；算例口径 种子 3202 示例：帧长 90 B、CRC16=0x17E2、RSSI -52 dBm、退避 4 s、输入约 722 token/输出约 442 token（示例单价折算 USD 0.000747）。

## 工程锚点表：成本核算口径与公式：抓包分析 R05…（D12-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D12-new-011 |
| 主题焦点 | 统一 token、缓存、重试与工具调用的成本公式，避免口径混乱；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi… · 记录 D12-new-011 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D12-new-011 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D12-new-011 |
| 主验证命令 | `python3 tools/cost_formula.py --in 12000 --out 800 --cache-rea…` · 记录 D12-new-011 |
| 验收指标 | 公式有单测覆盖 · 记录 D12-new-011 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D12-new-011 |

## 参数、时序与日志速查：成本核算口径与公式：抓包分析 R05 实战（D12-new-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象 抓包分析（D12-new-011） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3202 示例：帧长 90 B、CRC16=0x17E2、RSSI -52 dBm、退避 4 s、输入约 722 token/输出约 442 token（示例单价折算 USD 0.000747） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D12-new-011 的版本、链接与复查周期 |

## 核验事实列表（D12-new-011）

- **事实 1：** 基本公式：成本 = 输入 token×输入单价 + 输出 token×输出单价 + 缓存读/写 token×对应单价 + 工具调用费。（D12-new-011）
- **事实 2：** 所有单价标注货币、单位（每百万 token）、模型版本与核对日期。（D12-new-011）
- **事实 3：** 重试/失败调用单独列示，同时给出「每成功任务成本 = 总成本 / 成功任务数」。（D12-new-011）
- **事实 4：** 不同供应商计价差异（按 token/按请求/包月）要换算到可比口径。（D12-new-011）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D12-new-011）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D12-new-011）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D12-new-011）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D12-new-011）
- **事实 9：** 统一 token、缓存、重试与工具调用的成本公式，避免口径混乱：本页采用 Wireshark/tcpdump 抓包与空口分析 作为落地对象，示例值均标注条件（D12-new-011）
- **事实 10：** 种子 3202 示例：帧长 90 B、CRC16=0x17E2、RSSI -52 dBm、退避 4 s、输入约 722 token/输出约 442 token（示例单价折算 USD 0.000747）（D12-new-011）

## 工程边界与上下文：成本核算口径与公式：抓包分析 R05…（D12-new-011）

页面 D12-new-011 面向需要交付结果的读者：核心是 Wireshark/tcpdump 抓包与空口分析 的 成本核算口径与公式，参数按 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… 核对，种子 3202 示例：帧长 90 B、CRC16=0x17E2、RSSI -52 dBm、退避 4 s、输入约 722 token/输出约 442 token（示例单价折算 USD 0.000747）。（记录 S3202-5395/1） 操作时先读 tcpdump 手册页 的版本与章节，再对照本地 `python3 tools/cost_formula.py --in 12000 --out 800 --cache-rea…` 输出；若结果不符，回到 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8… 检查配置差异。（记录 S3202-5395/2）

在 D12-new-011 的核查（编号 S3202-5395）中，snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式。 记录 D12-new-011 的关键前提：抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s；对应 S3202-5395 的证据文件。 工作底稿里应保留这一条：典型故障现象：抓不到目标流量（接口/过滤/加密）（D12-new-011 / S3202-5395）（补充：见「成本核算口径与公式：抓包分析 R05 实战」）。

结合 成本核算口径与公式，典型故障现象：802.11 管理帧缺失（未开 monitor）；若与预期不符，按 S3202-5395 回到原始证据定位（D12-new-011）。 面向 Wireshark/tcpdump 抓包与空口分析，日志样例：tcpdump: verbose output suppressed, use -v or -vv for full protocol decode；若偏差超阈值，按 D12-new-011 的步骤回退（S3202-5395）。 编号 S3202-5395（D12-new-011）的算例条件：CRC16=0x17E2，帧长 90 B，信号 -52 dBm，重试退避 4 s，预算 722+442 token（USD 0.000747）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 tcpdump 手册页 的版本与访问日期（补充：见「成本核算口径与公式：抓包分析 R05 实战」）。（记录 S3202-5395/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S3202-5395/4）

围绕 D12-new-011，日志样例：tshark: 1234 packets captured；该条对应记录编号 S3202-5395。 从风险控制角度，基本公式：成本 = 输入 token×输入单价 + 输出 token×输出单价 + 缓存读/写 token×对应单价 + 工具调用费。（D12-new-011）；在 D12-new-011 中把它写成失败注入或回归用例（S3202-5395）。 将 重试/失败调用单独列示，同时给出「每成功任务成本 = 总成本 / 成功任务数」。（D12-new-011） 列为 D12-new-011 的必填证据（编号 S3202-5395）。 本页 S3202-5395 复算样例：0x17E2（CRC16）、90 B 载荷、-52 dBm、4 s、722/442 token、USD 0.000747，记录于 D12-new-011。

「成本核算口径与公式：抓包分析 R05 实战」（D12-new-011）不假设读者记住手册细节，先把 Wireshark/tcpdump 抓包与空口分析 的寄存器/协议字段与 成本核算口径与公式 的观测点放到同一证据目录。（记录 S3202-5395/5） 编号 S3202-5395（D12-new-011）的算例条件：CRC16=0x17E2，帧长 90 B，信号 -52 dBm，重试退避 4 s，预算 722+442 token（USD 0.000747）。 最终交付包含：证据包、命令记录、种子 3202 示例：帧长 90 B、CRC16=0x17E2、RSSI -52 dBm、退避 4 s、输入约 722 token/输出约 442 token（示例单价折算 USD 0.000747） 的预算说明、风险清单与验收签字。（记录 S3202-5395/6）

在 D12-new-011 的核查（编号 S3202-5395）中，tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D12-new-011）。 面向 Wireshark/tcpdump 抓包与空口分析，802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication（补充：见「成本核算口径与公式：抓包分析 R05 实战」）。（D12-new-011）；若偏差超阈值，按 D12-new-011 的步骤回退（S3202-5395）。 工作底稿里应保留这一条：统一 token、缓存、重试与工具调用的成本公式，避免口径混乱：本页采用 Wireshark/tcpdump 抓包与空口分析 作为落地对象，示例值均标注条件（D12-new-011）（D12-new-011 / S3202-5395）。

## 操作要点（8 条）（D12-new-011）

1. **范围与完成定义。** 「成本核算口径与公式：抓包分析 R05 实战」的第一约束是边界：对象 Wireshark/tcpdump 抓包与空口分析，方法 成本核算口径与公式，禁止把示例值当实测，任何范围外优化另立任务。 记录 D12-new-011：对象 Wireshark/tcpdump 抓包与空口分析，方法 成本核算口径与公式，验收命令 `python3 tools/cost_formula.py --in 12000 --out 800 --cache-rea…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 cost-accounting-formula，来源锚点 tcpdump 手册页，算例/预算 种子 3202 示例：帧长 90 B、CRC16=0x17E2、RSSI -52 dBm、退避 4 s、输入约 722 token/输出约 442 token（示例单价折算 USD 0.000747）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 3202 示例：帧长 90 B、CRC16=0x17E2、RSSI -52 dBm、退避 4 s、输入约 722 token/输出约 442 token（示例单价折算 USD 0.000747） 仅用于说明计算口径。 核验口径 D12-new-011：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D12-new-011：先执行 `python3 tools/cost_formula.py --in 12000 --out 800 --cache-rea…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 公式有单测覆盖 与异常路径；保留 `python3 tools/cost_formula.py --in 12000 --out 800 --cache-rea…` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D12-new-011）：公式有单测覆盖；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：输入/输出单价混用；次级风险：缓存读写按普通输入算。两者都应写成反例/失败注入并加入回归集。 反例记录（D12-new-011）：输入/输出单价混用；次级风险 缓存读写按普通输入算。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D12-new-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/cost_formula.py --in 12000 --out 800 --cache-rea…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D12-new-011）：下次重跑 `python3 tools/cost_formula.py --in 12000 --out 800 --cache-rea…`，更新来源日期与遗留项清单。

## 可执行示例与模板（D12-new-011）

以下命令按 Wireshark/tcpdump 抓包与空口分析 与 成本核算口径与公式 的路径改写后执行，输出与版本需保存到证据目录（记录 D12-new-011）。

```bash
python3 tools/cost_formula.py --in 12000 --out 800 --cache-read 6000 --price price_table_2026-12.json
pytest tests/test_cost_formula.py -q
grep -n 'price_table' src/billing/*.py
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 3202 示例：帧长 90 B、CRC16=0x17E2、RSSI -52 dBm、退避 4 s、输入约 722 token/输出约 442 token（示例单价折算 USD 0.000747）
sha256sum evidence_D12-new-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D12-new-011）

```json
{
  "topic": "cost-accounting-formula",
  "domain": "packet-capture",
  "steps": [
    "确定单价表与计价日期。",
    "实现统一计费函数与单测。"
  ],
  "checks": [
    "公式有单测覆盖",
    "单价表带版本/日期",
    "抽样与账单一致"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D12-new-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「成本核算口径与公式：抓包分析 R05 实战」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「成本核算口径与公式：抓包分析 R05 实战」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「成本核算口径与公式：抓包分析 R05 实战」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「成本核算口径与公式：抓包分析 R05 实战」核对：公式有单测覆盖 | 是否满足「公式有单测覆盖」 | 命令 `python3 tools/cost_formula.py --in 12000… | 通过 / 需复核（D12-new-011） |
| 检查维度 5 | 「成本核算口径与公式：抓包分析 R05 实战」核对：单价表带版本/日期 | 是否满足「单价表带版本/日期」 | 命令 `python3 tools/cost_formula.py --in 12000… | 通过 / 需复核（D12-new-011） |

## token/重试预算表（D12-new-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 722 token / 输出约 442 token | 按示例单价折算 USD 0.000747；种子 3202 示例：帧长 90 B、CRC16=0x17E2、RSSI -52 dBm、退避 4 s、输入约 722 token/输出约 442 token（示例单价折算 USD 0.000747） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -52 dBm，帧长 90 B，CRC16=0x17E2 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D12-new-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D12-new-011）

- **误区 1：** 把「输入/输出单价混用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D12-new-011）。 纠正：缓存读写按普通输入算（记录 D12-new-011）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页 的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析 匹配（D12-new-011）。 纠正：未注明明细导致对不上账单（记录 D12-new-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 缓存读写按普通输入算，必须保留失败输出与 diff（D12-new-011）。 纠正：包月折算口径不一致（记录 D12-new-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3202 示例：帧长 90 B、CRC16=0x17E2、RSSI -52 dBm、退避 4 s、输入约 722 token/输出约 442 token（示例单价折算 USD 0.000747） 仅作口径说明，上板需仪器与环境记录（D12-new-011）。 纠正：未切换到 monitor mode 或信道不匹配（记录 D12-new-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D12-new-011）。 纠正：过滤表达式把关键握手过滤掉（记录 D12-new-011）。

## 验收检查清单（D12-new-011）

- [ ] 公式有单测覆盖（D12-new-011）
- [ ] 单价表带版本/日期（D12-new-011）
- [ ] 抽样与账单一致（D12-new-011）
- [ ] 成功任务成本可计算（D12-new-011）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D12-new-011）
- [ ] 关键握手/重连序列完整呈现（D12-new-011）
- [ ] 已保存 `python3 tools/cost_formula.py --in 12000 --out 800 --cache-rea…` 的原始输出、退出码与版本/日期（2026-12-16…（D12-new-011）
- [ ] 已核对 tcpdump 手册页 的适用版本/章节并标注来源（D12-new-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D12-new-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D12-new-011）

## 参考与互链（D12-new-011）

- R05 配套深化页：[r05-deepen-011-cost-accounting-formula-automation.md](r05-deepen-011-cost-accounting-formula-automation.md)
- 同模块关联：[r05-004-batch-debug-jobs.md](r05-004-batch-debug-jobs.md)
- 跨模块阅读 D15：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)

## 来源与访问日期（D12-new-011）

以下来源用于「成本核算口径与公式：抓包分析 R05 实战」R05 口径核对（记录 D12-new-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-011）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-011）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-011）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-011）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-011）
