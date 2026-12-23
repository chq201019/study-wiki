---
title: "Wi-Fi STA/AP 配网与断连：故障注入与边界复现排错手册"
description: "Wi-Fi STA/AP 配网与断连场景下的故障注入与边界复现：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# Wi-Fi STA/AP 配网与断连：故障注入与边界复现排错手册

「Wi-Fi STA/AP 配网与断连：故障注入与边界复现排错手册」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-008）。本页按故障注入与边界复现组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「定义注入矩阵：故障类型 × 强度 × 注入时刻（补充：见「Wi-Fi STA/AP 配网与断连：故障注入与边界复现排错手册」）。」，核验日期 2026-12-16；算例口径种子 5821 示例：帧长 69 B、CRC16=0x0DAD、RSSI -86 dBm、退避 2 s、输入约 541 token/输出约 181 token（示例单价折算 USD 0.00038）。

## 事实与参数锚点：Wi-Fi STA/AP 配网与断连…（D05-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D05-new-008 |
| 主题焦点 | Wi-Fi STA/AP 配网与断连场景下的故障注入与边界复现：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-008 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D05-new-008 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D05-new-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D05-new-008 |
| 验收指标 | 定义注入矩阵：故障类型 × 强度 × 注入时刻。· 记录 D05-new-008 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D05-new-008 |

## 硬件/网络参数速查：Wi-Fi STA/AP 配网与断连…（D05-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D05-new-008） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5821 示例：帧长 69 B、CRC16=0x0DAD、RSSI -86 dBm、退避 2 s、输入约 541 token/输出约 181 token（示例单价折算 USD 0.00038） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-008 的版本、链接与复查周期 |

## 可核验事实（10 条）（D05-new-008）

- **事实 1：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D05-new-008）
- **事实 2：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-new-008）
- **事实 3：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D05-new-008）
- **事实 4：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-new-008）
- **事实 5：** wifi_err_reason_t 定义 201 WIFI_REASON_NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT 与 15 4WAY_HANDSHAKE_TIMEOUT。（D05-new-008）
- **事实 6：** 故障注入清单涵盖断网、丢包、延迟、抖动、重复、乱序、断电、弱信号、错误凭据与服务器 5xx。（D05-new-008）
- **事实 7：** Linux 用 tc netem 注入弱网，嵌入式用可编程衰减器/屏蔽箱或软件丢包开关。（D05-new-008）
- **事实 8：** 注入强度按阶梯递增（丢包 1%→5%→10%），记录首次失效阈值而非只测极限。（D05-new-008）
- **事实 9：** 每次注入必须可一键恢复（tc qdisc del dev eth0 root），并确认恢复后功能自愈。（D05-new-008）
- **事实 10：** 种子 5821 示例：帧长 69 B、CRC16=0x0DAD、RSSI -86 dBm、退避 2 s、输入约 541 token/输出约 181 token（示例单价折算 USD 0.00038）（D05-new-008）

## 场景拆解与工程边界：Wi-Fi STA/AP 配网与断连…（D05-new-008）

对「Wi-Fi STA/AP 配网与断连：故障注入与边界复现排错手册」而言（D05-new-008），最省时间的顺序是先核对 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按故障注入与边界复现执行并保留 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出。（记录 S5821-1412/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF ESP32-S3 Wi-Fi 文档的版本与访问日期。（记录 S5821-1412/2）

复核清单第 D05-new-008 项：记录基线指标后逐项注入并保存日志/抓包（编号 S5821-1412）。现场核对项（D05-new-008）：修复后重复注入矩阵，确保全部通过并更新清单，同时保留 S5821-1412 的原始输出。在 D05-new-008 的证据表中补一行：ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-new-008）（编号 S5821-1412）。

执行故障注入与边界复现时注意：2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D05-new-008）；最终由 D05-new-008 的清单核验（S5821-1412）。从风险控制角度，wifi_err_reason_t 定义 201 WIFI_REASON_NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT 与 15 4WAY_HANDSHAKE_TIMEOUT。（D05-new-008）；在 D05-new-008 中把它写成失败注入或回归用例（S5821-1412）。本页 D05-new-008 的种子算例（S5821-1412）：帧长 69 B、CRC16=0x0DAD、RSSI -86 dBm、退避 2 s、输入约 541 token/输出约 181 token（USD 0.00038）。

若日志或抓包与预期不符，先复核 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 与版本信息，再调整假设（D05-new-008）（补充：见「Wi-Fi STA/AP 配网与断连：故障注入与边界复现排错手册」）。（记录 S5821-1412/3） 最终交付包含：证据包、命令记录、种子 5821 示例：帧长 69 B、CRC16=0x0DAD、RSSI -86 dBm、退避 2 s、输入约 541 token/输出约 181 token（示例单价折算 USD 0.00038） 的预算说明、风险清单与验收签字。（记录 S5821-1412/4）

本页证据要求写明：Linux 用 tc netem 注入弱网，嵌入式用可编程衰减器/屏蔽箱或软件丢包开关。（D05-new-008），并据此记录 S5821-1412。在执行记录中补充：每次注入必须可一键恢复（tc qdisc del dev eth0 root），并确认恢复后功能自愈。（D05-new-008），并由 D05-new-008 的验收清单核对（S5821-1412）。对 D05-new-008 而言，SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE，这是后续判定与回归的依据（S5821-1412）。对 D05-new-008 的预算口径（S5821-1412）：输入 541 token、输出 181 token、折算 USD 0.00038；伴随 0x0DAD/69 B/-86 dBm/2 s 的复算参数。

D05-new-008 把「Wi-Fi STA/AP 配网与断连：故障注入与边界复现排错手册」当作可验证工程：对象 Wi-Fi STA/AP 配网与断连，方法故障注入与边界复现，预算口径种子 5821 示例：帧长 69 B、CRC16=0x0DAD、RSSI -86 dBm、退避 2 s、输入约 541 token/输出约 181 token（示例单价折算 USD 0.00038）。（记录 S5821-1412/5） 示例值核对行（D05-new-008 / S5821-1412）：69 B、CRC16=0x0DAD、-86 dBm、退避 2 s、token 541/181、费用 USD 0.00038。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「Wi-Fi STA/AP 配网与断连：故障注入与边界复现排错手册」）。（记录 S5821-1412/6）

现场核对项（D05-new-008）：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认），同时保留 S5821-1412 的原始输出。面向 Wi-Fi STA/AP 配网与断连，典型故障现象：sta 反复 disconnect reason=201/202；若偏差超阈值，按 D05-new-008 的步骤回退（S5821-1412）。在 D05-new-008 的证据表中补一行：典型故障现象：隐藏 SSID/中文 SSID 配网失败（编号 S5821-1412）。

## 核心操作要点（8 条）（D05-new-008）

1. **范围与完成定义。** 「Wi-Fi STA/AP 配网与断连：故障注入与边界复现排错手册」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法故障注入与边界复现，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-008：对象 Wi-Fi STA/AP 配网与断连，方法故障注入与边界复现，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本、章节与本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 fault-inject-wifi-provision，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 5821 示例：帧长 69 B、CRC16=0x0DAD、RSSI -86 dBm、退避 2 s、输入约 541 token/输出约 181 token（示例单价折算 USD 0.00038）。
3. **事实参数与口径。** 参数与寄存器以 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 为准，写清单位、位宽与条件（如 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-008：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-008：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖定义注入矩阵：故障类型 × 强度 × 注入时刻。与异常路径；保留 `idf.py set-target esp32s3 && idf.py menuconfig` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-new-008）：定义注入矩阵：故障类型 × 强度 × 注入时刻。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。两者都应写成反例/失败注入并加入回归集。反例记录（D05-new-008）：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-new-008）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-new-008）

以下命令按 Wi-Fi STA/AP 配网与断连与故障注入与边界复现的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-008）（补充：见「Wi-Fi STA/AP 配网与断连：故障注入与边界复现排错手册」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
wpa_supplicant -Dnl80211 -iwlan0 -c /etc/wpa_supplicant.conf -d
# 故障注入与边界复现 记录：定义注入矩阵：故障类型 × 强度 × 注入时刻。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 5821 示例：帧长 69 B、CRC16=0x0DAD、RSSI -86 dBm、退避 2 s、输入约 541 token/输出约 181 token（示例单价折算 USD 0.00038）
sha256sum evidence_D05-new-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-008）

```text
# 观测点：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器
# 假设 1：目标 AP 仅 5 GHz 或信道不在 1–13 范围
# 假设 2：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）
# 预期日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1
# 注入/回退：关闭 AP 电源 → 采集证据 → 恢复环境
# 判定：10 次上电自动重连 ≥9 次成功且 <15 s
# 方法要点：定义注入矩阵：故障类型 × 强度 × 注入时刻。；记录基线指标后逐项注入并保存日志/抓包。
```

## 检查维度对照（D05-new-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Wi-Fi STA/AP 配网与断连…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「Wi-Fi STA/AP 配网与断连…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「Wi-Fi STA/AP 配网与断连…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「Wi-Fi STA/AP 配网与断连…」核对：定义注入矩阵：故障类型 × 强度 × 注入时刻。| 是否满足「定义注入矩阵：故障类型 × 强度 × 注入时刻。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-new-008） |
| 检查维度 5 | 「Wi-Fi STA/AP 配网与断连…」核对：记录基线指标后逐项注入并保存日志/抓包。| 是否满足「记录基线指标后逐项注入并保存日志/抓包。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-new-008） |

## 预算、重试与时间口径（D05-new-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 541 token / 输出约 181 token | 按示例单价折算 USD 0.00038；种子 5821 示例：帧长 69 B、CRC16=0x0DAD、RSSI -86 dBm、退避 2 s、输入约 541 token/输出约 181 token（示例单价折算 USD 0.00038） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -86 dBm，帧长 69 B，CRC16=0x0DAD | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D05-new-008）

- **误区 1：** 把「目标 AP 仅 5 GHz 或信道不在 1–13 范围」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-008）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D05-new-008）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D05-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性），必须保留失败输出与 diff（D05-new-008）。纠正：注入后未清理 qdisc/路由导致后续结果全部污染；只测单一故障不测叠加（记录 D05-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5821 示例：帧长 69 B、CRC16=0x0DAD、RSSI -86 dBm、退避 2 s、输入约 541 token/输出约 181 token（示例单价折算 USD 0.00038） 仅作口径说明，上板需仪器与环境记录（D05-new-008）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D05-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-008）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-new-008）。

## 放行检查（D05-new-008）

- [ ] 定义注入矩阵：故障类型 × 强度 × 注入时刻。（D05-new-008）
- [ ] 记录基线指标后逐项注入并保存日志/抓包。（D05-new-008）
- [ ] 定位失效阈值与错误处理路径，验证超时/重试/回滚。（D05-new-008）
- [ ] 修复后重复注入矩阵，确保全部通过并更新清单。（D05-new-008）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D05-new-008）
- [ ] 日志无 reason 201/202 连续刷屏（D05-new-008）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-008）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D05-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-008）

## 关联页面（D05-new-008）

- 配套深化页：[r05-deepen-008-fault-inject-wifi-provision-weaknet-stress.md](r05-deepen-008-fault-inject-wifi-provision-weaknet-stress.md)
- 同模块关联：[r05-094-git-bisect-at-uart.md](r05-094-git-bisect-at-uart.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-new-008）

以下来源用于「Wi-Fi STA/AP 配网与断连：故障注入与边界复现排错手册」 口径核对（记录 D05-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-008）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-008）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-008）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-008）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-008）

---

**上一篇**：[Wi-Fi STA/AP 配网与断连的抓包与仪器协作取证：AI 辅助调试实战](./r05-007-instrument-capture-wifi-provision.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[寄存器/配置差异对比：Wi-Fi STA/AP 配网与断连场景的操作与验收](./r05-009-register-diff-wifi-provision.md)
