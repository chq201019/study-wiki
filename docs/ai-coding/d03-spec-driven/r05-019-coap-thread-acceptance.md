---
title: "从需求到证据：CoAP/Thread 验收标准"
description: "为 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833）编写验收标准…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11、Content-Format=12、Uri-Query=15、Block2=23、Block1=27；802.15.4 信道 11–26"
sources:
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread CLI 参考 · https://openthread.io/reference/cli/index · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread Thread 入门 · https://openthread.io/guides/thread-primer · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CSA Matter 概览 · https://csa-iot.org/all-solutions/matter/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从需求到证据：CoAP/Thread 验收标准

「从需求到证据：CoAP/Thread 验收标准」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-new-019）。本页按验收标准组织：验收命令为 `ot-ctl state`，通过标准为「验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词（补充：见「从需求到证据：CoAP/Thread 验收标准」）。」，核验日期 2026-12-16；算例口径种子 4870 示例：帧长 78 B、CRC16=0xFD26、RSSI -70 dBm、退避 1 s、输入约 990 token/输出约 190 token（示例单价折算 USD 0.000525）。

## 本页信息卡：从需求到证据：CoAP/Thread…（D03-new-019）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D03-new-019 |
| 主题焦点 | 为 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840… · 记录 D03-new-019 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D03-new-019 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D03-new-019 |
| 主验证命令 | `ot-ctl state` · 记录 D03-new-019 |
| 验收指标 | 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。· 记录 D03-new-019 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D03-new-019 |

## 协议字段与现象速查：从需求到证据：CoAP/Thread…（D03-new-019）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D03-new-019） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4870 示例：帧长 78 B、CRC16=0xFD26、RSSI -70 dBm、退避 1 s、输入约 990 token/输出约 190 token（示例单价折算 USD 0.000525） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-new-019 的版本、链接与复查周期 |

## 具体事实（10 项）（D03-new-019）

- **事实 1：** 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。（D03-new-019）
- **事实 2：** 每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则。（D03-new-019）
- **事实 3：** 网络类验收必须包含负面测试：错误密码 CONNACK 0x05、证书过期、断网 30 s 重连。（D03-new-019）
- **事实 4：** 量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。（D03-new-019）
- **事实 5：** 验收证据保存命令、版本、原始输出与时间戳，失败项不勾选。（D03-new-019）
- **事实 6：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D03-new-019）
- **事实 7：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D03-new-019）
- **事实 8：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D03-new-019）
- **事实 9：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D03-new-019）
- **事实 10：** 种子 4870 示例：帧长 78 B、CRC16=0xFD26、RSSI -70 dBm、退避 1 s、输入约 990 token/输出约 190 token（示例单价折算 USD 0.000525）（D03-new-019）

## 问题背景与适用边界：从需求到证据：CoAP/Thread…（D03-new-019）

面向 CoAP 与 Thread/Matter 入网的「从需求到证据：CoAP/Thread 验收标准」（D03-new-019）：先列验收标准的输入/输出与判定阈值，再运行 `ot-ctl state` 对照结果。（记录 S4870-4594/1） 把正常与异常现象都转为可判定条目，并保存到 CoAP 与 Thread/Matter 入网的证据目录；参数 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…。（记录 S4870-4594/2）

记录 D03-new-019 的关键前提：量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。（D03-new-019）；对应 S4870-4594 的证据文件。对 D03-new-019 而言，CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D03-new-019），这是后续判定与回归的依据（S4870-4594）。在 D03-new-019 的核查（编号 S4870-4594）中，CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D03-new-019）。

面向 CoAP 与 Thread/Matter 入网的交叉验证：CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27（补充：见「从需求到证据：CoAP/Thread 验收标准」）。（D03-new-019），与 S4870-4594 对应的日志/抓包时间窗一并归档（D03-new-019）。在 CoAP 与 Thread/Matter 入网任务里，CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留，随后用 D03-new-019/S4870-4594 的记录对照预期。示例值核对行（D03-new-019 / S4870-4594）：78 B、CRC16=0xFD26、-70 dBm、退避 1 s、token 990/190、费用 USD 0.000525。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「从需求到证据：CoAP/Thread 验收标准」）。（记录 S4870-4594/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S4870-4594/4）

围绕 D03-new-019，CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz；该条对应记录编号 S4870-4594。从 CoAP 与 Thread/Matter 入网的观测点出发，典型故障现象：ot-ctl state 一直是 detached；D03-new-019 的复跑结果记入 S4870-4594。把以下内容写入 D03-new-019 的复现记录：典型故障现象：节点加入后 1 min 内掉线（S4870-4594）。本页 D03-new-019 的种子算例（S4870-4594）：帧长 78 B、CRC16=0xFD26、RSSI -70 dBm、退避 1 s、输入约 990 token/输出约 190 token（USD 0.000525）。

本页 D03-new-019 处理「从需求到证据：CoAP/Thread 验收标准」，对象锁定为 CoAP 与 Thread/Matter 入网，方法以验收标准为主线，先固定种子 4870 示例：帧长 78 B、CRC16=0xFD26、RSSI -70 dBm、退避 1 s、输入约 990 token/输出约 190 token（示例单价折算 USD 0.000525）。（记录 S4870-4594/5） 对 D03-new-019 的预算口径（S4870-4594）：输入 990 token、输出 190 token、折算 USD 0.000525；伴随 0xFD26/78 B/-70 dBm/1 s 的复算参数。最终交付包含：证据包、命令记录、种子 4870 示例：帧长 78 B、CRC16=0xFD26、RSSI -70 dBm、退避 1 s、输入约 990 token/输出约 190 token（示例单价折算 USD 0.000525） 的预算说明、风险清单与验收签字。（记录 S4870-4594/6）

在 D03-new-019 的核查（编号 S4870-4594）中，日志样例：I (5001) ot: radio: channel=15 panid=0x1a2b。在 CoAP 与 Thread/Matter 入网任务里，验收标准缺少可测字段或版本引用，随后用 D03-new-019/S4870-4594 的记录对照预期。现场核对项（D03-new-019）：Thread 数据集（信道/PAN ID/网络密钥）不一致，同时保留 S4870-4594 的原始输出。

## 关键结论与口径（8 条）（D03-new-019）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `ot-ctl state` 的退出码/摘要，再决定是否修改配置或代码。记录 D03-new-019：对象 CoAP 与 Thread/Matter 入网，方法验收标准，验收命令 `ot-ctl state`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 RFC 7252 CoAP，噪声日志先裁剪并保留行号。本页输入标识 coap-thread-acceptance，来源锚点 RFC 7252 CoAP，算例/预算种子 4870 示例：帧长 78 B、CRC16=0xFD26、RSSI -70 dBm、退避 1 s、输入约 990 token/输出约 190 token（示例单价折算 USD 0.000525）。
3. **事实参数与口径。** 引用官方来源 RFC 7252 CoAP 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D03-new-019：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D03-new-019：先执行 `ot-ctl state` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D03-new-019）：验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：验收标准缺少可测字段或版本引用；次级风险：规格与测试/接口契约不一致。两者都应写成反例/失败注入并加入回归集。反例记录（D03-new-019）：验收标准缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 4870 示例：帧长 78 B、CRC16=0xFD26、RSSI -70 dBm、退避 1 s、输入约 990 token/输出约 190 token（示例单价折算 USD 0.000525） 记录。边界记录（D03-new-019）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D03-new-019）：下次重跑 `ot-ctl state`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D03-new-019）

以下命令按 CoAP 与 Thread/Matter 入网与验收标准的路径改写后执行，输出与版本需保存到证据目录（记录 D03-new-019）（补充：见「从需求到证据：CoAP/Thread 验收标准」）。

```bash
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
ot-ctl router table && ot-ctl child table
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 4870 示例：帧长 78 B、CRC16=0xFD26、RSSI -70 dBm、退避 1 s、输入约 990 token/输出约 190 token（示例单价折算 USD 0.000525）
sha256sum evidence_D03-new-019.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 验收标准字段模板（D03-new-019）

```yaml
- field: "验收项编号与关联需求"
- field: "前置条件与环境"
- field: "操作步骤/命令"
- field: "期望结果（可观测）"
- field: "判定方式（自动/人工）"
- field: "证据与签字"
  source: "CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not…"
  acceptance: "节点 60 s 内 attach 成功且 state=child/router"
  status: draft
```

## 判定矩阵与证据（D03-new-019）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「从需求到证据：CoAP/Thread 验收标准」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「从需求到证据：CoAP/Thread 验收标准」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「从需求到证据：CoAP/Thread 验收标准」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「从需求到证据：CoAP/Thread 验收标准」核对：验收标准使用 Given-When-Then… | 是否满足「验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式…」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D03-new-019） |
| 检查维度 5 | 「从需求到证据：CoAP/Thread 验收标准」核对：每条验收项对应一条可执行命令：pytest 用例… | 是否满足「每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言…」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D03-new-019） |

## 预算与权限边界表（D03-new-019）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 990 token / 输出约 190 token | 按示例单价折算 USD 0.000525；种子 4870 示例：帧长 78 B、CRC16=0xFD26、RSSI -70 dBm、退避 1 s、输入约 990 token/输出约 190 token（示例单价折算 USD 0.000525） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -70 dBm，帧长 78 B，CRC16=0xFD26 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-new-019 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D03-new-019）

- **误区 1：** 把「验收标准缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-new-019）。纠正：规格与测试/接口契约不一致（记录 D03-new-019）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D03-new-019）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D03-new-019）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-new-019）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D03-new-019）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4870 示例：帧长 78 B、CRC16=0xFD26、RSSI -70 dBm、退避 1 s、输入约 990 token/输出约 190 token（示例单价折算 USD 0.000525） 仅作口径说明，上板需仪器与环境记录（D03-new-019）。纠正：验收标准缺少可测字段或版本引用（记录 D03-new-019）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-new-019）。纠正：规格与测试/接口契约不一致（记录 D03-new-019）。

## 验收检查清单（D03-new-019）

- [ ] 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。（D03-new-019）
- [ ] 每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则。（D03-new-019）
- [ ] 网络类验收必须包含负面测试：错误密码 CONNACK 0x05、证书过期、断网 30 s 重连。（D03-new-019）
- [ ] 量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。（D03-new-019）
- [ ] 验收证据保存命令、版本、原始输出与时间戳，失败项不勾选。（D03-new-019）
- [ ] 字段带型号/版本/来源章节（D03-new-019）
- [ ] 已保存 `ot-ctl state` 的原始输出、退出码与版本/日期（2026-12-16）（D03-new-019）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D03-new-019）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-new-019）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-new-019）

## 相关页面（D03-new-019）

- 配套深化页：[r05-deepen-019-coap-thread-acceptance-capture-perm.md](r05-deepen-019-coap-thread-acceptance-capture-perm.md)
- 同模块关联：[r05-008-ble-gatt-contract.md](r05-008-ble-gatt-contract.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与访问日期（D03-new-019）

以下来源用于「从需求到证据：CoAP/Thread 验收标准」 口径核对（记录 D03-new-019），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-019）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-019）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-019）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-019）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-019）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-019）

---

**上一篇**：[CoAP 与 Thread/Matter 入网接口契约撰写指南](./r05-018-coap-thread-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CoAP/Thread项目测试计划字段与判定表](./r05-020-coap-thread-testplan.md)
