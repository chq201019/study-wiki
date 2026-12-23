---
title: "深化：Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册——模型路由、上下文窗口与长日志"
description: "模型路由、上下文窗口与长日志：围绕「Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册」补充 Wi-Fi STA/AP 配网与断连的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-002-logs-breakpoints-wifi-provision.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册——模型路由、上下文窗口与长日志

「深化：Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册——模型路由、上下文窗口与长日志」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-002）。本页按日志分级与断点调试组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「在状态入口/出口、错误分支与超时点加结构化日志（键=值）（补充：见「深化：Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册——模型路由、上下文窗口与长日志」）。」，核验日期 2026-12-16；算例口径种子 5252 示例：帧长 100 B、CRC16=0x9344、RSSI -67 dBm、退避 4 s、输入约 1372 token/输出约 572 token（示例单价折算 USD 0.001098）。

## 事实速查与参数表：深化：Wi-Fi STA/AP…（D05-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D05-deepen-002 |
| 主题焦点 | 模型路由、上下文窗口与长日志：围绕「Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册」补充 Wi-Fi STA/AP 配网与断连的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-002 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D05-deepen-002 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D05-deepen-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D05-deepen-002 |
| 验收指标 | 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。· 记录 D05-deepen-002 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D05-deepen-002 |

## 故障现象与参数对照：深化：Wi-Fi STA/AP 配网与断连…（D05-deepen-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D05-deepen-002） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5252 示例：帧长 100 B、CRC16=0x9344、RSSI -67 dBm、退避 4 s、输入约 1372 token/输出约 572 token（示例单价折算 USD 0.001098） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-002 的版本、链接与复查周期 |

## 数据与来源事实（D05-deepen-002）

- **事实 1：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D05-deepen-002）
- **事实 2：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-deepen-002）
- **事实 3：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D05-deepen-002）
- **事实 4：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-deepen-002）
- **事实 5：** wifi_err_reason_t 定义 201 WIFI_REASON_NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT 与 15 4WAY_HANDSHAKE_TIMEOUT。（D05-deepen-002）
- **事实 6：** 日志级别按 ERR/WARN/INFO/DEBUG 输出，网络故障定位至少保留 ERR/WARN/INFO 且默认不输出每包 DEBUG。（D05-deepen-002）
- **事实 7：** 日志必须带单调时间戳（ms）、模块名、任务名与上下文键（如 conn_id/client_id），否则无法对齐多任务。（D05-deepen-002）
- **事实 8：** 断点优先下在状态转换函数（如 wifi_event_handler、mqtt_event_handler、tcp_err）而不是循环体。（D05-deepen-002）
- **事实 9：** gdb/lldb 条件断点可按 errno、len 或句柄过滤；嵌入式用 J-Link/ST-Link 或 idf.py monitor 加 backtrace。（D05-deepen-002）
- **事实 10：** 种子 5252 示例：帧长 100 B、CRC16=0x9344、RSSI -67 dBm、退避 4 s、输入约 1372 token/输出约 572 token（示例单价折算 USD 0.001098）（D05-deepen-002）

## 适用场景与风险边界：深化：Wi-Fi STA/AP…（D05-deepen-002）

对「深化：Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册——模型路由、上下文窗口与长日志」而言（D05-deepen-002），最省时间的顺序是先核对 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按日志分级与断点调试执行并保留 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出。（记录 S5252-5824/1） 如果 ESP-IDF ESP32-S3 Wi-Fi 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S5252-5824/2）

具体到 D05-deepen-002：典型故障现象：隐藏 SSID/中文 SSID 配网失败。对 D05-deepen-002 的验收而言，日志样例：I (1567) wifi:state: assoc -> run (0x0)；核对通过后登记 S5252-5824。具体到 D05-deepen-002：目标 AP 仅 5 GHz 或信道不在 1–13 范围。

从 Wi-Fi STA/AP 配网与断连的观测点出发，密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）；D05-deepen-002 的复跑结果记入 S5252-5824。把上述事实落到 Wi-Fi STA/AP 配网与断连场景：日志级别过低丢失关键错误，或无时间戳/任务名导致无法关联，最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D05-deepen-002 / S5252-5824）。对 D05-deepen-002 的预算口径（S5252-5824）：输入 1372 token、输出 572 token、折算 USD 0.001098；伴随 0x9344/100 B/-67 dBm/4 s 的复算参数。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册——模型路由、上下文窗口与长日志」）。（记录 S5252-5824/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S5252-5824/4）

复核清单第 D05-deepen-002 项：编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希（编号 S5252-5824）。执行日志分级与断点调试时注意：把日志、抓包时间线和寄存器快照合并到同一时间轴，标注假设与差异；最终由 D05-deepen-002 的清单核验（S5252-5824）。把以下内容写入 D05-deepen-002 的复现记录：ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-deepen-002）（S5252-5824）。本页 D05-deepen-002 的种子算例（S5252-5824）：帧长 100 B、CRC16=0x9344、RSSI -67 dBm、退避 4 s、输入约 1372 token/输出约 572 token（USD 0.001098）。

本页 D05-deepen-002 的讨论边界限定在 Wi-Fi STA/AP 配网与断连：不做无关 refactor，只围绕日志分级与断点调试收集可验证证据，种子 5252 示例：帧长 100 B、CRC16=0x9344、RSSI -67 dBm、退避 4 s、输入约 1372 token/输出约 572 token（示例单价折算 USD 0.001098）。（记录 S5252-5824/5） 编号 S5252-5824（D05-deepen-002）的算例条件：CRC16=0x9344，帧长 100 B，信号 -67 dBm，重试退避 4 s，预算 1372+572 token（USD 0.001098）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册——模型路由、上下文窗口与长日志」）。（记录 S5252-5824/6）

具体到 D05-deepen-002：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-deepen-002）。针对日志分级与断点调试的落地：日志级别按 ERR/WARN/INFO/DEBUG 输出，网络故障定位至少保留 ERR/WARN/INFO 且默认不输出每包 DEBUG。（D05-deepen-002）；把 D05-deepen-002 的判定结果写入 S5252-5824。工作底稿里应保留这一条：断点优先下在状态转换函数（如 wifi_event_handler、mqtt_event_handler、tcp_err）而不是循环体。（D05-deepen-002）（D05-deepen-002 / S5252-5824）。

## 关键结论与口径（8 条）（D05-deepen-002）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py set-target esp32s3 && idf.py menuconfig` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-deepen-002：对象 Wi-Fi STA/AP 配网与断连，方法日志分级与断点调试，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 logs-breakpoints-wifi-provision-routing-context，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 5252 示例：帧长 100 B、CRC16=0x9344、RSSI -67 dBm、退避 4 s、输入约 1372 token/输出约 572 token（示例单价折算 USD 0.001098）。
3. **事实参数与口径。** 参数与寄存器以 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 为准，写清单位、位宽与条件（如 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-deepen-002：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py set-target esp32s3 && idf.py menuconfig` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-deepen-002：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-deepen-002）：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-deepen-002）：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-deepen-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-002）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D05-deepen-002）

以下命令按 Wi-Fi STA/AP 配网与断连与日志分级与断点调试的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-002）（补充：见「深化：Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册——模型路由、上下文窗口与长日志」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
wpa_supplicant -Dnl80211 -iwlan0 -c /etc/wpa_supplicant.conf -d
# 日志分级与断点调试 记录：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 5252 示例：帧长 100 B、CRC16=0x9344、RSSI -67 dBm、退避 4 s、输入约 1372 token/输出约 572 token（示例单价折算 USD 0.001098）
sha256sum evidence_D05-deepen-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-002）

```text
# 观测点：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器
# 假设 1：目标 AP 仅 5 GHz 或信道不在 1–13 范围
# 假设 2：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）
# 预期日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1
# 注入/回退：关闭 AP 电源 → 采集证据 → 恢复环境
# 判定：10 次上电自动重连 ≥9 次成功且 <15 s
# 方法要点：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。
```

## 风险与证据矩阵（D05-deepen-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。| 是否满足「在状态入口/出口、错误分支与超时点加结构化日志（键=值）。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-deepen-002） |
| 检查维度 5 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。| 是否满足「编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-deepen-002） |

## 资源与成本口径（D05-deepen-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1372 token / 输出约 572 token | 按示例单价折算 USD 0.001098；种子 5252 示例：帧长 100 B、CRC16=0x9344、RSSI -67 dBm、退避 4 s、输入约 1372 token/输出约 572 token（示例单价折算 USD 0.001098） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -67 dBm，帧长 100 B，CRC16=0x9344 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D05-deepen-002）

- **误区 1：** 把「目标 AP 仅 5 GHz 或信道不在 1–13 范围」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-002）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-deepen-002）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D05-deepen-002）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D05-deepen-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性），必须保留失败输出与 diff（D05-deepen-002）。纠正：日志级别过低丢失关键错误，或无时间戳/任务名导致无法关联（记录 D05-deepen-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5252 示例：帧长 100 B、CRC16=0x9344、RSSI -67 dBm、退避 4 s、输入约 1372 token/输出约 572 token（示例单价折算 USD 0.001098） 仅作口径说明，上板需仪器与环境记录（D05-deepen-002）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D05-deepen-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-002）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-deepen-002）。

## 签字前检查（D05-deepen-002）

- [ ] 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。（D05-deepen-002）
- [ ] 编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。（D05-deepen-002）
- [ ] 用 idf.py monitor / gdb-multiarch / J-Link RTT 实时查看，必要时设置条件断点。（D05-deepen-002）
- [ ] 把日志、抓包时间线和寄存器快照合并到同一时间轴，标注假设与差异。（D05-deepen-002）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D05-deepen-002）
- [ ] 日志无 reason 201/202 连续刷屏（D05-deepen-002）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-002）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D05-deepen-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-002）

## 延伸阅读（D05-deepen-002）

- 基础页：[r05-002-logs-breakpoints-wifi-provision.md](r05-002-logs-breakpoints-wifi-provision.md)
- 同模块关联：[r05-deepen-060-fix-regression-lwip-tcp-capture-perm.md](r05-deepen-060-fix-regression-lwip-tcp-capture-perm.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-deepen-002）

以下来源用于「深化：Wi-Fi STA/AP 配网与断连…」 口径核对（记录 D05-deepen-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：Wi-Fi STA/AP 配网与断连：日志分级与断点调试排错手册——模型路由、上下文窗口与长日志」）。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-002）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-002）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-002）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-002）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-002）

---

**上一篇**：[Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战——MCP 工具权](./r05-deepen-001-min-repro-wifi-provision-mcp-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收——团](./r05-deepen-003-core-dump-wifi-provision-team-seat.md)
