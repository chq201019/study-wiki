---
title: "AI 辅助调试——CoAP 与 Thread/Matter 入网×修复验证与回归防复发"
description: "CoAP 与 Thread/Matter 入网场景下的修复验证与回归防复发：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# AI 辅助调试——CoAP 与 Thread/Matter 入网×修复验证与回归防复发

「AI 辅助调试——CoAP 与 Thread/Matter 入网×修复验证与回归防复发」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-040）。本页按修复验证与回归防复发组织：验收命令为 `ot-ctl state`，通过标准为「保存修复前失败日志与基线指标（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×修复验证与回归防复发」）。」，核验日期 2026-12-16；算例口径种子 8925 示例：帧长 53 B、CRC16=0x8FCD、RSSI -55 dBm、退避 1 s、输入约 845 token/输出约 405 token（示例单价折算 USD 0.000739）。

## 对象、参数与验收锚点：AI 辅助调试——CoAP 与…（D05-new-040）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D05-new-040 |
| 主题焦点 | CoAP 与 Thread/Matter 入网场景下的修复验证与回归防复发：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-040 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D05-new-040 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D05-new-040 |
| 主验证命令 | `ot-ctl state` · 记录 D05-new-040 |
| 验收指标 | 保存修复前失败日志与基线指标。· 记录 D05-new-040 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D05-new-040 |

## 关键字段与命令速查表：AI 辅助调试——CoAP 与 Thread…（D05-new-040）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D05-new-040） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8925 示例：帧长 53 B、CRC16=0x8FCD、RSSI -55 dBm、退避 1 s、输入约 845 token/输出约 405 token（示例单价折算 USD 0.000739） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-040 的版本、链接与复查周期 |

## 事实与参数记录（D05-new-040）

- **事实 1：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D05-new-040）
- **事实 2：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D05-new-040）
- **事实 3：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D05-new-040）
- **事实 4：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D05-new-040）
- **事实 5：** CoAP 默认 ACK_TIMEOUT=2 s、ACK_RANDOM_FACTOR=1.5、MAX_RETRANSMIT=4，推导 EXCHANGE_LIFETIME=247 s。（D05-new-040）
- **事实 6：** 修复前必须先复现失败并保存日志，修复后在同一环境跑同一用例确认由失败变通过。（D05-new-040）
- **事实 7：** 改动遵循最小化：只改根因相关代码，不顺手重构无关模块，diff 可逐行解释。（D05-new-040）
- **事实 8：** 回归用例应加入自动化测试/CI，覆盖原始故障与至少两个相邻边界。（D05-new-040）
- **事实 9：** 验证通过需同时检查错误计数、内存/句柄、功耗或延迟等非功能指标未退化。（D05-new-040）
- **事实 10：** 种子 8925 示例：帧长 53 B、CRC16=0x8FCD、RSSI -55 dBm、退避 1 s、输入约 845 token/输出约 405 token（示例单价折算 USD 0.000739）（D05-new-040）

## 工程场景与边界条件：AI 辅助调试——CoAP 与…（D05-new-040）

围绕「AI 辅助调试——CoAP 与 Thread/Matter 入网×修复验证与回归防复发」（记录 D05-new-040），工程对象是 CoAP 与 Thread/Matter 入网，本轮用修复验证与回归防复发把现象、证据与验收拆成可复跑步骤，种子 8925 示例：帧长 53 B、CRC16=0x8FCD、RSSI -55 dBm、退避 1 s、输入约 845 token/输出约 405 token（示例单价折算 USD 0.000739）。（记录 S8925-0543/1） 每条结论都对应 RFC 7252 CoAP 的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D05-new-040）。（记录 S8925-0543/2）

将 CoAP 选项 delta 编码错误导致解析失败列为 D05-new-040 的必填证据（编号 S8925-0543）。对 D05-new-040 而言，只验证成功路径不跑回归；改了配置未同步文档；临时绕过未登记导致复发，这是后续判定与回归的依据（S8925-0543）。工作底稿里应保留这一条：实施最小修复，逐行审查 diff 与副作用（D05-new-040 / S8925-0543）。

面向 CoAP 与 Thread/Matter 入网，运行复现脚本 + 回归套件 + 压力/弱网测试；若偏差超阈值，按 D05-new-040 的步骤回退（S8925-0543）。在 CoAP 与 Thread/Matter 入网任务里，CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×修复验证与回归防复发」）。（D05-new-040），随后用 D05-new-040/S8925-0543 的记录对照预期。记录 D05-new-040/S8925-0543 的示例参数：53 B 帧、0x8FCD 校验、-55 dBm、1 s 退避、845/405 token（USD 0.000739）（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×修复验证与回归防复发」）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×修复验证与回归防复发」）。（记录 S8925-0543/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D05-new-040 记录不得只留结论。（记录 S8925-0543/4）

复核清单第 D05-new-040 项：CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D05-new-040）（编号 S8925-0543）。把上述事实落到 CoAP 与 Thread/Matter 入网场景：CoAP 默认 ACK_TIMEOUT=2 s、ACK_RANDOM_FACTOR=1.5、MAX_RETRANSMIT=4，推导 EXCHANGE_LIFETIME=247 s。（D05-new-040），最终以 `ot-ctl state` 输出复核（D05-new-040 / S8925-0543）。现场核对项（D05-new-040）：改动遵循最小化：只改根因相关代码，不顺手重构无关模块，diff 可逐行解释。（D05-new-040），同时保留 S8925-0543 的原始输出。记录 D05-new-040/S8925-0543 的示例参数：53 B 帧、0x8FCD 校验、-55 dBm、1 s 退避、845/405 token（USD 0.000739）（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×修复验证与回归防复发」）。

本页 D05-new-040 的讨论边界限定在 CoAP 与 Thread/Matter 入网：不做无关 refactor，只围绕修复验证与回归防复发收集可验证证据，种子 8925 示例：帧长 53 B、CRC16=0x8FCD、RSSI -55 dBm、退避 1 s、输入约 845 token/输出约 405 token（示例单价折算 USD 0.000739）。（记录 S8925-0543/5） 对 D05-new-040 的预算口径（S8925-0543）：输入 845 token、输出 405 token、折算 USD 0.000739；伴随 0x8FCD/53 B/-55 dBm/1 s 的复算参数。本页算例/预算口径：种子 8925 示例：帧长 53 B、CRC16=0x8FCD、RSSI -55 dBm、退避 1 s、输入约 845 token/输出约 405 token（示例单价折算 USD 0.000739）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S8925-0543/6）

复核 D05-new-040 时逐字确认：验证通过需同时检查错误计数、内存/句柄、功耗或延迟等非功能指标未退化。（D05-new-040）（S8925-0543）。从风险控制角度，CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留；在 D05-new-040 中把它写成失败注入或回归用例（S8925-0543）。复核 D05-new-040 时逐字确认：CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz（S8925-0543）。

## 操作要点（8 条）（D05-new-040）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `ot-ctl state` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-new-040：对象 CoAP 与 Thread/Matter 入网，方法修复验证与回归防复发，验收命令 `ot-ctl state`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 RFC 7252 CoAP，噪声日志先裁剪并保留行号。本页输入标识 fix-regression-coap-thread，来源锚点 RFC 7252 CoAP，算例/预算种子 8925 示例：帧长 53 B、CRC16=0x8FCD、RSSI -55 dBm、退避 1 s、输入约 845 token/输出约 405 token（示例单价折算 USD 0.000739）。
3. **事实参数与口径。** 参数与寄存器以 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 为准，写清单位、位宽与条件（如 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-040：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-040：先执行 `ot-ctl state` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-new-040）：保存修复前失败日志与基线指标。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-new-040）：Thread 数据集（信道/PAN ID/网络密钥）不一致；次级风险 CoAP 选项 delta 编码错误导致解析失败。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-new-040）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-new-040）：下次重跑 `ot-ctl state`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-new-040）

以下命令按 CoAP 与 Thread/Matter 入网与修复验证与回归防复发的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-040）（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×修复验证与回归防复发」）。

```bash
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
ot-ctl router table && ot-ctl child table
ot-ctl netstat -u
# 修复验证与回归防复发 记录：保存修复前失败日志与基线指标。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 8925 示例：帧长 53 B、CRC16=0x8FCD、RSSI -55 dBm、退避 1 s、输入约 845 token/输出约 405 token（示例单价折算 USD 0.000739）
sha256sum evidence_D05-new-040.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-040）

```text
# 观测点：OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端
# 假设 1：Thread 数据集（信道/PAN ID/网络密钥）不一致
# 假设 2：CoAP 选项 delta 编码错误导致解析失败
# 预期日志样例：I (2330) openthread: State: detached -> child
# 注入/回退：改错 channel → 采集证据 → 恢复环境
# 判定：节点 60 s 内 attach 成功且 state=child/router
# 方法要点：保存修复前失败日志与基线指标。；实施最小修复，逐行审查 diff 与副作用。
```

## 核对、判定与证据矩阵（D05-new-040）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「AI 辅助调试——CoAP 与 Thread…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「AI 辅助调试——CoAP 与 Thread…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「AI 辅助调试——CoAP 与 Thread…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「AI 辅助调试——CoAP 与 Thread…」核对：保存修复前失败日志与基线指标。| 是否满足「保存修复前失败日志与基线指标。」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D05-new-040） |
| 检查维度 5 | 「AI 辅助调试——CoAP 与 Thread…」核对：实施最小修复，逐行审查 diff 与副作用。| 是否满足「实施最小修复，逐行审查 diff 与副作用。」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D05-new-040） |

## token/重试预算表（D05-new-040）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 845 token / 输出约 405 token | 按示例单价折算 USD 0.000739；种子 8925 示例：帧长 53 B、CRC16=0x8FCD、RSSI -55 dBm、退避 1 s、输入约 845 token/输出约 405 token（示例单价折算 USD 0.000739） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -55 dBm，帧长 53 B，CRC16=0x8FCD | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-040 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-new-040）

- **误区 1：** 把「Thread 数据集（信道/PAN ID/网络密钥）不一致」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-040）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D05-new-040）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D05-new-040）。纠正：UDP 5683 被防火墙或 NAT 阻断（记录 D05-new-040）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CoAP 选项 delta 编码错误导致解析失败，必须保留失败输出与 diff（D05-new-040）。纠正：只验证成功路径不跑回归；改了配置未同步文档；临时绕过未登记导致复发（记录 D05-new-040）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8925 示例：帧长 53 B、CRC16=0x8FCD、RSSI -55 dBm、退避 1 s、输入约 845 token/输出约 405 token（示例单价折算 USD 0.000739） 仅作口径说明，上板需仪器与环境记录（D05-new-040）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D05-new-040）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-040）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D05-new-040）。

## 放行检查（D05-new-040）

- [ ] 保存修复前失败日志与基线指标。（D05-new-040）
- [ ] 实施最小修复，逐行审查 diff 与副作用。（D05-new-040）
- [ ] 运行复现脚本 + 回归套件 + 压力/弱网测试。（D05-new-040）
- [ ] 记录根因、修复与复查日期，更新知识库与检查清单。（D05-new-040）
- [ ] 节点 60 s 内 attach 成功且 state=child/router（D05-new-040）
- [ ] CoAP GET 在 2 s 内收到 2.05（D05-new-040）
- [ ] 已保存 `ot-ctl state` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-040）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D05-new-040）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-040）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-040）

## 延伸阅读（D05-new-040）

- 配套深化页：[r05-deepen-040-fix-regression-coap-thread-audit-license.md](r05-deepen-040-fix-regression-coap-thread-audit-license.md)
- 同模块关联：[r05-081-min-repro-ota-update.md](r05-081-min-repro-ota-update.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-new-040）

以下来源用于「AI 辅助调试——CoAP 与 Thread/Matter…」 口径核对（记录 D05-new-040），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×修复验证与回归防复发」）。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-040）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-040）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-040）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-040）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-040）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-040）

---

**上一篇**：[寄存器/配置差异对比：CoAP 与 Thread/Matter 入网场景的操作与验收](./r05-039-register-diff-coap-thread.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LoRa/LoRaWAN 入网与距离排错最小可复现构建：证据、命令与回归](./r05-041-min-repro-lorawan.md)
