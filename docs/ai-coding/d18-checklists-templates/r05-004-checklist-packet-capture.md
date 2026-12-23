---
title: " 专题：抓包与证据归档清单（CoAP/Thread）"
description: "抓包前中后检查：接口/信道/过滤/时长/时间同步/脱敏/归档；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread CLI 参考 · https://openthread.io/reference/cli/index · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread Thread 入门 · https://openthread.io/guides/thread-primer · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CSA Matter 概览 · https://csa-iot.org/all-solutions/matter/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：抓包与证据归档清单（CoAP/Thread）

「 专题：抓包与证据归档清单（CoAP/Thread）」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-new-004）。本页按抓包与证据归档清单组织：验收命令为 `iw dev wlan0 info`，通过标准为「抓包前表完整」，核验日期 2026-12-16；算例口径种子 8577 示例：帧长 65 B、CRC16=0x2331、RSSI -92 dBm、退避 4 s、输入约 497 token/输出约 537 token（示例单价折算 USD 0.000794）。

## 工程锚点表：专题：抓包与证据归档清单…（D18-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D18-new-004 |
| 主题焦点 | 抓包前中后检查：接口/信道/过滤/时长/时间同步/脱敏/归档；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE… · 记录 D18-new-004 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D18-new-004 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D18-new-004 |
| 主验证命令 | `iw dev wlan0 info` · 记录 D18-new-004 |
| 验收指标 | 抓包前表完整 · 记录 D18-new-004 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D18-new-004 |

## 故障现象与参数对照：专题：抓包与证据归档清单（CoAP…（D18-new-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D18-new-004） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8577 示例：帧长 65 B、CRC16=0x2331、RSSI -92 dBm、退避 4 s、输入约 497 token/输出约 537 token（示例单价折算 USD 0.000794） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-new-004 的版本、链接与复查周期 |

## 10 条具体事实（D18-new-004）

- **事实 1：** 抓包前：确认授权、接口、monitor 模式、信道、过滤、时长/大小上限和时间同步。（D18-new-004）
- **事实 2：** 抓包中：验证可见性（先抓 100 包）、监控丢包、记录命令与工具版本。（D18-new-004）
- **事实 3：** 抓包后：capinfos 校验完整性、tshark 导出摘要、脱敏、命名与元数据归档。（D18-new-004）
- **事实 4：** 归档保留期限与访问权限登记。（D18-new-004）
- **事实 5：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D18-new-004）
- **事实 6：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D18-new-004）
- **事实 7：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D18-new-004）
- **事实 8：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D18-new-004）
- **事实 9：** 抓包前中后检查：接口/信道/过滤/时长/时间同步/脱敏/归档：本页采用 CoAP 与 Thread/Matter 入网作为落地对象，示例值均标注条件（D18-new-004）
- **事实 10：** 种子 8577 示例：帧长 65 B、CRC16=0x2331、RSSI -92 dBm、退避 4 s、输入约 497 token/输出约 537 token（示例单价折算 USD 0.000794）（D18-new-004）

## 场景说明与限制条件：专题：抓包与证据归档清单…（D18-new-004）

页面 D18-new-004 面向需要交付结果的读者：核心是 CoAP 与 Thread/Matter 入网的抓包与证据归档清单，参数按 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… 核对，种子 8577 示例：帧长 65 B、CRC16=0x2331、RSSI -92 dBm、退避 4 s、输入约 497 token/输出约 537 token（示例单价折算 USD 0.000794）。（记录 S8577-3512/1） 如果 RFC 7252 CoAP 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S8577-3512/2）

本页证据要求写明：日志样例：W (8000) coap: retransmission #4 timeout，并据此记录 S8577-3512。对 D18-new-004 的验收而言，snaplen 截断/过滤过窄漏握手；核对通过后登记 S8577-3512。在 D18-new-004 的核查（编号 S8577-3512）中，抓包中：验证可见性（先抓 100 包）、监控丢包、记录命令与工具版本。（D18-new-004）。

把上述事实落到 CoAP 与 Thread/Matter 入网场景：抓包后：capinfos 校验完整性、tshark 导出摘要、脱敏、命名与元数据归档。（D18-new-004），最终以 `iw dev wlan0 info` 输出复核（D18-new-004 / S8577-3512）。在执行记录中补充：CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D18-new-004），并由 D18-new-004 的验收清单核对（S8577-3512）。对 D18-new-004 的预算口径（S8577-3512）：输入 497 token、输出 537 token、折算 USD 0.000794；伴随 0x2331/65 B/-92 dBm/4 s 的复算参数。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 RFC 7252 CoAP 的版本与访问日期（补充：见「 专题：抓包与证据归档清单（CoAP/Thread）」）。（记录 S8577-3512/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S8577-3512/4）

围绕 D18-new-004，CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D18-new-004）；该条对应记录编号 S8577-3512。执行抓包与证据归档清单时注意：抓包前中后检查：接口/信道/过滤/时长/时间同步/脱敏/归档：本页采用 CoAP 与 Thread/Matter 入网作为落地对象，示例值均标注条件（D18-new-004）；最终由 D18-new-004 的清单核验（S8577-3512）。对 D18-new-004 而言，CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留，这是后续判定与回归的依据（S8577-3512）。示例值核对行（D18-new-004 / S8577-3512）：65 B、CRC16=0x2331、-92 dBm、退避 4 s、token 497/537、费用 USD 0.000794。

阅读「 专题：抓包与证据归档清单（CoAP/Thread）」（D18-new-004）前先确认 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…，再按抓包与证据归档清单收集证据并运行 `iw dev wlan0 info`。（记录 S8577-3512/5） 编号 S8577-3512（D18-new-004）的算例条件：CRC16=0x2331，帧长 65 B，信号 -92 dBm，重试退避 4 s，预算 497+537 token（USD 0.000794）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「 专题：抓包与证据归档清单（CoAP/Thread）」）。（记录 S8577-3512/6）

复核清单第 D18-new-004 项：CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz（编号 S8577-3512）。把上述事实落到 CoAP 与 Thread/Matter 入网场景：典型故障现象：ot-ctl state 一直是 detached，最终以 `iw dev wlan0 info` 输出复核（D18-new-004 / S8577-3512）。对 D18-new-004 的验收而言，典型故障现象：节点加入后 1 min 内掉线；核对通过后登记 S8577-3512。

## 方法要点（8 条）（D18-new-004）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `iw dev wlan0 info` 的退出码/摘要，再决定是否修改配置或代码。记录 D18-new-004：对象 CoAP 与 Thread/Matter 入网，方法抓包与证据归档清单，验收命令 `iw dev wlan0 info`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 RFC 7252 CoAP，噪声日志先裁剪并保留行号。本页输入标识 checklist-packet-capture，来源锚点 RFC 7252 CoAP，算例/预算种子 8577 示例：帧长 65 B、CRC16=0x2331、RSSI -92 dBm、退避 4 s、输入约 497 token/输出约 537 token（示例单价折算 USD 0.000794）。
3. **事实参数与口径。** 参数与寄存器以 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 为准，写清单位、位宽与条件（如 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…）；涉及写 1 清除/只读位需回读确认。核验口径 D18-new-004：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D18-new-004：先执行 `iw dev wlan0 info` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D18-new-004）：抓包前表完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D18-new-004）：抓包未开 monitor 只抓到以太网；次级风险 snaplen 截断/过滤过窄漏握手。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D18-new-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `iw dev wlan0 info` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D18-new-004）：下次重跑 `iw dev wlan0 info`，更新来源日期与遗留项清单。

## 可执行示例与模板（D18-new-004）

以下命令按 CoAP 与 Thread/Matter 入网与抓包与证据归档清单的路径改写后执行，输出与版本需保存到证据目录（记录 D18-new-004）。

```bash
iw dev wlan0 info
tcpdump -i wlan0 -c 100 -nn -w test.pcap
capinfos test.pcap && tshark -r test.pcap -q -z io,stat,1
ot-ctl state
ot-ctl dataset active -x
# 证据保存与校验：种子 8577 示例：帧长 65 B、CRC16=0x2331、RSSI -92 dBm、退避 4 s、输入约 497 token/输出约 537 token（示例单价折算 USD 0.000794）
sha256sum evidence_D18-new-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-new-004）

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

## 证据与判定表（D18-new-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「 专题：抓包与证据归档清单（CoAP…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「 专题：抓包与证据归档清单（CoAP…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「 专题：抓包与证据归档清单（CoAP…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「 专题：抓包与证据归档清单（CoAP…」核对：抓包前表完整 | 是否满足「抓包前表完整」 | 命令 `iw dev wlan0 info` 输出/日志 | 通过 / 需复核（D18-new-004） |
| 检查维度 5 | 「 专题：抓包与证据归档清单（CoAP…」核对：可见性与丢包确认 | 是否满足「可见性与丢包确认」 | 命令 `iw dev wlan0 info` 输出/日志 | 通过 / 需复核（D18-new-004） |

## token/重试预算表（D18-new-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 497 token / 输出约 537 token | 按示例单价折算 USD 0.000794；种子 8577 示例：帧长 65 B、CRC16=0x2331、RSSI -92 dBm、退避 4 s、输入约 497 token/输出约 537 token（示例单价折算 USD 0.000794） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -92 dBm，帧长 65 B，CRC16=0x2331 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-new-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D18-new-004）

- **误区 1：** 把「抓包未开 monitor 只抓到以太网」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-new-004）。纠正：snaplen 截断/过滤过窄漏握手（记录 D18-new-004）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D18-new-004）。纠正：时间不同步无法对齐日志（记录 D18-new-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 snaplen 截断/过滤过窄漏握手，必须保留失败输出与 diff（D18-new-004）。纠正：未脱敏即归档（记录 D18-new-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8577 示例：帧长 65 B、CRC16=0x2331、RSSI -92 dBm、退避 4 s、输入约 497 token/输出约 537 token（示例单价折算 USD 0.000794） 仅作口径说明，上板需仪器与环境记录（D18-new-004）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D18-new-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-new-004）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D18-new-004）。

## 签字前检查（D18-new-004）

- [ ] 抓包前表完整（D18-new-004）
- [ ] 可见性与丢包确认（D18-new-004）
- [ ] 摘要+脱敏+元数据（D18-new-004）
- [ ] 访问/期限登记（D18-new-004）
- [ ] 节点 60 s 内 attach 成功且 state=child/router（D18-new-004）
- [ ] CoAP GET 在 2 s 内收到 2.05（D18-new-004）
- [ ] 已保存 `iw dev wlan0 info` 的原始输出、退出码与版本/日期（2026-12-16）（D18-new-004）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D18-new-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-new-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-new-004）

## 关联阅读（D18-new-004）

- 配套深化页：[r05-deepen-004-checklist-packet-capture-weaknet-stress.md](r05-deepen-004-checklist-packet-capture-weaknet-stress.md)
- 同模块关联：[r05-009-checklist-error-triage.md](r05-009-checklist-error-triage.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 引用来源与核验（D18-new-004）

以下来源用于「 专题：抓包与证据归档清单（CoAP/Thread）」 口径核对（记录 D18-new-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-004）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-004）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-004）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-004）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-004）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-004）

---

**上一篇**：[MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收](./r05-003-checklist-mqtt-tls.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[抓包分析项目OTA 发布验收清单指南](./r05-005-checklist-ota-release.md)
