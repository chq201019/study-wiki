---
title: "深化：R05 专题：批量调试任务成本（AT/UART）——模型路由、上下文窗口与长日志"
description: "模型路由、上下文窗口与长日志：围绕「R05 专题：批量调试任务成本（AT/UART）」补充 串口 AT 模组与 UART 日志排错 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r05", "成本与配额管理", "深化", "r05-独立深化", "at-uart", "topic/uart"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d12-cost-quota/r05-004-batch-debug-jobs.md"
sources:
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF GPIO 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R05 专题：批量调试任务成本（AT/UART）——模型路由、上下文窗口与长日志

「深化：R05 专题：批量调试任务成本（AT/UART）——模型路由、上下文窗口与长日志」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D12-deepen-004）。 本页按 模型路由、上下文窗口与长日志 组织：验收命令为 `python3 tools/batch_run.py --tasks tasks.jsonl --budget-usd 20…`，通过标准为「抽样验证通过再全量」，核验日期 2026-12-16；算例口径 种子 2536 示例：帧长 24 B、CRC16=0x8168、RSSI -46 dBm、退避 2 s、输入约 1456 token/输出约 256 token（示例单价折算 USD 0.000744）。

## 输入与约束锚点：深化：R05 专题：批量调试任务成本…（D12-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D12-deepen-004 |
| 主题焦点 | 模型路由、上下文窗口与长日志：围绕「R05 专题：批量调试任务成本（AT/UART）」补充 串口 AT 模组与 UART 日志排错 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D12-deepen-004 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D12-deepen-004 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D12-deepen-004 |
| 主验证命令 | `python3 tools/batch_run.py --tasks tasks.jsonl --budget-usd 20…` · 记录 D12-deepen-004 |
| 验收指标 | 抽样验证通过再全量 · 记录 D12-deepen-004 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D12-deepen-004 |

## 寄存器与命令速查：深化：R05 专题：批量调试任务成本（AT…（D12-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D12-deepen-004） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2536 示例：帧长 24 B、CRC16=0x8168、RSSI -46 dBm、退避 2 s、输入约 1456 token/输出约 256 token（示例单价折算 USD 0.000744） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D12-deepen-004 的版本、链接与复查周期 |

## 具体事实（10 项）（D12-deepen-004）

- **事实 1：** 批量前先抽样 5–10 个任务验证提示与输出质量，再全量。（D12-deepen-004）
- **事实 2：** 按 token/费用设置批任务总预算与单任务上限，超限停止并保留进度。（D12-deepen-004）
- **事实 3：** 并发控制避免触发限流（429），失败任务区分可重试/不可重试。（D12-deepen-004）
- **事实 4：** 结果落盘为结构化 JSONL，记录模型/版本/token/耗时便于复盘。（D12-deepen-004）
- **事实 5：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D12-deepen-004）
- **事实 6：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D12-deepen-004）
- **事实 7：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D12-deepen-004）
- **事实 8：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D12-deepen-004）
- **事实 9：** 批量运行日志/抓包分析任务时的并发、预算与失败重试控制：本页采用 串口 AT 模组与 UART 日志排错 作为落地对象，示例值均标注条件（D12-deepen-004）
- **事实 10：** 种子 2536 示例：帧长 24 B、CRC16=0x8168、RSSI -46 dBm、退避 2 s、输入约 1456 token/输出约 256 token（示例单价折算 USD 0.000744）（D12-deepen-004）

## 场景说明与限制条件：深化：R05 专题：批量调试任务成本…（D12-deepen-004）

本页 D12-deepen-004 处理「深化：R05 专题：批量调试任务成本（AT/UART）——模型路由、上下文窗口与长日志」，对象锁定为 串口 AT 模组与 UART 日志排错，方法以 模型路由、上下文窗口与长日志 为主线，先固定 种子 2536 示例：帧长 24 B、CRC16=0x8168、RSSI -46 dBm、退避 2 s、输入约 1456 token/输出约 256 token（示例单价折算 USD 0.000744）。（记录 S2536-4946/1） 事实依据来自 ESP-AT 文档 与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…。（记录 S2536-4946/2）

现场记录要点：典型故障现象：AT+CIPSEND 后无 SEND OK；填写时附上 D12-deepen-004 与编号 S2536-4946。 将 日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK 列为 D12-deepen-004 的必填证据（编号 S2536-4946）。 在 D12-deepen-004 的核查（编号 S2536-4946）中，运行批处理并写 JSONL 台账。

另一条可核验信息：批量前先抽样 5–10 个任务验证提示与输出质量，再全量。（D12-deepen-004）；它决定 串口 AT 模组与 UART 日志排错 的排错顺序与回退点（D12-deepen-004 / S2536-4946）（补充：见「深化：R05 专题：批量调试任务成本（AT/UART）——模型路由、上下文窗口与长日志」）。 面向 串口 AT 模组与 UART 日志排错，并发控制避免触发限流（429），失败任务区分可重试/不可重试。（D12-deepen-004）；若偏差超阈值，按 D12-deepen-004 的步骤回退（S2536-4946）。 示例值核对行（D12-deepen-004 / S2536-4946）：24 B、CRC16=0x8168、-46 dBm、退避 2 s、token 1456/256、费用 USD 0.000744。

每条结论都对应 ESP-AT 文档 的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D12-deepen-004）（补充：见「深化：R05 专题：批量调试任务成本（AT/UART）——模型路由、上下文窗口与长日志」）。（记录 S2536-4946/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D12-deepen-004 记录不得只留结论。（记录 S2536-4946/4）

把以下内容写入 D12-deepen-004 的复现记录：ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D12-deepen-004）（S2536-4946）。 从风险控制角度，AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D12-deepen-004）；在 D12-deepen-004 中把它写成失败注入或回归用例（S2536-4946）。 围绕 D12-deepen-004，批量运行日志/抓包分析任务时的并发、预算与失败重试控制：本页采用 串口 AT 模组与 UART 日志排错 作为落地对象，示例值均标注条件（D12-deepen-004）；该条对应记录编号 S2536-4946。 对 D12-deepen-004 的预算口径（S2536-4946）：输入 1456 token、输出 256 token、折算 USD 0.000744；伴随 0x8168/24 B/-46 dBm/2 s 的复算参数。

本页 D12-deepen-004 的讨论边界限定在 串口 AT 模组与 UART 日志排错：不做无关 refactor，只围绕 模型路由、上下文窗口与长日志 收集可验证证据，种子 2536 示例：帧长 24 B、CRC16=0x8168、RSSI -46 dBm、退避 2 s、输入约 1456 token/输出约 256 token（示例单价折算 USD 0.000744）。（记录 S2536-4946/5） 本页 S2536-4946 复算样例：0x8168（CRC16）、24 B 载荷、-46 dBm、2 s、1456/256 token、USD 0.000744，记录于 D12-deepen-004。 本页 D12-deepen-004 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S2536-4946/6）

记录 D12-deepen-004 的关键前提：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节；对应 S2536-4946 的证据文件。 面向 串口 AT 模组与 UART 日志排错 的交叉验证：UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入，与 S2536-4946 对应的日志/抓包时间窗一并归档（D12-deepen-004）。 记录 D12-deepen-004 的关键前提：典型故障现象：AT 无响应/乱码；对应 S2536-4946 的证据文件。

## 方法要点（8 条）（D12-deepen-004）

1. **范围与完成定义。** 处理「深化：R05 专题：批量调试任务成本（AT/UART）——模型路由、上下文窗口与长日志」时先固定完成定义：以 `python3 tools/batch_run.py --tasks tasks.jsonl --budget-usd 20…` 复跑并满足「抽样验证通过再全量」，改动范围限定在 串口 AT 模组与 UART 日志排错，不顺手修改无关模块。 记录 D12-deepen-004：对象 串口 AT 模组与 UART 日志排错，方法 模型路由、上下文窗口与长日志，验收命令 `python3 tools/batch_run.py --tasks tasks.jsonl --budget-usd 20…`。
2. **输入证据与上下文。** 把 ESP-AT 文档 的适用版本、章节与本地 `python3 tools/batch_run.py --tasks tasks.jsonl --budget-usd 20…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 batch-debug-jobs-routing-context，来源锚点 ESP-AT 文档，算例/预算 种子 2536 示例：帧长 24 B、CRC16=0x8168、RSSI -46 dBm、退避 2 s、输入约 1456 token/输出约 256 token（示例单价折算 USD 0.000744）。
3. **事实参数与口径。** 参数与寄存器以 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 为准，写清单位、位宽与条件（如 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…）；涉及写 1 清除/只读位需回读确认。 核验口径 D12-deepen-004：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/batch_run.py --tasks tasks.jsonl --budget-usd 20…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D12-deepen-004：先执行 `python3 tools/batch_run.py --tasks tasks.jsonl --budget-usd 20…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 抽样验证通过再全量 与异常路径；保留 `python3 tools/batch_run.py --tasks tasks.jsonl --budget-usd 20…` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D12-deepen-004）：抽样验证通过再全量；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D12-deepen-004）：未抽样直接全量浪费预算；次级风险 限流重试风暴。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D12-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D12-deepen-004）：下次重跑 `python3 tools/batch_run.py --tasks tasks.jsonl --budget-usd 20…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D12-deepen-004）

以下命令按 串口 AT 模组与 UART 日志排错 与 模型路由、上下文窗口与长日志 的路径改写后执行，输出与版本需保存到证据目录（记录 D12-deepen-004）（补充：见「深化：R05 专题：批量调试任务成本（AT/UART）——模型路由、上下文窗口与长日志」）。

```bash
python3 tools/batch_run.py --tasks tasks.jsonl --budget-usd 20 --concurrency 4
wc -l results.jsonl && jq '.error' results.jsonl | sort | uniq -c
python3 tools/cost_summary.py results.jsonl
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
# 证据保存与校验：种子 2536 示例：帧长 24 B、CRC16=0x8168、RSSI -46 dBm、退避 2 s、输入约 1456 token/输出约 256 token（示例单价折算 USD 0.000744）
sha256sum evidence_D12-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D12-deepen-004）

```json
{
  "topic": "batch-debug-jobs",
  "domain": "at-uart",
  "steps": [
    "准备任务清单与输入证据。",
    "抽样验证后设预算/并发。"
  ],
  "checks": [
    "抽样验证通过再全量",
    "预算/并发上限生效",
    "台账字段完整"
  ],
  "source": "ESP-AT 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D12-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：R05 专题：批量调试任务成本（AT/UART…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「深化：R05 专题：批量调试任务成本（AT/UART…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「深化：R05 专题：批量调试任务成本（AT/UART…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「深化：R05 专题：批量调试任务成本（AT/UART…」核对：抽样验证通过再全量 | 是否满足「抽样验证通过再全量」 | 命令 `python3 tools/batch_run.py --tasks… | 通过 / 需复核（D12-deepen-004） |
| 检查维度 5 | 「深化：R05 专题：批量调试任务成本（AT/UART…」核对：预算/并发上限生效 | 是否满足「预算/并发上限生效」 | 命令 `python3 tools/batch_run.py --tasks… | 通过 / 需复核（D12-deepen-004） |

## 成本与时间口径（D12-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1456 token / 输出约 256 token | 按示例单价折算 USD 0.000744；种子 2536 示例：帧长 24 B、CRC16=0x8168、RSSI -46 dBm、退避 2 s、输入约 1456 token/输出约 256 token（示例单价折算 USD 0.000744） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -46 dBm，帧长 24 B，CRC16=0x8168 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D12-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D12-deepen-004）

- **误区 1：** 把「未抽样直接全量浪费预算」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D12-deepen-004）。 纠正：限流重试风暴（记录 D12-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档 的适用版本/章节需与 串口 AT 模组与 UART 日志排错 匹配（D12-deepen-004）。 纠正：失败任务吞掉预算（记录 D12-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 限流重试风暴，必须保留失败输出与 diff（D12-deepen-004）。 纠正：结果无模型版本无法复现（记录 D12-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2536 示例：帧长 24 B、CRC16=0x8168、RSSI -46 dBm、退避 2 s、输入约 1456 token/输出约 256 token（示例单价折算 USD 0.000744） 仅作口径说明，上板需仪器与环境记录（D12-deepen-004）。 纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D12-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D12-deepen-004）。 纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D12-deepen-004）。

## 核对清单（D12-deepen-004）

- [ ] 抽样验证通过再全量（D12-deepen-004）
- [ ] 预算/并发上限生效（D12-deepen-004）
- [ ] 台账字段完整（D12-deepen-004）
- [ ] 失败分类可重试（D12-deepen-004）
- [ ] 上电 2 s 内 AT 返回 OK（D12-deepen-004）
- [ ] AT+GMR 返回版本信息（D12-deepen-004）
- [ ] 已保存 `python3 tools/batch_run.py --tasks tasks.jsonl --budget-usd 20…` 的原始输出、退出码与版本/日期（2026-12-16…（D12-deepen-004）
- [ ] 已核对 ESP-AT 文档 的适用版本/章节并标注来源（D12-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D12-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D12-deepen-004）

## 相关条目（D12-deepen-004）

- R05 基础页：[r05-004-batch-debug-jobs.md](r05-004-batch-debug-jobs.md)
- 同模块关联：[r05-deepen-008-model-routing-cost-cross-tool.md](r05-deepen-008-model-routing-cost-cross-tool.md)
- 跨模块阅读 D15：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)

## 来源与核验日期（D12-deepen-004）

以下来源用于「深化：R05 专题：批量调试任务成本（AT/UART…」R05 口径核对（记录 D12-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-004）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-004）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-004）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-004）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-004）
