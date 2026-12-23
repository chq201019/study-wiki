---
title: "AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位"
description: "串口 AT 模组与 UART 日志排错场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "at-uart", "topic/uart"]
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

# AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位

「AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-094）。本页按 Git Bisect 二分定位组织：验收命令为 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，通过标准为「找到最近可用的 good 标签/提交与当前 bad 提交（补充：见「AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位」）。」，核验日期 2026-12-16；算例口径种子 4190 示例：帧长 118 B、CRC16=0xBEFE、RSSI -50 dBm、退避 1 s、输入约 1710 token/输出约 470 token（示例单价折算 USD 0.001077）。

## 场景事实卡：AI 辅助调试——串口 AT 模组与…（D05-new-094）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D05-new-094 |
| 主题焦点 | 串口 AT 模组与 UART 日志排错场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-094 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D05-new-094 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D05-new-094 |
| 主验证命令 | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` · 记录 D05-new-094 |
| 验收指标 | 找到最近可用的 good 标签/提交与当前 bad 提交。· 记录 D05-new-094 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D05-new-094 |

## 协议参数与错误码速查：AI 辅助调试——串口 AT 模组与…（D05-new-094）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D05-new-094） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4190 示例：帧长 118 B、CRC16=0xBEFE、RSSI -50 dBm、退避 1 s、输入约 1710 token/输出约 470 token（示例单价折算 USD 0.001077） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-094 的版本、链接与复查周期 |

## 10 条具体事实（D05-new-094）

- **事实 1：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D05-new-094）
- **事实 2：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D05-new-094）
- **事实 3：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D05-new-094）
- **事实 4：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D05-new-094）
- **事实 5：** +IPD,<len>:<data> 为接收数据前缀，必须按 <len> 读取后续字节，不能按行读取（payload 可能含 CR/LF）。（D05-new-094）
- **事实 6：** git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-new-094）
- **事实 7：** 自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-new-094）
- **事实 8：** 验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-new-094）
- **事实 9：** 二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-new-094）
- **事实 10：** 种子 4190 示例：帧长 118 B、CRC16=0xBEFE、RSSI -50 dBm、退避 1 s、输入约 1710 token/输出约 470 token（示例单价折算 USD 0.001077）（D05-new-094）

## 场景拆解与工程边界：AI 辅助调试——串口 AT 模组与…（D05-new-094）

「AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位」是 D05-new-094 的核心记录：对象串口 AT 模组与 UART 日志排错，方法 Git Bisect 二分定位，所有数值均标注来源/测试条件，种子 4190 示例：帧长 118 B、CRC16=0xBEFE、RSSI -50 dBm、退避 1 s、输入约 1710 token/输出约 470 token（示例单价折算 USD 0.001077）（补充：见「AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位」）。（记录 S4190-6243/1） 事实依据来自 ESP-AT 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…。（记录 S4190-6243/2）

对 D05-new-094 而言，日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK，这是后续判定与回归的依据（S4190-6243）。记录 D05-new-094 的关键前提：波特率不匹配或 TX/RX 未交叉/未共地；对应 S4190-6243 的证据文件。将 SSID/密码中的引号、逗号、反斜杠未转义列为 D05-new-094 的必填证据（编号 S4190-6243）。

结合 Git Bisect 二分定位，verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去；若与预期不符，按 S4190-6243 回到原始证据定位（D05-new-094）。把上述事实落到串口 AT 模组与 UART 日志排错场景：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码，最终以 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 输出复核（D05-new-094 / S4190-6243）。本页 S4190-6243 复算样例：0xBEFE（CRC16）、118 B 载荷、-50 dBm、1 s、1710/470 token、USD 0.001077，记录于 D05-new-094。

风险前置检查：波特率不匹配或 TX/RX 未交叉/未共地；同时避免 AT 命令未以 CRLF 结尾或发送过快未等响应（补充：见「AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位」）。两项都要写成失败注入或回归用例（补充：见「AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位」）。（记录 S4190-6243/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S4190-6243/4）

现场记录要点：查看该提交 diff 与测试，修复并在同用例上回归；填写时附上 D05-new-094 与编号 S4190-6243。面向串口 AT 模组与 UART 日志排错，ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D05-new-094）；若偏差超阈值，按 D05-new-094 的步骤回退（S4190-6243）。复核 D05-new-094 时逐字确认：TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D05-new-094）（S4190-6243）。示例值核对行（D05-new-094 / S4190-6243）：118 B、CRC16=0xBEFE、-50 dBm、退避 1 s、token 1710/470、费用 USD 0.001077。

「AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位」是 D05-new-094 的核心记录：对象串口 AT 模组与 UART 日志排错，方法 Git Bisect 二分定位，所有数值均标注来源/测试条件，种子 4190 示例：帧长 118 B、CRC16=0xBEFE、RSSI -50 dBm、退避 1 s、输入约 1710 token/输出约 470 token（示例单价折算 USD 0.001077）（补充：见「AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位」）。（记录 S4190-6243/5） 本页 S4190-6243 复算样例：0xBEFE（CRC16）、118 B 载荷、-50 dBm、1 s、1710/470 token、USD 0.001077，记录于 D05-new-094。验收以「找到最近可用的 good 标签/提交与当前 bad 提交（补充：见「AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位」）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位」）。（记录 S4190-6243/6）

记录 D05-new-094 的关键前提：git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-new-094）；对应 S4190-6243 的证据文件。从串口 AT 模组与 UART 日志排错的观测点出发，验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-new-094）；D05-new-094 的复跑结果记入 S4190-6243。把以下内容写入 D05-new-094 的复现记录：种子 4190 示例：帧长 118 B、CRC16=0xBEFE、RSSI -50 dBm、退避 1 s、输入约 1710 token/输出约 470 token（示例单价折算 USD 0.001077）（D05-new-094）（S4190-6243）。

## 关键要点（8 条）（D05-new-094）

1. **范围与完成定义。** 「AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位」的第一约束是边界：对象串口 AT 模组与 UART 日志排错，方法 Git Bisect 二分定位，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-094：对象串口 AT 模组与 UART 日志排错，方法 Git Bisect 二分定位，验收命令 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-AT 文档，噪声日志先裁剪并保留行号。本页输入标识 git-bisect-at-uart，来源锚点 ESP-AT 文档，算例/预算种子 4190 示例：帧长 118 B、CRC16=0xBEFE、RSSI -50 dBm、退避 1 s、输入约 1710 token/输出约 470 token（示例单价折算 USD 0.001077）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 4190 示例：帧长 118 B、CRC16=0xBEFE、RSSI -50 dBm、退避 1 s、输入约 1710 token/输出约 470 token（示例单价折算 USD 0.001077） 仅用于说明计算口径。核验口径 D05-new-094：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-new-094：先执行 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖找到最近可用的 good 标签/提交与当前 bad 提交。与异常路径；保留 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-new-094）：找到最近可用的 good 标签/提交与当前 bad 提交。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-new-094）：波特率不匹配或 TX/RX 未交叉/未共地；次级风险 AT 命令未以 CRLF 结尾或发送过快未等响应。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-new-094）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-094）：下次重跑 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-new-094）

以下命令按串口 AT 模组与 UART 日志排错与 Git Bisect 二分定位的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-094）（补充：见「AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位」）。

```bash
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
AT+GMR
AT+CWMODE=1
AT+CWJAP="lab-ap","pass1234"
# Git Bisect 二分定位 记录：找到最近可用的 good 标签/提交与当前 bad 提交。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 4190 示例：帧长 118 B、CRC16=0xBEFE、RSSI -50 dBm、退避 1 s、输入约 1710 token/输出约 470 token（示例单价折算 USD 0.001077）
sha256sum evidence_D05-new-094.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-094）

```text
# 观测点：USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量
# 假设 1：波特率不匹配或 TX/RX 未交叉/未共地
# 假设 2：AT 命令未以 CRLF 结尾或发送过快未等响应
# 预期日志样例：AT+CWMODE=1 OK
# 注入/回退：把波特率改为 9600 观察乱码 → 采集证据 → 恢复环境
# 判定：上电 2 s 内 AT 返回 OK
# 方法要点：找到最近可用的 good 标签/提交与当前 bad 提交。；编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。
```

## 记录与判定表（D05-new-094）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「AI 辅助调试——串口 AT 模组与 UART…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「AI 辅助调试——串口 AT 模组与 UART…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「AI 辅助调试——串口 AT 模组与 UART…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「AI 辅助调试——串口 AT 模组与 UART…」核对：找到最近可用的 good 标签/提交与当前 bad 提交。| 是否满足「找到最近可用的 good 标签/提交与当前 bad 提交。」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-new-094） |
| 检查维度 5 | 「AI 辅助调试——串口 AT 模组与 UART…」核对：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本… | 是否满足「编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-new-094） |

## 预算与权限边界表（D05-new-094）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1710 token / 输出约 470 token | 按示例单价折算 USD 0.001077；种子 4190 示例：帧长 118 B、CRC16=0xBEFE、RSSI -50 dBm、退避 1 s、输入约 1710 token/输出约 470 token（示例单价折算 USD 0.001077） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -50 dBm，帧长 118 B，CRC16=0xBEFE | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-094 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D05-new-094）

- **误区 1：** 把「波特率不匹配或 TX/RX 未交叉/未共地」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-094）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-new-094）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D05-new-094）。纠正：SSID/密码中的引号、逗号、反斜杠未转义（记录 D05-new-094）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AT 命令未以 CRLF 结尾或发送过快未等响应，必须保留失败输出与 diff（D05-new-094）。纠正：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去（记录 D05-new-094）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4190 示例：帧长 118 B、CRC16=0xBEFE、RSSI -50 dBm、退避 1 s、输入约 1710 token/输出约 470 token（示例单价折算 USD 0.001077） 仅作口径说明，上板需仪器与环境记录（D05-new-094）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D05-new-094）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-094）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-new-094）。

## 放行检查（D05-new-094）

- [ ] 找到最近可用的 good 标签/提交与当前 bad 提交。（D05-new-094）
- [ ] 编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。（D05-new-094）
- [ ] 运行 git bisect run 自动定位首个坏提交。（D05-new-094）
- [ ] 查看该提交 diff 与测试，修复并在同用例上回归。（D05-new-094）
- [ ] 上电 2 s 内 AT 返回 OK（D05-new-094）
- [ ] AT+GMR 返回版本信息（D05-new-094）
- [ ] 已保存 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 的原始输出、退出码与版本/日期（2026-12-16…（D05-new-094）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D05-new-094）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-094）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-094）

## 关联阅读（D05-new-094）

- 配套深化页：[r05-deepen-094-git-bisect-at-uart-handoff.md](r05-deepen-094-git-bisect-at-uart-handoff.md)
- 同模块关联：[r05-024-git-bisect-mqtt-tls.md](r05-024-git-bisect-mqtt-tls.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-new-094）

以下来源用于「AI 辅助调试——串口 AT 模组与 UART 日志排错×Git…」 口径核对（记录 D05-new-094），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-094）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-094）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-094）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-094）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-094）

---

**上一篇**：[Core Dump 与回溯分析：串口 AT 模组与 UART 日志排错场景的操作与验收](./r05-093-core-dump-at-uart.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归](./r05-095-hypothesis-loop-at-uart.md)
