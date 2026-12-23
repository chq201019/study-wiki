---
title: "深化：Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战」补充 Wi-Fi STA/AP 配网与断连的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-001-min-repro-wifi-provision.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发

「深化：Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-001）。本页按最小可复现构建组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志（补充：见「深化：Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发」）。」，核验日期 2026-12-16；算例口径种子 5155 示例：帧长 123 B、CRC16=0x7733、RSSI -80 dBm、退避 1 s、输入约 1275 token/输出约 475 token（示例单价折算 USD 0.000953）。

## 对象、参数与验收锚点：深化：Wi-Fi STA/AP…（D05-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D05-deepen-001 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战」补充 Wi-Fi STA/AP 配网与断连的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-001 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D05-deepen-001 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D05-deepen-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D05-deepen-001 |
| 验收指标 | 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。· 记录 D05-deepen-001 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D05-deepen-001 |

## 关键字段与命令速查表：深化：Wi-Fi STA/AP…（D05-deepen-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D05-deepen-001） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5155 示例：帧长 123 B、CRC16=0x7733、RSSI -80 dBm、退避 1 s、输入约 1275 token/输出约 475 token（示例单价折算 USD 0.000953） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-001 的版本、链接与复查周期 |

## 具体事实（10 项）（D05-deepen-001）

- **事实 1：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D05-deepen-001）
- **事实 2：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-deepen-001）
- **事实 3：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D05-deepen-001）
- **事实 4：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-deepen-001）
- **事实 5：** wifi_err_reason_t 定义 201 WIFI_REASON_NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT 与 15 4WAY_HANDSHAKE_TIMEOUT。（D05-deepen-001）
- **事实 6：** 最小复现应同时固定硬件版本、固件 commit、SDK 版本、配置项、网络环境与输入数据五要素。（D05-deepen-001）
- **事实 7：** 把复现步骤压缩成单条可执行命令或脚本，任何人工前置步骤都会降低复现率。（D05-deepen-001）
- **事实 8：** 一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-deepen-001）
- **事实 9：** 记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-deepen-001）
- **事实 10：** 种子 5155 示例：帧长 123 B、CRC16=0x7733、RSSI -80 dBm、退避 1 s、输入约 1275 token/输出约 475 token（示例单价折算 USD 0.000953）（D05-deepen-001）

## 对象拆解与边界：深化：Wi-Fi STA/AP…（D05-deepen-001）

本页 D05-deepen-001 处理「深化：Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战——MCP…」，对象锁定为 Wi-Fi STA/AP 配网与断连，方法以最小可复现构建为主线，先固定种子 5155 示例：帧长 123 B、CRC16=0x7733、RSSI -80 dBm、退避 1 s、输入约 1275 token/输出约 475 token（示例单价折算 USD 0.000953）。（记录 S5155-7770/1） 如果 ESP-IDF ESP32-S3 Wi-Fi 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S5155-7770/2）

将 WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置（补充：见「深化：Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发」）。（D05-deepen-001） 列为 D05-deepen-001 的必填证据（编号 S5155-7770）。在 D05-deepen-001 的核查（编号 S5155-7770）中，最小复现应同时固定硬件版本、固件 commit、SDK 版本、配置项、网络环境与输入数据五要素。（D05-deepen-001）。具体到 D05-deepen-001：一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-deepen-001）。

面向 Wi-Fi STA/AP 配网与断连，记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-deepen-001）；若偏差超阈值，按 D05-deepen-001 的步骤回退（S5155-7770）。从风险控制角度，SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE；在 D05-deepen-001 中把它写成失败注入或回归用例（S5155-7770）。本页 D05-deepen-001 的种子算例（S5155-7770）：帧长 123 B、CRC16=0x7733、RSSI -80 dBm、退避 1 s、输入约 1275 token/输出约 475 token（USD 0.000953）。

把正常与异常现象都转为可判定条目，并保存到 Wi-Fi STA/AP 配网与断连的证据目录；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…（补充：见「深化：Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发」）。（记录 S5155-7770/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 Wi-Fi STA/AP 配网与断连故障先读本页清单避免重复踩坑。（记录 S5155-7770/4）

现场记录要点：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认）；填写时附上 D05-deepen-001 与编号 S5155-7770。针对最小可复现构建的落地：典型故障现象：sta 反复 disconnect reason=201/202；把 D05-deepen-001 的判定结果写入 S5155-7770。现场核对项（D05-deepen-001）：典型故障现象：隐藏 SSID/中文 SSID 配网失败，同时保留 S5155-7770 的原始输出。对 D05-deepen-001 的预算口径（S5155-7770）：输入 1275 token、输出 475 token、折算 USD 0.000953；伴随 0x7733/123 B/-80 dBm/1 s 的复算参数。

面向 Wi-Fi STA/AP 配网与断连的「深化：Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战——MCP…」（D05-deepen-001）：先列最小可复现构建的输入/输出与判定阈值，再运行 `idf.py set-target esp32s3 && idf.py menuconfig` 对照结果。（记录 S5155-7770/5） 编号 S5155-7770（D05-deepen-001）的算例条件：CRC16=0x7733，帧长 123 B，信号 -80 dBm，重试退避 1 s，预算 1275+475 token（USD 0.000953）。本页算例/预算口径：种子 5155 示例：帧长 123 B、CRC16=0x7733、RSSI -80 dBm、退避 1 s、输入约 1275 token/输出约 475 token（示例单价折算 USD 0.000953）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S5155-7770/6）

具体到 D05-deepen-001：日志样例：I (1567) wifi:state: assoc -> run (0x0)。针对最小可复现构建的落地：目标 AP 仅 5 GHz 或信道不在 1–13 范围；把 D05-deepen-001 的判定结果写入 S5155-7770。把以下内容写入 D05-deepen-001 的复现记录：握手兼容性或信号弱导致 reason 15/204（S5155-7770）。

## 关键结论与口径（8 条）（D05-deepen-001）

1. **范围与完成定义。** 处理「深化：Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战——MCP…」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D05-deepen-001：对象 Wi-Fi STA/AP 配网与断连，方法最小可复现构建，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。本页输入标识 min-repro-wifi-provision-mcp-perm，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 5155 示例：帧长 123 B、CRC16=0x7733、RSSI -80 dBm、退避 1 s、输入约 1275 token/输出约 475 token（示例单价折算 USD 0.000953）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 5155 示例：帧长 123 B、CRC16=0x7733、RSSI -80 dBm、退避 1 s、输入约 1275 token/输出约 475 token（示例单价折算 USD 0.000953） 仅用于说明计算口径。核验口径 D05-deepen-001：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py set-target esp32s3 && idf.py menuconfig` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-deepen-001：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-deepen-001）：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。两者都应写成反例/失败注入并加入回归集。反例记录（D05-deepen-001）：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-deepen-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-001）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D05-deepen-001）

以下命令按 Wi-Fi STA/AP 配网与断连与最小可复现构建的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-001）（补充：见「深化：Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
wpa_supplicant -Dnl80211 -iwlan0 -c /etc/wpa_supplicant.conf -d
# 最小可复现构建 记录：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 5155 示例：帧长 123 B、CRC16=0x7733、RSSI -80 dBm、退避 1 s、输入约 1275 token/输出约 475 token（示例单价折算 USD 0.000953）
sha256sum evidence_D05-deepen-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-001）

```text
# 观测点：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器
# 假设 1：目标 AP 仅 5 GHz 或信道不在 1–13 范围
# 假设 2：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）
# 预期日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1
# 注入/回退：关闭 AP 电源 → 采集证据 → 恢复环境
# 判定：10 次上电自动重连 ≥9 次成功且 <15 s
# 方法要点：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。
```

## 证据与判定表（D05-deepen-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wi-Fi STA/AP 配网与断连的最小可复…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Wi-Fi STA/AP 配网与断连的最小可复…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Wi-Fi STA/AP 配网与断连的最小可复…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Wi-Fi STA/AP 配网与断连的最小可复…」核对：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。| 是否满足「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-deepen-001） |
| 检查维度 5 | 「深化：Wi-Fi STA/AP 配网与断连的最小可复…」核对：写 run.sh：烧录指定 commit → 按固定顺序上电 →… | 是否满足「写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 →… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-deepen-001） |

## 预算与权限边界表（D05-deepen-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1275 token / 输出约 475 token | 按示例单价折算 USD 0.000953；种子 5155 示例：帧长 123 B、CRC16=0x7733、RSSI -80 dBm、退避 1 s、输入约 1275 token/输出约 475 token（示例单价折算 USD 0.000953） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -80 dBm，帧长 123 B，CRC16=0x7733 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D05-deepen-001）

- **误区 1：** 把「目标 AP 仅 5 GHz 或信道不在 1–13 范围」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-001）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-deepen-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D05-deepen-001）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D05-deepen-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性），必须保留失败输出与 diff（D05-deepen-001）。纠正：复现依赖手工步骤或特定手机/路由器环境，换人即失效（记录 D05-deepen-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5155 示例：帧长 123 B、CRC16=0x7733、RSSI -80 dBm、退避 1 s、输入约 1275 token/输出约 475 token（示例单价折算 USD 0.000953） 仅作口径说明，上板需仪器与环境记录（D05-deepen-001）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D05-deepen-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-001）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-deepen-001）。

## 交付前自查（D05-deepen-001）

- [ ] 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。（D05-deepen-001）
- [ ] 写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。（D05-deepen-001）
- [ ] 连续运行 ≥10 次统计复现率，低于 80% 时继续收敛变量。（D05-deepen-001）
- [ ] 把最小复现目录、hex/elf 校验和与网络拓扑图归档到证据目录。（D05-deepen-001）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D05-deepen-001）
- [ ] 日志无 reason 201/202 连续刷屏（D05-deepen-001）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-001）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D05-deepen-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-001）

## 相关条目（D05-deepen-001）

- 基础页：[r05-001-min-repro-wifi-provision.md](r05-001-min-repro-wifi-provision.md)
- 同模块关联：[r05-deepen-057-instrument-capture-lwip-tcp-automation.md](r05-deepen-057-instrument-capture-lwip-tcp-automation.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-deepen-001）

以下来源用于「深化：Wi-Fi STA/AP 配网与断连的最小可复现构建：AI…」 口径核对（记录 D05-deepen-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-001）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-001）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-001）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-001）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-001）

---

**上一篇**：[联网任务 HardFault/竞态/栈溢出：修复验证与回归防复发排错手册](./r05-110-fix-regression-rtos-net-crash.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册——模型路由、上下文窗口与](./r05-deepen-002-logs-breakpoints-wifi-provision-routing-context.md)
