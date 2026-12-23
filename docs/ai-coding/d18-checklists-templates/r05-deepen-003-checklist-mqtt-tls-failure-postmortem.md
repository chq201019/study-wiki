---
title: "深化：MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收——失败案例复盘"
description: "失败案例复盘：围绕「MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收」补充 Wi-Fi STA/AP 配网与断连场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d18-checklists-templates/r05-003-checklist-mqtt-tls.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收——失败案例复盘

「深化：MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收——失败案例复盘」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-deepen-003）。本页按失败案例复盘组织：验收命令为 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d`，通过标准为「24 h 在线」，核验日期 2026-12-16；算例口径种子 8493 示例：帧长 101 B、CRC16=0x351D、RSSI -63 dBm、退避 8 s、输入约 413 token/输出约 453 token（示例单价折算 USD 0.000668）。

## 工程锚点表：深化：MQTT/TLS 联网验收清单——…（D18-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D18-deepen-003 |
| 主题焦点 | 失败案例复盘：围绕「MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收」补充 Wi-Fi STA/AP 配网与断连场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D18-deepen-003 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D18-deepen-003 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D18-deepen-003 |
| 主验证命令 | `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` · 记录 D18-deepen-003 |
| 验收指标 | 24 h 在线 · 记录 D18-deepen-003 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D18-deepen-003 |

## 现场速查卡：深化：MQTT/TLS 联网验收清单——面向…（D18-deepen-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D18-deepen-003） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8493 示例：帧长 101 B、CRC16=0x351D、RSSI -63 dBm、退避 8 s、输入约 413 token/输出约 453 token（示例单价折算 USD 0.000668） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-deepen-003 的版本、链接与复查周期 |

## 核验事实列表（D18-deepen-003）

- **事实 1：** 覆盖 CONNECT/CONNACK、订阅恢复、QoS0/1/2、遗嘱、keepalive、断网重连、证书/时间/ACL 错误。（D18-deepen-003）
- **事实 2：** 检查 TLS 校验开启、SNI/SAN、时间同步、密码不在日志。（D18-deepen-003）
- **事实 3：** 验收指标：24 h 在线、断网 30 s 内重连、QoS1 重复只处理一次。（D18-deepen-003）
- **事实 4：** 每条附抓包字段（tshark）或设备日志与 broker 日志。（D18-deepen-003）
- **事实 5：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D18-deepen-003）
- **事实 6：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D18-deepen-003）
- **事实 7：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D18-deepen-003）
- **事实 8：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D18-deepen-003）
- **事实 9：** MQTT 3.1.1/5 over TLS 连接、重连、QoS、遗嘱与证书验收清单：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D18-deepen-003）
- **事实 10：** 种子 8493 示例：帧长 101 B、CRC16=0x351D、RSSI -63 dBm、退避 8 s、输入约 413 token/输出约 453 token（示例单价折算 USD 0.000668）（D18-deepen-003）

## 问题背景与适用边界：深化：MQTT/TLS 联网验收清单——…（D18-deepen-003）

围绕「深化：MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收——失败案例复盘」（记录 D18-deepen-003），工程对象是 Wi-Fi STA/AP 配网与断连，本轮用失败案例复盘把现象、证据与验收拆成可复跑步骤，种子 8493 示例：帧长 101 B、CRC16=0x351D、RSSI -63 dBm、退避 8 s、输入约 413 token/输出约 453 token（示例单价折算 USD 0.000668）。（记录 S8493-7597/1） 执行顺序采用单变量：先记录基线 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S8493-7597/2）

具体到 D18-deepen-003：日志样例：I (1567) wifi:state: assoc -> run (0x0)。现场核对项（D18-deepen-003）：keepalive 过短且无 PINGREQ，同时保留 S8493-7597 的原始输出。复核 D18-deepen-003 时逐字确认：准备 Mosquitto + 自签 CA 测试环境（S8493-7597）。

面向 Wi-Fi STA/AP 配网与断连的交叉验证：按清单执行正常/错误/弱网用例，与 S8493-7597 对应的日志/抓包时间窗一并归档（D18-deepen-003）。面向 Wi-Fi STA/AP 配网与断连，覆盖 CONNECT/CONNACK、订阅恢复、QoS0/1/2、遗嘱、keepalive、断网重连、证书/时间/ACL 错误。（D18-deepen-003）；若偏差超阈值，按 D18-deepen-003 的步骤回退（S8493-7597）。示例值核对行（D18-deepen-003 / S8493-7597）：101 B、CRC16=0x351D、-63 dBm、退避 8 s、token 413/453、费用 USD 0.000668（补充：见「深化：MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收——失败案例复盘」）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收——失败案例复盘」）。（记录 S8493-7597/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S8493-7597/4）

在 D18-deepen-003 的核查（编号 S8493-7597）中，验收指标：24 h 在线、断网 30 s 内重连、QoS1 重复只处理一次。（D18-deepen-003）。结合失败案例复盘，ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D18-deepen-003）；若与预期不符，按 S8493-7597 回到原始证据定位（D18-deepen-003）。复核清单第 D18-deepen-003 项：2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D18-deepen-003）（编号 S8493-7597）。示例值核对行（D18-deepen-003 / S8493-7597）：101 B、CRC16=0x351D、-63 dBm、退避 8 s、token 413/453、费用 USD 0.000668（补充：见「深化：MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收——失败案例复盘」）。

「深化：MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收——失败案例复盘」（D18-deepen-003）不假设读者记住手册细节，先把 Wi-Fi STA/AP 配网与断连的寄存器/协议字段与失败案例复盘的观测点放到同一证据目录。（记录 S8493-7597/5） 本页 S8493-7597 复算样例：0x351D（CRC16）、101 B 载荷、-63 dBm、8 s、413/453 token、USD 0.000668，记录于 D18-deepen-003。遗留项须写清影响范围、临时绕过方式与到期复查日；D18-deepen-003 记录不得只留结论。（记录 S8493-7597/6）

把以下内容写入 D18-deepen-003 的复现记录：MQTT 3.1.1/5 over TLS 连接、重连、QoS、遗嘱与证书验收清单：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D18-deepen-003）（S8493-7597）。把上述事实落到 Wi-Fi STA/AP 配网与断连场景：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE，最终以 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 输出复核（D18-deepen-003 / S8493-7597）（补充：见「深化：MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收——失败案例复盘」）。具体到 D18-deepen-003：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认）。

## 方法要点（8 条）（D18-deepen-003）

1. **范围与完成定义。** 「深化：MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收——失败案例复盘」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法失败案例复盘，禁止把示例值当实测，任何范围外优化另立任务。记录 D18-deepen-003：对象 Wi-Fi STA/AP 配网与断连，方法失败案例复盘，验收命令 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d`。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本、章节与本地 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 checklist-mqtt-tls-failure-postmortem，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 8493 示例：帧长 101 B、CRC16=0x351D、RSSI -63 dBm、退避 8 s、输入约 413 token/输出约 453 token（示例单价折算 USD 0.000668）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8493 示例：帧长 101 B、CRC16=0x351D、RSSI -63 dBm、退避 8 s、输入约 413 token/输出约 453 token（示例单价折算 USD 0.000668） 仅用于说明计算口径。核验口径 D18-deepen-003：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D18-deepen-003：先执行 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D18-deepen-003）：24 h 在线；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D18-deepen-003）：关闭证书校验；次级风险 keepalive 过短且无 PINGREQ。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D18-deepen-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D18-deepen-003）：下次重跑 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D18-deepen-003）

以下命令按 Wi-Fi STA/AP 配网与断连与失败案例复盘的路径改写后执行，输出与版本需保存到证据目录（记录 D18-deepen-003）（补充：见「深化：MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收——失败案例复盘」）。

```bash
mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d
tshark -r mqtt.pcap -Y 'mqtt.msgtype == 2' -V | head -40
openssl s_client -connect broker:8883 -servername broker -showcerts
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
# 证据保存与校验：种子 8493 示例：帧长 101 B、CRC16=0x351D、RSSI -63 dBm、退避 8 s、输入约 413 token/输出约 453 token（示例单价折算 USD 0.000668）
sha256sum evidence_D18-deepen-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-deepen-003）

```json
{
  "topic": "checklist-mqtt-tls",
  "domain": "wifi-provision",
  "steps": [
    "准备 Mosquitto + 自签 CA 测试环境。",
    "按清单执行正常/错误/弱网用例。"
  ],
  "checks": [
    "24 h 在线",
    "断网 30 s 重连",
    "证书/ACL 错误路径正确"
  ],
  "source": "ESP-IDF ESP32-S3 Wi-Fi 文档",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D18-deepen-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：MQTT/TLS 联网验收清单——面向Wi-F…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：MQTT/TLS 联网验收清单——面向Wi-F…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：MQTT/TLS 联网验收清单——面向Wi-F…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：MQTT/TLS 联网验收清单——面向Wi-F…」核对：24 h 在线 | 是否满足「24 h 在线」 | 命令 `mosquitto_sub -h broker -p 8883 --cafile… | 通过 / 需复核（D18-deepen-003） |
| 检查维度 5 | 「深化：MQTT/TLS 联网验收清单——面向Wi-F…」核对：断网 30 s 重连 | 是否满足「断网 30 s 重连」 | 命令 `mosquitto_sub -h broker -p 8883 --cafile… | 通过 / 需复核（D18-deepen-003） |

## 时间窗口与预算（D18-deepen-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 413 token / 输出约 453 token | 按示例单价折算 USD 0.000668；种子 8493 示例：帧长 101 B、CRC16=0x351D、RSSI -63 dBm、退避 8 s、输入约 413 token/输出约 453 token（示例单价折算 USD 0.000668） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -63 dBm，帧长 101 B，CRC16=0x351D | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-deepen-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D18-deepen-003）

- **误区 1：** 把「关闭证书校验」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-deepen-003）。纠正：keepalive 过短且无 PINGREQ（记录 D18-deepen-003）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D18-deepen-003）。纠正：重连后未重新订阅（记录 D18-deepen-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 keepalive 过短且无 PINGREQ，必须保留失败输出与 diff（D18-deepen-003）。纠正：QoS1 未幂等（记录 D18-deepen-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8493 示例：帧长 101 B、CRC16=0x351D、RSSI -63 dBm、退避 8 s、输入约 413 token/输出约 453 token（示例单价折算 USD 0.000668） 仅作口径说明，上板需仪器与环境记录（D18-deepen-003）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D18-deepen-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-deepen-003）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D18-deepen-003）。

## 放行检查（D18-deepen-003）

- [ ] 24 h 在线（D18-deepen-003）
- [ ] 断网 30 s 重连（D18-deepen-003）
- [ ] 证书/ACL 错误路径正确（D18-deepen-003）
- [ ] 抓包字段符合规范（D18-deepen-003）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D18-deepen-003）
- [ ] 日志无 reason 201/202 连续刷屏（D18-deepen-003）
- [ ] 已保存 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 的原始输出、退出码与版本/日期（2026-12-16）（D18-deepen-003）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D18-deepen-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-deepen-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-deepen-003）

## 延伸阅读（D18-deepen-003）

- 基础页：[r05-003-checklist-mqtt-tls.md](r05-003-checklist-mqtt-tls.md)
- 同模块关联：[r05-deepen-008-checklist-log-redaction-capture-perm.md](r05-deepen-008-checklist-log-redaction-capture-perm.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 引用来源与核验（D18-deepen-003）

以下来源用于「深化：MQTT/TLS 联网验收清单——面向Wi-Fi…」 口径核对（记录 D18-deepen-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-003）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-003）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-003）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-003）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-003）

---

**上一篇**：[串口 AT 模组与 UART 日志排错场景下的BLE 连接与 GATT 验收清单——跨工具](./r05-deepen-002-checklist-ble-connect-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：抓包与证据归档清单（CoAP/Thread）——弱网与并发压测](./r05-deepen-004-checklist-packet-capture-weaknet-stress.md)
