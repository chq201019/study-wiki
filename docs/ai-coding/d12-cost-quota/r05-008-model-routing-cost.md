---
title: "模型路由降本——面向AT/UART的操作与验收"
description: "按任务难度与密级选择模型，在质量阈值内降低成本；结合串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340…（核验日期 2026-12-16）。"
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

# 模型路由降本——面向AT/UART的操作与验收

「模型路由降本——面向AT/UART的操作与验收」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D12-new-008）。本页按模型路由降本组织：验收命令为 `python3 tools/router_report.py --since 2026-12-01`，通过标准为「路由前后质量不降」，核验日期 2026-12-16；算例口径种子 2911 示例：帧长 39 B、CRC16=0xC3AF、RSSI -91 dBm、退避 2 s、输入约 431 token/输出约 151 token（示例单价折算 USD 0.000311）。

## 本页信息卡：模型路由降本——面向AT/UART的操作…（D12-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D12-new-008 |
| 主题焦点 | 按任务难度与密级选择模型，在质量阈值内降低成本；结合串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART /… · 记录 D12-new-008 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D12-new-008 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D12-new-008 |
| 主验证命令 | `python3 tools/router_report.py --since 2026-12-01` · 记录 D12-new-008 |
| 验收指标 | 路由前后质量不降 · 记录 D12-new-008 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D12-new-008 |

## 参数、时序与日志速查：模型路由降本——面向AT/UART的操作与验…（D12-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D12-new-008） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2911 示例：帧长 39 B、CRC16=0xC3AF、RSSI -91 dBm、退避 2 s、输入约 431 token/输出约 151 token（示例单价折算 USD 0.000311） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D12-new-008 的版本、链接与复查周期 |

## 核验事实列表（D12-new-008）

- **事实 1：** 按任务分类（分类/抽取/根因分析/代码修复）设定模型档位与质量阈值。（D12-new-008）
- **事实 2：** 简单任务用小/本地模型，复杂任务才升级；升级需记录原因。（D12-new-008）
- **事实 3：** 对比路由前后成功率与本均成本，防止省了单价却增加返工。（D12-new-008）
- **事实 4：** 保留回退到强模型的人工触发开关。（D12-new-008）
- **事实 5：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D12-new-008）
- **事实 6：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D12-new-008）
- **事实 7：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D12-new-008）
- **事实 8：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D12-new-008）
- **事实 9：** 按任务难度与密级选择模型，在质量阈值内降低成本：本页采用串口 AT 模组与 UART 日志排错作为落地对象，示例值均标注条件（D12-new-008）
- **事实 10：** 种子 2911 示例：帧长 39 B、CRC16=0xC3AF、RSSI -91 dBm、退避 2 s、输入约 431 token/输出约 151 token（示例单价折算 USD 0.000311）（D12-new-008）

## 适用场景与风险边界：模型路由降本——面向AT/UART的操作…（D12-new-008）

本页 D12-new-008 的讨论边界限定在串口 AT 模组与 UART 日志排错：不做无关 refactor，只围绕模型路由降本收集可验证证据，种子 2911 示例：帧长 39 B、CRC16=0xC3AF、RSSI -91 dBm、退避 2 s、输入约 431 token/输出约 151 token（示例单价折算 USD 0.000311）。（记录 S2911-6954/1） 团队复用时把本页的检查清单和模板放入串口 AT 模组与 UART 日志排错的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S2911-6954/2）

在 D12-new-008 的核查（编号 S2911-6954）中，USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量。具体到 D12-new-008：典型故障现象：AT+CWJAP 返回 ERROR。记录 D12-new-008 的关键前提：日志样例：AT+CWMODE=1 OK；对应 S2911-6954 的证据文件。

执行模型路由降本时注意：日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK；最终由 D12-new-008 的清单核验（S2911-6954）。在串口 AT 模组与 UART 日志排错任务里，采集任务类型、耗时、成功率与成本，随后用 D12-new-008/S2911-6954 的记录对照预期。记录 D12-new-008/S2911-6954 的示例参数：39 B 帧、0xC3AF 校验、-91 dBm、2 s 退避、431/151 token（USD 0.000311）。

把正常与异常现象都转为可判定条目，并保存到串口 AT 模组与 UART 日志排错的证据目录；参数 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…（补充：见「模型路由降本——面向AT/UART的操作与验收」）。（记录 S2911-6954/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类串口 AT 模组与 UART 日志排错故障先读本页清单避免重复踩坑。（记录 S2911-6954/4）

复核 D12-new-008 时逐字确认：简单任务用小/本地模型，复杂任务才升级；升级需记录原因。（D12-new-008）（S2911-6954）。从串口 AT 模组与 UART 日志排错的观测点出发，保留回退到强模型的人工触发开关。（D12-new-008）；D12-new-008 的复跑结果记入 S2911-6954。记录 D12-new-008 的关键前提：ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D12-new-008）；对应 S2911-6954 的证据文件。编号 S2911-6954（D12-new-008）的算例条件：CRC16=0xC3AF，帧长 39 B，信号 -91 dBm，重试退避 2 s，预算 431+151 token（USD 0.000311）。

面向串口 AT 模组与 UART 日志排错的「模型路由降本——面向AT/UART的操作与验收」（D12-new-008）：先列模型路由降本的输入/输出与判定阈值，再运行 `python3 tools/router_report.py --since 2026-12-01` 对照结果。（记录 S2911-6954/5） 示例值核对行（D12-new-008 / S2911-6954）：39 B、CRC16=0xC3AF、-91 dBm、退避 2 s、token 431/151、费用 USD 0.000311。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类串口 AT 模组与 UART 日志排错故障先读本页清单避免重复踩坑（补充：见「模型路由降本——面向AT/UART的操作与验收」）。（记录 S2911-6954/6）

在 D12-new-008 的核查（编号 S2911-6954）中，TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D12-new-008）。把上述事实落到串口 AT 模组与 UART 日志排错场景：种子 2911 示例：帧长 39 B、CRC16=0xC3AF、RSSI -91 dBm、退避 2 s、输入约 431 token/输出约 151 token（示例单价折算 USD 0.000311）（D12-new-008），最终以 `python3 tools/router_report.py --since 2026-12-01` 输出复核（D12-new-008 / S2911-6954）。对 D12-new-008 的验收而言，AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass",0,0,""；AT+MQTTCONN=0,"broker",1883,0；AT+MQTTPUB=0,"topic","data",1,0；AT+GMR 版本；AT+RST/AT+RESTORE；核对通过后登记 S2911-6954。

## 关键结论与口径（8 条）（D12-new-008）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/router_report.py --since 2026-12-01` 的退出码/摘要，再决定是否修改配置或代码。记录 D12-new-008：对象串口 AT 模组与 UART 日志排错，方法模型路由降本，验收命令 `python3 tools/router_report.py --since 2026-12-01`。
2. **输入证据与上下文。** 把 ESP-AT 文档的适用版本、章节与本地 `python3 tools/router_report.py --since 2026-12-01` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 model-routing-cost，来源锚点 ESP-AT 文档，算例/预算种子 2911 示例：帧长 39 B、CRC16=0xC3AF、RSSI -91 dBm、退避 2 s、输入约 431 token/输出约 151 token（示例单价折算 USD 0.000311）。
3. **事实参数与口径。** 引用官方来源 ESP-AT 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D12-new-008：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D12-new-008：先执行 `python3 tools/router_report.py --since 2026-12-01` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖路由前后质量不降与异常路径；保留 `python3 tools/router_report.py --since 2026-12-01` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D12-new-008）：路由前后质量不降；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D12-new-008）：只看单价忽略返工；次级风险升级无记录。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2911 示例：帧长 39 B、CRC16=0xC3AF、RSSI -91 dBm、退避 2 s、输入约 431 token/输出约 151 token（示例单价折算 USD 0.000311） 记录。边界记录（D12-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D12-new-008）：下次重跑 `python3 tools/router_report.py --since 2026-12-01`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D12-new-008）

以下命令按串口 AT 模组与 UART 日志排错与模型路由降本的路径改写后执行，输出与版本需保存到证据目录（记录 D12-new-008）。

```bash
python3 tools/router_report.py --since 2026-12-01
python3 tools/cost_model.py --mix 70,20,10
pytest tests/test_routing_rules.py -q
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
# 证据保存与校验：种子 2911 示例：帧长 39 B、CRC16=0xC3AF、RSSI -91 dBm、退避 2 s、输入约 431 token/输出约 151 token（示例单价折算 USD 0.000311）
sha256sum evidence_D12-new-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D12-new-008）

```json
{
  "topic": "model-routing-cost",
  "domain": "at-uart",
  "steps": [
    "采集任务类型、耗时、成功率与成本。",
    "定义路由规则与升级条件。"
  ],
  "checks": [
    "路由前后质量不降",
    "本均成本下降",
    "升级率可控"
  ],
  "source": "ESP-AT 文档",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D12-new-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「模型路由降本——面向AT/UART的操作与验收」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「模型路由降本——面向AT/UART的操作与验收」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「模型路由降本——面向AT/UART的操作与验收」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「模型路由降本——面向AT/UART的操作与验收」核对：路由前后质量不降 | 是否满足「路由前后质量不降」 | 命令 `python3 tools/router_report.py --since… | 通过 / 需复核（D12-new-008） |
| 检查维度 5 | 「模型路由降本——面向AT/UART的操作与验收」核对：本均成本下降 | 是否满足「本均成本下降」 | 命令 `python3 tools/router_report.py --since… | 通过 / 需复核（D12-new-008） |

## 预算与权限边界表（D12-new-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 431 token / 输出约 151 token | 按示例单价折算 USD 0.000311；种子 2911 示例：帧长 39 B、CRC16=0xC3AF、RSSI -91 dBm、退避 2 s、输入约 431 token/输出约 151 token（示例单价折算 USD 0.000311） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -91 dBm，帧长 39 B，CRC16=0xC3AF | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D12-new-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D12-new-008）

- **误区 1：** 把「只看单价忽略返工」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D12-new-008）。纠正：升级无记录（记录 D12-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D12-new-008）。纠正：路由规则过复杂难维护（记录 D12-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖升级无记录，必须保留失败输出与 diff（D12-new-008）。纠正：质量下降未告警（记录 D12-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2911 示例：帧长 39 B、CRC16=0xC3AF、RSSI -91 dBm、退避 2 s、输入约 431 token/输出约 151 token（示例单价折算 USD 0.000311） 仅作口径说明，上板需仪器与环境记录（D12-new-008）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D12-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D12-new-008）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D12-new-008）。

## 核对清单（D12-new-008）

- [ ] 路由前后质量不降（D12-new-008）
- [ ] 本均成本下降（D12-new-008）
- [ ] 升级率可控（D12-new-008）
- [ ] 人工回退可用（D12-new-008）
- [ ] 上电 2 s 内 AT 返回 OK（D12-new-008）
- [ ] AT+GMR 返回版本信息（D12-new-008）
- [ ] 已保存 `python3 tools/router_report.py --since 2026-12-01` 的原始输出、退出码与版本/日期（2026-12-16）（D12-new-008）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D12-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D12-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D12-new-008）

## 相关条目（D12-new-008）

- 配套深化页：[r05-deepen-008-model-routing-cost-cross-tool.md](r05-deepen-008-model-routing-cost-cross-tool.md)
- 同模块关联：[r05-006-quota-pool-team.md](r05-006-quota-pool-team.md)
- 跨模块阅读 D15：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)

## 来源与口径核对（D12-new-008）

以下来源用于「模型路由降本——面向AT/UART的操作与验收」 口径核对（记录 D12-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-008）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-008）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-008）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-008）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-008）

---

**上一篇**：[Wireshark/tcpdump 抓包与空口分析场景下的重试成本控制](./r05-007-retry-cost-control.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：团队成本分摊与复盘（Wi-Fi 配网）](./r05-009-team-cost-allocation.md)
