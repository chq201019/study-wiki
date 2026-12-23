---
title: "深化：AT/UART项目联网安全审计清单指南——模型路由、上下文窗口与长日志"
description: "模型路由、上下文窗口与长日志：围绕「AT/UART项目联网安全审计清单指南」补充串口 AT 模组与 UART 日志排错场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d18-checklists-templates/r05-010-checklist-security-audit.md"
sources:
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF GPIO 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# AT/UART项目联网安全审计清单指南——模型路由、上下文窗口与长日志

「深化：AT/UART项目联网安全审计清单指南——模型路由、上下文窗口与长日志」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-deepen-010）。本页按模型路由、上下文窗口与长日志组织：验收命令为 `nmap -sT -Pn -p- 192.0.2.50`，通过标准为「检查项逐条有证据」，核验日期 2026-12-16；算例口径种子 9172 示例：帧长 60 B、CRC16=0xF994、RSSI -82 dBm、退避 4 s、输入约 1092 token/输出约 172 token（示例单价折算 USD 0.000534）。

## 场景锚点与输入事实：深化：AT/UART项目联网安全审计清单…（D18-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D18-deepen-010 |
| 主题焦点 | 模型路由、上下文窗口与长日志：围绕「AT/UART项目联网安全审计清单指南」补充串口 AT 模组与 UART 日志排错场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D18-deepen-010 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D18-deepen-010 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D18-deepen-010 |
| 主验证命令 | `nmap -sT -Pn -p- 192.0.2.50` · 记录 D18-deepen-010 |
| 验收指标 | 检查项逐条有证据 · 记录 D18-deepen-010 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D18-deepen-010 |

## 关键字段与命令速查表：深化：AT/UART项目联网安全审计清单指南…（D18-deepen-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D18-deepen-010） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9172 示例：帧长 60 B、CRC16=0xF994、RSSI -82 dBm、退避 4 s、输入约 1092 token/输出约 172 token（示例单价折算 USD 0.000534） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-deepen-010 的版本、链接与复查周期 |

## 数据与来源事实（D18-deepen-010）

- **事实 1：** 检查：默认凭据、开放端口、调试接口、TLS 校验、OTA 验签、日志脱敏、密钥存储、依赖许可与 CVE。（D18-deepen-010）
- **事实 2：** AI/工具链：数据外发白名单、脱敏、权限最小化、审计日志与账号管理。（D18-deepen-010）
- **事实 3：** 每项有通过标准、证据与豁免期限。（D18-deepen-010）
- **事实 4：** 审计结果分级（阻断/高/中/低）并跟踪关闭。（D18-deepen-010）
- **事实 5：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D18-deepen-010）
- **事实 6：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D18-deepen-010）
- **事实 7：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D18-deepen-010）
- **事实 8：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D18-deepen-010）
- **事实 9：** 固件/网络/AI 工具链安全检查清单：本页采用串口 AT 模组与 UART 日志排错作为落地对象，示例值均标注条件（D18-deepen-010）
- **事实 10：** 种子 9172 示例：帧长 60 B、CRC16=0xF994、RSSI -82 dBm、退避 4 s、输入约 1092 token/输出约 172 token（示例单价折算 USD 0.000534）（D18-deepen-010）

## 问题背景与适用边界：深化：AT/UART项目联网安全审计清单…（D18-deepen-010）

把「深化：AT/UART项目联网安全审计清单指南——模型路由、上下文窗口与长日志」当作一次可复跑的小工程（D18-deepen-010）：对象串口 AT 模组与 UART 日志排错，关键约束 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，并用模型路由、上下文窗口与长日志固定变量。（记录 S9172-7355/1） 把正常与异常现象都转为可判定条目，并保存到串口 AT 模组与 UART 日志排错的证据目录；参数 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…。（记录 S9172-7355/2）

把以下内容写入 D18-deepen-010 的复现记录：按清单执行静态检查与动态扫描（S9172-7355）。复核清单第 D18-deepen-010 项：检查：默认凭据、开放端口、调试接口、TLS 校验、OTA 验签、日志脱敏、密钥存储、依赖许可与 CVE。（D18-deepen-010）（编号 S9172-7355）。围绕 D18-deepen-010，每项有通过标准、证据与豁免期限。（D18-deepen-010）；该条对应记录编号 S9172-7355（补充：见「深化：AT/UART项目联网安全审计清单指南——模型路由、上下文窗口与长日志」）。

从串口 AT 模组与 UART 日志排错的观测点出发，审计结果分级（阻断/高/中/低）并跟踪关闭。（D18-deepen-010）；D18-deepen-010 的复跑结果记入 S9172-7355。面向串口 AT 模组与 UART 日志排错的交叉验证：ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D18-deepen-010），与 S9172-7355 对应的日志/抓包时间窗一并归档（D18-deepen-010）。示例值核对行（D18-deepen-010 / S9172-7355）：60 B、CRC16=0xF994、-82 dBm、退避 4 s、token 1092/172、费用 USD 0.000534。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「深化：AT/UART项目联网安全审计清单指南——模型路由、上下文窗口与长日志」）。（记录 S9172-7355/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类串口 AT 模组与 UART 日志排错故障先读本页清单避免重复踩坑。（记录 S9172-7355/4）

围绕 D18-deepen-010，TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D18-deepen-010）；该条对应记录编号 S9172-7355（补充：见「深化：AT/UART项目联网安全审计清单指南——模型路由、上下文窗口与长日志」）。结合串口 AT 模组与 UART 日志排错的现场条件，种子 9172 示例：帧长 60 B、CRC16=0xF994、RSSI -82 dBm、退避 4 s、输入约 1092 token/输出约 172 token（示例单价折算 USD 0.000534）（D18-deepen-010）；在 D18-deepen-010 中以 `nmap -sT -Pn -p- 192.0.2.50` 复验并登记 S9172-7355。检查 D18-deepen-010 时不要漏掉：AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass",0,0,""；AT+MQTTCONN=0,"broker",1883,0；AT+MQTTPUB=0,"topic","data",1,0；AT+GMR 版本；AT+RST/AT+RESTORE；把它对应到编号 S9172-7355 的命令输出。对 D18-deepen-010 的预算口径（S9172-7355）：输入 1092 token、输出 172 token、折算 USD 0.000534；伴随 0xF994/60 B/-82 dBm/4 s 的复算参数。

阅读「深化：AT/UART项目联网安全审计清单指南——模型路由、上下文窗口与长日志」（D18-deepen-010）前先确认 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，再按模型路由、上下文窗口与长日志收集证据并运行 `nmap -sT -Pn -p- 192.0.2.50`。（记录 S9172-7355/5） 编号 S9172-7355（D18-deepen-010）的算例条件：CRC16=0xF994，帧长 60 B，信号 -82 dBm，重试退避 4 s，预算 1092+172 token（USD 0.000534）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：AT/UART项目联网安全审计清单指南——模型路由、上下文窗口与长日志」）。（记录 S9172-7355/6）

将 USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量列为 D18-deepen-010 的必填证据（编号 S9172-7355）。结合模型路由、上下文窗口与长日志，典型故障现象：AT+CWJAP 返回 ERROR；若与预期不符，按 S9172-7355 回到原始证据定位（D18-deepen-010）。围绕 D18-deepen-010，日志样例：AT+CWMODE=1 OK；该条对应记录编号 S9172-7355。

## 关键要点（8 条）（D18-deepen-010）

1. **范围与完成定义。** 处理「深化：AT/UART项目联网安全审计清单指南——模型路由、上下文窗口与长日志」时先固定完成定义：以 `nmap -sT -Pn -p- 192.0.2.50` 复跑并满足「检查项逐条有证据」，改动范围限定在串口 AT 模组与 UART 日志排错，不顺手修改无关模块。记录 D18-deepen-010：对象串口 AT 模组与 UART 日志排错，方法模型路由、上下文窗口与长日志，验收命令 `nmap -sT -Pn -p- 192.0.2.50`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 checklist-security-audit-routing-context，来源锚点 ESP-AT 文档，算例/预算种子 9172 示例：帧长 60 B、CRC16=0xF994、RSSI -82 dBm、退避 4 s、输入约 1092 token/输出约 172 token（示例单价折算 USD 0.000534）。
3. **事实参数与口径。** 引用官方来源 ESP-AT 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D18-deepen-010：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D18-deepen-010：先执行 `nmap -sT -Pn -p- 192.0.2.50` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖检查项逐条有证据与异常路径；保留 `nmap -sT -Pn -p- 192.0.2.50` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D18-deepen-010）：检查项逐条有证据；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D18-deepen-010）：审计只做一次不复测；次级风险豁免无期限。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 9172 示例：帧长 60 B、CRC16=0xF994、RSSI -82 dBm、退避 4 s、输入约 1092 token/输出约 172 token（示例单价折算 USD 0.000534） 记录。边界记录（D18-deepen-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `nmap -sT -Pn -p- 192.0.2.50` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D18-deepen-010）：下次重跑 `nmap -sT -Pn -p- 192.0.2.50`，更新来源日期与遗留项清单。

## 可执行示例与模板（D18-deepen-010）

以下命令按串口 AT 模组与 UART 日志排错与模型路由、上下文窗口与长日志的路径改写后执行，输出与版本需保存到证据目录（记录 D18-deepen-010）（补充：见「深化：AT/UART项目联网安全审计清单指南——模型路由、上下文窗口与长日志」）。

```bash
nmap -sT -Pn -p- 192.0.2.50
gitleaks detect --source . --no-git
python3 tools/egress_test.py --expect-blocked secret.bin
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
# 证据保存与校验：种子 9172 示例：帧长 60 B、CRC16=0xF994、RSSI -82 dBm、退避 4 s、输入约 1092 token/输出约 172 token（示例单价折算 USD 0.000534）
sha256sum evidence_D18-deepen-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-deepen-010）

```json
{
  "topic": "checklist-security-audit",
  "domain": "at-uart",
  "steps": [
    "按清单执行静态检查与动态扫描。",
    "记录发现与证据。"
  ],
  "checks": [
    "检查项逐条有证据",
    "阻断/高风险关闭",
    "豁免有期限/审批"
  ],
  "source": "ESP-AT 文档",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D18-deepen-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：AT/UART项目联网安全审计清单指南——模型…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「深化：AT/UART项目联网安全审计清单指南——模型…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「深化：AT/UART项目联网安全审计清单指南——模型…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「深化：AT/UART项目联网安全审计清单指南——模型…」核对：检查项逐条有证据 | 是否满足「检查项逐条有证据」 | 命令 `nmap -sT -Pn -p- 192.0.2.50` 输出/日志 | 通过 / 需复核（D18-deepen-010） |
| 检查维度 5 | 「深化：AT/UART项目联网安全审计清单指南——模型…」核对：阻断/高风险关闭 | 是否满足「阻断/高风险关闭」 | 命令 `nmap -sT -Pn -p- 192.0.2.50` 输出/日志 | 通过 / 需复核（D18-deepen-010） |

## 成本与时间口径（D18-deepen-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1092 token / 输出约 172 token | 按示例单价折算 USD 0.000534；种子 9172 示例：帧长 60 B、CRC16=0xF994、RSSI -82 dBm、退避 4 s、输入约 1092 token/输出约 172 token（示例单价折算 USD 0.000534） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -82 dBm，帧长 60 B，CRC16=0xF994 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-deepen-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D18-deepen-010）

- **误区 1：** 把「审计只做一次不复测」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-deepen-010）。纠正：豁免无期限（记录 D18-deepen-010）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D18-deepen-010）。纠正：工具链外发未检查（记录 D18-deepen-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖豁免无期限，必须保留失败输出与 diff（D18-deepen-010）。纠正：高危项带病发布（记录 D18-deepen-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9172 示例：帧长 60 B、CRC16=0xF994、RSSI -82 dBm、退避 4 s、输入约 1092 token/输出约 172 token（示例单价折算 USD 0.000534） 仅作口径说明，上板需仪器与环境记录（D18-deepen-010）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D18-deepen-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-deepen-010）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D18-deepen-010）。

## 核对清单（D18-deepen-010）

- [ ] 检查项逐条有证据（D18-deepen-010）
- [ ] 阻断/高风险关闭（D18-deepen-010）
- [ ] 豁免有期限/审批（D18-deepen-010）
- [ ] 复审计划明确（D18-deepen-010）
- [ ] 上电 2 s 内 AT 返回 OK（D18-deepen-010）
- [ ] AT+GMR 返回版本信息（D18-deepen-010）
- [ ] 已保存 `nmap -sT -Pn -p- 192.0.2.50` 的原始输出、退出码与版本/日期（2026-12-16）（D18-deepen-010）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D18-deepen-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-deepen-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-deepen-010）

## 关联阅读（D18-deepen-010）

- 基础页：[r05-010-checklist-security-audit.md](r05-010-checklist-security-audit.md)
- 同模块关联：[r05-deepen-008-checklist-log-redaction-capture-perm.md](r05-deepen-008-checklist-log-redaction-capture-perm.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 来源与口径核对（D18-deepen-010）

以下来源用于「深化：AT/UART项目联网安全审计清单指南——模型路由…」 口径核对（记录 D18-deepen-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-010）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-010）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-010）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-010）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-010）

---

**上一篇**：[专题：错误码排错清单（抓包分析）——MCP 工具权限与数据外发](./r05-deepen-009-checklist-error-triage-mcp-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[交接与归档清单：Wi-Fi 配网实战——团队席位、成本与退出迁移](./r05-deepen-011-checklist-handoff-team-seat.md)
