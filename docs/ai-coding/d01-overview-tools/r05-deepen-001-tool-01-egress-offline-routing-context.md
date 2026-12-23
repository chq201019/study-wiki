---
title: "深化：Claude Code 事实卡：网络出口、代理与离线回退（网络/协议调试边界）——模型路由、上下文窗口与长日志"
description: "模型路由、上下文窗口与长日志：围绕 Claude Code 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 Wi-Fi STA/AP 配网与断连调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-001-tool-01-egress-offline.md"
fact_card: true
sources:
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 定价 · https://www.anthropic.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Claude Code 事实卡：网络出口、代理与离线回退（网络/协议调试边界）——模型路由、上下文窗口与长日志

「深化：Claude Code 事实卡：网络出口、代理与离线回退（网络/协议调试边界）——模型路由、上下文窗口与长日志」不假设读者已记住手册细节，因此把对象「Claude Code（Wi-Fi STA/AP 配网与断连场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-001）。本页按模型路由、上下文窗口与长日志组织：验收命令为 `claude --version`，通过标准为「核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 1119 示例：帧长 47 B、CRC16=0xECAF、RSSI -59 dBm、退避 16 s、输入约 1439 token/输出约 279 token（示例单价折算 USD 0.000767）。

## 场景锚点与输入事实：深化：Claude Code 事实卡…（D01-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（Wi-Fi STA/AP 配网与断连场景） · 记录 D01-deepen-001 |
| 主题焦点 | 模型路由、上下文窗口与长日志：围绕 Claude Code 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 Wi-Fi STA/AP 配网与断连调试 · 记录 D01-deepen-001 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D01-deepen-001 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D01-deepen-001 |
| 主验证命令 | `claude --version` · 记录 D01-deepen-001 |
| 验收指标 | 核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-001 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D01-deepen-001 |

## 协议参数与错误码速查：深化：Claude Code 事实卡…（D01-deepen-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D01-deepen-001） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1119 示例：帧长 47 B、CRC16=0xECAF、RSSI -59 dBm、退避 16 s、输入约 1439 token/输出约 279 token（示例单价折算 USD 0.000767） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-001 的版本、链接与复查周期 |

## 10 条具体事实（D01-deepen-001）

- **事实 1：** 工具身份：Claude Code 属于终端编码代理 / IDE 插件，厂商 Anthropic，适用版本 2026-12 当前稳定 CLI 与模型系列（D01-deepen-001）
- **事实 2：** 计费事实：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token 分别计费…（D01-deepen-001）
- **事实 3：** 许可事实：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源。（D01-deepen-001）
- **事实 4：** 数据条款：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发。（D01-deepen-001）
- **事实 5：** 上下文限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口。（D01-deepen-001）
- **事实 6：** 平台与模型：macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code…（D01-deepen-001）
- **事实 7：** 命令示例：`claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact 压缩上下文。`（D01-deepen-001）
- **事实 8：** 权限与沙箱：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…（D01-deepen-001）
- **事实 9：** 补充能力与网络调试映射：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…；本页角度模型路由、上下文窗口与长日志，场景 Wi-Fi STA/AP 配网与断连（D01-deepen-001）
- **事实 10：** 官方来源：Claude Code 文档 https://docs.anthropic.com/en/docs/claude-code/overview；核验日期 2026-12-16（D01-deepen-001）

## 对象拆解与边界：深化：Claude Code 事实卡…（D01-deepen-001）

面向 Wi-Fi STA/AP 配网与断连的「深化：Claude Code 事实卡：网络出口、代理与离线回退（网络/协议调试边界）——模型路由…」（D01-deepen-001）：先列模型路由、上下文窗口与长日志的输入/输出与判定阈值，再运行 `claude --version` 对照结果。（记录 S1119-3603/1） 若日志或抓包与预期不符，先复核 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 与版本信息，再调整假设（D01-deepen-001）。（记录 S1119-3603/2）

现场记录要点：数据条款：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发。（D01-deepen-001）；填写时附上 D01-deepen-001 与编号 S1119-3603。复核 D01-deepen-001 时逐字确认：平台与模型：macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code…（D01-deepen-001）（S1119-3603）。在 D01-deepen-001 的核查（编号 S1119-3603）中，权限与沙箱：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…（D01-deepen-001）。

从风险控制角度，补充能力与网络调试映射：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…；本页角度模型路由、上下文窗口与长日志，场景 Wi-Fi STA/AP 配网与断连（D01-deepen-001）；在 D01-deepen-001 中把它写成失败注入或回归用例（S1119-3603）。从风险控制角度，SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE；在 D01-deepen-001 中把它写成失败注入或回归用例（S1119-3603）。对 D01-deepen-001 的预算口径（S1119-3603）：输入 1439 token、输出 279 token、折算 USD 0.000767；伴随 0xECAF/47 B/-59 dBm/16 s 的复算参数（补充：见「深化：Claude Code 事实卡：网络出口、代理与离线回退（网络/协议调试边界）——模型路由、上下文窗口与长日志」）。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「深化：Claude Code 事实卡：网络出口、代理与离线回退（网络/协议调试边界）——模型路由、上下文窗口与长日志」）。（记录 S1119-3603/3） 本页算例/预算口径：种子 1119 示例：帧长 47 B、CRC16=0xECAF、RSSI -59 dBm、退避 16 s、输入约 1439 token/输出约 279 token（示例单价折算 USD 0.000767）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S1119-3603/4）

对 D01-deepen-001 而言，认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认），这是后续判定与回归的依据（S1119-3603）。面向 Wi-Fi STA/AP 配网与断连的交叉验证：典型故障现象：sta 反复 disconnect reason=201/202，与 S1119-3603 对应的日志/抓包时间窗一并归档（D01-deepen-001）。现场核对项（D01-deepen-001）：典型故障现象：隐藏 SSID/中文 SSID 配网失败，同时保留 S1119-3603 的原始输出。对 D01-deepen-001 的预算口径（S1119-3603）：输入 1439 token、输出 279 token、折算 USD 0.000767；伴随 0xECAF/47 B/-59 dBm/16 s 的复算参数（补充：见「深化：Claude Code 事实卡：网络出口、代理与离线回退（网络/协议调试边界）——模型路由、上下文窗口与长日志」）。

D01-deepen-001 记录的对象为 Claude Code（Wi-Fi STA/AP 配网与断连场景），主验证命令 `claude --version`；本文用模型路由、上下文窗口与长日志组织事实、操作与反例，种子 1119 示例：帧长 47 B、CRC16=0xECAF、RSSI -59 dBm、退避 16 s、输入约 1439 token/输出约 279 token（示例单价折算 USD 0.000767）。（记录 S1119-3603/5） 记录 D01-deepen-001/S1119-3603 的示例参数：47 B 帧、0xECAF 校验、-59 dBm、16 s 退避、1439/279 token（USD 0.000767）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：Claude Code 事实卡：网络出口、代理与离线回退（网络/协议调试边界）——模型路由、上下文窗口与长日志」）。（记录 S1119-3603/6）

将日志样例：I (1567) wifi:state: assoc -> run (0x0) 列为 D01-deepen-001 的必填证据（编号 S1119-3603）。针对模型路由、上下文窗口与长日志的落地：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；把 D01-deepen-001 的判定结果写入 S1119-3603。对 D01-deepen-001 的验收而言，目标 AP 仅 5 GHz 或信道不在 1–13 范围；核对通过后登记 S1119-3603。

## 实践要点速览（8 条）（D01-deepen-001）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `claude --version` 的退出码/摘要，再决定是否修改配置或代码。记录 D01-deepen-001：对象 Claude Code（Wi-Fi STA/AP 配网与断连场景），方法模型路由、上下文窗口与长日志，验收命令 `claude --version`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-01-egress-offline-routing-context，来源锚点 Claude Code 文档，算例/预算种子 1119 示例：帧长 47 B、CRC16=0xECAF、RSSI -59 dBm、退避 16 s、输入约 1439 token/输出约 279 token（示例单价折算 USD 0.000767）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 1119 示例：帧长 47 B、CRC16=0xECAF、RSSI -59 dBm、退避 16 s、输入约 1439 token/输出约 279 token（示例单价折算 USD 0.000767） 仅用于说明计算口径。核验口径 D01-deepen-001：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D01-deepen-001：先执行 `claude --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `claude --version` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D01-deepen-001）：核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D01-deepen-001）：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；次级风险订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial…。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D01-deepen-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D01-deepen-001）：下次重跑 `claude --version`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D01-deepen-001）

以下命令按 Wi-Fi STA/AP 配网与断连与模型路由、上下文窗口与长日志的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-001）（补充：见「深化：Claude Code 事实卡：网络出口、代理与离线回退（网络/协议调试边界）——模型路由、上下文窗口与长日志」）。

```bash
claude --version
claude -p "任务"
claude --permission-mode plan
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
# 证据保存与校验：种子 1119 示例：帧长 47 B、CRC16=0xECAF、RSSI -59 dBm、退避 16 s、输入约 1439 token/输出约 279 token（示例单价折算 USD 0.000767）
sha256sum evidence_D01-deepen-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-001）

```json
{
  "tool": "Claude Code",
  "version": "2026-12 当前稳定 CLI 与模型系列",
  "aspect": "模型路由、上下文窗口与长日志",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则…",
  "data_terms": "订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA…",
  "limit": "上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口。"
}
```

## 核对、判定与证据矩阵（D01-deepen-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Claude Code 事实卡：网络出口…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Claude Code 事实卡：网络出口…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Claude Code 事实卡：网络出口…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Claude Code 事实卡：网络出口…」核对：核验 Claude Code 官方价格/版本/许可/数据条款… | 是否满足「核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `claude --version` 输出/日志 | 通过 / 需复核（D01-deepen-001） |
| 检查维度 5 | 「深化：Claude Code 事实卡：网络出口…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `claude --version` 输出/日志 | 通过 / 需复核（D01-deepen-001） |

## 预算、重试与时间口径（D01-deepen-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1439 token / 输出约 279 token | 按示例单价折算 USD 0.000767；种子 1119 示例：帧长 47 B、CRC16=0xECAF、RSSI -59 dBm、退避 16 s、输入约 1439 token/输出约 279 token（示例单价折算 USD 0.000767） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -59 dBm，帧长 47 B，CRC16=0xECAF | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D01-deepen-001）

- **误区 1：** 把「默认逐次询问工具调用；--permission-mode plan 只读规划…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-001）。纠正：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms…（记录 D01-deepen-001）。
- **误区 2：** 未核对版本与来源就引用参数：Claude Code 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D01-deepen-001）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D01-deepen-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖订阅与 API 的留存/训练规则依 Anthropic Privacy…，必须保留失败输出与 diff（D01-deepen-001）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1119 示例：帧长 47 B、CRC16=0xECAF、RSSI -59 dBm、退避 16 s、输入约 1439 token/输出约 279 token（示例单价折算 USD 0.000767） 仅作口径说明，上板需仪器与环境记录（D01-deepen-001）。纠正：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…（记录 D01-deepen-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-001）。纠正：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms…（记录 D01-deepen-001）。

## 签字前检查（D01-deepen-001）

- [ ] 核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-001）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-001）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-001）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-001）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-001）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-001）
- [ ] 已保存 `claude --version` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-001）
- [ ] 已核对 Claude Code 文档的适用版本/章节并标注来源（D01-deepen-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-001）

## 相关条目（D01-deepen-001）

- 基础页：[r05-001-tool-01-egress-offline.md](r05-001-tool-01-egress-offline.md)
- 同模块关联：[r05-deepen-018-tool-18-audit-license-failure-postmortem.md](r05-deepen-018-tool-18-audit-license-failure-postmortem.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与口径核对（D01-deepen-001）

以下来源用于「深化：Claude Code 事实卡：网络出口、代理与离线回退…」 口径核对（记录 D01-deepen-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-001）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-001）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-001）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-001）

---

**上一篇**：[Kiro 审计证据、合规与许可评估：从官方来源到无线项目验收](./r05-030-tool-30-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenAI Codex CLI 抓包/串口命令审批与沙箱评估：从官方来源到无线项目验收](./r05-deepen-002-tool-02-capture-perm-team-seat.md)
