---
title: "深化：AT/UART项目MCP OTA 发布工具指南——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「AT/UART项目MCP OTA 发布工具指南」补充串口 AT 模组与 UART 日志排错场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d09-mcp-agent-skills/r05-005-mcp-ota-deploy.md"
sources:
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF GPIO 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# AT/UART项目MCP OTA 发布工具指南——抓包/串口命令审批与沙箱

「深化：AT/UART项目MCP OTA 发布工具指南——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D09-deepen-005）。本页按抓包/串口命令审批与沙箱组织：验收命令为 `openssl dgst -sha256 build/app.bin`，通过标准为「缺字段/坏签名被拒绝」，核验日期 2026-12-16；算例口径种子 9579 示例：帧长 107 B、CRC16=0x71FB、RSSI -49 dBm、退避 16 s、输入约 1499 token/输出约 579 token（示例单价折算 USD 0.001144）。

## 输入与约束锚点：深化：AT/UART项目MCP OTA…（D09-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D09-deepen-005 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「AT/UART项目MCP OTA 发布工具指南」补充串口 AT 模组与 UART 日志排错场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D09-deepen-005 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D09-deepen-005 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D09-deepen-005 |
| 主验证命令 | `openssl dgst -sha256 build/app.bin` · 记录 D09-deepen-005 |
| 验收指标 | 缺字段/坏签名被拒绝 · 记录 D09-deepen-005 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D09-deepen-005 |

## 参数、时序与日志速查：深化：AT/UART项目MCP OTA…（D09-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D09-deepen-005） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9579 示例：帧长 107 B、CRC16=0x71FB、RSSI -49 dBm、退避 16 s、输入约 1499 token/输出约 579 token（示例单价折算 USD 0.001144） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D09-deepen-005 的版本、链接与复查周期 |

## 事实与参数记录（D09-deepen-005）

- **事实 1：** 工具输入需含版本号、镜像路径、SHA-256、签名状态、目标设备组；缺少任一字段拒绝。（D09-deepen-005）
- **事实 2：** 发布前强制校验签名/哈希与分区大小，禁止跳过 TLS 校验或直接把 DEV 镜像推全量。（D09-deepen-005）
- **事实 3：** 支持灰度百分比与回滚到上一版本，操作需审批并写审计日志。（D09-deepen-005）
- **事实 4：** 工具不得返回签名私钥或完整设备列表敏感字段。（D09-deepen-005）
- **事实 5：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D09-deepen-005）
- **事实 6：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D09-deepen-005）
- **事实 7：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D09-deepen-005）
- **事实 8：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D09-deepen-005）
- **事实 9：** 把 OTA 镜像上传/发布封装成受控工具：版本校验、签名校验、灰度与回滚：本页采用串口 AT 模组与 UART 日志排错作为落地对象，示例值均标注条件（D09-deepen-005）
- **事实 10：** 种子 9579 示例：帧长 107 B、CRC16=0x71FB、RSSI -49 dBm、退避 16 s、输入约 1499 token/输出约 579 token（示例单价折算 USD 0.001144）（D09-deepen-005）

## 工程边界与上下文：深化：AT/UART项目MCP OTA…（D09-deepen-005）

围绕「深化：AT/UART项目MCP OTA 发布工具指南——抓包/串口命令审批与沙箱」（记录 D09-deepen-005），工程对象是串口 AT 模组与 UART 日志排错，本轮用抓包/串口命令审批与沙箱把现象、证据与验收拆成可复跑步骤，种子 9579 示例：帧长 107 B、CRC16=0x71FB、RSSI -49 dBm、退避 16 s、输入约 1499 token/输出约 579 token（示例单价折算 USD 0.001144）。（记录 S9579-5001/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S9579-5001/2）

在 D09-deepen-005 的核查（编号 S9579-5001）中，工具不得返回签名私钥或完整设备列表敏感字段。（D09-deepen-005）。现场核对项（D09-deepen-005）：ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR（补充：见「深化：AT/UART项目MCP OTA 发布工具指南——抓包/串口命令审批与沙箱」）。（D09-deepen-005），同时保留 S9579-5001 的原始输出。具体到 D09-deepen-005：TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D09-deepen-005）。

结合抓包/串口命令审批与沙箱，把 OTA 镜像上传/发布封装成受控工具：版本校验、签名校验、灰度与回滚：本页采用串口 AT 模组与 UART 日志排错作为落地对象，示例值均标注条件（D09-deepen-005）；若与预期不符，按 S9579-5001 回到原始证据定位（D09-deepen-005）。另一条可核验信息：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节；它决定串口 AT 模组与 UART 日志排错的排错顺序与回退点（D09-deepen-005 / S9579-5001）。本页 D09-deepen-005 的种子算例（S9579-5001）：帧长 107 B、CRC16=0x71FB、RSSI -49 dBm、退避 16 s、输入约 1499 token/输出约 579 token（USD 0.001144）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-AT 文档的版本与访问日期（补充：见「深化：AT/UART项目MCP OTA 发布工具指南——抓包/串口命令审批与沙箱」）。（记录 S9579-5001/3） 本页算例/预算口径：种子 9579 示例：帧长 107 B、CRC16=0x71FB、RSSI -49 dBm、退避 16 s、输入约 1499 token/输出约 579 token（示例单价折算 USD 0.001144）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S9579-5001/4）

在 D09-deepen-005 的证据表中补一行：UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入（编号 S9579-5001）。把上述事实落到串口 AT 模组与 UART 日志排错场景：典型故障现象：AT 无响应/乱码，最终以 `openssl dgst -sha256 build/app.bin` 输出复核（D09-deepen-005 / S9579-5001）。围绕 D09-deepen-005，典型故障现象：AT+CIPSEND 后无 SEND OK；该条对应记录编号 S9579-5001。记录 D09-deepen-005/S9579-5001 的示例参数：107 B 帧、0x71FB 校验、-49 dBm、16 s 退避、1499/579 token（USD 0.001144）。

「深化：AT/UART项目MCP OTA 发布工具指南——抓包/串口命令审批与沙箱」（D09-deepen-005）不假设读者记住手册细节，先把串口 AT 模组与 UART 日志排错的寄存器/协议字段与抓包/串口命令审批与沙箱的观测点放到同一证据目录。（记录 S9579-5001/5） 对 D09-deepen-005 的预算口径（S9579-5001）：输入 1499 token、输出 579 token、折算 USD 0.001144；伴随 0x71FB/107 B/-49 dBm/16 s 的复算参数。最终交付包含：证据包、命令记录、种子 9579 示例：帧长 107 B、CRC16=0x71FB、RSSI -49 dBm、退避 16 s、输入约 1499 token/输出约 579 token（示例单价折算 USD 0.001144） 的预算说明、风险清单与验收签字。（记录 S9579-5001/6）

在 D09-deepen-005 的证据表中补一行：日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK（编号 S9579-5001）。执行抓包/串口命令审批与沙箱时注意：工具泄露签名密钥/设备清单；最终由 D09-deepen-005 的清单核验（S9579-5001）。把以下内容写入 D09-deepen-005 的复现记录：实现哈希/签名/版本检查与审计（S9579-5001）。

## 实践要点速览（8 条）（D09-deepen-005）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `openssl dgst -sha256 build/app.bin` 的退出码/摘要，再决定是否修改配置或代码。记录 D09-deepen-005：对象串口 AT 模组与 UART 日志排错，方法抓包/串口命令审批与沙箱，验收命令 `openssl dgst -sha256 build/app.bin`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-AT 文档，噪声日志先裁剪并保留行号。本页输入标识 mcp-ota-deploy-capture-perm，来源锚点 ESP-AT 文档，算例/预算种子 9579 示例：帧长 107 B、CRC16=0x71FB、RSSI -49 dBm、退避 16 s、输入约 1499 token/输出约 579 token（示例单价折算 USD 0.001144）。
3. **事实参数与口径。** 引用官方来源 ESP-AT 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D09-deepen-005：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D09-deepen-005：先执行 `openssl dgst -sha256 build/app.bin` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖缺字段/坏签名被拒绝与异常路径；保留 `openssl dgst -sha256 build/app.bin` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D09-deepen-005）：缺字段/坏签名被拒绝；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D09-deepen-005）：未签名镜像发布；次级风险灰度参数失效全量推送。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D09-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D09-deepen-005）：下次重跑 `openssl dgst -sha256 build/app.bin`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D09-deepen-005）

以下命令按串口 AT 模组与 UART 日志排错与抓包/串口命令审批与沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D09-deepen-005）（补充：见「深化：AT/UART项目MCP OTA 发布工具指南——抓包/串口命令审批与沙箱」）。

```bash
openssl dgst -sha256 build/app.bin
curl -I https://ota.example/fw.bin
idf.py -p /dev/ttyUSB0 monitor  # 验证启动版本
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
# 证据保存与校验：种子 9579 示例：帧长 107 B、CRC16=0x71FB、RSSI -49 dBm、退避 16 s、输入约 1499 token/输出约 579 token（示例单价折算 USD 0.001144）
sha256sum evidence_D09-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D09-deepen-005）

```json
{
  "topic": "mcp-ota-deploy",
  "domain": "at-uart",
  "steps": [
    "定义 prepare/publish/rollback 三个受控工具。",
    "实现哈希/签名/版本检查与审计。"
  ],
  "checks": [
    "缺字段/坏签名被拒绝",
    "灰度与回滚可执行",
    "审计日志完整"
  ],
  "source": "ESP-AT 文档",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D09-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：AT/UART项目MCP OTA…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「深化：AT/UART项目MCP OTA…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「深化：AT/UART项目MCP OTA…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「深化：AT/UART项目MCP OTA…」核对：缺字段/坏签名被拒绝 | 是否满足「缺字段/坏签名被拒绝」 | 命令 `openssl dgst -sha256 build/app.bin` 输出/日志 | 通过 / 需复核（D09-deepen-005） |
| 检查维度 5 | 「深化：AT/UART项目MCP OTA…」核对：灰度与回滚可执行 | 是否满足「灰度与回滚可执行」 | 命令 `openssl dgst -sha256 build/app.bin` 输出/日志 | 通过 / 需复核（D09-deepen-005） |

## token/重试预算表（D09-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1499 token / 输出约 579 token | 按示例单价折算 USD 0.001144；种子 9579 示例：帧长 107 B、CRC16=0x71FB、RSSI -49 dBm、退避 16 s、输入约 1499 token/输出约 579 token（示例单价折算 USD 0.001144） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -49 dBm，帧长 107 B，CRC16=0x71FB | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D09-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D09-deepen-005）

- **误区 1：** 把「未签名镜像发布」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D09-deepen-005）。纠正：灰度参数失效全量推送（记录 D09-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D09-deepen-005）。纠正：无法回滚到已知好版本（记录 D09-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖灰度参数失效全量推送，必须保留失败输出与 diff（D09-deepen-005）。纠正：工具泄露签名密钥/设备清单（记录 D09-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9579 示例：帧长 107 B、CRC16=0x71FB、RSSI -49 dBm、退避 16 s、输入约 1499 token/输出约 579 token（示例单价折算 USD 0.001144） 仅作口径说明，上板需仪器与环境记录（D09-deepen-005）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D09-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D09-deepen-005）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D09-deepen-005）。

## 签字前检查（D09-deepen-005）

- [ ] 缺字段/坏签名被拒绝（D09-deepen-005）
- [ ] 灰度与回滚可执行（D09-deepen-005）
- [ ] 审计日志完整（D09-deepen-005）
- [ ] 敏感字段不返回（D09-deepen-005）
- [ ] 上电 2 s 内 AT 返回 OK（D09-deepen-005）
- [ ] AT+GMR 返回版本信息（D09-deepen-005）
- [ ] 已保存 `openssl dgst -sha256 build/app.bin` 的原始输出、退出码与版本/日期（2026-12-16）（D09-deepen-005）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D09-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D09-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D09-deepen-005）

## 参考与互链（D09-deepen-005）

- 基础页：[r05-005-mcp-ota-deploy.md](r05-005-mcp-ota-deploy.md)
- 同模块关联：[r05-deepen-002-mcp-serial-monitor-automation.md](r05-deepen-002-mcp-serial-monitor-automation.md)
- 跨模块阅读 D12：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)

## 来源与核验日期（D09-deepen-005）

以下来源用于「深化：AT/UART项目MCP OTA 发布工具指南——抓包…」 口径核对（记录 D09-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-005）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-005）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-005）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-005）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-005）

---

**上一篇**：[专题：MCP 寄存器映射查询工具（抓包分析）——网络出口、代理与离线回退](./r05-deepen-004-mcp-register-map-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP 日志分析工具：Wi-Fi 配网实战——MCP 工具权限与数据外发](./r05-deepen-006-mcp-log-analyzer-mcp-perm.md)
