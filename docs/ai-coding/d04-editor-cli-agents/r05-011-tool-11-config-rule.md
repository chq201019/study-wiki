---
title: "Kilo Code 配置与规则文件：串口 AT 模组与 UART 日志排错项目落地"
description: "围绕 Kilo Code 的配置与规则文件：AGENTS.md/CLAUDE.md/.cursorrules/opencode.json 等规则文件中的网络调试约束、命令白名单与项目上下文，结合串口 AT 模组与 UART 日志排错调试给出命令、权限边界…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Kilo Code 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Kilo Code 配置与规则文件：串口 AT 模组与 UART 日志排错项目落地

「Kilo Code 配置与规则文件：串口 AT 模组与 UART 日志排错项目落地」不假设读者已记住手册细节，因此把对象「Kilo Code（串口 AT 模组与 UART 日志排错场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-011）。本页按配置与规则文件组织：验收命令为 `VS Code 侧栏打开 Kilo Code`，通过标准为「核验 Kilo Code 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 5103 示例：帧长 71 B、CRC16=0xBF3F、RSSI -83 dBm、退避 8 s、输入约 1223 token/输出约 423 token（示例单价折算 USD 0.000874）。

## 对象、参数与验收锚点：Kilo Code 配置与规则文件：串口…（D04-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Kilo Code（串口 AT 模组与 UART 日志排错场景） · 记录 D04-new-011 |
| 主题焦点 | 围绕 Kilo Code 的配置与规则文件：AGENTS.md/CLAUDE.md/.cursorrules/opencode.json 等规则文件中的网络调试约束、命令白名单与项目上下文，结合串口 AT 模组与… · 记录 D04-new-011 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D04-new-011 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D04-new-011 |
| 主验证命令 | `VS Code 侧栏打开 Kilo Code` · 记录 D04-new-011 |
| 验收指标 | 核验 Kilo Code 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-011 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D04-new-011 |

## 现场速查卡：Kilo Code 配置与规则文件：串口…（D04-new-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D04-new-011） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5103 示例：帧长 71 B、CRC16=0xBF3F、RSSI -83 dBm、退避 8 s、输入约 1223 token/输出约 423 token（示例单价折算 USD 0.000874） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-011 的版本、链接与复查周期 |

## 具体事实（10 项）（D04-new-011）

- **事实 1：** 工具身份：Kilo Code 属于VS Code / JetBrains 编码代理扩展，厂商 Kilo Code，适用版本 2026-12 当前版本（D04-new-011）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。（D04-new-011）
- **事实 3：** 许可事实：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。（D04-new-011）
- **事实 4：** 数据条款：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点。（D04-new-011）
- **事实 5：** 上下文限制：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用，上下文受所选模型窗口和自动压缩机制限制。（D04-new-011）
- **事实 6：** 平台与模型：VS Code、JetBrains（部分能力）、CLI 形态；支持 500+ 模型接入（含 OpenRouter、Anthropic、OpenAI、本地 Ollama 等）。（D04-new-011）
- **事实 7：** 命令示例：`VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式。`（D04-new-011）
- **事实 8：** 权限与沙箱：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。（D04-new-011）
- **事实 9：** 补充能力与网络调试映射：兼容 Roo/Cline 规则传统（.kilocode/rules、AGENTS.md），提供代码库索引与项目级规则。；本页角度配置与规则文件，场景串口 AT 模组与 UART 日志排错（D04-new-011）
- **事实 10：** 官方来源：Kilo Code 文档 https://kilocode.ai/docs/；核验日期 2026-12-16（D04-new-011）

## 适用场景与风险边界：Kilo Code 配置与规则文件：串口…（D04-new-011）

对「Kilo Code 配置与规则文件：串口 AT 模组与 UART 日志排错项目落地」而言（D04-new-011），最省时间的顺序是先核对 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，再按配置与规则文件执行并保留 `VS Code 侧栏打开 Kilo Code` 的原始输出。（记录 S5103-5407/1） 把正常与异常现象都转为可判定条目，并保存到串口 AT 模组与 UART 日志排错的证据目录；参数 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…。（记录 S5103-5407/2）

检查 D04-new-011 时不要漏掉：日志样例：AT+CIPSEND=5 OK > hello SEND OK；把它对应到编号 S5103-5407 的命令输出。对 D04-new-011 的验收而言，扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key…；核对通过后登记 S5103-5407。对 D04-new-011 而言，把工具默认权限当最小授权，未审查外发与记录，这是后续判定与回归的依据（S5103-5407）。

执行配置与规则文件时注意：核验 Kilo Code 官方价格/版本/许可/数据条款（2026-12-16）；最终由 D04-new-011 的清单核验（S5103-5407）。另一条可核验信息：只读/写操作权限分级并测试拒绝越界；它决定串口 AT 模组与 UART 日志排错的排错顺序与回退点（D04-new-011 / S5103-5407）。记录 D04-new-011/S5103-5407 的示例参数：71 B 帧、0xBF3F 校验、-83 dBm、8 s 退避、1223/423 token（USD 0.000874）。

操作时先读 Kilo Code 文档的版本与章节，再对照本地 `VS Code 侧栏打开 Kilo Code` 输出；若结果不符，回到 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 检查配置差异。（记录 S5103-5407/3） 最终交付包含：证据包、命令记录、种子 5103 示例：帧长 71 B、CRC16=0xBF3F、RSSI -83 dBm、退避 8 s、输入约 1223 token/输出约 423 token（示例单价折算 USD 0.000874） 的预算说明、风险清单与验收签字。（记录 S5103-5407/4）

具体到 D04-new-011：核对官方文档、版本与价格/许可字段。面向串口 AT 模组与 UART 日志排错的交叉验证：用网络调试任务验证命令与输出，与 S5103-5407 对应的日志/抓包时间窗一并归档（D04-new-011）。具体到 D04-new-011：计费事实：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。（D04-new-011）。本页 S5103-5407 复算样例：0xBF3F（CRC16）、71 B 载荷、-83 dBm、8 s、1223/423 token、USD 0.000874，记录于 D04-new-011。

D04-new-011 把「Kilo Code 配置与规则文件：串口 AT 模组与 UART 日志排错项目落地」当作可验证工程：对象 Kilo Code（串口 AT 模组与 UART 日志排错场景），方法配置与规则文件，预算口径种子 5103 示例：帧长 71 B、CRC16=0xBF3F、RSSI -83 dBm、退避 8 s、输入约 1223 token/输出约 423 token（示例单价折算 USD 0.000874）。（记录 S5103-5407/5） 对 D04-new-011 的预算口径（S5103-5407）：输入 1223 token、输出 423 token、折算 USD 0.000874；伴随 0xBF3F/71 B/-83 dBm/8 s 的复算参数。最终交付包含：证据包、命令记录、种子 5103 示例：帧长 71 B、CRC16=0xBF3F、RSSI -83 dBm、退避 8 s、输入约 1223 token/输出约 423 token（示例单价折算 USD 0.000874） 的预算说明、风险清单与验收签字。（记录 S5103-5407/6）

围绕 D04-new-011，数据条款：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点。（D04-new-011）；该条对应记录编号 S5103-5407。从串口 AT 模组与 UART 日志排错的观测点出发，平台与模型：VS Code、JetBrains（部分能力）、CLI 形态；支持 500+ 模型接入（含 OpenRouter、Anthropic、OpenAI、本地 Ollama 等）。（D04-new-011）；D04-new-011 的复跑结果记入 S5103-5407。本页证据要求写明：权限与沙箱：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。（D04-new-011），并据此记录 S5103-5407。

## 关键结论与口径（8 条）（D04-new-011）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `VS Code 侧栏打开 Kilo Code` 的退出码/摘要，再决定是否修改配置或代码。记录 D04-new-011：对象 Kilo Code（串口 AT 模组与 UART 日志排错场景），方法配置与规则文件，验收命令 `VS Code 侧栏打开 Kilo Code`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-11-config-rule，来源锚点 Kilo Code 文档，算例/预算种子 5103 示例：帧长 71 B、CRC16=0xBF3F、RSSI -83 dBm、退避 8 s、输入约 1223 token/输出约 423 token（示例单价折算 USD 0.000874）。
3. **事实参数与口径。** 引用官方来源 Kilo Code 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D04-new-011：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `VS Code 侧栏打开 Kilo Code` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D04-new-011：先执行 `VS Code 侧栏打开 Kilo Code` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D04-new-011）：核验 Kilo Code 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D04-new-011）：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。；次级风险扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管…。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 5103 示例：帧长 71 B、CRC16=0xBF3F、RSSI -83 dBm、退避 8 s、输入约 1223 token/输出约 423 token（示例单价折算 USD 0.000874） 记录。边界记录（D04-new-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D04-new-011）：下次重跑 `VS Code 侧栏打开 Kilo Code`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D04-new-011）

以下命令按串口 AT 模组与 UART 日志排错与配置与规则文件的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-011）。

```bash
VS Code 侧栏打开 Kilo Code
斜杠命令 /init、/new、/modes
设置中配置 provider key 与自定义模式。
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
AT+GMR
# 证据保存与校验：种子 5103 示例：帧长 71 B、CRC16=0xBF3F、RSSI -83 dBm、退避 8 s、输入约 1223 token/输出约 423 token（示例单价折算 USD 0.000874）
sha256sum evidence_D04-new-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-011）

```json
{
  "tool": "Kilo Code",
  "version": "2026-12 当前版本",
  "aspect": "配置与规则文件",
  "price_reviewed_at": "2026-12-16",
  "permission": "按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。",
  "data_terms": "扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点。",
  "limit": "支持 Orchestrator/Architect/Code/Debug 等模式与文件引用，上下文受所选模型窗口和自动压缩机制限制。"
}
```

## 核对、判定与证据矩阵（D04-new-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Kilo Code 配置与规则文件：串口 AT…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「Kilo Code 配置与规则文件：串口 AT…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「Kilo Code 配置与规则文件：串口 AT…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「Kilo Code 配置与规则文件：串口 AT…」核对：核验 Kilo Code 官方价格/版本/许可/数据条款… | 是否满足「核验 Kilo Code 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `VS Code 侧栏打开 Kilo Code` 输出/日志 | 通过 / 需复核（D04-new-011） |
| 检查维度 5 | 「Kilo Code 配置与规则文件：串口 AT…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `VS Code 侧栏打开 Kilo Code` 输出/日志 | 通过 / 需复核（D04-new-011） |

## 预算与权限边界表（D04-new-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1223 token / 输出约 423 token | 按示例单价折算 USD 0.000874；种子 5103 示例：帧长 71 B、CRC16=0xBF3F、RSSI -83 dBm、退避 8 s、输入约 1223 token/输出约 423 token（示例单价折算 USD 0.000874） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -83 dBm，帧长 71 B，CRC16=0xBF3F | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D04-new-011）

- **误区 1：** 把「按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-011）。纠正：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key…（记录 D04-new-011）。
- **误区 2：** 未核对版本与来源就引用参数：Kilo Code 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D04-new-011）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D04-new-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖扩展将请求发往所选 provider 或 Kilo 网关…，必须保留失败输出与 diff（D04-new-011）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5103 示例：帧长 71 B、CRC16=0xBF3F、RSSI -83 dBm、退避 8 s、输入约 1223 token/输出约 423 token（示例单价折算 USD 0.000874） 仅作口径说明，上板需仪器与环境记录（D04-new-011）。纠正：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。（记录 D04-new-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-011）。纠正：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key…（记录 D04-new-011）。

## 核对清单（D04-new-011）

- [ ] 核验 Kilo Code 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-011）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-011）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-011）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-011）
- [ ] 命令可复制复跑并记录退出码（D04-new-011）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-011）
- [ ] 已保存 `VS Code 侧栏打开 Kilo Code` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-011）
- [ ] 已核对 Kilo Code 文档的适用版本/章节并标注来源（D04-new-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-011）

## 延伸阅读（D04-new-011）

- 配套深化页：[r05-deepen-011-tool-11-config-rule-cross-tool.md](r05-deepen-011-tool-11-config-rule-cross-tool.md)
- 同模块关联：[r05-005-tool-05-team-cost-exit.md](r05-005-tool-05-team-cost-exit.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 引用来源与核验（D04-new-011）

以下来源用于「Kilo Code 配置与规则文件：串口 AT 模组与 UART…」 口径核对（记录 D04-new-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-011）
- Kilo Code 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-011）
- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-011）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-011）

---

**上一篇**：[Roo Code 团队策略、成本与退出迁移拆分与验收：以太网 PHY案例](./r05-010-tool-10-team-cost-exit.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与网络沙箱手册：Aider × GNSS/NFC/ESP-NOW 外设联调](./r05-012-tool-12-permission-sandbox.md)
