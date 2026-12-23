---
title: "Core Dump 与回溯分析：CoAP 与 Thread/Matter 入网场景的操作与验收"
description: "CoAP 与 Thread/Matter 入网场景下的Core Dump 与回溯分析：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "coap-thread", "topic/coap", "topic/thread"]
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

# Core Dump 与回溯分析：CoAP 与 Thread/Matter 入网场景的操作与验收

「Core Dump 与回溯分析：CoAP 与 Thread/Matter 入网场景的操作与验收」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-033）。本页按 Core Dump 与回溯分析组织：验收命令为 `ot-ctl state`，通过标准为「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（补充：见「Core Dump 与回溯分析：CoAP 与 Thread/Matter 入网场景的操作与验收」）。」，核验日期 2026-12-16；算例口径种子 8246 示例：帧长 94 B、CRC16=0xCB56、RSSI -91 dBm、退避 2 s、输入约 1566 token/输出约 206 token（示例单价折算 USD 0.000717）。

## 本页信息卡：Core Dump 与回溯分析：CoAP…（D05-new-033）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D05-new-033 |
| 主题焦点 | CoAP 与 Thread/Matter 入网场景下的Core Dump 与回溯分析：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-033 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D05-new-033 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D05-new-033 |
| 主验证命令 | `ot-ctl state` · 记录 D05-new-033 |
| 验收指标 | 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。· 记录 D05-new-033 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D05-new-033 |

## 关键字段与命令速查表：Core Dump 与回溯分析：CoAP 与…（D05-new-033）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D05-new-033） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8246 示例：帧长 94 B、CRC16=0xCB56、RSSI -91 dBm、退避 2 s、输入约 1566 token/输出约 206 token（示例单价折算 USD 0.000717） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-033 的版本、链接与复查周期 |

## 数据与来源事实（D05-new-033）

- **事实 1：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D05-new-033）
- **事实 2：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D05-new-033）
- **事实 3：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D05-new-033）
- **事实 4：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D05-new-033）
- **事实 5：** CoAP 默认 ACK_TIMEOUT=2 s、ACK_RANDOM_FACTOR=1.5、MAX_RETRANSMIT=4，推导 EXCHANGE_LIFETIME=247 s。（D05-new-033）
- **事实 6：** ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-new-033）
- **事实 7：** espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-new-033）
- **事实 8：** Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-new-033）
- **事实 9：** addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-new-033）
- **事实 10：** 种子 8246 示例：帧长 94 B、CRC16=0xCB56、RSSI -91 dBm、退避 2 s、输入约 1566 token/输出约 206 token（示例单价折算 USD 0.000717）（D05-new-033）

## 适用场景与风险边界：Core Dump 与回溯分析：CoAP…（D05-new-033）

D05-new-033 记录的对象为 CoAP 与 Thread/Matter 入网，主验证命令 `ot-ctl state`；本文用 Core Dump 与回溯分析组织事实、操作与反例，种子 8246 示例：帧长 94 B、CRC16=0xCB56、RSSI -91 dBm、退避 2 s、输入约 1566 token/输出约 206 token（示例单价折算 USD 0.000717）（补充：见「Core Dump 与回溯分析：CoAP 与 Thread/Matter 入网场景的操作与验收」）。（记录 S8246-4397/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 RFC 7252 CoAP 的版本与访问日期。（记录 S8246-4397/2）

把以下内容写入 D05-new-033 的复现记录：典型故障现象：ot-ctl state 一直是 detached（S8246-4397）。本页证据要求写明：典型故障现象：节点加入后 1 min 内掉线，并据此记录 S8246-4397。在 D05-new-033 的核查（编号 S8246-4397）中，日志样例：I (5001) ot: radio: channel=15 panid=0x1a2b。

从 CoAP 与 Thread/Matter 入网的观测点出发，日志样例：W (8000) coap: retransmission #4 timeout；D05-new-033 的复跑结果记入 S8246-4397。结合 Core Dump 与回溯分析，CoAP 选项 delta 编码错误导致解析失败；若与预期不符，按 S8246-4397 回到原始证据定位（D05-new-033）。示例值核对行（D05-new-033 / S8246-4397）：94 B、CRC16=0xCB56、-91 dBm、退避 2 s、token 1566/206、费用 USD 0.000717（补充：见「Core Dump 与回溯分析：CoAP 与 Thread/Matter 入网场景的操作与验收」）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 RFC 7252 CoAP 的版本与访问日期（补充：见「Core Dump 与回溯分析：CoAP 与 Thread/Matter 入网场景的操作与验收」）。（记录 S8246-4397/3） 记录 D05-new-033 的下一步：按 `ot-ctl state` 复跑并保存输出；若仍失败，把 Thread 数据集（信道/PAN ID/网络密钥）不一致写成最小反例。（记录 S8246-4397/4）

复核清单第 D05-new-033 项：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（编号 S8246-4397）。结合 Core Dump 与回溯分析，确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯；若与预期不符，按 S8246-4397 回到原始证据定位（D05-new-033）。本页证据要求写明：修复后用同一压力用例回归并确认不再产生新的 coredump，并据此记录 S8246-4397。示例值核对行（D05-new-033 / S8246-4397）：94 B、CRC16=0xCB56、-91 dBm、退避 2 s、token 1566/206、费用 USD 0.000717（补充：见「Core Dump 与回溯分析：CoAP 与 Thread/Matter 入网场景的操作与验收」）。

D05-new-033 记录的对象为 CoAP 与 Thread/Matter 入网，主验证命令 `ot-ctl state`；本文用 Core Dump 与回溯分析组织事实、操作与反例，种子 8246 示例：帧长 94 B、CRC16=0xCB56、RSSI -91 dBm、退避 2 s、输入约 1566 token/输出约 206 token（示例单价折算 USD 0.000717）（补充：见「Core Dump 与回溯分析：CoAP 与 Thread/Matter 入网场景的操作与验收」）。（记录 S8246-4397/5） 记录 D05-new-033/S8246-4397 的示例参数：94 B 帧、0xCB56 校验、-91 dBm、2 s 退避、1566/206 token（USD 0.000717）。最终交付包含：证据包、命令记录、种子 8246 示例：帧长 94 B、CRC16=0xCB56、RSSI -91 dBm、退避 2 s、输入约 1566 token/输出约 206 token（示例单价折算 USD 0.000717） 的预算说明、风险清单与验收签字。（记录 S8246-4397/6）

检查 D05-new-033 时不要漏掉：CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D05-new-033）；把它对应到编号 S8246-4397 的命令输出。把上述事实落到 CoAP 与 Thread/Matter 入网场景：CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D05-new-033），最终以 `ot-ctl state` 输出复核（D05-new-033 / S8246-4397）。对 D05-new-033 的验收而言，ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-new-033）；核对通过后登记 S8246-4397。

## 实践要点速览（8 条）（D05-new-033）

1. **范围与完成定义。** 「Core Dump 与回溯分析：CoAP 与 Thread/Matter 入网场景的操作与验收」的第一约束是边界：对象 CoAP 与 Thread/Matter 入网，方法 Core Dump 与回溯分析，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-033：对象 CoAP 与 Thread/Matter 入网，方法 Core Dump 与回溯分析，验收命令 `ot-ctl state`。
2. **输入证据与上下文。** 把 RFC 7252 CoAP 的适用版本、章节与本地 `ot-ctl state` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 core-dump-coap-thread，来源锚点 RFC 7252 CoAP，算例/预算种子 8246 示例：帧长 94 B、CRC16=0xCB56、RSSI -91 dBm、退避 2 s、输入约 1566 token/输出约 206 token（示例单价折算 USD 0.000717）。
3. **事实参数与口径。** 参数与寄存器以 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 为准，写清单位、位宽与条件（如 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-033：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-033：先执行 `ot-ctl state` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-new-033）：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：Thread 数据集（信道/PAN ID/网络密钥）不一致；次级风险：CoAP 选项 delta 编码错误导致解析失败。两者都应写成反例/失败注入并加入回归集。反例记录（D05-new-033）：Thread 数据集（信道/PAN ID/网络密钥）不一致；次级风险 CoAP 选项 delta 编码错误导致解析失败。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-new-033）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-033）：下次重跑 `ot-ctl state`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-new-033）

以下命令按 CoAP 与 Thread/Matter 入网与 Core Dump 与回溯分析的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-033）（补充：见「Core Dump 与回溯分析：CoAP 与 Thread/Matter 入网场景的操作与验收」）。

```bash
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
ot-ctl router table && ot-ctl child table
ot-ctl netstat -u
# Core Dump 与回溯分析 记录：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 8246 示例：帧长 94 B、CRC16=0xCB56、RSSI -91 dBm、退避 2 s、输入约 1566 token/输出约 206 token（示例单价折算 USD 0.000717）
sha256sum evidence_D05-new-033.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-033）

```text
# 观测点：OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端
# 假设 1：Thread 数据集（信道/PAN ID/网络密钥）不一致
# 假设 2：CoAP 选项 delta 编码错误导致解析失败
# 预期日志样例：I (2330) openthread: State: detached -> child
# 注入/回退：改错 channel → 采集证据 → 恢复环境
# 判定：节点 60 s 内 attach 成功且 state=child/router
# 方法要点：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。
```

## 证据与判定表（D05-new-033）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Core Dump 与回溯分析：CoAP 与…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「Core Dump 与回溯分析：CoAP 与…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「Core Dump 与回溯分析：CoAP 与…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「Core Dump 与回溯分析：CoAP 与…」核对：复现故障并保存完整日志与 coredump（flash 读取或… | 是否满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）… | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D05-new-033） |
| 检查维度 5 | 「Core Dump 与回溯分析：CoAP 与…」核对：确认 ELF 与固件版本哈希一致，运行 espcoredump… | 是否满足「确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D05-new-033） |

## token/重试预算表（D05-new-033）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1566 token / 输出约 206 token | 按示例单价折算 USD 0.000717；种子 8246 示例：帧长 94 B、CRC16=0xCB56、RSSI -91 dBm、退避 2 s、输入约 1566 token/输出约 206 token（示例单价折算 USD 0.000717） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -91 dBm，帧长 94 B，CRC16=0xCB56 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-033 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-new-033）

- **误区 1：** 把「Thread 数据集（信道/PAN ID/网络密钥）不一致」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-033）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D05-new-033）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D05-new-033）。纠正：UDP 5683 被防火墙或 NAT 阻断（记录 D05-new-033）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CoAP 选项 delta 编码错误导致解析失败，必须保留失败输出与 diff（D05-new-033）。纠正：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（记录 D05-new-033）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8246 示例：帧长 94 B、CRC16=0xCB56、RSSI -91 dBm、退避 2 s、输入约 1566 token/输出约 206 token（示例单价折算 USD 0.000717） 仅作口径说明，上板需仪器与环境记录（D05-new-033）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D05-new-033）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-033）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D05-new-033）。

## 验收检查清单（D05-new-033）

- [ ] 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。（D05-new-033）
- [ ] 确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。（D05-new-033）
- [ ] 检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问。（D05-new-033）
- [ ] 修复后用同一压力用例回归并确认不再产生新的 coredump。（D05-new-033）
- [ ] 节点 60 s 内 attach 成功且 state=child/router（D05-new-033）
- [ ] CoAP GET 在 2 s 内收到 2.05（D05-new-033）
- [ ] 已保存 `ot-ctl state` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-033）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D05-new-033）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-033）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-033）

## 延伸阅读（D05-new-033）

- 配套深化页：[r05-deepen-033-core-dump-coap-thread-automation.md](r05-deepen-033-core-dump-coap-thread-automation.md)
- 同模块关联：[r05-060-fix-regression-lwip-tcp.md](r05-060-fix-regression-lwip-tcp.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-new-033）

以下来源用于「Core Dump 与回溯分析：CoAP 与 Thread…」 口径核对（记录 D05-new-033），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-033）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-033）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-033）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-033）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-033）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-033）

---

**上一篇**：[CoAP 与 Thread/Matter 入网：日志分级与断点调试排错手册](./r05-032-logs-breakpoints-coap-thread.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位](./r05-034-git-bisect-coap-thread.md)
