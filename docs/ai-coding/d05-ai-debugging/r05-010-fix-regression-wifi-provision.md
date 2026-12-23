---
title: "AI 辅助调试——Wi-Fi STA/AP 配网与断连×修复验证与回归防复发"
description: "Wi-Fi STA/AP 配网与断连场景下的修复验证与回归防复发：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# AI 辅助调试——Wi-Fi STA/AP 配网与断连×修复验证与回归防复发

「AI 辅助调试——Wi-Fi STA/AP 配网与断连×修复验证与回归防复发」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-010）。本页按修复验证与回归防复发组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「保存修复前失败日志与基线指标（补充：见「AI 辅助调试——Wi-Fi STA/AP 配网与断连×修复验证与回归防复发」）。」，核验日期 2026-12-16；算例口径种子 6015 示例：帧长 23 B、CRC16=0x45CF、RSSI -60 dBm、退避 1 s、输入约 735 token/输出约 375 token（示例单价折算 USD 0.00067）。

## 场景锚点与输入事实：AI 辅助调试——Wi-Fi STA…（D05-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D05-new-010 |
| 主题焦点 | Wi-Fi STA/AP 配网与断连场景下的修复验证与回归防复发：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-010 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D05-new-010 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D05-new-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D05-new-010 |
| 验收指标 | 保存修复前失败日志与基线指标。· 记录 D05-new-010 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D05-new-010 |

## 寄存器与命令速查：AI 辅助调试——Wi-Fi STA/AP…（D05-new-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D05-new-010） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6015 示例：帧长 23 B、CRC16=0x45CF、RSSI -60 dBm、退避 1 s、输入约 735 token/输出约 375 token（示例单价折算 USD 0.00067） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-010 的版本、链接与复查周期 |

## 具体事实（10 项）（D05-new-010）

- **事实 1：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D05-new-010）
- **事实 2：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-new-010）
- **事实 3：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D05-new-010）
- **事实 4：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-new-010）
- **事实 5：** wifi_err_reason_t 定义 201 WIFI_REASON_NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT 与 15 4WAY_HANDSHAKE_TIMEOUT。（D05-new-010）
- **事实 6：** 修复前必须先复现失败并保存日志，修复后在同一环境跑同一用例确认由失败变通过。（D05-new-010）
- **事实 7：** 改动遵循最小化：只改根因相关代码，不顺手重构无关模块，diff 可逐行解释。（D05-new-010）
- **事实 8：** 回归用例应加入自动化测试/CI，覆盖原始故障与至少两个相邻边界。（D05-new-010）
- **事实 9：** 验证通过需同时检查错误计数、内存/句柄、功耗或延迟等非功能指标未退化。（D05-new-010）
- **事实 10：** 种子 6015 示例：帧长 23 B、CRC16=0x45CF、RSSI -60 dBm、退避 1 s、输入约 735 token/输出约 375 token（示例单价折算 USD 0.00067）（D05-new-010）

## 适用场景与风险边界：AI 辅助调试——Wi-Fi STA…（D05-new-010）

页面 D05-new-010 面向需要交付结果的读者：核心是 Wi-Fi STA/AP 配网与断连的修复验证与回归防复发，参数按 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 核对，种子 6015 示例：帧长 23 B、CRC16=0x45CF、RSSI -60 dBm、退避 1 s、输入约 735 token/输出约 375 token（示例单价折算 USD 0.00067）。（记录 S6015-4755/1） 关键参数包括 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，寄存器/协议字段涉及 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S6015-4755/2）

现场核对项（D05-new-010）：只验证成功路径不跑回归；改了配置未同步文档；临时绕过未登记导致复发，同时保留 S6015-4755 的原始输出。具体到 D05-new-010：实施最小修复，逐行审查 diff 与副作用。在 D05-new-010 的核查（编号 S6015-4755）中，记录根因、修复与复查日期，更新知识库与检查清单。

面向 Wi-Fi STA/AP 配网与断连的交叉验证：ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect（补充：见「AI 辅助调试——Wi-Fi STA/AP 配网与断连×修复验证与回归防复发」）。（D05-new-010），与 S6015-4755 对应的日志/抓包时间窗一并归档（D05-new-010）。从 Wi-Fi STA/AP 配网与断连的观测点出发，2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz（补充：见「AI 辅助调试——Wi-Fi STA/AP 配网与断连×修复验证与回归防复发」）。（D05-new-010）；D05-new-010 的复跑结果记入 S6015-4755。示例值核对行（D05-new-010 / S6015-4755）：23 B、CRC16=0x45CF、-60 dBm、退避 1 s、token 735/375、费用 USD 0.00067。

事实依据来自 ESP-IDF ESP32-S3 Wi-Fi 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…（补充：见「AI 辅助调试——Wi-Fi STA/AP 配网与断连×修复验证与回归防复发」）。（记录 S6015-4755/3） 记录 D05-new-010 的下一步：按 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并保存输出；若仍失败，把目标 AP 仅 5 GHz 或信道不在 1–13 范围写成最小反例。（记录 S6015-4755/4）

记录 D05-new-010 的关键前提：wifi_err_reason_t 定义 201 WIFI_REASON_NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT 与 15 4WAY_HANDSHAKE_TIMEOUT。（D05-new-010）；对应 S6015-4755 的证据文件。面向 Wi-Fi STA/AP 配网与断连，改动遵循最小化：只改根因相关代码，不顺手重构无关模块，diff 可逐行解释。（D05-new-010）；若偏差超阈值，按 D05-new-010 的步骤回退（S6015-4755）。对 D05-new-010 而言，验证通过需同时检查错误计数、内存/句柄、功耗或延迟等非功能指标未退化。（D05-new-010），这是后续判定与回归的依据（S6015-4755）。本页 S6015-4755 复算样例：0x45CF（CRC16）、23 B 载荷、-60 dBm、1 s、735/375 token、USD 0.00067，记录于 D05-new-010。

本页 D05-new-010 的讨论边界限定在 Wi-Fi STA/AP 配网与断连：不做无关 refactor，只围绕修复验证与回归防复发收集可验证证据，种子 6015 示例：帧长 23 B、CRC16=0x45CF、RSSI -60 dBm、退避 1 s、输入约 735 token/输出约 375 token（示例单价折算 USD 0.00067）。（记录 S6015-4755/5） 示例值核对行（D05-new-010 / S6015-4755）：23 B、CRC16=0x45CF、-60 dBm、退避 1 s、token 735/375、费用 USD 0.00067。完成后把本页 D05-new-010 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S6015-4755/6）

在 D05-new-010 的证据表中补一行：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE（编号 S6015-4755）。面向 Wi-Fi STA/AP 配网与断连，认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认）；若偏差超阈值，按 D05-new-010 的步骤回退（S6015-4755）。本页证据要求写明：典型故障现象：sta 反复 disconnect reason=201/202，并据此记录 S6015-4755。

## 落地步骤要点（8 条）（D05-new-010）

1. **范围与完成定义。** 处理「AI 辅助调试——Wi-Fi STA/AP 配网与断连×修复验证与回归防复发」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「保存修复前失败日志与基线指标。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D05-new-010：对象 Wi-Fi STA/AP 配网与断连，方法修复验证与回归防复发，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本、章节与本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 fix-regression-wifi-provision，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 6015 示例：帧长 23 B、CRC16=0x45CF、RSSI -60 dBm、退避 1 s、输入约 735 token/输出约 375 token（示例单价折算 USD 0.00067）。
3. **事实参数与口径。** 参数与寄存器以 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 为准，写清单位、位宽与条件（如 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-010：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-010：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖保存修复前失败日志与基线指标。与异常路径；保留 `idf.py set-target esp32s3 && idf.py menuconfig` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-new-010）：保存修复前失败日志与基线指标。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-new-010）：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-new-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-010）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-new-010）

以下命令按 Wi-Fi STA/AP 配网与断连与修复验证与回归防复发的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-010）（补充：见「AI 辅助调试——Wi-Fi STA/AP 配网与断连×修复验证与回归防复发」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
wpa_supplicant -Dnl80211 -iwlan0 -c /etc/wpa_supplicant.conf -d
# 修复验证与回归防复发 记录：保存修复前失败日志与基线指标。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 6015 示例：帧长 23 B、CRC16=0x45CF、RSSI -60 dBm、退避 1 s、输入约 735 token/输出约 375 token（示例单价折算 USD 0.00067）
sha256sum evidence_D05-new-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-010）

```text
# 观测点：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器
# 假设 1：目标 AP 仅 5 GHz 或信道不在 1–13 范围
# 假设 2：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）
# 预期日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1
# 注入/回退：关闭 AP 电源 → 采集证据 → 恢复环境
# 判定：10 次上电自动重连 ≥9 次成功且 <15 s
# 方法要点：保存修复前失败日志与基线指标。；实施最小修复，逐行审查 diff 与副作用。
```

## 记录与判定表（D05-new-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「AI 辅助调试——Wi-Fi STA/AP…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「AI 辅助调试——Wi-Fi STA/AP…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「AI 辅助调试——Wi-Fi STA/AP…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「AI 辅助调试——Wi-Fi STA/AP…」核对：保存修复前失败日志与基线指标。| 是否满足「保存修复前失败日志与基线指标。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-new-010） |
| 检查维度 5 | 「AI 辅助调试——Wi-Fi STA/AP…」核对：实施最小修复，逐行审查 diff 与副作用。| 是否满足「实施最小修复，逐行审查 diff 与副作用。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-new-010） |

## 时间窗口与预算（D05-new-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 735 token / 输出约 375 token | 按示例单价折算 USD 0.00067；种子 6015 示例：帧长 23 B、CRC16=0x45CF、RSSI -60 dBm、退避 1 s、输入约 735 token/输出约 375 token（示例单价折算 USD 0.00067） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -60 dBm，帧长 23 B，CRC16=0x45CF | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-new-010）

- **误区 1：** 把「目标 AP 仅 5 GHz 或信道不在 1–13 范围」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-010）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-new-010）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D05-new-010）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D05-new-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性），必须保留失败输出与 diff（D05-new-010）。纠正：只验证成功路径不跑回归；改了配置未同步文档；临时绕过未登记导致复发（记录 D05-new-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6015 示例：帧长 23 B、CRC16=0x45CF、RSSI -60 dBm、退避 1 s、输入约 735 token/输出约 375 token（示例单价折算 USD 0.00067） 仅作口径说明，上板需仪器与环境记录（D05-new-010）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D05-new-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-010）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-new-010）。

## 核对清单（D05-new-010）

- [ ] 保存修复前失败日志与基线指标。（D05-new-010）
- [ ] 实施最小修复，逐行审查 diff 与副作用。（D05-new-010）
- [ ] 运行复现脚本 + 回归套件 + 压力/弱网测试。（D05-new-010）
- [ ] 记录根因、修复与复查日期，更新知识库与检查清单。（D05-new-010）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D05-new-010）
- [ ] 日志无 reason 201/202 连续刷屏（D05-new-010）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-010）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D05-new-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-010）

## 关联页面（D05-new-010）

- 配套深化页：[r05-deepen-010-fix-regression-wifi-provision-handoff.md](r05-deepen-010-fix-regression-wifi-provision-handoff.md)
- 同模块关联：[r05-100-fix-regression-at-uart.md](r05-100-fix-regression-at-uart.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-new-010）

以下来源用于「AI 辅助调试——Wi-Fi STA/AP…」 口径核对（记录 D05-new-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-010）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-010）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-010）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-010）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-010）

---

**上一篇**：[寄存器/配置差异对比：Wi-Fi STA/AP 配网与断连场景的操作与验收](./r05-009-register-diff-wifi-provision.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT/GAP 连接与通知最小可复现构建：证据、命令与回归](./r05-011-min-repro-ble-gatt.md)
