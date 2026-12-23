---
title: "CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册"
description: "CoAP 与 Thread/Matter 入网场景下的故障注入与边界复现：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册

「CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-038）。本页按故障注入与边界复现组织：验收命令为 `ot-ctl state`，通过标准为「定义注入矩阵：故障类型 × 强度 × 注入时刻（补充：见「CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册」）。」，核验日期 2026-12-16；算例口径种子 8731 示例：帧长 99 B、CRC16=0x57AB、RSSI -81 dBm、退避 2 s、输入约 651 token/输出约 211 token（示例单价折算 USD 0.000449）。

## 场景事实卡：CoAP 与 Thread/Matter…（D05-new-038）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D05-new-038 |
| 主题焦点 | CoAP 与 Thread/Matter 入网场景下的故障注入与边界复现：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-038 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D05-new-038 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D05-new-038 |
| 主验证命令 | `ot-ctl state` · 记录 D05-new-038 |
| 验收指标 | 定义注入矩阵：故障类型 × 强度 × 注入时刻。· 记录 D05-new-038 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D05-new-038 |

## 关键字段与命令速查表：CoAP 与 Thread/Matter…（D05-new-038）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D05-new-038） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8731 示例：帧长 99 B、CRC16=0x57AB、RSSI -81 dBm、退避 2 s、输入约 651 token/输出约 211 token（示例单价折算 USD 0.000449） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-038 的版本、链接与复查周期 |

## 具体事实（10 项）（D05-new-038）

- **事实 1：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D05-new-038）
- **事实 2：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D05-new-038）
- **事实 3：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D05-new-038）
- **事实 4：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D05-new-038）
- **事实 5：** CoAP 默认 ACK_TIMEOUT=2 s、ACK_RANDOM_FACTOR=1.5、MAX_RETRANSMIT=4，推导 EXCHANGE_LIFETIME=247 s。（D05-new-038）
- **事实 6：** 故障注入清单涵盖断网、丢包、延迟、抖动、重复、乱序、断电、弱信号、错误凭据与服务器 5xx。（D05-new-038）
- **事实 7：** Linux 用 tc netem 注入弱网，嵌入式用可编程衰减器/屏蔽箱或软件丢包开关。（D05-new-038）
- **事实 8：** 注入强度按阶梯递增（丢包 1%→5%→10%），记录首次失效阈值而非只测极限。（D05-new-038）
- **事实 9：** 每次注入必须可一键恢复（tc qdisc del dev eth0 root），并确认恢复后功能自愈。（D05-new-038）
- **事实 10：** 种子 8731 示例：帧长 99 B、CRC16=0x57AB、RSSI -81 dBm、退避 2 s、输入约 651 token/输出约 211 token（示例单价折算 USD 0.000449）（D05-new-038）

## 工程场景与边界条件：CoAP 与 Thread/Matter…（D05-new-038）

阅读「CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册」（D05-new-038）前先确认 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…，再按故障注入与边界复现收集证据并运行 `ot-ctl state`。（记录 S8731-3662/1） 操作时先读 RFC 7252 CoAP 的版本与章节，再对照本地 `ot-ctl state` 输出；若结果不符，回到 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 检查配置差异。（记录 S8731-3662/2）

复核清单第 D05-new-038 项：注入后未清理 qdisc/路由导致后续结果全部污染；只测单一故障不测叠加（编号 S8731-3662）。把以下内容写入 D05-new-038 的复现记录：记录基线指标后逐项注入并保存日志/抓包（S8731-3662）。本页证据要求写明：修复后重复注入矩阵，确保全部通过并更新清单，并据此记录 S8731-3662。

面向 CoAP 与 Thread/Matter 入网，CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D05-new-038）；若偏差超阈值，按 D05-new-038 的步骤回退（S8731-3662）。在执行记录中补充：CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D05-new-038），并由 D05-new-038 的验收清单核对（S8731-3662）。编号 S8731-3662（D05-new-038）的算例条件：CRC16=0x57AB，帧长 99 B，信号 -81 dBm，重试退避 2 s，预算 651+211 token（USD 0.000449）（补充：见「CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册」）。

风险前置检查：Thread 数据集（信道/PAN ID/网络密钥）不一致；同时避免 CoAP 选项 delta 编码错误导致解析失败（补充：见「CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册」）。两项都要写成失败注入或回归用例（补充：见「CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册」）。（记录 S8731-3662/3） 本页 D05-new-038 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S8731-3662/4）

把以下内容写入 D05-new-038 的复现记录：CoAP 默认 ACK_TIMEOUT=2 s、ACK_RANDOM_FACTOR=1.5、MAX_RETRANSMIT=4，推导 EXCHANGE_LIFETIME=247 s。（D05-new-038）（S8731-3662）。从风险控制角度，Linux 用 tc netem 注入弱网，嵌入式用可编程衰减器/屏蔽箱或软件丢包开关。（D05-new-038）；在 D05-new-038 中把它写成失败注入或回归用例（S8731-3662）。将每次注入必须可一键恢复（tc qdisc del dev eth0 root），并确认恢复后功能自愈。（D05-new-038） 列为 D05-new-038 的必填证据（编号 S8731-3662）。编号 S8731-3662（D05-new-038）的算例条件：CRC16=0x57AB，帧长 99 B，信号 -81 dBm，重试退避 2 s，预算 651+211 token（USD 0.000449）（补充：见「CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册」）。

「CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册」是 D05-new-038 的核心记录：对象 CoAP 与 Thread/Matter 入网，方法故障注入与边界复现，所有数值均标注来源/测试条件，种子 8731 示例：帧长 99 B、CRC16=0x57AB、RSSI -81 dBm、退避 2 s、输入约 651 token/输出约 211 token（示例单价折算 USD 0.000449）。（记录 S8731-3662/5） 编号 S8731-3662（D05-new-038）的算例条件：CRC16=0x57AB，帧长 99 B，信号 -81 dBm，重试退避 2 s，预算 651+211 token（USD 0.000449）。验收以「定义注入矩阵：故障类型 × 强度 × 注入时刻（补充：见「CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册」）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册」）。（记录 S8731-3662/6）

现场核对项（D05-new-038）：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留，同时保留 S8731-3662 的原始输出。结合 CoAP 与 Thread/Matter 入网的现场条件，CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz；在 D05-new-038 中以 `ot-ctl state` 复验并登记 S8731-3662。复核 D05-new-038 时逐字确认：典型故障现象：ot-ctl state 一直是 detached（S8731-3662）。

## 核心操作要点（8 条）（D05-new-038）

1. **范围与完成定义。** 「CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册」的第一约束是边界：对象 CoAP 与 Thread/Matter 入网，方法故障注入与边界复现，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-038：对象 CoAP 与 Thread/Matter 入网，方法故障注入与边界复现，验收命令 `ot-ctl state`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 RFC 7252 CoAP，噪声日志先裁剪并保留行号。本页输入标识 fault-inject-coap-thread，来源锚点 RFC 7252 CoAP，算例/预算种子 8731 示例：帧长 99 B、CRC16=0x57AB、RSSI -81 dBm、退避 2 s、输入约 651 token/输出约 211 token（示例单价折算 USD 0.000449）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8731 示例：帧长 99 B、CRC16=0x57AB、RSSI -81 dBm、退避 2 s、输入约 651 token/输出约 211 token（示例单价折算 USD 0.000449） 仅用于说明计算口径。核验口径 D05-new-038：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-new-038：先执行 `ot-ctl state` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-new-038）：定义注入矩阵：故障类型 × 强度 × 注入时刻。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-new-038）：Thread 数据集（信道/PAN ID/网络密钥）不一致；次级风险 CoAP 选项 delta 编码错误导致解析失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 8731 示例：帧长 99 B、CRC16=0x57AB、RSSI -81 dBm、退避 2 s、输入约 651 token/输出约 211 token（示例单价折算 USD 0.000449） 记录。边界记录（D05-new-038）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-038）：下次重跑 `ot-ctl state`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-new-038）

以下命令按 CoAP 与 Thread/Matter 入网与故障注入与边界复现的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-038）（补充：见「CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册」）。

```bash
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
ot-ctl router table && ot-ctl child table
ot-ctl netstat -u
# 故障注入与边界复现 记录：定义注入矩阵：故障类型 × 强度 × 注入时刻。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 8731 示例：帧长 99 B、CRC16=0x57AB、RSSI -81 dBm、退避 2 s、输入约 651 token/输出约 211 token（示例单价折算 USD 0.000449）
sha256sum evidence_D05-new-038.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-038）

```text
# 观测点：OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端
# 假设 1：Thread 数据集（信道/PAN ID/网络密钥）不一致
# 假设 2：CoAP 选项 delta 编码错误导致解析失败
# 预期日志样例：I (2330) openthread: State: detached -> child
# 注入/回退：改错 channel → 采集证据 → 恢复环境
# 判定：节点 60 s 内 attach 成功且 state=child/router
# 方法要点：定义注入矩阵：故障类型 × 强度 × 注入时刻。；记录基线指标后逐项注入并保存日志/抓包。
```

## 检查维度对照（D05-new-038）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「CoAP 与 Thread/Matter 入网…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「CoAP 与 Thread/Matter 入网…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「CoAP 与 Thread/Matter 入网…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「CoAP 与 Thread/Matter 入网…」核对：定义注入矩阵：故障类型 × 强度 × 注入时刻。| 是否满足「定义注入矩阵：故障类型 × 强度 × 注入时刻。」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D05-new-038） |
| 检查维度 5 | 「CoAP 与 Thread/Matter 入网…」核对：记录基线指标后逐项注入并保存日志/抓包。| 是否满足「记录基线指标后逐项注入并保存日志/抓包。」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D05-new-038） |

## 成本与时间口径（D05-new-038）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 651 token / 输出约 211 token | 按示例单价折算 USD 0.000449；种子 8731 示例：帧长 99 B、CRC16=0x57AB、RSSI -81 dBm、退避 2 s、输入约 651 token/输出约 211 token（示例单价折算 USD 0.000449） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -81 dBm，帧长 99 B，CRC16=0x57AB | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-038 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-new-038）

- **误区 1：** 把「Thread 数据集（信道/PAN ID/网络密钥）不一致」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-038）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D05-new-038）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D05-new-038）。纠正：UDP 5683 被防火墙或 NAT 阻断（记录 D05-new-038）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CoAP 选项 delta 编码错误导致解析失败，必须保留失败输出与 diff（D05-new-038）。纠正：注入后未清理 qdisc/路由导致后续结果全部污染；只测单一故障不测叠加（记录 D05-new-038）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8731 示例：帧长 99 B、CRC16=0x57AB、RSSI -81 dBm、退避 2 s、输入约 651 token/输出约 211 token（示例单价折算 USD 0.000449） 仅作口径说明，上板需仪器与环境记录（D05-new-038）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D05-new-038）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-038）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D05-new-038）。

## 核对清单（D05-new-038）

- [ ] 定义注入矩阵：故障类型 × 强度 × 注入时刻。（D05-new-038）
- [ ] 记录基线指标后逐项注入并保存日志/抓包。（D05-new-038）
- [ ] 定位失效阈值与错误处理路径，验证超时/重试/回滚。（D05-new-038）
- [ ] 修复后重复注入矩阵，确保全部通过并更新清单。（D05-new-038）
- [ ] 节点 60 s 内 attach 成功且 state=child/router（D05-new-038）
- [ ] CoAP GET 在 2 s 内收到 2.05（D05-new-038）
- [ ] 已保存 `ot-ctl state` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-038）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D05-new-038）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-038）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-038）

## 延伸阅读（D05-new-038）

- 配套深化页：[r05-deepen-038-fault-inject-coap-thread-routing-context.md](r05-deepen-038-fault-inject-coap-thread-routing-context.md)
- 同模块关联：[r05-075-hypothesis-loop-eth-phy.md](r05-075-hypothesis-loop-eth-phy.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-new-038）

以下来源用于「CoAP 与 Thread/Matter 入网…」 口径核对（记录 D05-new-038），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「CoAP 与 Thread/Matter 入网：故障注入与边界复现排错手册」）。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-038）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-038）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-038）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-038）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-038）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-038）

---

**上一篇**：[CoAP 与 Thread/Matter 入网的抓包与仪器协作取证：AI 辅助调试实战](./r05-037-instrument-capture-coap-thread.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[寄存器/配置差异对比：CoAP 与 Thread/Matter 入网场景的操作与验收](./r05-039-register-diff-coap-thread.md)
