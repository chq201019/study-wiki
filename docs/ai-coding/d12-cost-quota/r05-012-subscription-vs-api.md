---
title: "串口 AT 模组与 UART 日志排错场景下的订阅与 API 计费对比"
description: "比较包月订阅/席位与按量 API 在不同调试任务量下的成本；结合串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d12", "成本与配额管理", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF GPIO 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 串口 AT 模组与 UART 日志排错场景下的订阅与 API 计费对比

「串口 AT 模组与 UART 日志排错场景下的订阅与 API 计费对比」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D12-new-012）。本页按订阅与 API 计费对比组织：验收命令为 `python3 tools/sub_vs_api.py --users 10 --tokens 50M --price pr…`，通过标准为「盈亏平衡点有计算」，核验日期 2026-12-16；算例口径种子 3299 示例：帧长 67 B、CRC16=0x33F3、RSSI -94 dBm、退避 16 s、输入约 819 token/输出约 539 token（示例单价折算 USD 0.000892）。

## 事实与参数锚点：串口 AT 模组与 UART…（D12-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D12-new-012 |
| 主题焦点 | 比较包月订阅/席位与按量 API 在不同调试任务量下的成本；结合串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4… · 记录 D12-new-012 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D12-new-012 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D12-new-012 |
| 主验证命令 | `python3 tools/sub_vs_api.py --users 10 --tokens 50M --price pr…` · 记录 D12-new-012 |
| 验收指标 | 盈亏平衡点有计算 · 记录 D12-new-012 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D12-new-012 |

## 寄存器与命令速查：串口 AT 模组与 UART…（D12-new-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D12-new-012） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3299 示例：帧长 67 B、CRC16=0x33F3、RSSI -94 dBm、退避 16 s、输入约 819 token/输出约 539 token（示例单价折算 USD 0.000892） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D12-new-012 的版本、链接与复查周期 |

## 可核验事实清单（D12-new-012）

- **事实 1：** 订阅适合高频固定用户，API 按量适合突发/低频率/CI 任务；需按实际任务量建模。（D12-new-012）
- **事实 2：** 注意订阅额度上限/速率限制、团队席位与共享规则。（D12-new-012）
- **事实 3：** API 需计入重试、上下文长度与缓存费用；订阅需计入闲置席位成本。（D12-new-012）
- **事实 4：** 每月根据用量分布复核选择，记录决策依据与日期。（D12-new-012）
- **事实 5：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D12-new-012）
- **事实 6：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D12-new-012）
- **事实 7：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D12-new-012）
- **事实 8：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D12-new-012）
- **事实 9：** 比较包月订阅/席位与按量 API 在不同调试任务量下的成本：本页采用串口 AT 模组与 UART 日志排错作为落地对象，示例值均标注条件（D12-new-012）
- **事实 10：** 种子 3299 示例：帧长 67 B、CRC16=0x33F3、RSSI -94 dBm、退避 16 s、输入约 819 token/输出约 539 token（示例单价折算 USD 0.000892）（D12-new-012）

## 工程边界与上下文：串口 AT 模组与 UART…（D12-new-012）

本页 D12-new-012 的讨论边界限定在串口 AT 模组与 UART 日志排错：不做无关 refactor，只围绕订阅与 API 计费对比收集可验证证据，种子 3299 示例：帧长 67 B、CRC16=0x33F3、RSSI -94 dBm、退避 16 s、输入约 819 token/输出约 539 token（示例单价折算 USD 0.000892）（补充：见「串口 AT 模组与 UART 日志排错场景下的订阅与 API 计费对比」）。（记录 S3299-3707/1） 风险前置检查：只看单价不看使用率；同时避免忽略订阅速率限制。两项都要写成失败注入或回归用例（补充：见「串口 AT 模组与 UART 日志排错场景下的订阅与 API 计费对比」）。（记录 S3299-3707/2）

本页证据要求写明：分别按订阅与 API 计价建模，并据此记录 S3299-3707。围绕 D12-new-012，注意订阅额度上限/速率限制、团队席位与共享规则。（D12-new-012）；该条对应记录编号 S3299-3707。对 D12-new-012 的验收而言，每月根据用量分布复核选择，记录决策依据与日期。（D12-new-012）；核对通过后登记 S3299-3707。

结合串口 AT 模组与 UART 日志排错的现场条件，ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D12-new-012）；在 D12-new-012 中以 `python3 tools/sub_vs_api.py --users 10 --tokens 50M --price pr…` 复验并登记 S3299-3707（补充：见「串口 AT 模组与 UART 日志排错场景下的订阅与 API 计费对比」）。结合串口 AT 模组与 UART 日志排错的现场条件，AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D12-new-012）；在 D12-new-012 中以 `python3 tools/sub_vs_api.py --users 10 --tokens 50M --price pr…` 复验并登记 S3299-3707（补充：见「串口 AT 模组与 UART 日志排错场景下的订阅与 API 计费对比」）。本页 S3299-3707 复算样例：0x33F3（CRC16）、67 B 载荷、-94 dBm、16 s、819/539 token、USD 0.000892，记录于 D12-new-012。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-AT 文档的版本与访问日期（补充：见「串口 AT 模组与 UART 日志排错场景下的订阅与 API 计费对比」）。（记录 S3299-3707/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D12-new-012 记录不得只留结论。（记录 S3299-3707/4）

检查 D12-new-012 时不要漏掉：比较包月订阅/席位与按量 API 在不同调试任务量下的成本：本页采用串口 AT 模组与 UART 日志排错作为落地对象，示例值均标注条件（D12-new-012）；把它对应到编号 S3299-3707 的命令输出。从风险控制角度，UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节；在 D12-new-012 中把它写成失败注入或回归用例（S3299-3707）。检查 D12-new-012 时不要漏掉：UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入；把它对应到编号 S3299-3707 的命令输出。编号 S3299-3707（D12-new-012）的算例条件：CRC16=0x33F3，帧长 67 B，信号 -94 dBm，重试退避 16 s，预算 819+539 token（USD 0.000892）。

本页 D12-new-012 的讨论边界限定在串口 AT 模组与 UART 日志排错：不做无关 refactor，只围绕订阅与 API 计费对比收集可验证证据，种子 3299 示例：帧长 67 B、CRC16=0x33F3、RSSI -94 dBm、退避 16 s、输入约 819 token/输出约 539 token（示例单价折算 USD 0.000892）（补充：见「串口 AT 模组与 UART 日志排错场景下的订阅与 API 计费对比」）。（记录 S3299-3707/5） 记录 D12-new-012/S3299-3707 的示例参数：67 B 帧、0x33F3 校验、-94 dBm、16 s 退避、819/539 token（USD 0.000892）。遗留项须写清影响范围、临时绕过方式与到期复查日；D12-new-012 记录不得只留结论。（记录 S3299-3707/6）

复核 D12-new-012 时逐字确认：典型故障现象：AT 无响应/乱码（S3299-3707）。在串口 AT 模组与 UART 日志排错任务里，典型故障现象：AT+CIPSEND 后无 SEND OK，随后用 D12-new-012/S3299-3707 的记录对照预期。记录 D12-new-012 的关键前提：日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK；对应 S3299-3707 的证据文件。

## 落地步骤要点（8 条）（D12-new-012）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/sub_vs_api.py --users 10 --tokens 50M --price pr…` 的退出码/摘要，再决定是否修改配置或代码。记录 D12-new-012：对象串口 AT 模组与 UART 日志排错，方法订阅与 API 计费对比，验收命令 `python3 tools/sub_vs_api.py --users 10 --tokens 50M --price pr…`。
2. **输入证据与上下文。** 把 ESP-AT 文档的适用版本、章节与本地 `python3 tools/sub_vs_api.py --users 10 --tokens 50M --price pr…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 subscription-vs-api，来源锚点 ESP-AT 文档，算例/预算种子 3299 示例：帧长 67 B、CRC16=0x33F3、RSSI -94 dBm、退避 16 s、输入约 819 token/输出约 539 token（示例单价折算 USD 0.000892）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3299 示例：帧长 67 B、CRC16=0x33F3、RSSI -94 dBm、退避 16 s、输入约 819 token/输出约 539 token（示例单价折算 USD 0.000892） 仅用于说明计算口径。核验口径 D12-new-012：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D12-new-012：先执行 `python3 tools/sub_vs_api.py --users 10 --tokens 50M --price pr…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖盈亏平衡点有计算与异常路径；保留 `python3 tools/sub_vs_api.py --users 10 --tokens 50M --price pr…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D12-new-012）：盈亏平衡点有计算；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D12-new-012）：只看单价不看使用率；次级风险忽略订阅速率限制。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D12-new-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/sub_vs_api.py --users 10 --tokens 50M --price pr…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D12-new-012）：下次重跑 `python3 tools/sub_vs_api.py --users 10 --tokens 50M --price pr…`，更新来源日期与遗留项清单。

## 可执行示例与模板（D12-new-012）

以下命令按串口 AT 模组与 UART 日志排错与订阅与 API 计费对比的路径改写后执行，输出与版本需保存到证据目录（记录 D12-new-012）。

```bash
python3 tools/sub_vs_api.py --users 10 --tokens 50M --price price_table_2026-12.json
python3 tools/usage_report.py --by user --month 2026-12
grep -n 'plan|seat|quota' billing_notes.md
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
# 证据保存与校验：种子 3299 示例：帧长 67 B、CRC16=0x33F3、RSSI -94 dBm、退避 16 s、输入约 819 token/输出约 539 token（示例单价折算 USD 0.000892）
sha256sum evidence_D12-new-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D12-new-012）

```json
{
  "topic": "subscription-vs-api",
  "domain": "at-uart",
  "steps": [
    "统计团队月度任务量/token 分布。",
    "分别按订阅与 API 计价建模。"
  ],
  "checks": [
    "盈亏平衡点有计算",
    "速率/额度限制已核对",
    "决策记录含日期"
  ],
  "source": "ESP-AT 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D12-new-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「串口 AT 模组与 UART 日志排错场景下的订阅与…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「串口 AT 模组与 UART 日志排错场景下的订阅与…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「串口 AT 模组与 UART 日志排错场景下的订阅与…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「串口 AT 模组与 UART 日志排错场景下的订阅与…」核对：盈亏平衡点有计算 | 是否满足「盈亏平衡点有计算」 | 命令 `python3 tools/sub_vs_api.py --users 10… | 通过 / 需复核（D12-new-012） |
| 检查维度 5 | 「串口 AT 模组与 UART 日志排错场景下的订阅与…」核对：速率/额度限制已核对 | 是否满足「速率/额度限制已核对」 | 命令 `python3 tools/sub_vs_api.py --users 10… | 通过 / 需复核（D12-new-012） |

## 资源与成本口径（D12-new-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 819 token / 输出约 539 token | 按示例单价折算 USD 0.000892；种子 3299 示例：帧长 67 B、CRC16=0x33F3、RSSI -94 dBm、退避 16 s、输入约 819 token/输出约 539 token（示例单价折算 USD 0.000892） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -94 dBm，帧长 67 B，CRC16=0x33F3 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D12-new-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D12-new-012）

- **误区 1：** 把「只看单价不看使用率」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D12-new-012）。纠正：忽略订阅速率限制（记录 D12-new-012）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D12-new-012）。纠正：团队共享账号无审计（记录 D12-new-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖忽略订阅速率限制，必须保留失败输出与 diff（D12-new-012）。纠正：未计闲置成本（记录 D12-new-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3299 示例：帧长 67 B、CRC16=0x33F3、RSSI -94 dBm、退避 16 s、输入约 819 token/输出约 539 token（示例单价折算 USD 0.000892） 仅作口径说明，上板需仪器与环境记录（D12-new-012）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D12-new-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D12-new-012）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D12-new-012）。

## 交付前自查（D12-new-012）

- [ ] 盈亏平衡点有计算（D12-new-012）
- [ ] 速率/额度限制已核对（D12-new-012）
- [ ] 决策记录含日期（D12-new-012）
- [ ] 月度用量可复核（D12-new-012）
- [ ] 上电 2 s 内 AT 返回 OK（D12-new-012）
- [ ] AT+GMR 返回版本信息（D12-new-012）
- [ ] 已保存 `python3 tools/sub_vs_api.py --users 10 --tokens 50M --price pr…` 的原始输出、退出码与版本/日期（2026-12-16…（D12-new-012）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D12-new-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D12-new-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D12-new-012）

## 相关页面（D12-new-012）

- 同模块关联：[r05-007-retry-cost-control.md](r05-007-retry-cost-control.md)
- 跨模块阅读 D15：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)

## 引用来源与核验（D12-new-012）

以下来源用于「串口 AT 模组与 UART 日志排错场景下的订阅与 API…」 口径核对（记录 D12-new-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-012）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-012）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-012）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-012）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-012）

---

**上一篇**：[成本核算口径与公式：抓包分析实战](./r05-011-cost-accounting-formula.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[抓包/日志任务的 Token 计量：Wi-Fi 配网实战——网络出口、代理与离线](./r05-deepen-001-token-metering-mqtt-egress-offline.md)
