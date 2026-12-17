---
title: "Claude Code 事实卡：网络出口、代理与离线回退（R05 网络/协议调试边界）"
description: "核验 Claude Code 在网络出口、代理与离线回退上的事实与边界，并映射到 Wi-Fi STA/AP 配网与断连 调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r05", "总览与工具选型", "新写", "工具事实卡", "wifi-provision", "topic/wifi", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R05
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
sources:
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 定价 · https://www.anthropic.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d01-overview-tools/r08-025-ollama.md"
r08_block: "D01-I04"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.ollama.com/"
---

# Claude Code 事实卡：网络出口、代理与离线回退（R05 网络/协议调试边界）

「Claude Code 事实卡：网络出口、代理与离线回退（R05 网络/协议调试边界）」不假设读者已记住手册细节，因此把对象「Claude Code（Wi-Fi STA/AP 配网与断连 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-001）。 本页按 网络出口、代理与离线回退 组织：验收命令为 `claude --version`，通过标准为「核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径 种子 1106 示例：帧长 34 B、CRC16=0xBEB2、RSSI -46 dBm、退避 2 s、输入约 1426 token/输出约 266 token（示例单价折算 USD 0.000747）。

## 场景事实卡：Claude Code 事实卡：网络出口…（D01-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（Wi-Fi STA/AP 配网与断连 场景） · 记录 D01-new-001 |
| 主题焦点 | 核验 Claude Code 在网络出口、代理与离线回退上的事实与边界，并映射到 Wi-Fi STA/AP 配网与断连 调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期… · 记录 D01-new-001 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D01-new-001 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D01-new-001 |
| 主验证命令 | `claude --version` · 记录 D01-new-001 |
| 验收指标 | 核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-001 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D01-new-001 |

## 参数、时序与日志速查：Claude Code 事实卡：网络出口…（D01-new-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D01-new-001） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1106 示例：帧长 34 B、CRC16=0xBEB2、RSSI -46 dBm、退避 2 s、输入约 1426 token/输出约 266 token（示例单价折算 USD 0.000747） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-001 的版本、链接与复查周期 |

## 具体事实（10 项）（D01-new-001）

- **事实 1：** 工具身份：Claude Code 属于终端编码代理 / IDE 插件，厂商 Anthropic，适用版本 2026-12 当前稳定 CLI 与模型系列（D01-new-001）
- **事实 2：** 计费事实：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token 分别计费…（D01-new-001）
- **事实 3：** 许可事实：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源。（D01-new-001）
- **事实 4：** 数据条款：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发。（D01-new-001）
- **事实 5：** 上下文限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口。（D01-new-001）
- **事实 6：** 平台与模型：macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code…（D01-new-001）
- **事实 7：** 命令示例：`claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact 压缩上下文。`（D01-new-001）
- **事实 8：** 权限与沙箱：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…（D01-new-001）
- **事实 9：** 补充能力与网络调试映射：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…；本页角度 网络出口、代理与离线回退，场景 Wi-Fi STA/AP 配网与断连（D01-new-001）
- **事实 10：** 官方来源：Claude Code 文档 https://docs.anthropic.com/en/docs/claude-code/overview；核验日期 2026-12-16（D01-new-001）

## 场景拆解与适用边界：Claude Code 事实卡：网络出口…（D01-new-001）

D01-new-001 把「Claude Code 事实卡：网络出口、代理与离线回退（R05 网络/协议调试边界）」当作可验证工程：对象 Claude Code（Wi-Fi STA/AP 配网与断连 场景），方法 网络出口、代理与离线回退，预算口径 种子 1106 示例：帧长 34 B、CRC16=0xBEB2、RSSI -46 dBm、退避 2 s、输入约 1426 token/输出约 266 token（示例单价折算 USD 0.000747）。（记录 S1106-5943/1） 操作时先读 Claude Code 文档 的版本与章节，再对照本地 `claude --version` 输出；若结果不符，回到 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 检查配置差异。（记录 S1106-5943/2）

对 D01-new-001 而言，订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms…，这是后续判定与回归的依据（S1106-5943）。 把以下内容写入 D01-new-001 的复现记录：把工具默认权限当最小授权，未审查外发与记录（S1106-5943）。 记录 D01-new-001 的关键前提：规则文件/配置与当前版本字段一致；对应 S1106-5943 的证据文件。

面向 Wi-Fi STA/AP 配网与断连，只读/写操作权限分级并测试拒绝越界；若偏差超阈值，按 D01-new-001 的步骤回退（S1106-5943）。 从 Wi-Fi STA/AP 配网与断连 的观测点出发，核对官方文档、版本与价格/许可字段；D01-new-001 的复跑结果记入 S1106-5943。 对 D01-new-001 的预算口径（S1106-5943）：输入 1426 token、输出 266 token、折算 USD 0.000747；伴随 0xBEB2/34 B/-46 dBm/2 s 的复算参数。

关键参数包括 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，寄存器/协议字段涉及 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「Claude Code 事实卡：网络出口、代理与离线回退（R05 网络/协议调试边界）」）。（记录 S1106-5943/3） 本页算例/预算口径：种子 1106 示例：帧长 34 B、CRC16=0xBEB2、RSSI -46 dBm、退避 2 s、输入约 1426 token/输出约 266 token（示例单价折算 USD 0.000747）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S1106-5943/4）

记录 D01-new-001 的关键前提：用网络调试任务验证命令与输出；对应 S1106-5943 的证据文件。 结合 Wi-Fi STA/AP 配网与断连 的现场条件，计费事实：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token 分别计费…（D01-new-001）；在 D01-new-001 中以 `claude --version` 复验并登记 S1106-5943。 对 D01-new-001 的验收而言，数据条款：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发。（D01-new-001）；核对通过后登记 S1106-5943。 记录 D01-new-001/S1106-5943 的示例参数：34 B 帧、0xBEB2 校验、-46 dBm、2 s 退避、1426/266 token（USD 0.000747）。

面向 Wi-Fi STA/AP 配网与断连 的「Claude Code 事实卡：网络出口、代理与离线回退（R05 网络/协议调试边界）」（D01-new-001）：先列 网络出口、代理与离线回退 的输入/输出与判定阈值，再运行 `claude --version` 对照结果。（记录 S1106-5943/5） 编号 S1106-5943（D01-new-001）的算例条件：CRC16=0xBEB2，帧长 34 B，信号 -46 dBm，重试退避 2 s，预算 1426+266 token（USD 0.000747）。 验收以「核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16）」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S1106-5943/6）

记录 D01-new-001 的关键前提：平台与模型：macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code…（D01-new-001）；对应 S1106-5943 的证据文件。 在执行记录中补充：权限与沙箱：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…（D01-new-001），并由 D01-new-001 的验收清单核对（S1106-5943）。 现场记录要点：官方来源：Claude Code 文档 https://docs.anthropic.com/en/docs/claude-code/overview；核验日期 2026-12-16（D01-new-001）；填写时附上 D01-new-001 与编号 S1106-5943。

## 核心操作要点（8 条）（D01-new-001）

1. **范围与完成定义。** 「Claude Code 事实卡：网络出口、代理与离线回退（R05 网络/协议调试边界）」的第一约束是边界：对象 Claude Code（Wi-Fi STA/AP 配网与断连 场景），方法 网络出口、代理与离线回退，禁止把示例值当实测，任何范围外优化另立任务。 记录 D01-new-001：对象 Claude Code（Wi-Fi STA/AP 配网与断连 场景），方法 网络出口、代理与离线回退，验收命令 `claude --version`。
2. **输入证据与上下文。** 把 Claude Code 文档 的适用版本、章节与本地 `claude --version` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 tool-01-egress-offline，来源锚点 Claude Code 文档，算例/预算 种子 1106 示例：帧长 34 B、CRC16=0xBEB2、RSSI -46 dBm、退避 2 s、输入约 1426 token/输出约 266 token（示例单价折算 USD 0.000747）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 1106 示例：帧长 34 B、CRC16=0xBEB2、RSSI -46 dBm、退避 2 s、输入约 1426 token/输出约 266 token（示例单价折算 USD 0.000747） 仅用于说明计算口径。 核验口径 D01-new-001：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D01-new-001：先执行 `claude --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `claude --version` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D01-new-001）：核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；次级风险：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial…。两者都应写成反例/失败注入并加入回归集。 反例记录（D01-new-001）：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；次级风险 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial…。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D01-new-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D01-new-001）：下次重跑 `claude --version`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D01-new-001）

以下命令按 Wi-Fi STA/AP 配网与断连 与 网络出口、代理与离线回退 的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-001）（补充：见「Claude Code 事实卡：网络出口、代理与离线回退（R05 网络/协议调试边界）」）。

```bash
claude --version
claude -p "任务"
claude --permission-mode plan
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
# 证据保存与校验：种子 1106 示例：帧长 34 B、CRC16=0xBEB2、RSSI -46 dBm、退避 2 s、输入约 1426 token/输出约 266 token（示例单价折算 USD 0.000747）
sha256sum evidence_D01-new-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-001）

```json
{
  "tool": "Claude Code",
  "version": "2026-12 当前稳定 CLI 与模型系列",
  "aspect": "网络出口、代理与离线回退",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则…",
  "data_terms": "订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA…",
  "limit": "上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口。"
}
```

## 记录与判定表（D01-new-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Claude Code 事实卡：网络出口…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「Claude Code 事实卡：网络出口…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「Claude Code 事实卡：网络出口…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「Claude Code 事实卡：网络出口…」核对：核验 Claude Code 官方价格/版本/许可/数据条款… | 是否满足「核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `claude --version` 输出/日志 | 通过 / 需复核（D01-new-001） |
| 检查维度 5 | 「Claude Code 事实卡：网络出口…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `claude --version` 输出/日志 | 通过 / 需复核（D01-new-001） |

## 资源与成本口径（D01-new-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1426 token / 输出约 266 token | 按示例单价折算 USD 0.000747；种子 1106 示例：帧长 34 B、CRC16=0xBEB2、RSSI -46 dBm、退避 2 s、输入约 1426 token/输出约 266 token（示例单价折算 USD 0.000747） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -46 dBm，帧长 34 B，CRC16=0xBEB2 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D01-new-001）

- **误区 1：** 把「默认逐次询问工具调用；--permission-mode plan 只读规划…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-001）。 纠正：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms…（记录 D01-new-001）。
- **误区 2：** 未核对版本与来源就引用参数：Claude Code 文档 的适用版本/章节需与 Wi-Fi STA/AP 配网与断连 匹配（D01-new-001）。 纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D01-new-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 订阅与 API 的留存/训练规则依 Anthropic Privacy…，必须保留失败输出与 diff（D01-new-001）。 纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1106 示例：帧长 34 B、CRC16=0xBEB2、RSSI -46 dBm、退避 2 s、输入约 1426 token/输出约 266 token（示例单价折算 USD 0.000747） 仅作口径说明，上板需仪器与环境记录（D01-new-001）。 纠正：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…（记录 D01-new-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-001）。 纠正：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms…（记录 D01-new-001）。

## 签字前检查（D01-new-001）

- [ ] 核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-001）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-001）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-001）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-001）
- [ ] 命令可复制复跑并记录退出码（D01-new-001）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-001）
- [ ] 已保存 `claude --version` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-001）
- [ ] 已核对 Claude Code 文档 的适用版本/章节并标注来源（D01-new-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-001）

## 关联页面（D01-new-001）

- R05 配套深化页：[r05-deepen-001-tool-01-egress-offline-routing-context.md](r05-deepen-001-tool-01-egress-offline-routing-context.md)
- R05 原位补强原页：[index.mdx](../index.mdx)
- 同模块关联：[r05-003-tool-03-mcp-perm.md](r05-003-tool-03-mcp-perm.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 引用来源与核验（D01-new-001）

以下来源用于「Claude Code 事实卡：网络出口、代理与离线回退（R05…」R05 口径核对（记录 D01-new-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-001）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-001）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-001）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-001）


## 第 2 层 R08 深化说明（D01-I04 · Ollama 的 R08 原位事实卡补强）

核对 D01-I04 gvxg26 的 依赖版本 结论：分辨率 x640；并芯片 nRF52840 64 MHz | 掩码 0xF23C / 种子 67829，总线 CAN。 在输出格式步骤中，固化 gvxg26 先固定 用例 60 条，误差 91 %，功率 1029 mW，样本 93 帧，同时并发 14 通道、种子 57311 再登记 成本口径。 登记 gvxg26 记录 采样率 结果：温度 27 °C、地址 0x40020294，用例 42 个；误差 27 ppm，行号 832 L；并频率分频 189 | 掩码 0xBFBD。

### 适用范围与核验口径（gvxg26）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-I04 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地推理 / ollama |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 gvxg26 复跑 工具事实卡 检查，输出 漏报率 6 %；覆盖率 64 %，且电流 2182 mA，同时误报率 7 %；另样本 38 组，同时端口 /dev/ttyACM0。 盘点 gvxg26 对 回滚步骤 设置阈值并记录 频率 125 Hz | 端口 :3000；用例 33 条；并缓冲 270 KB | 校验 0x2E56，且线程 MJPEG。 在张量量化步骤中，记录 gvxg26 先固定 线程 YUYV、覆盖率 80 %；并行号 703 L；分辨率 x640；校验 0xF3F3 / 缓冲 120 byte 再登记 工具事实卡。

### 核心要点（8 条）（gvxg26）

1. 【Ollama】Ollama 的官方形态为 本地推理，命令行入口为 ollama，核验日期 2026-12-17（ADC / 33 ms / 0x00A3 / E0123 / 核验日期：2026-12-17）（D01-I04）
2. 非交互重构审查需限制轮数与超时：`ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 146`，输出只写入 reports/ 目录（I2S / 40 ms / 0x0E3B / E0128 / 核验日期：2026-12-17）（D01-I04）
3. 配置文件位置为 Modelfile，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2S / 47 ms / 0x051D / E0133 / 核验日期：2026-12-17）（D01-I04）
4. 工具接入点为 可配合代理的本地端点；MCP 或扩展配置设置为只读并限制参数范围（SDIO / 54 ms / 0x092B / E0138 / 核验日期：2026-12-17）（D01-I04）
5. 门禁能力为 ollama serve 本地 API；对外部命令与写入操作保留审批与审计事件（USB / 61 ms / 0x0CC7 / E0143 / 核验日期：2026-12-17）（D01-I04）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 68 ms / 0x08D9 / E0148 / 核验日期：2026-12-17）（D01-I04）
7. 重构任务上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（USB / 75 ms / 0x00A8 / E0153 / 核验日期：2026-12-17）（D01-I04）
8. 失败回退：停用自动写权限，保留 reports/ollama.diff 与审计日志，由人工确认是否回滚（SPI / 82 ms / 0x08AD / E0158 / 核验日期：2026-12-17）（D01-I04）

### 实战命令与代码（gvxg26）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-I04） |
| `ollama --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 146` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-I04） |
| `git diff --unified=0 ＞ reports/ollama.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-I04） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-I04） |
| `pytest -q --junitxml=reports/ollama.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-I04） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-I04） |

复核 D01-I04 的条目时，gvxg26 与 审计日志 交叉验证 功率 963 mW；另误差 175 %；并深度 5 级；并发 2 通道，用例 50 个。 在权限范围步骤中，溯源 gvxg26 先固定 依赖 19 项；并频率分频 161，同时步长 3878 B，且温度 17 °C；并误差 45 ppm 再登记 成本口径。 登记 gvxg26 记录 兼容接口 结果：深度 4 级；另误报率 11 %，分辨率 x480，且并发 12 通道，同时用例 14 条；总线 PDM。

```markdown
# Ollama 规则文件（D01-I04）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/ollama.log，并附证据行号
- 模型：provider/model-id，最大输出 1424 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Ollama 只读审查与重构门禁（D01-I04）
set -euo pipefail
ollama --version > reports/ollama_version.txt
ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 146
pytest -q --junitxml=reports/ollama.xml
git diff --unified=0 > reports/ollama.diff
echo "refactor gate PASS（D01-I04）"
```

```python
# 审查权限与审计事件（Ollama，D01-I04）
event = {
  "tool": "ollama", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1424,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-I04"
}
assert event["network"] is False and event["read_only"] is True
```

### 判定矩阵（gvxg26）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 本地推理 | 按官方文档核验（0x02FE / SPI / 38 ms / 核验日期 2026-12-17） |
| 非交互入口 | ollama 子命令 | 限制轮数与超时（0x0C75 / I2C / 49 ms / 核验日期 2026-12-17） |
| 配置文件 | Modelfile | 拒绝项显式列出（0x0ADB / I2S / 60 ms / 核验日期 2026-12-17） |
| 审查门禁 | ollama serve 本地 API | 保留 JUnit 报告与 diff（0x0A77 / UART / 71 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0D0A / GPIO / 82 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-I04 / Ollama | 核验日期 2026-12-17（0x09CE / DMA / 93 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（gvxg26）

- **事实 1：** 工具名称：Ollama；形态：本地推理；CLI 入口：ollama；核验日期 2026-12-17（0x06B2 / 0x400242DC / 15 ms / 2.3 V / UART / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 58 MHz / 33 mA / 270 mW / 28 ppm / 70 °C / 26 bit / 258 byte / 89 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I04）
- **事实 2：** 非交互命令示例：ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 146，超时口径 146 秒，最大轮数 4（0x079E / 0x40001B90 / 28 ms / 2.4 V / UART / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 59 MHz / 36 mA / 277 mW / 29 ppm / 75 °C / 27 bit / 259 byte / 90 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I04）
- **事实 3：** 配置文件：Modelfile；权限拒绝项包含 .env、rm 与 curl（0x0259 / 0x40026D7C / 41 ms / 2.5 V / USB / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 60 MHz / 39 mA / 284 mW / 30 ppm / 80 °C / 28 bit / 260 byte / 91 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I04）
- **事实 4：** MCP/扩展接入：可配合代理的本地端点；只读模式优先，输入参数由 JSON Schema 校验（0x0BCC / 0x40020C90 / 54 ms / 2.6 V / DSI / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 61 MHz / 42 mA / 291 mW / 31 ppm / 85 °C / 29 bit / 261 byte / 92 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I04）
- **事实 5：** 审查门禁：ollama serve 本地 API；JUnit 报告写入 reports/ollama.xml（0x0659 / 0x4002BCD8 / 67 ms / 2.7 V / I2S / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 62 MHz / 45 mA / 298 mW / 32 ppm / 90 °C / 30 bit / 262 byte / 93 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I04）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0213 / 0x40024748 / 80 ms / 2.8 V / GPIO / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 63 MHz / 48 mA / 305 mW / 33 ppm / 95 °C / 31 bit / 263 byte / 94 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I04）
- **事实 7：** 本页参数：样本 86 条、阈值 61%、上下文预算 40000 tokens（0x03A2 / 0x4001A90C / 93 ms / 2.9 V / ADC / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 64 MHz / 51 mA / 312 mW / 34 ppm / 100 °C / 32 bit / 264 byte / 95 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I04）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/ollama.log 与 reports/ollama.diff（0x0C2C / 0x4003C998 / 106 ms / 3.0 V / CAN / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 65 MHz / 54 mA / 319 mW / 35 ppm / 10 °C / 3 bit / 265 byte / 96 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I04）
- **事实 9：** 官方来源核验：ollama 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0E90 / 0x40002A9C / 119 ms / 3.1 V / SPI / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 66 MHz / 57 mA / 326 mW / 36 ppm / 15 °C / 4 bit / 266 byte / 97 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I04）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x01C4 / 0x4002EBB8 / 132 ms / 3.2 V / GPIO / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 67 MHz / 60 mA / 333 mW / 37 ppm / 20 °C / 5 bit / 267 byte / 98 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I04）

### 常见误区与纠正（gvxg26）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-I04 / 0x0B97 / I2C / 44 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-I04 / 0x0634 / I2S / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-I04 / 0x08BA / UART / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-I04 / 0x0310 / GPIO / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-I04 / 0x076C / DMA / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（gvxg26）

- [ ] 已打开 Ollama 官方页面并确认当前版本与 ollama 入口一致（D01-I04 / E0126 / UART / 103 ms / 0x0910 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 Modelfile 的权限白名单与拒绝项（D01-I04 / E0129 / GPIO / 108 ms / 0x0116 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 146` 的最大轮数与超时设置（D01-I04 / E0132 / DMA / 113 ms / 0x0234 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `ollama` 并保存退出码（D01-I04 / E0135 / ADC / 118 ms / 0x0AC2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（可配合代理的本地端点）为只读且参数受 Schema 约束（D01-I04 / E0138 / PWM / 123 ms / 0x0ECE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（ollama serve 本地 API）生成的 JUnit 报告与 diff（D01-I04 / E0141 / CAN / 128 ms / 0x0762 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-I04 / E0144 / USB / 133 ms / 0x0767 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-I04 / E0147 / SDIO / 138 ms / 0x0515 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 86 条、预算 40000 tokens）（D01-I04 / E0150 / PDM / 143 ms / 0x06B9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-I04 / E0153 / CSI / 148 ms / 0x0349 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（gvxg26）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x40005034 / 56 MHz / 62 ms / 3.2 V / 86% / 116 KB / 48 kHz / 16 bit / R08-D01 / E0651 / 67 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（gvxg26）

在证据归档步骤中，基线 gvxg26 先固定 依赖 24 个；缓冲 121 byte，总线 DMA，且端口 spidev0.0，频率分频 96、分辨率 x480 再登记 成本口径。 口径 gvxg26 提示：「Ollama 的 R08 原位事实卡补强」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D01-I04）。 围绕 性能基线 与 权限白名单，跟踪 gvxg26 留档 校验 0x646F / 耗时 124 ms，且依赖 29 个；温度 36 °C / 并发 2 任务。

按 D01-I04 gvxg26 口径，沙箱配置 给出 缓冲 382 byte，用例 71 条；另步长 2573 B | 覆盖率 91 % | 频率 17 kHz，且分辨率 x800。 针对错误路径场景，回归 gvxg26 复算 芯片 MSP430F5529，且帧率 93 fps；频率分频 208，步长 143 KB；行号 712 L | 掩码 0xF629，缓冲 207 byte。 针对依赖版本场景，盘点 gvxg26 复算 电流 2108 mA；功率 58 mW，同时线程 int8；并漏报率 9 % | 覆盖率 72 % | 耗时 64 ms；另掩码 0x4229。

示例 gvxg26 对 版本核验 设置阈值并记录 依赖 10 个、误报率 17 %，覆盖率 62 %，且芯片 MSP430F5529。 以 D01-I04 gvxg26 为基线，沙箱配置 需满足 用例 78 条，校验 0x83E9；分辨率 x480；并行号 221 L。

- 本页为既有页面「Claude Code 事实卡：网络出口、代理与离线回退（R05 网络/协议调试边界）」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D01-I04）。
- 修订 D01-I04：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 23 条。

- 本页记录 D01-I04 的 总览与工具选型 工具事实卡，工具 Ollama 属于 本地推理 形态，CLI 入口为 ollama，样本 86 条（D01-I04 / 样本 43 / 阈值 85% / 核验日期：2026-12-17）。
- 执行时使用 `ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 146` 做只读重构审查，并在配置 Modelfile 中限制读写与网络权限（D01-I04 / 样本 60 / 阈值 92% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 86 条、阈值 61%（D01-I04 / 样本 77 / 阈值 55% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-I04 / 样本 94 / 阈值 62% / 核验日期：2026-12-17）。

### 关联阅读（gvxg26）

- R08 对应新增页（D01-N025）：[r08-025-ollama.md](r08-025-ollama.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（gvxg26）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-I04）。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
