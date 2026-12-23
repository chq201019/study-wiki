---
title: "CoAP 与 Thread/Matter 入网产品需求文档 PRD：规格与验收"
description: "为 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833）编写…（核验日期 2026-12-16）。"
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

# CoAP 与 Thread/Matter 入网产品需求文档 PRD：规格与验收

「CoAP 与 Thread/Matter 入网产品需求文档 PRD：规格与验收」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-new-016）。本页按产品需求文档 PRD 组织：验收命令为 `ot-ctl state`，通过标准为「PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用（补充：见「CoAP 与 Thread/Matter 入网产品需求文档 PRD：规格与验收」）。」，核验日期 2026-12-16；算例口径种子 4579 示例：帧长 27 B、CRC16=0xA8F3、RSSI -54 dBm、退避 16 s、输入约 699 token/输出约 379 token（示例单价折算 USD 0.000664）。

## 本页信息卡：CoAP 与 Thread/Matter…（D03-new-016）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D03-new-016 |
| 主题焦点 | 为 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840… · 记录 D03-new-016 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D03-new-016 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D03-new-016 |
| 主验证命令 | `ot-ctl state` · 记录 D03-new-016 |
| 验收指标 | PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。· 记录 D03-new-016 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D03-new-016 |

## 协议字段与现象速查：CoAP 与 Thread/Matter…（D03-new-016）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D03-new-016） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4579 示例：帧长 27 B、CRC16=0xA8F3、RSSI -54 dBm、退避 16 s、输入约 699 token/输出约 379 token（示例单价折算 USD 0.000664） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-new-016 的版本、链接与复查周期 |

## 本页事实清单（D03-new-016）

- **事实 1：** PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。（D03-new-016）
- **事实 2：** 非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s、MQTT 断线重连 <30 s、休眠电流 <50 µA（按场景）。（D03-new-016）
- **事实 3：** PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3。（D03-new-016）
- **事实 4：** 硬件约束写明芯片型号/外设数量/引脚冲突，避免需求超出资源（如 ESP32-S3 无 802.15.4）。（D03-new-016）
- **事实 5：** 不在范围（Out of Scope）单列，避免开发把 5 GHz Wi-Fi 等未支持能力当默认要求。（D03-new-016）
- **事实 6：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D03-new-016）
- **事实 7：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D03-new-016）
- **事实 8：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D03-new-016）
- **事实 9：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D03-new-016）
- **事实 10：** 种子 4579 示例：帧长 27 B、CRC16=0xA8F3、RSSI -54 dBm、退避 16 s、输入约 699 token/输出约 379 token（示例单价折算 USD 0.000664）（D03-new-016）

## 适用场景与风险边界：CoAP 与 Thread/Matter…（D03-new-016）

本页 D03-new-016 处理「CoAP 与 Thread/Matter 入网产品需求文档 PRD：规格与验收」，对象锁定为 CoAP 与 Thread/Matter 入网，方法以产品需求文档 PRD 为主线，先固定种子 4579 示例：帧长 27 B、CRC16=0xA8F3、RSSI -54 dBm、退避 16 s、输入约 699 token/输出约 379 token（示例单价折算 USD 0.000664）。（记录 S4579-8919/1） 操作时先读 RFC 7252 CoAP 的版本与章节，再对照本地 `ot-ctl state` 输出；若结果不符，回到 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 检查配置差异。（记录 S4579-8919/2）

对 D03-new-016 的验收而言，Thread 数据集（信道/PAN ID/网络密钥）不一致；核对通过后登记 S4579-8919。在 D03-new-016 的证据表中补一行：PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用（编号 S4579-8919）。复核 D03-new-016 时逐字确认：PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3（S4579-8919）。

把上述事实落到 CoAP 与 Thread/Matter 入网场景：硬件约束写明芯片型号/外设数量/引脚冲突，避免需求超出资源（如 ESP32-S3 无 802.15.4），最终以 `ot-ctl state` 输出复核（D03-new-016 / S4579-8919）。把上述事实落到 CoAP 与 Thread/Matter 入网场景：填写产品需求文档 PRD字段并标注来源，最终以 `ot-ctl state` 输出复核（D03-new-016 / S4579-8919）。本页 S4579-8919 复算样例：0xA8F3（CRC16）、27 B 载荷、-54 dBm、16 s、699/379 token、USD 0.000664，记录于 D03-new-016（补充：见「CoAP 与 Thread/Matter 入网产品需求文档 PRD：规格与验收」）。

如果 RFC 7252 CoAP 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「CoAP 与 Thread/Matter 入网产品需求文档 PRD：规格与验收」）。（记录 S4579-8919/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S4579-8919/4）

现场记录要点：PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。（D03-new-016）；填写时附上 D03-new-016 与编号 S4579-8919。结合 CoAP 与 Thread/Matter 入网的现场条件，PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3。（D03-new-016）；在 D03-new-016 中以 `ot-ctl state` 复验并登记 S4579-8919。复核清单第 D03-new-016 项：不在范围（Out of Scope）单列，避免开发把 5 GHz Wi-Fi 等未支持能力当默认要求。（D03-new-016）（编号 S4579-8919）。本页 S4579-8919 复算样例：0xA8F3（CRC16）、27 B 载荷、-54 dBm、16 s、699/379 token、USD 0.000664，记录于 D03-new-016（补充：见「CoAP 与 Thread/Matter 入网产品需求文档 PRD：规格与验收」）。

把「CoAP 与 Thread/Matter 入网产品需求文档 PRD：规格与验收」当作一次可复跑的小工程（D03-new-016）：对象 CoAP 与 Thread/Matter 入网，关键约束 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…，并用产品需求文档 PRD 固定变量。（记录 S4579-8919/5） 记录 D03-new-016/S4579-8919 的示例参数：27 B 帧、0xA8F3 校验、-54 dBm、16 s 退避、699/379 token（USD 0.000664）。记录 D03-new-016 的下一步：按 `ot-ctl state` 复跑并保存输出；若仍失败，把 PRD 缺少可测字段或版本引用写成最小反例。（记录 S4579-8919/6）

记录 D03-new-016 的关键前提：CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D03-new-016）；对应 S4579-8919 的证据文件。面向 CoAP 与 Thread/Matter 入网的交叉验证：CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27（补充：见「CoAP 与 Thread/Matter 入网产品需求文档 PRD：规格与验收」）。（D03-new-016），与 S4579-8919 对应的日志/抓包时间窗一并归档（D03-new-016）。本页证据要求写明：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留，并据此记录 S4579-8919。

## 交付要点（8 条）（D03-new-016）

1. **范围与完成定义。** 处理「CoAP 与 Thread/Matter 入网产品需求文档 PRD：规格与验收」时先固定完成定义：以 `ot-ctl state` 复跑并满足「PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。」，改动范围限定在 CoAP 与 Thread/Matter 入网，不顺手修改无关模块。记录 D03-new-016：对象 CoAP 与 Thread/Matter 入网，方法产品需求文档 PRD，验收命令 `ot-ctl state`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 coap-thread-prd，来源锚点 RFC 7252 CoAP，算例/预算种子 4579 示例：帧长 27 B、CRC16=0xA8F3、RSSI -54 dBm、退避 16 s、输入约 699 token/输出约 379 token（示例单价折算 USD 0.000664）。
3. **事实参数与口径。** 引用官方来源 RFC 7252 CoAP 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D03-new-016：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D03-new-016：先执行 `ot-ctl state` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D03-new-016）：PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D03-new-016）：PRD 缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 4579 示例：帧长 27 B、CRC16=0xA8F3、RSSI -54 dBm、退避 16 s、输入约 699 token/输出约 379 token（示例单价折算 USD 0.000664） 记录。边界记录（D03-new-016）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D03-new-016）：下次重跑 `ot-ctl state`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D03-new-016）

以下命令按 CoAP 与 Thread/Matter 入网与产品需求文档 PRD 的路径改写后执行，输出与版本需保存到证据目录（记录 D03-new-016）（补充：见「CoAP 与 Thread/Matter 入网产品需求文档 PRD：规格与验收」）。

```bash
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
ot-ctl router table && ot-ctl child table
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 4579 示例：帧长 27 B、CRC16=0xA8F3、RSSI -54 dBm、退避 16 s、输入约 699 token/输出约 379 token（示例单价折算 USD 0.000664）
sha256sum evidence_D03-new-016.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 产品需求文档 PRD 字段模板（D03-new-016）

```yaml
- field: "背景与问题陈述"
- field: "目标用户/使用场景"
- field: "功能需求（编号 FR-01…）"
- field: "非功能需求（吞吐/延迟/功耗/安全）"
- field: "硬件/协议约束与型号"
- field: "验收指标与不在范围"
  source: "CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not…"
  acceptance: "节点 60 s 内 attach 成功且 state=child/router"
  status: draft
```

## 风险与证据矩阵（D03-new-016）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「CoAP 与 Thread/Matter 入网…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「CoAP 与 Thread/Matter 入网…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「CoAP 与 Thread/Matter 入网…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「CoAP 与 Thread/Matter 入网…」核对：PRD 每条需求有唯一编号（FR-01），可被后续接口契约… | 是否满足「PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D03-new-016） |
| 检查维度 5 | 「CoAP 与 Thread/Matter 入网…」核对：非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s… | 是否满足「非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s、MQTT 断线重连… | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D03-new-016） |

## 预算与权限边界表（D03-new-016）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 699 token / 输出约 379 token | 按示例单价折算 USD 0.000664；种子 4579 示例：帧长 27 B、CRC16=0xA8F3、RSSI -54 dBm、退避 16 s、输入约 699 token/输出约 379 token（示例单价折算 USD 0.000664） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -54 dBm，帧长 27 B，CRC16=0xA8F3 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-new-016 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D03-new-016）

- **误区 1：** 把「PRD 缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-new-016）。纠正：规格与测试/接口契约不一致（记录 D03-new-016）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D03-new-016）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D03-new-016）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-new-016）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D03-new-016）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4579 示例：帧长 27 B、CRC16=0xA8F3、RSSI -54 dBm、退避 16 s、输入约 699 token/输出约 379 token（示例单价折算 USD 0.000664） 仅作口径说明，上板需仪器与环境记录（D03-new-016）。纠正：PRD 缺少可测字段或版本引用（记录 D03-new-016）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-new-016）。纠正：规格与测试/接口契约不一致（记录 D03-new-016）。

## 交付前自查（D03-new-016）

- [ ] PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。（D03-new-016）
- [ ] 非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s、MQTT 断线重连 <30 s、休眠电流 <50 µA（按场景）。（D03-new-016）
- [ ] PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3。（D03-new-016）
- [ ] 硬件约束写明芯片型号/外设数量/引脚冲突，避免需求超出资源（如 ESP32-S3 无 802.15.4）。（D03-new-016）
- [ ] 不在范围（Out of Scope）单列，避免开发把 5 GHz Wi-Fi 等未支持能力当默认要求。（D03-new-016）
- [ ] 字段带型号/版本/来源章节（D03-new-016）
- [ ] 已保存 `ot-ctl state` 的原始输出、退出码与版本/日期（2026-12-16）（D03-new-016）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D03-new-016）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-new-016）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-new-016）

## 关联页面（D03-new-016）

- 配套深化页：[r05-deepen-016-coap-thread-prd-automation.md](r05-deepen-016-coap-thread-prd-automation.md)
- 同模块关联：[r05-024-lwip-tcp-acceptance.md](r05-024-lwip-tcp-acceptance.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与核验日期（D03-new-016）

以下来源用于「CoAP 与 Thread/Matter 入网产品需求文档…」 口径核对（记录 D03-new-016），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）

---

**上一篇**：[MQTT/TLS项目测试计划字段与判定表](./r05-015-mqtt-tls-testplan.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[架构决策记录 ADR模板：CoAP/Thread协议栈规格包](./r05-017-coap-thread-adr.md)
