---
title: "Emacs AI（gptel / Aidermacs） 选型速查：网络出口、代理与离线回退与协议调试工作流"
description: "核验 Emacs AI（gptel / Aidermacs） 在网络出口、代理与离线回退上的事实与边界，并映射到 Wi-Fi STA/AP 配网与断连调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "gptel · https://github.com/karthink/gptel · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Aidermacs · https://github.com/MatthewZMD/aidermacs · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Emacs AI（gptel / Aidermacs） 选型速查：网络出口、代理与离线回退与协议调试工作流

「Emacs AI（gptel / Aidermacs） 选型速查：网络出口、代理与离线回退与协议调试工作流」不假设读者已记住手册细节，因此把对象「Emacs AI（gptel / Aidermacs）（Wi-Fi STA/AP 配网与断连场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-025）。本页按网络出口、代理与离线回退组织：验收命令为 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀`，通过标准为「核验 Emacs AI（gptel / Aidermacs） 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 3434 示例：帧长 82 B、CRC16=0x604A、RSSI -64 dBm、退避 16 s、输入约 954 token/输出约 194 token（示例单价折算 USD 0.000519）。

## 场景事实卡：Emacs AI（gptel /…（D01-new-025）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Emacs AI（gptel / Aidermacs）（Wi-Fi STA/AP 配网与断连场景） · 记录 D01-new-025 |
| 主题焦点 | 核验 Emacs AI（gptel / Aidermacs） 在网络出口、代理与离线回退上的事实与边界，并映射到 Wi-Fi STA/AP 配网与断连调试任务：价格、许可、数据条款、上下文限制、命令… · 记录 D01-new-025 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D01-new-025 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D01-new-025 |
| 主验证命令 | `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` · 记录 D01-new-025 |
| 验收指标 | 核验 Emacs AI（gptel / Aidermacs） 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-025 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D01-new-025 |

## 协议参数与错误码速查：Emacs AI（gptel /…（D01-new-025）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D01-new-025） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3434 示例：帧长 82 B、CRC16=0x604A、RSSI -64 dBm、退避 16 s、输入约 954 token/输出约 194 token（示例单价折算 USD 0.000519） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-025 的版本、链接与复查周期 |

## 事实与参数记录（D01-new-025）

- **事实 1：** 工具身份：Emacs AI（gptel / Aidermacs） 属于Emacs 编辑器 AI 插件生态，厂商社区开源，适用版本 2026-12 社区当前版本（D01-new-025）
- **事实 2：** 计费事实：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担。（D01-new-025）
- **事实 3：** 许可事实：GPL 生态开源插件；模型服务另有条款。（D01-new-025）
- **事实 4：** 数据条款：请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线，云端后端按 provider 隐私条款。（D01-new-025）
- **事实 5：** 上下文限制：上下文来自当前 buffer、region、org-mode 与显式附加文件；用户需手动控制缓冲大小与 token 预算。（D01-new-025）
- **事实 6：** 平台与模型：GNU Emacs 27+（随插件要求）；支持 OpenAI、Anthropic、Gemini、Ollama、Kagi、OpenRouter 等后端。（D01-new-025）
- **事实 7：** 命令示例：`gptel：C-c RET 发送、C-u C-c RET 带上下文前缀；M-x gptel-menu；Aidermacs：M-x aidermacs-transient-menu。`（D01-new-025）
- **事实 8：** 权限与沙箱：编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff 并请求确认；敏感文件不自动上传。（D01-new-025）
- **事实 9：** 补充能力与网络调试映射：gptel 支持 org 工具调用与 tool-use；Aidermacs 模仿 Aider 的 /add、/architect、git commit 流程，适合 Emacs 原生工作流。；本页角度网络出口、代理与离线回退，场景 Wi-Fi STA/AP 配网与断连（D01-new-025）
- **事实 10：** 官方来源：gptel https://github.com/karthink/gptel；核验日期 2026-12-16（D01-new-025）

## 场景拆解与工程边界：Emacs AI（gptel /…（D01-new-025）

围绕「Emacs AI（gptel / Aidermacs） 选型速查：网络出口…」（记录 D01-new-025），工程对象是 Emacs AI（gptel / Aidermacs）（Wi-Fi STA/AP 配网与断连场景），本轮用网络出口、代理与离线回退把现象、证据与验收拆成可复跑步骤，种子 3434 示例：帧长 82 B、CRC16=0x604A、RSSI -64 dBm、退避 16 s、输入约 954 token/输出约 194 token（示例单价折算 USD 0.000519）。（记录 S3434-8081/1） 如果 gptel 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S3434-8081/2）

记录 D01-new-025 的关键前提：核验 Emacs AI（gptel / Aidermacs） 官方价格/版本/许可/数据条款（2026-12-16）；对应 S3434-8081 的证据文件。复核清单第 D01-new-025 项：只读/写操作权限分级并测试拒绝越界（编号 S3434-8081）。复核清单第 D01-new-025 项：核对官方文档、版本与价格/许可字段（编号 S3434-8081）。

执行网络出口、代理与离线回退时注意：按最小权限配置规则/沙箱并测试越界；最终由 D01-new-025 的清单核验（S3434-8081）。面向 Wi-Fi STA/AP 配网与断连，工具身份：Emacs AI（gptel / Aidermacs） 属于Emacs 编辑器 AI 插件生态，厂商社区开源，适用版本 2026-12 社区当前版本（D01-new-025）；若偏差超阈值，按 D01-new-025 的步骤回退（S3434-8081）。示例值核对行（D01-new-025 / S3434-8081）：82 B、CRC16=0x604A、-64 dBm、退避 16 s、token 954/194、费用 USD 0.000519。

风险前置检查：编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff…；同时避免请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线…。两项都要写成失败注入或回归用例（补充：见「Emacs AI（gptel / Aidermacs） 选型速查：网络出口、代理与离线回退与协议调试工作流」）。（记录 S3434-8081/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 Wi-Fi STA/AP 配网与断连故障先读本页清单避免重复踩坑。（记录 S3434-8081/4）

检查 D01-new-025 时不要漏掉：许可事实：GPL 生态开源插件；模型服务另有条款。（D01-new-025）；把它对应到编号 S3434-8081 的命令输出。在 Wi-Fi STA/AP 配网与断连任务里，上下文限制：上下文来自当前 buffer、region、org-mode 与显式附加文件；用户需手动控制缓冲大小与 token 预算。（D01-new-025），随后用 D01-new-025/S3434-8081 的记录对照预期。将命令示例：`gptel：C-c RET 发送、C-u C-c RET 带上下文前缀；M-x gptel-menu；Aidermacs：M-x aidermacs-transient-menu（补充：见「Emacs AI（gptel / Aidermacs） 选型速查：网络出口、代理与离线回退与协议调试工作流」）。`（D01-new-025） 列为 D01-new-025 的必填证据（编号 S3434-8081）。本页 S3434-8081 复算样例：0x604A（CRC16）、82 B 载荷、-64 dBm、16 s、954/194 token、USD 0.000519，记录于 D01-new-025。

「Emacs AI（gptel / Aidermacs） 选型速查：网络出口…」（D01-new-025）不假设读者记住手册细节，先把 Emacs AI（gptel / Aidermacs）（Wi-Fi STA/AP 配网与断连场景） 的寄存器/协议字段与网络出口、代理与离线回退的观测点放到同一证据目录。（记录 S3434-8081/5） 记录 D01-new-025/S3434-8081 的示例参数：82 B 帧、0x604A 校验、-64 dBm、16 s 退避、954/194 token（USD 0.000519）。遗留项须写清影响范围、临时绕过方式与到期复查日；D01-new-025 记录不得只留结论。（记录 S3434-8081/6）

围绕 D01-new-025，补充能力与网络调试映射：gptel 支持 org 工具调用与 tool-use；Aidermacs 模仿 Aider 的 /add、/architect、git commit 流程，适合 Emacs 原生工作流。；本页角度网络出口、代理与离线回退，场景 Wi-Fi STA/AP 配网与断连（D01-new-025）；该条对应记录编号 S3434-8081。另一条可核验信息：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE；它决定 Wi-Fi STA/AP 配网与断连的排错顺序与回退点（D01-new-025 / S3434-8081）（补充：见「Emacs AI（gptel / Aidermacs） 选型速查：网络出口、代理与离线回退与协议调试工作流」）。复核 D01-new-025 时逐字确认：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认）（S3434-8081）。

## 方法要点（8 条）（D01-new-025）

1. **范围与完成定义。** 处理「Emacs AI（gptel / Aidermacs） 选型速查：网络出口…」时先固定完成定义：以 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 复跑并满足「核验 Emacs AI（gptel / Aidermacs） 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 Emacs AI（gptel / Aidermacs）（Wi-Fi STA/AP 配网与断连场景），不顺手修改无关模块。记录 D01-new-025：对象 Emacs AI（gptel / Aidermacs）（Wi-Fi STA/AP 配网与断连场景），方法网络出口、代理与离线回退，验收命令 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-25-egress-offline，来源锚点 gptel，算例/预算种子 3434 示例：帧长 82 B、CRC16=0x604A、RSSI -64 dBm、退避 16 s、输入约 954 token/输出约 194 token（示例单价折算 USD 0.000519）。
3. **事实参数与口径。** 引用官方来源 gptel 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D01-new-025：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D01-new-025：先执行 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D01-new-025）：核验 Emacs AI（gptel / Aidermacs） 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D01-new-025）：编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff…；次级风险请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线…。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D01-new-025）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D01-new-025）：下次重跑 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D01-new-025）

以下命令按 Wi-Fi STA/AP 配网与断连与网络出口、代理与离线回退的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-025）（补充：见「Emacs AI（gptel / Aidermacs） 选型速查：网络出口、代理与离线回退与协议调试工作流」）。

```bash
gptel：C-c RET 发送、C-u C-c RET 带上下文前缀
M-x gptel-menu
Aidermacs：M-x aidermacs-transient-menu。
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
# 证据保存与校验：种子 3434 示例：帧长 82 B、CRC16=0x604A、RSSI -64 dBm、退避 16 s、输入约 954 token/输出约 194 token（示例单价折算 USD 0.000519）
sha256sum evidence_D01-new-025.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-025）

```json
{
  "tool": "Emacs AI（gptel / Aidermacs）",
  "version": "2026-12 社区当前版本",
  "aspect": "网络出口、代理与离线回退",
  "price_reviewed_at": "2026-12-16",
  "permission": "编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff 并请求确认；敏感文件不自动上传。",
  "data_terms": "请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线，云端后端按 provider 隐私条款。",
  "limit": "上下文来自当前 buffer、region、org-mode 与显式附加文件；用户需手动控制缓冲大小与 token 预算。"
}
```

## 检查维度对照（D01-new-025）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Emacs AI（gptel / Aidermacs…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「Emacs AI（gptel / Aidermacs…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「Emacs AI（gptel / Aidermacs…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「Emacs AI（gptel / Aidermacs…」核对：核验 Emacs AI（gptel / Aidermacs）… | 是否满足「核验 Emacs AI（gptel / Aidermacs） 官方价格/版本/许可… | 命令 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 输出/日志 | 通过 / 需复核（D01-new-025） |
| 检查维度 5 | 「Emacs AI（gptel / Aidermacs…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 输出/日志 | 通过 / 需复核（D01-new-025） |

## 资源与成本口径（D01-new-025）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 954 token / 输出约 194 token | 按示例单价折算 USD 0.000519；种子 3434 示例：帧长 82 B、CRC16=0x604A、RSSI -64 dBm、退避 16 s、输入约 954 token/输出约 194 token（示例单价折算 USD 0.000519） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -64 dBm，帧长 82 B，CRC16=0x604A | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-025 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D01-new-025）

- **误区 1：** 把「编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-025）。纠正：请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线，云端后端按…（记录 D01-new-025）。
- **误区 2：** 未核对版本与来源就引用参数：gptel 的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D01-new-025）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D01-new-025）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama…，必须保留失败输出与 diff（D01-new-025）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-025）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3434 示例：帧长 82 B、CRC16=0x604A、RSSI -64 dBm、退避 16 s、输入约 954 token/输出约 194 token（示例单价折算 USD 0.000519） 仅作口径说明，上板需仪器与环境记录（D01-new-025）。纠正：编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff…（记录 D01-new-025）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-025）。纠正：请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线，云端后端按…（记录 D01-new-025）。

## 签字前检查（D01-new-025）

- [ ] 核验 Emacs AI（gptel / Aidermacs） 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-025）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-025）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-025）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-025）
- [ ] 命令可复制复跑并记录退出码（D01-new-025）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-025）
- [ ] 已保存 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-025）
- [ ] 已核对 gptel 的适用版本/章节并标注来源（D01-new-025）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-025）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-025）

## 延伸阅读（D01-new-025）

- 配套深化页：[r05-deepen-025-tool-25-egress-offline-routing-context.md](r05-deepen-025-tool-25-egress-offline-routing-context.md)
- 同模块关联：[r05-016-tool-16-routing-context.md](r05-016-tool-16-routing-context.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与访问日期（D01-new-025）

以下来源用于「Emacs AI（gptel / Aidermacs） 选型速查…」 口径核对（记录 D01-new-025），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- gptel：[https://github.com/karthink/gptel](https://github.com/karthink/gptel)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-025）
- Aidermacs：[https://github.com/MatthewZMD/aidermacs](https://github.com/MatthewZMD/aidermacs)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-025）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-025）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-025）

---

**上一篇**：[面向联网固件团队的 Neovim AI 插件（avante.nvim / CodeCompani](./r05-024-tool-24-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Tabnine 在 Wi-Fi/BLE/MQTT 项目中的抓包/串口命令审批与沙箱要点](./r05-026-tool-26-capture-perm.md)
