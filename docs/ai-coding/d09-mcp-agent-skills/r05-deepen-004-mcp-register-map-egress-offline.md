---
title: "深化：专题：MCP 寄存器映射查询工具（抓包分析）——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「 专题：MCP 寄存器映射查询工具（抓包分析）」补充 Wireshark/tcpdump 抓包与空口分析场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d09-mcp-agent-skills/r05-004-mcp-register-map.md"
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：MCP 寄存器映射查询工具（抓包分析）——网络出口、代理与离线回退

「深化：专题：MCP 寄存器映射查询工具（抓包分析）——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D09-deepen-004）。本页按网络出口、代理与离线回退组织：验收命令为 `grep -n 'BMCR\|0x00' docs/lan8720.md`，通过标准为「查询结果带型号/章节/访问属性」，核验日期 2026-12-16；算例口径种子 9482 示例：帧长 10 B、CRC16=0x55EA、RSSI -62 dBm、退避 4 s、输入约 1402 token/输出约 482 token（示例单价折算 USD 0.000999）。

## 工程锚点表：深化：专题：MCP…（D09-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D09-deepen-004 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「 专题：MCP 寄存器映射查询工具（抓包分析）」补充 Wireshark/tcpdump 抓包与空口分析场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D09-deepen-004 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D09-deepen-004 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D09-deepen-004 |
| 主验证命令 | `grep -n 'BMCR\\|0x00' docs/lan8720.md` · 记录 D09-deepen-004 |
| 验收指标 | 查询结果带型号/章节/访问属性 · 记录 D09-deepen-004 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D09-deepen-004 |

## 协议参数与错误码速查：深化：专题：MCP 寄存器映射查询工…（D09-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D09-deepen-004） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9482 示例：帧长 10 B、CRC16=0x55EA、RSSI -62 dBm、退避 4 s、输入约 1402 token/输出约 482 token（示例单价折算 USD 0.000999） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D09-deepen-004 的版本、链接与复查周期 |

## 本页事实清单（D09-deepen-004）

- **事实 1：** 数据模型字段：model、peripheral、register、address、bitfield、reset、access、description、source。（D09-deepen-004）
- **事实 2：** 查询结果按型号过滤，禁止把 ESP32-S3 的地址用于 ESP32-C3。（D09-deepen-004）
- **事实 3：** 写 1 清除（W1C）/只读/保留位必须标注，模型建议写寄存器前先查属性。（D09-deepen-004）
- **事实 4：** 工具只读，不提供「直接写寄存器」能力；写操作由人工或独立受控工具完成。（D09-deepen-004）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D09-deepen-004）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D09-deepen-004）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D09-deepen-004）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D09-deepen-004）
- **事实 9：** 封装寄存器地址/位域/复位值/读写属性查询，明确返回手册出处与适用型号：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D09-deepen-004）
- **事实 10：** 种子 9482 示例：帧长 10 B、CRC16=0x55EA、RSSI -62 dBm、退避 4 s、输入约 1402 token/输出约 482 token（示例单价折算 USD 0.000999）（D09-deepen-004）

## 场景说明与限制条件：深化：专题：MCP…（D09-deepen-004）

页面 D09-deepen-004 以 Wireshark/tcpdump 抓包与空口分析为中心，不做范围外改动；主线网络出口、代理与离线回退，种子 9482 示例：帧长 10 B、CRC16=0x55EA、RSSI -62 dBm、退避 4 s、输入约 1402 token/输出约 482 token（示例单价折算 USD 0.000999）（补充：见「深化：专题：MCP 寄存器映射查询工具（抓包分析）——网络出口、代理与离线回退」）。（记录 S9482-2248/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 tcpdump 手册页的版本与访问日期。（记录 S9482-2248/2）

围绕 D09-deepen-004，Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D09-deepen-004）；该条对应记录编号 S9482-2248。对 D09-deepen-004 的验收而言，种子 9482 示例：帧长 10 B、CRC16=0x55EA、RSSI -62 dBm、退避 4 s、输入约 1402 token/输出约 482 token（示例单价折算 USD 0.000999）（D09-deepen-004）；核对通过后登记 S9482-2248。工作底稿里应保留这一条：802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data（D09-deepen-004 / S9482-2248）（补充：见「深化：专题：MCP 寄存器映射查询工具（抓包分析）——网络出口、代理与离线回退」）。

另一条可核验信息：抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s；它决定 Wireshark/tcpdump 抓包与空口分析的排错顺序与回退点（D09-deepen-004 / S9482-2248）。从 Wireshark/tcpdump 抓包与空口分析的观测点出发，典型故障现象：抓不到目标流量（接口/过滤/加密）；D09-deepen-004 的复跑结果记入 S9482-2248。示例值核对行（D09-deepen-004 / S9482-2248）：10 B、CRC16=0x55EA、-62 dBm、退避 4 s、token 1402/482、费用 USD 0.000999。

操作时先读 tcpdump 手册页的版本与章节，再对照本地 `grep -n 'BMCR\|0x00' docs/lan8720.md` 输出；若结果不符，回到 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8… 检查配置差异（补充：见「深化：专题：MCP 寄存器映射查询工具（抓包分析）——网络出口、代理与离线回退」）。（记录 S9482-2248/3） 验收以「查询结果带型号/章节/访问属性」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S9482-2248/4）

现场核对项（D09-deepen-004）：典型故障现象：pcap 丢包（ring buffer 不足），同时保留 S9482-2248 的原始输出。另一条可核验信息：日志样例：listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header)；它决定 Wireshark/tcpdump 抓包与空口分析的排错顺序与回退点（D09-deepen-004 / S9482-2248）。具体到 D09-deepen-004：查询结果带型号/章节/访问属性。本页 S9482-2248 复算样例：0x55EA（CRC16）、10 B 载荷、-62 dBm、4 s、1402/482 token、USD 0.000999，记录于 D09-deepen-004。

页面 D09-deepen-004 以 Wireshark/tcpdump 抓包与空口分析为中心，不做范围外改动；主线网络出口、代理与离线回退，种子 9482 示例：帧长 10 B、CRC16=0x55EA、RSSI -62 dBm、退避 4 s、输入约 1402 token/输出约 482 token（示例单价折算 USD 0.000999）（补充：见「深化：专题：MCP 寄存器映射查询工具（抓包分析）——网络出口、代理与离线回退」）。（记录 S9482-2248/5） 本页 S9482-2248 复算样例：0x55EA（CRC16）、10 B 载荷、-62 dBm、4 s、1402/482 token、USD 0.000999，记录于 D09-deepen-004。本页 D09-deepen-004 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S9482-2248/6）

复核 D09-deepen-004 时逐字确认：整理目标芯片寄存器表（含手册章节）（S9482-2248）。结合 Wireshark/tcpdump 抓包与空口分析的现场条件，用已知寄存器（如 LAN8720 BMCR 0x00 bit15 reset）验证；在 D09-deepen-004 中以 `grep -n 'BMCR\|0x00' docs/lan8720.md` 复验并登记 S9482-2248。把以下内容写入 D09-deepen-004 的复现记录：查询结果按型号过滤，禁止把 ESP32-S3 的地址用于 ESP32-C3。（D09-deepen-004）（S9482-2248）。

## 方法要点（8 条）（D09-deepen-004）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `grep -n 'BMCR\|0x00' docs/lan8720.md` 的退出码/摘要，再决定是否修改配置或代码。记录 D09-deepen-004：对象 Wireshark/tcpdump 抓包与空口分析，方法网络出口、代理与离线回退，验收命令 `grep -n 'BMCR\|0x00' docs/lan8720.md`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 mcp-register-map-egress-offline，来源锚点 tcpdump 手册页，算例/预算种子 9482 示例：帧长 10 B、CRC16=0x55EA、RSSI -62 dBm、退避 4 s、输入约 1402 token/输出约 482 token（示例单价折算 USD 0.000999）。
3. **事实参数与口径。** 引用官方来源 tcpdump 手册页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D09-deepen-004：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D09-deepen-004：先执行 `grep -n 'BMCR\|0x00' docs/lan8720.md` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D09-deepen-004）：查询结果带型号/章节/访问属性；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D09-deepen-004）：型号混淆返回错误地址；次级风险位域复位值/属性错误。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 9482 示例：帧长 10 B、CRC16=0x55EA、RSSI -62 dBm、退避 4 s、输入约 1402 token/输出约 482 token（示例单价折算 USD 0.000999） 记录。边界记录（D09-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D09-deepen-004）：下次重跑 `grep -n 'BMCR\|0x00' docs/lan8720.md`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D09-deepen-004）

以下命令按 Wireshark/tcpdump 抓包与空口分析与网络出口、代理与离线回退的路径改写后执行，输出与版本需保存到证据目录（记录 D09-deepen-004）（补充：见「深化：专题：MCP 寄存器映射查询工具（抓包分析）——网络出口、代理与离线回退」）。

```bash
grep -n 'BMCR\|0x00' docs/lan8720.md
python3 tools/regmap.py --model esp32s3 --reg WIFI_REASON
idf.py monitor  # 对照读回值
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 9482 示例：帧长 10 B、CRC16=0x55EA、RSSI -62 dBm、退避 4 s、输入约 1402 token/输出约 482 token（示例单价折算 USD 0.000999）
sha256sum evidence_D09-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D09-deepen-004）

```json
{
  "topic": "mcp-register-map",
  "domain": "packet-capture",
  "steps": [
    "整理目标芯片寄存器表（含手册章节）。",
    "实现按型号+寄存器名/地址查询接口。"
  ],
  "checks": [
    "查询结果带型号/章节/访问属性",
    "不支持型号明确报错",
    "关键寄存器抽样对照手册 100% 一致"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D09-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：专题：MCP 寄存器映射查询工具…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「深化：专题：MCP 寄存器映射查询工具…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「深化：专题：MCP 寄存器映射查询工具…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「深化：专题：MCP 寄存器映射查询工具…」核对：查询结果带型号/章节/访问属性 | 是否满足「查询结果带型号/章节/访问属性」 | 命令 `grep -n 'BMCR\\|0x00' docs/lan8720.md` 输出/日志 | 通过 / 需复核（D09-deepen-004） |
| 检查维度 5 | 「深化：专题：MCP 寄存器映射查询工具…」核对：不支持型号明确报错 | 是否满足「不支持型号明确报错」 | 命令 `grep -n 'BMCR\\|0x00' docs/lan8720.md` 输出/日志 | 通过 / 需复核（D09-deepen-004） |

## 预算、重试与时间口径（D09-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1402 token / 输出约 482 token | 按示例单价折算 USD 0.000999；种子 9482 示例：帧长 10 B、CRC16=0x55EA、RSSI -62 dBm、退避 4 s、输入约 1402 token/输出约 482 token（示例单价折算 USD 0.000999） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -62 dBm，帧长 10 B，CRC16=0x55EA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D09-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D09-deepen-004）

- **误区 1：** 把「型号混淆返回错误地址」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D09-deepen-004）。纠正：位域复位值/属性错误（记录 D09-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D09-deepen-004）。纠正：把 W1C 当普通读写（记录 D09-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖位域复位值/属性错误，必须保留失败输出与 diff（D09-deepen-004）。纠正：数据表版本过旧（记录 D09-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9482 示例：帧长 10 B、CRC16=0x55EA、RSSI -62 dBm、退避 4 s、输入约 1402 token/输出约 482 token（示例单价折算 USD 0.000999） 仅作口径说明，上板需仪器与环境记录（D09-deepen-004）。纠正：未切换到 monitor mode 或信道不匹配（记录 D09-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D09-deepen-004）。纠正：过滤表达式把关键握手过滤掉（记录 D09-deepen-004）。

## 放行检查（D09-deepen-004）

- [ ] 查询结果带型号/章节/访问属性（D09-deepen-004）
- [ ] 不支持型号明确报错（D09-deepen-004）
- [ ] 关键寄存器抽样对照手册 100% 一致（D09-deepen-004）
- [ ] 工具只读无副作用（D09-deepen-004）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D09-deepen-004）
- [ ] 关键握手/重连序列完整呈现（D09-deepen-004）
- [ ] 已保存 `grep -n 'BMCR\|0x00' docs/lan8720.md` 的原始输出、退出码与版本/日期（2026-12-16）（D09-deepen-004）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D09-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D09-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D09-deepen-004）

## 相关条目（D09-deepen-004）

- 基础页：[r05-004-mcp-register-map.md](r05-004-mcp-register-map.md)
- 同模块关联：[r05-deepen-009-skill-wifi-provision-audit-license.md](r05-deepen-009-skill-wifi-provision-audit-license.md)
- 跨模块阅读 D12：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)

## 来源与访问日期（D09-deepen-004）

以下来源用于「深化：专题：MCP 寄存器映射查询工具（抓包分析…」 口径核对（记录 D09-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-004）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-004）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-004）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-004）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-004）

---

**上一篇**：[MCP 数据手册检索工具——面向CoAP/Thread的操作与验收——团队交接与知识沉淀](./r05-deepen-003-mcp-datasheet-search-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AT/UART项目MCP OTA 发布工具指南——抓包/串口命令审批与沙箱](./r05-deepen-005-mcp-ota-deploy-capture-perm.md)
