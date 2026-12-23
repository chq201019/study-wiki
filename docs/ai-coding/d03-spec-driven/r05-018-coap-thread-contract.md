---
title: "CoAP 与 Thread/Matter 入网接口契约撰写指南"
description: "为 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833）编写接口契约…（核验日期 2026-12-16）。"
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

# CoAP 与 Thread/Matter 入网接口契约撰写指南

「CoAP 与 Thread/Matter 入网接口契约撰写指南」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-new-018）。本页按接口契约组织：验收命令为 `ot-ctl state`，通过标准为「接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON…」，核验日期 2026-12-16；算例口径种子 4773 示例：帧长 101 B、CRC16=0xE115、RSSI -83 dBm、退避 8 s、输入约 893 token/输出约 573 token（示例单价折算 USD 0.000955）。

## 场景事实卡：CoAP 与 Thread/Matter…（D03-new-018）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D03-new-018 |
| 主题焦点 | 为 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840… · 记录 D03-new-018 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D03-new-018 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D03-new-018 |
| 主验证命令 | `ot-ctl state` · 记录 D03-new-018 |
| 验收指标 | 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON… · 记录 D03-new-018 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D03-new-018 |

## 现场速查卡：CoAP 与 Thread/Matter…（D03-new-018）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D03-new-018） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4773 示例：帧长 101 B、CRC16=0xE115、RSSI -83 dBm、退避 8 s、输入约 893 token/输出约 573 token（示例单价折算 USD 0.000955） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-new-018 的版本、链接与复查周期 |

## 核验事实列表（D03-new-018）

- **事实 1：** 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON schema 字段与类型。（D03-new-018）
- **事实 2：** 错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理。（D03-new-018）
- **事实 3：** 契约声明超时与重试：如连接 10 s、请求 5 s、重试最多 3 次、退避 1/2/4 s，幂等键为 packet_id。（D03-new-018）
- **事实 4：** 寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-new-018）
- **事实 5：** 版本变更遵循兼容原则：新增字段可选，删除/改名需升版本并保留过渡期。（D03-new-018）
- **事实 6：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D03-new-018）
- **事实 7：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D03-new-018）
- **事实 8：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D03-new-018）
- **事实 9：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D03-new-018）
- **事实 10：** 种子 4773 示例：帧长 101 B、CRC16=0xE115、RSSI -83 dBm、退避 8 s、输入约 893 token/输出约 573 token（示例单价折算 USD 0.000955）（D03-new-018）

## 工程场景与边界条件：CoAP 与 Thread/Matter…（D03-new-018）

D03-new-018 把「CoAP 与 Thread/Matter 入网接口契约撰写指南」当作可验证工程：对象 CoAP 与 Thread/Matter 入网，方法接口契约，预算口径种子 4773 示例：帧长 101 B、CRC16=0xE115、RSSI -83 dBm、退避 8 s、输入约 893 token/输出约 573 token（示例单价折算 USD 0.000955）（补充：见「CoAP 与 Thread/Matter 入网接口契约撰写指南」）。（记录 S4773-5529/1） 关键参数包括 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…，寄存器/协议字段涉及 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S4773-5529/2）

记录 D03-new-018 的关键前提：评审并映射测试/验收证据；对应 S4773-5529 的证据文件。在 D03-new-018 的核查（编号 S4773-5529）中，错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理。（D03-new-018）。检查 D03-new-018 时不要漏掉：寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-new-018）；把它对应到编号 S4773-5529 的命令输出。

在执行记录中补充：版本变更遵循兼容原则：新增字段可选，删除/改名需升版本并保留过渡期。（D03-new-018），并由 D03-new-018 的验收清单核对（S4773-5529）。面向 CoAP 与 Thread/Matter 入网，CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D03-new-018）；若偏差超阈值，按 D03-new-018 的步骤回退（S4773-5529）。本页 D03-new-018 的种子算例（S4773-5529）：帧长 101 B、CRC16=0xE115、RSSI -83 dBm、退避 8 s、输入约 893 token/输出约 573 token（USD 0.000955）。

如果 RFC 7252 CoAP 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「CoAP 与 Thread/Matter 入网接口契约撰写指南」）。（记录 S4773-5529/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 CoAP 与 Thread/Matter 入网故障先读本页清单避免重复踩坑。（记录 S4773-5529/4）

现场记录要点：CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D03-new-018）；填写时附上 D03-new-018 与编号 S4773-5529。在执行记录中补充：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留，并由 D03-new-018 的验收清单核对（S4773-5529）。把以下内容写入 D03-new-018 的复现记录：CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz（S4773-5529）。示例值核对行（D03-new-018 / S4773-5529）：101 B、CRC16=0xE115、-83 dBm、退避 8 s、token 893/573、费用 USD 0.000955。

D03-new-018 把「CoAP 与 Thread/Matter 入网接口契约撰写指南」当作可验证工程：对象 CoAP 与 Thread/Matter 入网，方法接口契约，预算口径种子 4773 示例：帧长 101 B、CRC16=0xE115、RSSI -83 dBm、退避 8 s、输入约 893 token/输出约 573 token（示例单价折算 USD 0.000955）（补充：见「CoAP 与 Thread/Matter 入网接口契约撰写指南」）。（记录 S4773-5529/5） 本页 D03-new-018 的种子算例（S4773-5529）：帧长 101 B、CRC16=0xE115、RSSI -83 dBm、退避 8 s、输入约 893 token/输出约 573 token（USD 0.000955）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「CoAP 与 Thread/Matter 入网接口契约撰写指南」）。（记录 S4773-5529/6）

在 D03-new-018 的证据表中补一行：典型故障现象：ot-ctl state 一直是 detached（编号 S4773-5529）。面向 CoAP 与 Thread/Matter 入网的交叉验证：典型故障现象：节点加入后 1 min 内掉线，与 S4773-5529 对应的日志/抓包时间窗一并归档（D03-new-018）。将日志样例：I (5001) ot: radio: channel=15 panid=0x1a2b 列为 D03-new-018 的必填证据（编号 S4773-5529）。

## 方法要点（8 条）（D03-new-018）

1. **范围与完成定义。** 处理「CoAP 与 Thread/Matter 入网接口契约撰写指南」时先固定完成定义：以 `ot-ctl state` 复跑并满足「接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON…」，改动范围限定在 CoAP 与 Thread/Matter 入网，不顺手修改无关模块。记录 D03-new-018：对象 CoAP 与 Thread/Matter 入网，方法接口契约，验收命令 `ot-ctl state`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 coap-thread-contract，来源锚点 RFC 7252 CoAP，算例/预算种子 4773 示例：帧长 101 B、CRC16=0xE115、RSSI -83 dBm、退避 8 s、输入约 893 token/输出约 573 token（示例单价折算 USD 0.000955）。
3. **事实参数与口径。** 参数与寄存器以 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 为准，写清单位、位宽与条件（如 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…）；涉及写 1 清除/只读位需回读确认。核验口径 D03-new-018：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D03-new-018：先执行 `ot-ctl state` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D03-new-018）：接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON…；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：接口契约缺少可测字段或版本引用；次级风险：规格与测试/接口契约不一致。两者都应写成反例/失败注入并加入回归集。反例记录（D03-new-018）：接口契约缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D03-new-018）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D03-new-018）：下次重跑 `ot-ctl state`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D03-new-018）

以下命令按 CoAP 与 Thread/Matter 入网与接口契约的路径改写后执行，输出与版本需保存到证据目录（记录 D03-new-018）（补充：见「CoAP 与 Thread/Matter 入网接口契约撰写指南」）。

```bash
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
ot-ctl router table && ot-ctl child table
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 4773 示例：帧长 101 B、CRC16=0xE115、RSSI -83 dBm、退避 8 s、输入约 893 token/输出约 573 token（示例单价折算 USD 0.000955）
sha256sum evidence_D03-new-018.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 接口契约字段模板（D03-new-018）

```yaml
- field: "接口/协议名称与版本"
- field: "端点/主题/资源/寄存器地址"
- field: "字段/参数/单位/范围"
- field: "错误码与重试语义"
- field: "超时/重连/QoS/幂等"
- field: "示例请求与响应"
  source: "CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not…"
  acceptance: "节点 60 s 内 attach 成功且 state=child/router"
  status: draft
```

## 证据与判定表（D03-new-018）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「CoAP 与 Thread/Matter 入网…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「CoAP 与 Thread/Matter 入网…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「CoAP 与 Thread/Matter 入网…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「CoAP 与 Thread/Matter 入网…」核对：接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS… | 是否满足「接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain…」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D03-new-018） |
| 检查维度 5 | 「CoAP 与 Thread/Matter 入网…」核对：错误语义必须列全：CONNACK 0x04/0x05、ATT… | 是否满足「错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP… | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D03-new-018） |

## 时间窗口与预算（D03-new-018）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 893 token / 输出约 573 token | 按示例单价折算 USD 0.000955；种子 4773 示例：帧长 101 B、CRC16=0xE115、RSSI -83 dBm、退避 8 s、输入约 893 token/输出约 573 token（示例单价折算 USD 0.000955） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -83 dBm，帧长 101 B，CRC16=0xE115 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-new-018 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D03-new-018）

- **误区 1：** 把「接口契约缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-new-018）。纠正：规格与测试/接口契约不一致（记录 D03-new-018）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D03-new-018）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D03-new-018）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-new-018）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D03-new-018）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4773 示例：帧长 101 B、CRC16=0xE115、RSSI -83 dBm、退避 8 s、输入约 893 token/输出约 573 token（示例单价折算 USD 0.000955） 仅作口径说明，上板需仪器与环境记录（D03-new-018）。纠正：接口契约缺少可测字段或版本引用（记录 D03-new-018）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-new-018）。纠正：规格与测试/接口契约不一致（记录 D03-new-018）。

## 验收检查清单（D03-new-018）

- [ ] 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON schema 字段与类型。（D03-new-018）
- [ ] 错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理。（D03-new-018）
- [ ] 契约声明超时与重试：如连接 10 s、请求 5 s、重试最多 3 次、退避 1/2/4 s，幂等键为 packet_id。（D03-new-018）
- [ ] 寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-new-018）
- [ ] 版本变更遵循兼容原则：新增字段可选，删除/改名需升版本并保留过渡期。（D03-new-018）
- [ ] 字段带型号/版本/来源章节（D03-new-018）
- [ ] 已保存 `ot-ctl state` 的原始输出、退出码与版本/日期（2026-12-16）（D03-new-018）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D03-new-018）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-new-018）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-new-018）

## 延伸阅读（D03-new-018）

- 配套深化页：[r05-deepen-018-coap-thread-contract-egress-offline.md](r05-deepen-018-coap-thread-contract-egress-offline.md)
- 同模块关联：[r05-005-wifi-provision-testplan.md](r05-005-wifi-provision-testplan.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与口径核对（D03-new-018）

以下来源用于「CoAP 与 Thread/Matter 入网接口契约撰写指南」 口径核对（记录 D03-new-018），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-018）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-018）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-018）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-018）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-018）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-018）

---

**上一篇**：[架构决策记录 ADR模板：CoAP/Thread协议栈规格包](./r05-017-coap-thread-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从需求到证据：CoAP/Thread 验收标准](./r05-019-coap-thread-acceptance.md)
