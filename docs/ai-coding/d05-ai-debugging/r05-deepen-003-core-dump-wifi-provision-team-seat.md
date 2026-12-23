---
title: "深化：Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」补充 Wi-Fi STA/AP 配网与断连的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-003-core-dump-wifi-provision.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收——团队席位、成本与退出迁移

「深化：Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-003）。本页按 Core Dump 与回溯分析组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（补充：见「深化：Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收——团队席位、成本与退出迁移」）。」，核验日期 2026-12-16；算例口径种子 5349 示例：帧长 77 B、CRC16=0xAF55、RSSI -54 dBm、退避 16 s、输入约 1469 token/输出约 189 token（示例单价折算 USD 0.000668）。

## 场景事实卡：深化：Core Dump 与回溯分析…（D05-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D05-deepen-003 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」补充 Wi-Fi STA/AP 配网与断连的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-003 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D05-deepen-003 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D05-deepen-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D05-deepen-003 |
| 验收指标 | 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。· 记录 D05-deepen-003 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D05-deepen-003 |

## 故障现象与参数对照：深化：Core Dump 与回溯分析…（D05-deepen-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D05-deepen-003） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5349 示例：帧长 77 B、CRC16=0xAF55、RSSI -54 dBm、退避 16 s、输入约 1469 token/输出约 189 token（示例单价折算 USD 0.000668） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-003 的版本、链接与复查周期 |

## 可核验事实清单（D05-deepen-003）

- **事实 1：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D05-deepen-003）
- **事实 2：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-deepen-003）
- **事实 3：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D05-deepen-003）
- **事实 4：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-deepen-003）
- **事实 5：** wifi_err_reason_t 定义 201 WIFI_REASON_NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT 与 15 4WAY_HANDSHAKE_TIMEOUT。（D05-deepen-003）
- **事实 6：** ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-deepen-003）
- **事实 7：** espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-deepen-003）
- **事实 8：** Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-deepen-003）
- **事实 9：** addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-deepen-003）
- **事实 10：** 种子 5349 示例：帧长 77 B、CRC16=0xAF55、RSSI -54 dBm、退避 16 s、输入约 1469 token/输出约 189 token（示例单价折算 USD 0.000668）（D05-deepen-003）

## 工程边界与上下文：深化：Core Dump 与回溯分析…（D05-deepen-003）

页面 D05-deepen-003 以 Wi-Fi STA/AP 配网与断连为中心，不做范围外改动；主线 Core Dump 与回溯分析，种子 5349 示例：帧长 77 B、CRC16=0xAF55、RSSI -54 dBm、退避 16 s、输入约 1469 token/输出约 189 token（示例单价折算 USD 0.000668）。（记录 S5349-6821/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S5349-6821/2）

记录 D05-deepen-003 的关键前提：ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-deepen-003）；对应 S5349-6821 的证据文件。具体到 D05-deepen-003：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-deepen-003）。在 D05-deepen-003 的核查（编号 S5349-6821）中，ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-deepen-003）。

从风险控制角度，espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯（补充：见「深化：Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收——团队席位、成本与退出迁移」）。（D05-deepen-003）；在 D05-deepen-003 中把它写成失败注入或回归用例（S5349-6821）。从 Wi-Fi STA/AP 配网与断连的观测点出发，addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-deepen-003）；D05-deepen-003 的复跑结果记入 S5349-6821。对 D05-deepen-003 的预算口径（S5349-6821）：输入 1469 token、输出 189 token、折算 USD 0.000668；伴随 0xAF55/77 B/-54 dBm/16 s 的复算参数。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF ESP32-S3 Wi-Fi 文档的版本与访问日期（补充：见「深化：Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收——团队席位、成本与退出迁移」）。（记录 S5349-6821/3） 验收以「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「深化：Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收——团队席位、成本与退出迁移」）。（记录 S5349-6821/4）

本页证据要求写明：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE，并据此记录 S5349-6821。在 Wi-Fi STA/AP 配网与断连任务里，认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认），随后用 D05-deepen-003/S5349-6821 的记录对照预期。现场记录要点：典型故障现象：sta 反复 disconnect reason=201/202；填写时附上 D05-deepen-003 与编号 S5349-6821。示例值核对行（D05-deepen-003 / S5349-6821）：77 B、CRC16=0xAF55、-54 dBm、退避 16 s、token 1469/189、费用 USD 0.000668。

阅读「深化：Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收——团队席位…」（D05-deepen-003）前先确认 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按 Core Dump 与回溯分析收集证据并运行 `idf.py set-target esp32s3 && idf.py menuconfig`。（记录 S5349-6821/5） 记录 D05-deepen-003/S5349-6821 的示例参数：77 B 帧、0xAF55 校验、-54 dBm、16 s 退避、1469/189 token（USD 0.000668）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收——团队席位、成本与退出迁移」）。（记录 S5349-6821/6）

在 D05-deepen-003 的证据表中补一行：典型故障现象：隐藏 SSID/中文 SSID 配网失败（编号 S5349-6821）。结合 Core Dump 与回溯分析，日志样例：I (1567) wifi:state: assoc -> run (0x0)；若与预期不符，按 S5349-6821 回到原始证据定位（D05-deepen-003）。对 D05-deepen-003 而言，目标 AP 仅 5 GHz 或信道不在 1–13 范围，这是后续判定与回归的依据（S5349-6821）。

## 关键结论与口径（8 条）（D05-deepen-003）

1. **范围与完成定义。** 处理「深化：Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收——团队席位…」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D05-deepen-003：对象 Wi-Fi STA/AP 配网与断连，方法 Core Dump 与回溯分析，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 core-dump-wifi-provision-team-seat，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 5349 示例：帧长 77 B、CRC16=0xAF55、RSSI -54 dBm、退避 16 s、输入约 1469 token/输出约 189 token（示例单价折算 USD 0.000668）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 5349 示例：帧长 77 B、CRC16=0xAF55、RSSI -54 dBm、退避 16 s、输入约 1469 token/输出约 189 token（示例单价折算 USD 0.000668） 仅用于说明计算口径。核验口径 D05-deepen-003：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py set-target esp32s3 && idf.py menuconfig` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-deepen-003：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-deepen-003）：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-003）：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 5349 示例：帧长 77 B、CRC16=0xAF55、RSSI -54 dBm、退避 16 s、输入约 1469 token/输出约 189 token（示例单价折算 USD 0.000668） 记录。边界记录（D05-deepen-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-deepen-003）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-deepen-003）

以下命令按 Wi-Fi STA/AP 配网与断连与 Core Dump 与回溯分析的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-003）（补充：见「深化：Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收——团队席位、成本与退出迁移」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
wpa_supplicant -Dnl80211 -iwlan0 -c /etc/wpa_supplicant.conf -d
# Core Dump 与回溯分析 记录：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 5349 示例：帧长 77 B、CRC16=0xAF55、RSSI -54 dBm、退避 16 s、输入约 1469 token/输出约 189 token（示例单价折算 USD 0.000668）
sha256sum evidence_D05-deepen-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-003）

```text
# 观测点：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器
# 假设 1：目标 AP 仅 5 GHz 或信道不在 1–13 范围
# 假设 2：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）
# 预期日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1
# 注入/回退：关闭 AP 电源 → 采集证据 → 恢复环境
# 判定：10 次上电自动重连 ≥9 次成功且 <15 s
# 方法要点：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。
```

## 判定矩阵与证据（D05-deepen-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Core Dump 与回溯分析：Wi-Fi…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Core Dump 与回溯分析：Wi-Fi…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Core Dump 与回溯分析：Wi-Fi…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Core Dump 与回溯分析：Wi-Fi…」核对：复现故障并保存完整日志与 coredump（flash 读取或… | 是否满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-deepen-003） |
| 检查维度 5 | 「深化：Core Dump 与回溯分析：Wi-Fi…」核对：确认 ELF 与固件版本哈希一致，运行 espcoredump… | 是否满足「确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-deepen-003） |

## token/重试预算表（D05-deepen-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1469 token / 输出约 189 token | 按示例单价折算 USD 0.000668；种子 5349 示例：帧长 77 B、CRC16=0xAF55、RSSI -54 dBm、退避 16 s、输入约 1469 token/输出约 189 token（示例单价折算 USD 0.000668） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -54 dBm，帧长 77 B，CRC16=0xAF55 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-deepen-003）

- **误区 1：** 把「目标 AP 仅 5 GHz 或信道不在 1–13 范围」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-003）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-deepen-003）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D05-deepen-003）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D05-deepen-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性），必须保留失败输出与 diff（D05-deepen-003）。纠正：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（记录 D05-deepen-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5349 示例：帧长 77 B、CRC16=0xAF55、RSSI -54 dBm、退避 16 s、输入约 1469 token/输出约 189 token（示例单价折算 USD 0.000668） 仅作口径说明，上板需仪器与环境记录（D05-deepen-003）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D05-deepen-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-003）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-deepen-003）。

## 签字前检查（D05-deepen-003）

- [ ] 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。（D05-deepen-003）
- [ ] 确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。（D05-deepen-003）
- [ ] 检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问。（D05-deepen-003）
- [ ] 修复后用同一压力用例回归并确认不再产生新的 coredump。（D05-deepen-003）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D05-deepen-003）
- [ ] 日志无 reason 201/202 连续刷屏（D05-deepen-003）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-003）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D05-deepen-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-003）

## 延伸阅读（D05-deepen-003）

- 基础页：[r05-003-core-dump-wifi-provision.md](r05-003-core-dump-wifi-provision.md)
- 同模块关联：[r05-deepen-063-core-dump-packet-capture-team-seat.md](r05-deepen-063-core-dump-packet-capture-team-seat.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-deepen-003）

以下来源用于「深化：Core Dump 与回溯分析：Wi-Fi STA/AP…」 口径核对（记录 D05-deepen-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-003）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-003）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-003）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-003）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-003）

---

**上一篇**：[Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册——模型路由、上下文窗口与](./r05-deepen-002-logs-breakpoints-wifi-provision-routing-context.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位—](./r05-deepen-004-git-bisect-wifi-provision-audit-license.md)
