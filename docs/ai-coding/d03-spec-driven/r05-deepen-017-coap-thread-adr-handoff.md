---
title: "深化：架构决策记录 ADR模板：CoAP/Thread协议栈规格包——团队交接与知识沉淀"
description: "团队交接与知识沉淀：围绕「架构决策记录 ADR模板：CoAP/Thread协议栈规格包」补充规格变更影响、证据链审计、反例与跨平台迁移检查表（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r05-017-coap-thread-adr.md"
manual_ref: "CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11、Content-Format=12、Uri-Query=15、Block2=23、Block1=27；802.15.4 信道 11–26"
sources:
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread CLI 参考 · https://openthread.io/reference/cli/index · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread Thread 入门 · https://openthread.io/guides/thread-primer · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CSA Matter 概览 · https://csa-iot.org/all-solutions/matter/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 架构决策记录 ADR模板：CoAP/Thread协议栈规格包——团队交接与知识沉淀

「深化：架构决策记录 ADR模板：CoAP/Thread协议栈规格包——团队交接与知识沉淀」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-deepen-017）。本页按架构决策记录 ADR 组织：验收命令为 `ot-ctl state`，通过标准为「ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因（补充：见「深化：架构决策记录 ADR模板：CoAP/Thread协议栈规格包——团队交接与知识沉淀」）。」，核验日期 2026-12-16；算例口径种子 4689 示例：帧长 17 B、CRC16=0xF301、RSSI -54 dBm、退避 16 s、输入约 809 token/输出约 489 token（示例单价折算 USD 0.000829）。

## 事实速查与参数表：深化：架构决策记录 ADR模板：CoAP…（D03-deepen-017）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D03-deepen-017 |
| 主题焦点 | 团队交接与知识沉淀：围绕「架构决策记录 ADR模板：CoAP/Thread协议栈规格包」补充规格变更影响、证据链审计、反例与跨平台迁移检查表 · 记录 D03-deepen-017 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D03-deepen-017 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D03-deepen-017 |
| 主验证命令 | `ot-ctl state` · 记录 D03-deepen-017 |
| 验收指标 | ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。· 记录 D03-deepen-017 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D03-deepen-017 |

## 关键字段与命令速查表：深化：架构决策记录 ADR模板：CoAP…（D03-deepen-017）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D03-deepen-017） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4689 示例：帧长 17 B、CRC16=0xF301、RSSI -54 dBm、退避 16 s、输入约 809 token/输出约 489 token（示例单价折算 USD 0.000829） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-deepen-017 的版本、链接与复查周期 |

## 数据与来源事实（D03-deepen-017）

- **事实 1：** ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。（D03-deepen-017）
- **事实 2：** 嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）。（D03-deepen-017）
- **事实 3：** ADR 状态可演进：Superseded 时应指向新 ADR 编号，保留历史链接。（D03-deepen-017）
- **事实 4：** ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文。（D03-deepen-017）
- **事实 5：** 协议栈选择 ADR 示例：LwIP vs W5500 硬件栈、Mosquitto 桥接 vs 直连、Thread vs Zigbee。（D03-deepen-017）
- **事实 6：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D03-deepen-017）
- **事实 7：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D03-deepen-017）
- **事实 8：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D03-deepen-017）
- **事实 9：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D03-deepen-017）
- **事实 10：** 种子 4689 示例：帧长 17 B、CRC16=0xF301、RSSI -54 dBm、退避 16 s、输入约 809 token/输出约 489 token（示例单价折算 USD 0.000829）（D03-deepen-017）

## 问题背景与适用边界：深化：架构决策记录 ADR模板：CoAP…（D03-deepen-017）

页面 D03-deepen-017 面向需要交付结果的读者：核心是 CoAP 与 Thread/Matter 入网的架构决策记录 ADR，参数按 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… 核对，种子 4689 示例：帧长 17 B、CRC16=0xF301、RSSI -54 dBm、退避 16 s、输入约 809 token/输出约 489 token（示例单价折算 USD 0.000829）。（记录 S4689-9392/1） 团队复用时把本页的检查清单和模板放入 CoAP 与 Thread/Matter 入网的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S4689-9392/2）

对 D03-deepen-017 的验收而言，CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D03-deepen-017）；核对通过后登记 S4689-9392。本页证据要求写明：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留，并据此记录 S4689-9392。检查 D03-deepen-017 时不要漏掉：CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz；把它对应到编号 S4689-9392 的命令输出。

在执行记录中补充：OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端，并由 D03-deepen-017 的验收清单核对（S4689-9392）。另一条可核验信息：典型故障现象：CoAP 4.04 或超时无响应；它决定 CoAP 与 Thread/Matter 入网的排错顺序与回退点（D03-deepen-017 / S4689-9392）（补充：见「深化：架构决策记录 ADR模板：CoAP/Thread协议栈规格包——团队交接与知识沉淀」）。本页 D03-deepen-017 的种子算例（S4689-9392）：帧长 17 B、CRC16=0xF301、RSSI -54 dBm、退避 16 s、输入约 809 token/输出约 489 token（USD 0.000829）。

风险前置检查：ADR 缺少可测字段或版本引用；同时避免规格与测试/接口契约不一致（补充：见「深化：架构决策记录 ADR模板：CoAP/Thread协议栈规格包——团队交接与知识沉淀」）。两项都要写成失败注入或回归用例（补充：见「深化：架构决策记录 ADR模板：CoAP/Thread协议栈规格包——团队交接与知识沉淀」）。（记录 S4689-9392/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S4689-9392/4）

把以下内容写入 D03-deepen-017 的复现记录：日志样例：I (2330) openthread: State: detached -> child（S4689-9392）。从风险控制角度，日志样例：W (8000) coap: retransmission #4 timeout；在 D03-deepen-017 中把它写成失败注入或回归用例（S4689-9392）。在 D03-deepen-017 的证据表中补一行：规格与测试/接口契约不一致（编号 S4689-9392）。示例值核对行（D03-deepen-017 / S4689-9392）：17 B、CRC16=0xF301、-54 dBm、退避 16 s、token 809/489、费用 USD 0.000829。

「深化：架构决策记录 ADR模板：CoAP/Thread协议栈规格包——团队交接与知识沉淀」（D03-deepen-017）不假设读者记住手册细节，先把 CoAP 与 Thread/Matter 入网的寄存器/协议字段与架构决策记录 ADR 的观测点放到同一证据目录。（记录 S4689-9392/5） 本页 D03-deepen-017 的种子算例（S4689-9392）：帧长 17 B、CRC16=0xF301、RSSI -54 dBm、退避 16 s、输入约 809 token/输出约 489 token（USD 0.000829）。最终交付包含：证据包、命令记录、种子 4689 示例：帧长 17 B、CRC16=0xF301、RSSI -54 dBm、退避 16 s、输入约 809 token/输出约 489 token（示例单价折算 USD 0.000829） 的预算说明、风险清单与验收签字。（记录 S4689-9392/6）

本页证据要求写明：CoAP 选项 delta 编码错误导致解析失败，并据此记录 S4689-9392。面向 CoAP 与 Thread/Matter 入网的交叉验证：嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化），与 S4689-9392 对应的日志/抓包时间窗一并归档（D03-deepen-017）。现场记录要点：ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文；填写时附上 D03-deepen-017 与编号 S4689-9392。

## 操作要点（8 条）（D03-deepen-017）

1. **范围与完成定义。** 处理「深化：架构决策记录 ADR模板：CoAP/Thread协议栈规格包——团队交接与知识沉淀」时先固定完成定义：以 `ot-ctl state` 复跑并满足「ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。」，改动范围限定在 CoAP 与 Thread/Matter 入网，不顺手修改无关模块。记录 D03-deepen-017：对象 CoAP 与 Thread/Matter 入网，方法架构决策记录 ADR，验收命令 `ot-ctl state`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 coap-thread-adr-handoff，来源锚点 RFC 7252 CoAP，算例/预算种子 4689 示例：帧长 17 B、CRC16=0xF301、RSSI -54 dBm、退避 16 s、输入约 809 token/输出约 489 token（示例单价折算 USD 0.000829）。
3. **事实参数与口径。** 引用官方来源 RFC 7252 CoAP 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D03-deepen-017：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D03-deepen-017：先执行 `ot-ctl state` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D03-deepen-017）：ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D03-deepen-017）：ADR 缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D03-deepen-017）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D03-deepen-017）：下次重跑 `ot-ctl state`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D03-deepen-017）

以下命令按 CoAP 与 Thread/Matter 入网与架构决策记录 ADR 的路径改写后执行，输出与版本需保存到证据目录（记录 D03-deepen-017）（补充：见「深化：架构决策记录 ADR模板：CoAP/Thread协议栈规格包——团队交接与知识沉淀」）。

```bash
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
ot-ctl router table && ot-ctl child table
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 4689 示例：帧长 17 B、CRC16=0xF301、RSSI -54 dBm、退避 16 s、输入约 809 token/输出约 489 token（示例单价折算 USD 0.000829）
sha256sum evidence_D03-deepen-017.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 架构决策记录 ADR 字段模板（D03-deepen-017）

```yaml
- field: "标题与状态（Proposed/Accepted/Superseded）"
- field: "背景与约束"
- field: "候选方案（≥2）"
- field: "决策与理由"
- field: "后果与风险"
- field: "复查日期与关联 ADR"
  source: "CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not…"
  acceptance: "节点 60 s 内 attach 成功且 state=child/router"
  status: draft
```

## 核对、判定与证据矩阵（D03-deepen-017）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：架构决策记录 ADR模板：CoAP…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「深化：架构决策记录 ADR模板：CoAP…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「深化：架构决策记录 ADR模板：CoAP…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「深化：架构决策记录 ADR模板：CoAP…」核对：ADR 记录为什么选 A 不选 B，必须列出至少 2… | 是否满足「ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D03-deepen-017） |
| 检查维度 5 | 「深化：架构决策记录 ADR模板：CoAP…」核对：嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如… | 是否满足「嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部…」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D03-deepen-017） |

## 时间窗口与预算（D03-deepen-017）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 809 token / 输出约 489 token | 按示例单价折算 USD 0.000829；种子 4689 示例：帧长 17 B、CRC16=0xF301、RSSI -54 dBm、退避 16 s、输入约 809 token/输出约 489 token（示例单价折算 USD 0.000829） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -54 dBm，帧长 17 B，CRC16=0xF301 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-deepen-017 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D03-deepen-017）

- **误区 1：** 把「ADR 缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-deepen-017）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-017）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D03-deepen-017）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D03-deepen-017）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-deepen-017）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D03-deepen-017）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4689 示例：帧长 17 B、CRC16=0xF301、RSSI -54 dBm、退避 16 s、输入约 809 token/输出约 489 token（示例单价折算 USD 0.000829） 仅作口径说明，上板需仪器与环境记录（D03-deepen-017）。纠正：ADR 缺少可测字段或版本引用（记录 D03-deepen-017）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-deepen-017）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-017）。

## 放行检查（D03-deepen-017）

- [ ] ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。（D03-deepen-017）
- [ ] 嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）。（D03-deepen-017）
- [ ] ADR 状态可演进：Superseded 时应指向新 ADR 编号，保留历史链接。（D03-deepen-017）
- [ ] ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文。（D03-deepen-017）
- [ ] 协议栈选择 ADR 示例：LwIP vs W5500 硬件栈、Mosquitto 桥接 vs 直连、Thread vs Zigbee。（D03-deepen-017）
- [ ] 字段带型号/版本/来源章节（D03-deepen-017）
- [ ] 已保存 `ot-ctl state` 的原始输出、退出码与版本/日期（2026-12-16）（D03-deepen-017）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D03-deepen-017）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-deepen-017）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-deepen-017）

## 相关条目（D03-deepen-017）

- 基础页：[r05-017-coap-thread-adr.md](r05-017-coap-thread-adr.md)
- 同模块关联：[r05-deepen-021-lwip-tcp-prd-routing-context.md](r05-deepen-021-lwip-tcp-prd-routing-context.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与访问日期（D03-deepen-017）

以下来源用于「深化：架构决策记录 ADR模板：CoAP…」 口径核对（记录 D03-deepen-017），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）

---

**上一篇**：[r05-deepen-016-coap-thread-prd-automation](./r05-deepen-016-coap-thread-prd-automation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r05-deepen-018-coap-thread-contract-egress-offli](./r05-deepen-018-coap-thread-contract-egress-offline.md)
