---
title: "Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收"
description: "Wi-Fi STA/AP 配网与断连场景下的Core Dump 与回溯分析：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收

「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-003）。本页按 Core Dump 与回溯分析组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（补充：见「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」）。」，核验日期 2026-12-16；算例口径种子 5336 示例：帧长 64 B、CRC16=0x8158、RSSI -41 dBm、退避 2 s、输入约 1456 token/输出约 176 token（示例单价折算 USD 0.000648）。

## 场景事实卡：Core Dump 与回溯分析…（D05-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D05-new-003 |
| 主题焦点 | Wi-Fi STA/AP 配网与断连场景下的Core Dump 与回溯分析：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-003 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D05-new-003 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D05-new-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D05-new-003 |
| 验收指标 | 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。· 记录 D05-new-003 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D05-new-003 |

## 关键字段与命令速查表：Core Dump 与回溯分析：Wi-Fi…（D05-new-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D05-new-003） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5336 示例：帧长 64 B、CRC16=0x8158、RSSI -41 dBm、退避 2 s、输入约 1456 token/输出约 176 token（示例单价折算 USD 0.000648） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-003 的版本、链接与复查周期 |

## 数据与来源事实（D05-new-003）

- **事实 1：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D05-new-003）
- **事实 2：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-new-003）
- **事实 3：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D05-new-003）
- **事实 4：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-new-003）
- **事实 5：** wifi_err_reason_t 定义 201 WIFI_REASON_NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT 与 15 4WAY_HANDSHAKE_TIMEOUT。（D05-new-003）
- **事实 6：** ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-new-003）
- **事实 7：** espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-new-003）
- **事实 8：** Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-new-003）
- **事实 9：** addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-new-003）
- **事实 10：** 种子 5336 示例：帧长 64 B、CRC16=0x8158、RSSI -41 dBm、退避 2 s、输入约 1456 token/输出约 176 token（示例单价折算 USD 0.000648）（D05-new-003）

## 场景拆解与适用边界：Core Dump 与回溯分析…（D05-new-003）

本页 D05-new-003 处理「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」，对象锁定为 Wi-Fi STA/AP 配网与断连，方法以 Core Dump 与回溯分析为主线，先固定种子 5336 示例：帧长 64 B、CRC16=0x8158、RSSI -41 dBm、退避 2 s、输入约 1456 token/输出约 176 token（示例单价折算 USD 0.000648）。（记录 S5336-1093/1） 事实依据来自 ESP-IDF ESP32-S3 Wi-Fi 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…。（记录 S5336-1093/2）

将典型故障现象：隐藏 SSID/中文 SSID 配网失败列为 D05-new-003 的必填证据（编号 S5336-1093）。本页证据要求写明：日志样例：I (1567) wifi:state: assoc -> run (0x0)，并据此记录 S5336-1093。将目标 AP 仅 5 GHz 或信道不在 1–13 范围列为 D05-new-003 的必填证据（编号 S5336-1093）。

另一条可核验信息：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）；它决定 Wi-Fi STA/AP 配网与断连的排错顺序与回退点（D05-new-003 / S5336-1093）（补充：见「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」）。针对 Core Dump 与回溯分析的落地：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单；把 D05-new-003 的判定结果写入 S5336-1093。记录 D05-new-003/S5336-1093 的示例参数：64 B 帧、0x8158 校验、-41 dBm、2 s 退避、1456/176 token（USD 0.000648）（补充：见「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」）。

每条结论都对应 ESP-IDF ESP32-S3 Wi-Fi 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D05-new-003）（补充：见「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」）。（记录 S5336-1093/3） 验收以「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」）。（记录 S5336-1093/4）

围绕 D05-new-003，确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯；该条对应记录编号 S5336-1093。面向 Wi-Fi STA/AP 配网与断连的交叉验证：修复后用同一压力用例回归并确认不再产生新的 coredump，与 S5336-1093 对应的日志/抓包时间窗一并归档（D05-new-003）。工作底稿里应保留这一条：ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号（补充：见「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」）。（D05-new-003）（D05-new-003 / S5336-1093）。记录 D05-new-003/S5336-1093 的示例参数：64 B 帧、0x8158 校验、-41 dBm、2 s 退避、1456/176 token（USD 0.000648）（补充：见「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」）。

本页 D05-new-003 的讨论边界限定在 Wi-Fi STA/AP 配网与断连：不做无关 refactor，只围绕 Core Dump 与回溯分析收集可验证证据，种子 5336 示例：帧长 64 B、CRC16=0x8158、RSSI -41 dBm、退避 2 s、输入约 1456 token/输出约 176 token（示例单价折算 USD 0.000648）。（记录 S5336-1093/5） 对 D05-new-003 的预算口径（S5336-1093）：输入 1456 token、输出 176 token、折算 USD 0.000648；伴随 0x8158/64 B/-41 dBm/2 s 的复算参数。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」）。（记录 S5336-1093/6）

复核 D05-new-003 时逐字确认：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-new-003）（S5336-1093）。结合 Core Dump 与回溯分析，ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-new-003）；若与预期不符，按 S5336-1093 回到原始证据定位（D05-new-003）。检查 D05-new-003 时不要漏掉：Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-new-003）；把它对应到编号 S5336-1093 的命令输出。

## 落地步骤要点（8 条）（D05-new-003）

1. **范围与完成定义。** 「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法 Core Dump 与回溯分析，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-003：对象 Wi-Fi STA/AP 配网与断连，方法 Core Dump 与回溯分析，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。本页输入标识 core-dump-wifi-provision，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 5336 示例：帧长 64 B、CRC16=0x8158、RSSI -41 dBm、退避 2 s、输入约 1456 token/输出约 176 token（示例单价折算 USD 0.000648）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF ESP32-S3 Wi-Fi 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-new-003：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-003：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-003）：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。两者都应写成反例/失败注入并加入回归集。反例记录（D05-new-003）：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-new-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-new-003）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-new-003）

以下命令按 Wi-Fi STA/AP 配网与断连与 Core Dump 与回溯分析的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-003）（补充：见「Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
wpa_supplicant -Dnl80211 -iwlan0 -c /etc/wpa_supplicant.conf -d
# Core Dump 与回溯分析 记录：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 5336 示例：帧长 64 B、CRC16=0x8158、RSSI -41 dBm、退避 2 s、输入约 1456 token/输出约 176 token（示例单价折算 USD 0.000648）
sha256sum evidence_D05-new-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-003）

```text
# 观测点：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器
# 假设 1：目标 AP 仅 5 GHz 或信道不在 1–13 范围
# 假设 2：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）
# 预期日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1
# 注入/回退：关闭 AP 电源 → 采集证据 → 恢复环境
# 判定：10 次上电自动重连 ≥9 次成功且 <15 s
# 方法要点：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。
```

## 核对、判定与证据矩阵（D05-new-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Core Dump 与回溯分析：Wi-Fi STA…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「Core Dump 与回溯分析：Wi-Fi STA…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「Core Dump 与回溯分析：Wi-Fi STA…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「Core Dump 与回溯分析：Wi-Fi STA…」核对：复现故障并保存完整日志与 coredump（flash 读取或… | 是否满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-new-003） |
| 检查维度 5 | 「Core Dump 与回溯分析：Wi-Fi STA…」核对：确认 ELF 与固件版本哈希一致，运行 espcoredump… | 是否满足「确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-new-003） |

## 成本与时间口径（D05-new-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1456 token / 输出约 176 token | 按示例单价折算 USD 0.000648；种子 5336 示例：帧长 64 B、CRC16=0x8158、RSSI -41 dBm、退避 2 s、输入约 1456 token/输出约 176 token（示例单价折算 USD 0.000648） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -41 dBm，帧长 64 B，CRC16=0x8158 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-new-003）

- **误区 1：** 把「目标 AP 仅 5 GHz 或信道不在 1–13 范围」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-003）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-new-003）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D05-new-003）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D05-new-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性），必须保留失败输出与 diff（D05-new-003）。纠正：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（记录 D05-new-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5336 示例：帧长 64 B、CRC16=0x8158、RSSI -41 dBm、退避 2 s、输入约 1456 token/输出约 176 token（示例单价折算 USD 0.000648） 仅作口径说明，上板需仪器与环境记录（D05-new-003）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D05-new-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-003）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-new-003）。

## 验收核对表（D05-new-003）

- [ ] 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。（D05-new-003）
- [ ] 确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。（D05-new-003）
- [ ] 检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问。（D05-new-003）
- [ ] 修复后用同一压力用例回归并确认不再产生新的 coredump。（D05-new-003）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D05-new-003）
- [ ] 日志无 reason 201/202 连续刷屏（D05-new-003）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-003）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D05-new-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-003）

## 参考与互链（D05-new-003）

- 配套深化页：[r05-deepen-003-core-dump-wifi-provision-team-seat.md](r05-deepen-003-core-dump-wifi-provision-team-seat.md)
- 同模块关联：[r05-079-register-diff-eth-phy.md](r05-079-register-diff-eth-phy.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-new-003）

以下来源用于「Core Dump 与回溯分析：Wi-Fi STA/AP…」 口径核对（记录 D05-new-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）

---

**上一篇**：[Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册](./r05-002-logs-breakpoints-wifi-provision.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位](./r05-004-git-bisect-wifi-provision.md)
