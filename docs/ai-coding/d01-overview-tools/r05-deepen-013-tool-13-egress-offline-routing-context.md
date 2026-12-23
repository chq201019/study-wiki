---
title: "深化：Continue 事实卡：网络出口、代理与离线回退的价格、许可、权限与限制——模型路由、上下文窗口与长日志"
description: "模型路由、上下文窗口与长日志：围绕 Continue 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 Wi-Fi STA/AP 配网与断连调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-013-tool-13-egress-offline.md"
fact_card: true
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Continue 仓库 · https://github.com/continuedev/continue · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Continue 事实卡：网络出口、代理与离线回退的价格、许可、权限与限制——模型路由、上下文窗口与长日志

「深化：Continue 事实卡：网络出口、代理与离线回退的价格、许可、权限与限制——模型路由、上下文窗口与长日志」不假设读者已记住手册细节，因此把对象「Continue（Wi-Fi STA/AP 配网与断连场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-013）。本页按模型路由、上下文窗口与长日志组织：验收命令为 `侧栏打开 Continue`，通过标准为「核验 Continue 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 2283 示例：帧长 11 B、CRC16=0x3D7B、RSSI -68 dBm、退避 8 s、输入约 1203 token/输出约 483 token（示例单价折算 USD 0.00094）。

## 本页信息卡：深化：Continue 事实卡：网络出口…（D01-deepen-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Continue（Wi-Fi STA/AP 配网与断连场景） · 记录 D01-deepen-013 |
| 主题焦点 | 模型路由、上下文窗口与长日志：围绕 Continue 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 Wi-Fi STA/AP 配网与断连调试 · 记录 D01-deepen-013 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D01-deepen-013 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D01-deepen-013 |
| 主验证命令 | `侧栏打开 Continue` · 记录 D01-deepen-013 |
| 验收指标 | 核验 Continue 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-013 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D01-deepen-013 |

## 协议参数与错误码速查：深化：Continue 事实卡：网络出口…（D01-deepen-013）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D01-deepen-013） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2283 示例：帧长 11 B、CRC16=0x3D7B、RSSI -68 dBm、退避 8 s、输入约 1203 token/输出约 483 token（示例单价折算 USD 0.00094） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-013 的版本、链接与复查周期 |

## 核验事实列表（D01-deepen-013）

- **事实 1：** 工具身份：Continue 属于IDE 插件与 CLI 配置框架，厂商 Continue，适用版本 2026-12 当前版本（D01-deepen-013）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力。（D01-deepen-013）
- **事实 3：** 许可事实：Apache-2.0 开源（continuedev/continue 仓库为准）。（D01-deepen-013）
- **事实 4：** 数据条款：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管。（D01-deepen-013）
- **事实 5：** 上下文限制：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat/Edit/Agent 的上下文长度。（D01-deepen-013）
- **事实 6：** 平台与模型：VS Code、JetBrains；支持任意模型 provider（OpenAI/Anthropic/Gemini/Ollama/Bedrock/自定义 OpenAI 兼容端点）。（D01-deepen-013）
- **事实 7：** 命令示例：`侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目 .continue/。`（D01-deepen-013）
- **事实 8：** 权限与沙箱：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。（D01-deepen-013）
- **事实 9：** 补充能力与网络调试映射：支持 Rules、Prompts、@docs 索引、MCP 与 CLIs（cn）；config.yaml 用 YAML 分模型角色（chat/edit/apply/embed）。；本页角度模型路由、上下文窗口与长日志，场景 Wi-Fi STA/AP 配网与断连（D01-deepen-013）
- **事实 10：** 官方来源：Continue 文档 https://docs.continue.dev/；核验日期 2026-12-16（D01-deepen-013）

## 场景说明与限制条件：深化：Continue 事实卡：网络出口…（D01-deepen-013）

D01-deepen-013 把「深化：Continue 事实卡：网络出口、代理与离线回退的价格、许可、权限与限制——模型路由…」当作可验证工程：对象 Continue（Wi-Fi STA/AP 配网与断连场景），方法模型路由、上下文窗口与长日志，预算口径种子 2283 示例：帧长 11 B、CRC16=0x3D7B、RSSI -68 dBm、退避 8 s、输入约 1203 token/输出约 483 token（示例单价折算 USD 0.00094）。（记录 S2283-1303/1） 关键参数包括 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，寄存器/协议字段涉及 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S2283-1303/2）

复核 D01-deepen-013 时逐字确认：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的…（S2283-1303）。在 D01-deepen-013 的证据表中补一行：目标 AP 仅 5 GHz 或信道不在 1–13 范围（编号 S2283-1303）。在 D01-deepen-013 的核查（编号 S2283-1303）中，核验 Continue 官方价格/版本/许可/数据条款（2026-12-16）。

面向 Wi-Fi STA/AP 配网与断连的交叉验证：规则文件/配置与当前版本字段一致，与 S2283-1303 对应的日志/抓包时间窗一并归档（D01-deepen-013）。另一条可核验信息：抓包/日志输出脱敏且不含 token 或密码；它决定 Wi-Fi STA/AP 配网与断连的排错顺序与回退点（D01-deepen-013 / S2283-1303）。本页 S2283-1303 复算样例：0x3D7B（CRC16）、11 B 载荷、-68 dBm、8 s、1203/483 token、USD 0.00094，记录于 D01-deepen-013。

把正常与异常现象都转为可判定条目，并保存到 Wi-Fi STA/AP 配网与断连的证据目录；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…（补充：见「深化：Continue 事实卡：网络出口、代理与离线回退的价格、许可、权限与限制——模型路由、上下文窗口与长日志」）。（记录 S2283-1303/3） 本页算例/预算口径：种子 2283 示例：帧长 11 B、CRC16=0x3D7B、RSSI -68 dBm、退避 8 s、输入约 1203 token/输出约 483 token（示例单价折算 USD 0.00094）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S2283-1303/4）

对 D01-deepen-013 的验收而言，按最小权限配置规则/沙箱并测试越界；核对通过后登记 S2283-1303。在执行记录中补充：工具身份：Continue 属于IDE 插件与 CLI 配置框架，厂商 Continue，适用版本 2026-12 当前版本（D01-deepen-013），并由 D01-deepen-013 的验收清单核对（S2283-1303）。本页证据要求写明：许可事实：Apache-2.0 开源（continuedev/continue 仓库为准）。（D01-deepen-013），并据此记录 S2283-1303。对 D01-deepen-013 的预算口径（S2283-1303）：输入 1203 token、输出 483 token、折算 USD 0.00094；伴随 0x3D7B/11 B/-68 dBm/8 s 的复算参数。

面向 Wi-Fi STA/AP 配网与断连的「深化：Continue 事实卡：网络出口、代理与离线回退的价格、许可、权限与限制——模型路由…」（D01-deepen-013）：先列模型路由、上下文窗口与长日志的输入/输出与判定阈值，再运行 `侧栏打开 Continue` 对照结果。（记录 S2283-1303/5） 记录 D01-deepen-013/S2283-1303 的示例参数：11 B 帧、0x3D7B 校验、-68 dBm、8 s 退避、1203/483 token（USD 0.00094）。记录 D01-deepen-013 的下一步：按 `侧栏打开 Continue` 复跑并保存输出；若仍失败，把 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的… 写成最小反例。（记录 S2283-1303/6）

检查 D01-deepen-013 时不要漏掉：上下文限制：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat/Edit/Agent 的上下文长度。（D01-deepen-013）；把它对应到编号 S2283-1303 的命令输出。在执行记录中补充：命令示例：`侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目 .continue/。`（D01-deepen-013），并由 D01-deepen-013 的验收清单核对（S2283-1303）。对 D01-deepen-013 的验收而言，补充能力与网络调试映射：支持 Rules、Prompts、@docs 索引、MCP 与 CLIs（cn）；config.yaml 用 YAML 分模型角色（chat/edit/apply/embed）。；本页角度模型路由、上下文窗口与长日志，场景 Wi-Fi STA/AP 配网与断连（D01-deepen-013）；核对通过后登记 S2283-1303。

## 落地步骤要点（8 条）（D01-deepen-013）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `侧栏打开 Continue` 的退出码/摘要，再决定是否修改配置或代码。记录 D01-deepen-013：对象 Continue（Wi-Fi STA/AP 配网与断连场景），方法模型路由、上下文窗口与长日志，验收命令 `侧栏打开 Continue`。
2. **输入证据与上下文。** 把 Continue 文档的适用版本、章节与本地 `侧栏打开 Continue` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-13-egress-offline-routing-context，来源锚点 Continue 文档，算例/预算种子 2283 示例：帧长 11 B、CRC16=0x3D7B、RSSI -68 dBm、退避 8 s、输入约 1203 token/输出约 483 token（示例单价折算 USD 0.00094）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 2283 示例：帧长 11 B、CRC16=0x3D7B、RSSI -68 dBm、退避 8 s、输入约 1203 token/输出约 483 token（示例单价折算 USD 0.00094） 仅用于说明计算口径。核验口径 D01-deepen-013：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D01-deepen-013：先执行 `侧栏打开 Continue` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D01-deepen-013）：核验 Continue 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D01-deepen-013）：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的…；次级风险配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub…。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D01-deepen-013）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D01-deepen-013）：下次重跑 `侧栏打开 Continue`，更新来源日期与遗留项清单。

## 可执行示例与模板（D01-deepen-013）

以下命令按 Wi-Fi STA/AP 配网与断连与模型路由、上下文窗口与长日志的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-013）（补充：见「深化：Continue 事实卡：网络出口、代理与离线回退的价格、许可、权限与限制——模型路由、上下文窗口与长日志」）。

```bash
侧栏打开 Continue
Ctrl+L 加入选中代码到上下文
Ctrl+I 内联编辑
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
# 证据保存与校验：种子 2283 示例：帧长 11 B、CRC16=0x3D7B、RSSI -68 dBm、退避 8 s、输入约 1203 token/输出约 483 token（示例单价折算 USD 0.00094）
sha256sum evidence_D01-deepen-013.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-013）

```json
{
  "tool": "Continue",
  "version": "2026-12 当前版本",
  "aspect": "模型路由、上下文窗口与长日志",
  "price_reviewed_at": "2026-12-16",
  "permission": "Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。",
  "data_terms": "配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管。",
  "limit": "支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat/Edit/Agent 的上下文长度。"
}
```

## 记录与判定表（D01-deepen-013）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Continue 事实卡：网络出口…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Continue 事实卡：网络出口…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Continue 事实卡：网络出口…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Continue 事实卡：网络出口…」核对：核验 Continue 官方价格/版本/许可/数据条款… | 是否满足「核验 Continue 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `侧栏打开 Continue` 输出/日志 | 通过 / 需复核（D01-deepen-013） |
| 检查维度 5 | 「深化：Continue 事实卡：网络出口…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `侧栏打开 Continue` 输出/日志 | 通过 / 需复核（D01-deepen-013） |

## 预算、重试与时间口径（D01-deepen-013）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1203 token / 输出约 483 token | 按示例单价折算 USD 0.00094；种子 2283 示例：帧长 11 B、CRC16=0x3D7B、RSSI -68 dBm、退避 8 s、输入约 1203 token/输出约 483 token（示例单价折算 USD 0.00094） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -68 dBm，帧长 11 B，CRC16=0x3D7B | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-013 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D01-deepen-013）

- **误区 1：** 把「Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-013）。纠正：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub…（记录 D01-deepen-013）。
- **误区 2：** 未核对版本与来源就引用参数：Continue 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D01-deepen-013）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D01-deepen-013）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点…，必须保留失败输出与 diff（D01-deepen-013）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-013）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2283 示例：帧长 11 B、CRC16=0x3D7B、RSSI -68 dBm、退避 8 s、输入约 1203 token/输出约 483 token（示例单价折算 USD 0.00094） 仅作口径说明，上板需仪器与环境记录（D01-deepen-013）。纠正：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的…（记录 D01-deepen-013）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-013）。纠正：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub…（记录 D01-deepen-013）。

## 验收核对表（D01-deepen-013）

- [ ] 核验 Continue 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-013）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-013）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-013）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-013）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-013）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-013）
- [ ] 已保存 `侧栏打开 Continue` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-013）
- [ ] 已核对 Continue 文档的适用版本/章节并标注来源（D01-deepen-013）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-013）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-013）

## 延伸阅读（D01-deepen-013）

- 基础页：[r05-013-tool-13-egress-offline.md](r05-013-tool-13-egress-offline.md)
- 同模块关联：[r05-deepen-003-tool-03-mcp-perm-audit-license.md](r05-deepen-003-tool-03-mcp-perm-audit-license.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 引用来源与核验（D01-deepen-013）

以下来源用于「深化：Continue 事实卡：网络出口、代理与离线回退的价格…」 口径核对（记录 D01-deepen-013），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-013）
- Continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-013）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-013）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-013）

---

**上一篇**：[Aider 在 Wi-Fi/BLE/MQTT 项目中的团队交接与知识沉淀要点——MCP](./r05-deepen-012-tool-12-handoff-mcp-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[opencode 抓包/串口命令审批与沙箱核对表：版本、命令与数据边界——团队席位、成本与](./r05-deepen-014-tool-14-capture-perm-team-seat.md)
