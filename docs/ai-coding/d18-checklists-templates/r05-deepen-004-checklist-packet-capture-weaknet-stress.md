---
title: "深化：专题：抓包与证据归档清单（CoAP/Thread）——弱网与并发压测"
description: "弱网与并发压测：围绕「 专题：抓包与证据归档清单（CoAP/Thread）」补充 CoAP 与 Thread/Matter 入网场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d18-checklists-templates/r05-004-checklist-packet-capture.md"
sources:
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread CLI 参考 · https://openthread.io/reference/cli/index · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread Thread 入门 · https://openthread.io/guides/thread-primer · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CSA Matter 概览 · https://csa-iot.org/all-solutions/matter/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：抓包与证据归档清单（CoAP/Thread）——弱网与并发压测

「深化：专题：抓包与证据归档清单（CoAP/Thread）——弱网与并发压测」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-deepen-004）。本页按弱网与并发压测组织：验收命令为 `iw dev wlan0 info`，通过标准为「抓包前表完整」，核验日期 2026-12-16；算例口径种子 8590 示例：帧长 78 B、CRC16=0x512E、RSSI -50 dBm、退避 1 s、输入约 510 token/输出约 550 token（示例单价折算 USD 0.000813）。

## 事实与参数锚点：深化：专题：抓包与证据归档清单…（D18-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D18-deepen-004 |
| 主题焦点 | 弱网与并发压测：围绕「 专题：抓包与证据归档清单（CoAP/Thread）」补充 CoAP 与 Thread/Matter 入网场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D18-deepen-004 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D18-deepen-004 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D18-deepen-004 |
| 主验证命令 | `iw dev wlan0 info` · 记录 D18-deepen-004 |
| 验收指标 | 抓包前表完整 · 记录 D18-deepen-004 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D18-deepen-004 |

## 协议参数与错误码速查：深化：专题：抓包与证据归档清单…（D18-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D18-deepen-004） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8590 示例：帧长 78 B、CRC16=0x512E、RSSI -50 dBm、退避 1 s、输入约 510 token/输出约 550 token（示例单价折算 USD 0.000813） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-deepen-004 的版本、链接与复查周期 |

## 可核验事实（10 条）（D18-deepen-004）

- **事实 1：** 抓包前：确认授权、接口、monitor 模式、信道、过滤、时长/大小上限和时间同步。（D18-deepen-004）
- **事实 2：** 抓包中：验证可见性（先抓 100 包）、监控丢包、记录命令与工具版本。（D18-deepen-004）
- **事实 3：** 抓包后：capinfos 校验完整性、tshark 导出摘要、脱敏、命名与元数据归档。（D18-deepen-004）
- **事实 4：** 归档保留期限与访问权限登记。（D18-deepen-004）
- **事实 5：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D18-deepen-004）
- **事实 6：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D18-deepen-004）
- **事实 7：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D18-deepen-004）
- **事实 8：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D18-deepen-004）
- **事实 9：** 抓包前中后检查：接口/信道/过滤/时长/时间同步/脱敏/归档：本页采用 CoAP 与 Thread/Matter 入网作为落地对象，示例值均标注条件（D18-deepen-004）
- **事实 10：** 种子 8590 示例：帧长 78 B、CRC16=0x512E、RSSI -50 dBm、退避 1 s、输入约 510 token/输出约 550 token（示例单价折算 USD 0.000813）（D18-deepen-004）

## 对象拆解与边界：深化：专题：抓包与证据归档清单…（D18-deepen-004）

阅读「深化：专题：抓包与证据归档清单（CoAP/Thread）——弱网与并发压测」（D18-deepen-004）前先确认 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…，再按弱网与并发压测收集证据并运行 `iw dev wlan0 info`。（记录 S8590-1864/1） 每条结论都对应 RFC 7252 CoAP 的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D18-deepen-004）。（记录 S8590-1864/2）

围绕 D18-deepen-004，CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留；该条对应记录编号 S8590-1864。记录 D18-deepen-004 的关键前提：CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz；对应 S8590-1864 的证据文件。在 D18-deepen-004 的证据表中补一行：典型故障现象：ot-ctl state 一直是 detached（编号 S8590-1864）。

面向 CoAP 与 Thread/Matter 入网的交叉验证：典型故障现象：CoAP 4.04 或超时无响应，与 S8590-1864 对应的日志/抓包时间窗一并归档（D18-deepen-004）。执行弱网与并发压测时注意：日志样例：I (2330) openthread: State: detached -> child；最终由 D18-deepen-004 的清单核验（S8590-1864）。对 D18-deepen-004 的预算口径（S8590-1864）：输入 510 token、输出 550 token、折算 USD 0.000813；伴随 0x512E/78 B/-50 dBm/1 s 的复算参数。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 RFC 7252 CoAP 的版本与访问日期（补充：见「深化：专题：抓包与证据归档清单（CoAP/Thread）——弱网与并发压测」）。（记录 S8590-1864/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S8590-1864/4）

复核 D18-deepen-004 时逐字确认：日志样例：W (8000) coap: retransmission #4 timeout（S8590-1864）。从 CoAP 与 Thread/Matter 入网的观测点出发，snaplen 截断/过滤过窄漏握手；D18-deepen-004 的复跑结果记入 S8590-1864。在 D18-deepen-004 的核查（编号 S8590-1864）中，抓包中：验证可见性（先抓 100 包）、监控丢包、记录命令与工具版本。（D18-deepen-004）。本页 D18-deepen-004 的种子算例（S8590-1864）：帧长 78 B、CRC16=0x512E、RSSI -50 dBm、退避 1 s、输入约 510 token/输出约 550 token（USD 0.000813）。

「深化：专题：抓包与证据归档清单（CoAP/Thread）——弱网与并发压测」是 D18-deepen-004 的核心记录：对象 CoAP 与 Thread/Matter 入网，方法弱网与并发压测，所有数值均标注来源/测试条件，种子 8590 示例：帧长 78 B、CRC16=0x512E、RSSI -50 dBm、退避 1 s、输入约 510 token/输出约 550 token（示例单价折算 USD 0.000813）。（记录 S8590-1864/5） 记录 D18-deepen-004/S8590-1864 的示例参数：78 B 帧、0x512E 校验、-50 dBm、1 s 退避、510/550 token（USD 0.000813）。验收以「抓包前表完整」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S8590-1864/6）

对 D18-deepen-004 而言，归档保留期限与访问权限登记。（D18-deepen-004），这是后续判定与回归的依据（S8590-1864）。在 CoAP 与 Thread/Matter 入网任务里，CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail（补充：见「深化：专题：抓包与证据归档清单（CoAP/Thread）——弱网与并发压测」）。（D18-deepen-004），随后用 D18-deepen-004/S8590-1864 的记录对照预期。检查 D18-deepen-004 时不要漏掉：CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D18-deepen-004）；把它对应到编号 S8590-1864 的命令输出。

## 方法要点（8 条）（D18-deepen-004）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `iw dev wlan0 info` 的退出码/摘要，再决定是否修改配置或代码。记录 D18-deepen-004：对象 CoAP 与 Thread/Matter 入网，方法弱网与并发压测，验收命令 `iw dev wlan0 info`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 checklist-packet-capture-weaknet-stress，来源锚点 RFC 7252 CoAP，算例/预算种子 8590 示例：帧长 78 B、CRC16=0x512E、RSSI -50 dBm、退避 1 s、输入约 510 token/输出约 550 token（示例单价折算 USD 0.000813）。
3. **事实参数与口径。** 引用官方来源 RFC 7252 CoAP 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D18-deepen-004：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D18-deepen-004：先执行 `iw dev wlan0 info` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖抓包前表完整与异常路径；保留 `iw dev wlan0 info` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D18-deepen-004）：抓包前表完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D18-deepen-004）：抓包未开 monitor 只抓到以太网；次级风险 snaplen 截断/过滤过窄漏握手。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 8590 示例：帧长 78 B、CRC16=0x512E、RSSI -50 dBm、退避 1 s、输入约 510 token/输出约 550 token（示例单价折算 USD 0.000813） 记录。边界记录（D18-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D18-deepen-004）：下次重跑 `iw dev wlan0 info`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D18-deepen-004）

以下命令按 CoAP 与 Thread/Matter 入网与弱网与并发压测的路径改写后执行，输出与版本需保存到证据目录（记录 D18-deepen-004）（补充：见「深化：专题：抓包与证据归档清单（CoAP/Thread）——弱网与并发压测」）。

```bash
iw dev wlan0 info
tcpdump -i wlan0 -c 100 -nn -w test.pcap
capinfos test.pcap && tshark -r test.pcap -q -z io,stat,1
ot-ctl state
ot-ctl dataset active -x
# 证据保存与校验：种子 8590 示例：帧长 78 B、CRC16=0x512E、RSSI -50 dBm、退避 1 s、输入约 510 token/输出约 550 token（示例单价折算 USD 0.000813）
sha256sum evidence_D18-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-deepen-004）

```json
{
  "topic": "checklist-packet-capture",
  "domain": "coap-thread",
  "steps": [
    "填写抓包前检查表。",
    "执行抓包并现场验证。"
  ],
  "checks": [
    "抓包前表完整",
    "可见性与丢包确认",
    "摘要+脱敏+元数据"
  ],
  "source": "RFC 7252 CoAP",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D18-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：专题：抓包与证据归档清单（CoAP…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「深化：专题：抓包与证据归档清单（CoAP…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「深化：专题：抓包与证据归档清单（CoAP…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「深化：专题：抓包与证据归档清单（CoAP…」核对：抓包前表完整 | 是否满足「抓包前表完整」 | 命令 `iw dev wlan0 info` 输出/日志 | 通过 / 需复核（D18-deepen-004） |
| 检查维度 5 | 「深化：专题：抓包与证据归档清单（CoAP…」核对：可见性与丢包确认 | 是否满足「可见性与丢包确认」 | 命令 `iw dev wlan0 info` 输出/日志 | 通过 / 需复核（D18-deepen-004） |

## 时间窗口与预算（D18-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 510 token / 输出约 550 token | 按示例单价折算 USD 0.000813；种子 8590 示例：帧长 78 B、CRC16=0x512E、RSSI -50 dBm、退避 1 s、输入约 510 token/输出约 550 token（示例单价折算 USD 0.000813） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -50 dBm，帧长 78 B，CRC16=0x512E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D18-deepen-004）

- **误区 1：** 把「抓包未开 monitor 只抓到以太网」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-deepen-004）。纠正：snaplen 截断/过滤过窄漏握手（记录 D18-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D18-deepen-004）。纠正：时间不同步无法对齐日志（记录 D18-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 snaplen 截断/过滤过窄漏握手，必须保留失败输出与 diff（D18-deepen-004）。纠正：未脱敏即归档（记录 D18-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8590 示例：帧长 78 B、CRC16=0x512E、RSSI -50 dBm、退避 1 s、输入约 510 token/输出约 550 token（示例单价折算 USD 0.000813） 仅作口径说明，上板需仪器与环境记录（D18-deepen-004）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D18-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-deepen-004）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D18-deepen-004）。

## 验收核对表（D18-deepen-004）

- [ ] 抓包前表完整（D18-deepen-004）
- [ ] 可见性与丢包确认（D18-deepen-004）
- [ ] 摘要+脱敏+元数据（D18-deepen-004）
- [ ] 访问/期限登记（D18-deepen-004）
- [ ] 节点 60 s 内 attach 成功且 state=child/router（D18-deepen-004）
- [ ] CoAP GET 在 2 s 内收到 2.05（D18-deepen-004）
- [ ] 已保存 `iw dev wlan0 info` 的原始输出、退出码与版本/日期（2026-12-16）（D18-deepen-004）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D18-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-deepen-004）

## 相关条目（D18-deepen-004）

- 基础页：[r05-004-checklist-packet-capture.md](r05-004-checklist-packet-capture.md)
- 同模块关联：[r05-deepen-011-checklist-handoff-team-seat.md](r05-deepen-011-checklist-handoff-team-seat.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 来源与访问日期（D18-deepen-004）

以下来源用于「深化：专题：抓包与证据归档清单（CoAP/Thread…」 口径核对（记录 D18-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-004）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-004）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-004）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-004）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-004）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-004）

---

**上一篇**：[MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收——失败案例复盘](./r05-deepen-003-checklist-mqtt-tls-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[抓包分析项目OTA 发布验收清单指南——自动化脚本与批处理](./r05-deepen-005-checklist-ota-release-automation.md)
