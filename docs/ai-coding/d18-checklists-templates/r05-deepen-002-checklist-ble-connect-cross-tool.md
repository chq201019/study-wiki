---
title: "深化：串口 AT 模组与 UART 日志排错场景下的BLE 连接与 GATT 验收清单——跨工具同任务对照"
description: "跨工具同任务对照：围绕「串口 AT 模组与 UART 日志排错场景下的BLE 连接与 GATT 验收清单」补充串口 AT 模组与 UART 日志排错场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d18-checklists-templates/r05-002-checklist-ble-connect.md"
sources:
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF GPIO 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 串口 AT 模组与 UART 日志排错场景下的BLE 连接与 GATT 验收清单——跨工具同任务对照

「深化：串口 AT 模组与 UART 日志排错场景下的BLE 连接与 GATT 验收清单——跨工具同任务对照」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-deepen-002）。本页按跨工具同任务对照组织：验收命令为 `btmon -w ble.btsnoop`，通过标准为「广播/连接参数达标」，核验日期 2026-12-16；算例口径种子 8396 示例：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（示例单价折算 USD 0.000942）。

## 场景事实卡：深化：串口 AT 模组与 UART…（D18-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D18-deepen-002 |
| 主题焦点 | 跨工具同任务对照：围绕「串口 AT 模组与 UART 日志排错场景下的BLE 连接与 GATT 验收清单」补充串口 AT 模组与 UART 日志排错场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D18-deepen-002 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D18-deepen-002 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D18-deepen-002 |
| 主验证命令 | `btmon -w ble.btsnoop` · 记录 D18-deepen-002 |
| 验收指标 | 广播/连接参数达标 · 记录 D18-deepen-002 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D18-deepen-002 |

## 协议参数与错误码速查：深化：串口 AT 模组与 UART…（D18-deepen-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D18-deepen-002） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8396 示例：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（示例单价折算 USD 0.000942） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-deepen-002 的版本、链接与复查周期 |

## 具体事实（10 项）（D18-deepen-002）

- **事实 1：** 覆盖：广播间隔与数据 ≤31 B、连接参数、MTU 协商、服务/特性读写、CCCD 通知、断开重连、越界错误码。（D18-deepen-002）
- **事实 2：** 测试含手机/iOS/Android 兼容、长包、错误偏移、并发 notify、断开 100 次。（D18-deepen-002）
- **事实 3：** 每条记录 btmon/日志证据与判定阈值。（D18-deepen-002）
- **事实 4：** 安全项检查配对/加密与密钥不打印。（D18-deepen-002）
- **事实 5：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D18-deepen-002）
- **事实 6：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D18-deepen-002）
- **事实 7：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D18-deepen-002）
- **事实 8：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D18-deepen-002）
- **事实 9：** BLE 广播/连接/MTU/GATT 读写通知/重连的验收清单：本页采用串口 AT 模组与 UART 日志排错作为落地对象，示例值均标注条件（D18-deepen-002）
- **事实 10：** 种子 8396 示例：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（示例单价折算 USD 0.000942）（D18-deepen-002）

## 场景拆解与适用边界：深化：串口 AT 模组与 UART…（D18-deepen-002）

对「深化：串口 AT 模组与 UART 日志排错场景下的BLE 连接与 GATT…」而言（D18-deepen-002），最省时间的顺序是先核对 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，再按跨工具同任务对照执行并保留 `btmon -w ble.btsnoop` 的原始输出。（记录 S8396-9027/1） 每条结论都对应 ESP-AT 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D18-deepen-002）。（记录 S8396-9027/2）

复核 D18-deepen-002 时逐字确认：长包/MTU 23 未覆盖（S8396-9027）。工作底稿里应保留这一条：GATT 读写与错误码正确（D18-deepen-002 / S8396-9027）。检查 D18-deepen-002 时不要漏掉：覆盖：广播间隔与数据 ≤31 B、连接参数、MTU 协商、服务/特性读写、CCCD 通知、断开重连、越界错误码。（D18-deepen-002）；把它对应到编号 S8396-9027 的命令输出（补充：见「深化：串口 AT 模组与 UART 日志排错场景下的BLE 连接与 GATT 验收清单——跨工具同任务对照」）。

执行跨工具同任务对照时注意：测试含手机/iOS/Android 兼容、长包、错误偏移、并发 notify、断开 100 次。（D18-deepen-002）；最终由 D18-deepen-002 的清单核验（S8396-9027）。在执行记录中补充：安全项检查配对/加密与密钥不打印。（D18-deepen-002），并由 D18-deepen-002 的验收清单核对（S8396-9027）。本页 D18-deepen-002 的种子算例（S8396-9027）：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（USD 0.000942）。

如果 ESP-AT 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：串口 AT 模组与 UART 日志排错场景下的BLE 连接与 GATT 验收清单——跨工具同任务对照」）。（记录 S8396-9027/3） 最终交付包含：证据包、命令记录、种子 8396 示例：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（示例单价折算 USD 0.000942） 的预算说明、风险清单与验收签字。（记录 S8396-9027/4）

检查 D18-deepen-002 时不要漏掉：ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D18-deepen-002）；把它对应到编号 S8396-9027 的命令输出（补充：见「深化：串口 AT 模组与 UART 日志排错场景下的BLE 连接与 GATT 验收清单——跨工具同任务对照」）。把上述事实落到串口 AT 模组与 UART 日志排错场景：TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D18-deepen-002），最终以 `btmon -w ble.btsnoop` 输出复核（D18-deepen-002 / S8396-9027）。复核清单第 D18-deepen-002 项：种子 8396 示例：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（示例单价折算 USD 0.000942）（D18-deepen-002）（编号 S8396-9027）。本页 S8396-9027 复算样例：0x190C（CRC16）、124 B 载荷、-76 dBm、2 s、1716/356 token、USD 0.000942，记录于 D18-deepen-002。

本页 D18-deepen-002 的讨论边界限定在串口 AT 模组与 UART 日志排错：不做无关 refactor，只围绕跨工具同任务对照收集可验证证据，种子 8396 示例：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（示例单价折算 USD 0.000942）。（记录 S8396-9027/5） 示例值核对行（D18-deepen-002 / S8396-9027）：124 B、CRC16=0x190C、-76 dBm、退避 2 s、token 1716/356、费用 USD 0.000942。本页 D18-deepen-002 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S8396-9027/6）

本页证据要求写明：AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass",0,0,""；AT+MQTTCONN=0,"broker",1883,0；AT+MQTTPUB=0,"topic","data",1,0；AT+GMR 版本；AT+RST/AT+RESTORE，并据此记录 S8396-9027。从风险控制角度，USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量；在 D18-deepen-002 中把它写成失败注入或回归用例（S8396-9027）。对 D18-deepen-002 而言，典型故障现象：AT+CWJAP 返回 ERROR，这是后续判定与回归的依据（S8396-9027）。

## 交付要点（8 条）（D18-deepen-002）

1. **范围与完成定义。** 处理「深化：串口 AT 模组与 UART 日志排错场景下的BLE 连接与 GATT…」时先固定完成定义：以 `btmon -w ble.btsnoop` 复跑并满足「广播/连接参数达标」，改动范围限定在串口 AT 模组与 UART 日志排错，不顺手修改无关模块。记录 D18-deepen-002：对象串口 AT 模组与 UART 日志排错，方法跨工具同任务对照，验收命令 `btmon -w ble.btsnoop`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 checklist-ble-connect-cross-tool，来源锚点 ESP-AT 文档，算例/预算种子 8396 示例：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（示例单价折算 USD 0.000942）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8396 示例：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（示例单价折算 USD 0.000942） 仅用于说明计算口径。核验口径 D18-deepen-002：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D18-deepen-002：先执行 `btmon -w ble.btsnoop` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖广播/连接参数达标与异常路径；保留 `btmon -w ble.btsnoop` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D18-deepen-002）：广播/连接参数达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D18-deepen-002）：未测 CCCD 未使能场景；次级风险长包/MTU 23 未覆盖。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D18-deepen-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D18-deepen-002）：下次重跑 `btmon -w ble.btsnoop`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D18-deepen-002）

以下命令按串口 AT 模组与 UART 日志排错与跨工具同任务对照的路径改写后执行，输出与版本需保存到证据目录（记录 D18-deepen-002）（补充：见「深化：串口 AT 模组与 UART 日志排错场景下的BLE 连接与 GATT 验收清单——跨工具同任务对照」）。

```bash
btmon -w ble.btsnoop
bluetoothctl  # connect; gatt.list-attributes
tshark -r ble.pcapng -Y 'btatt'
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
# 证据保存与校验：种子 8396 示例：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（示例单价折算 USD 0.000942）
sha256sum evidence_D18-deepen-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-deepen-002）

```json
{
  "topic": "checklist-ble-connect",
  "domain": "at-uart",
  "steps": [
    "准备 nRF Connect 与 btmon 采集。",
    "按清单逐项测试并记录。"
  ],
  "checks": [
    "广播/连接参数达标",
    "GATT 读写与错误码正确",
    "100 次重连无泄漏"
  ],
  "source": "ESP-AT 文档",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D18-deepen-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：串口 AT 模组与 UART…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「深化：串口 AT 模组与 UART…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「深化：串口 AT 模组与 UART…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「深化：串口 AT 模组与 UART…」核对：广播/连接参数达标 | 是否满足「广播/连接参数达标」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D18-deepen-002） |
| 检查维度 5 | 「深化：串口 AT 模组与 UART…」核对：GATT 读写与错误码正确 | 是否满足「GATT 读写与错误码正确」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D18-deepen-002） |

## 预算、重试与时间口径（D18-deepen-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1716 token / 输出约 356 token | 按示例单价折算 USD 0.000942；种子 8396 示例：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（示例单价折算 USD 0.000942） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -76 dBm，帧长 124 B，CRC16=0x190C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-deepen-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D18-deepen-002）

- **误区 1：** 把「未测 CCCD 未使能场景」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-deepen-002）。纠正：长包/MTU 23 未覆盖（记录 D18-deepen-002）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D18-deepen-002）。纠正：断开后不重广播（记录 D18-deepen-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖长包/MTU 23 未覆盖，必须保留失败输出与 diff（D18-deepen-002）。纠正：ATT 错误码与预期不符（记录 D18-deepen-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8396 示例：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（示例单价折算 USD 0.000942） 仅作口径说明，上板需仪器与环境记录（D18-deepen-002）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D18-deepen-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-deepen-002）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D18-deepen-002）。

## 核对清单（D18-deepen-002）

- [ ] 广播/连接参数达标（D18-deepen-002）
- [ ] GATT 读写与错误码正确（D18-deepen-002）
- [ ] 100 次重连无泄漏（D18-deepen-002）
- [ ] 加密与日志检查通过（D18-deepen-002）
- [ ] 上电 2 s 内 AT 返回 OK（D18-deepen-002）
- [ ] AT+GMR 返回版本信息（D18-deepen-002）
- [ ] 已保存 `btmon -w ble.btsnoop` 的原始输出、退出码与版本/日期（2026-12-16）（D18-deepen-002）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D18-deepen-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-deepen-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-deepen-002）

## 相关条目（D18-deepen-002）

- 基础页：[r05-002-checklist-ble-connect.md](r05-002-checklist-ble-connect.md)
- 同模块关联：[r05-deepen-005-checklist-ota-release-automation.md](r05-deepen-005-checklist-ota-release-automation.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 引用来源与核验（D18-deepen-002）

以下来源用于「深化：串口 AT 模组与 UART 日志排错场景下的BLE…」 口径核对（记录 D18-deepen-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-002）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-002）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-002）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-002）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-002）

---

**上一篇**：[Wi-Fi 配网验收清单：抓包分析实战——版本升级回归](./r05-deepen-001-checklist-wifi-provision-upgrade-regression.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收——失败案例复盘](./r05-deepen-003-checklist-mqtt-tls-failure-postmortem.md)
