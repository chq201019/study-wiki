---
title: "MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收"
description: "MQTT 3.1.1/5 over TLS 连接、重连、QoS、遗嘱与证书验收清单；结合 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "wifi-provision", "topic/wifi"]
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

# MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收

「MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-new-003）。本页按 MQTT/TLS 联网验收清单组织：验收命令为 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d`，通过标准为「24 h 在线」，核验日期 2026-12-16；算例口径种子 8480 示例：帧长 88 B、CRC16=0x0720、RSSI -50 dBm、退避 1 s、输入约 400 token/输出约 440 token（示例单价折算 USD 0.000648）。

## 工程锚点表：MQTT/TLS 联网验收清单——面向W…（D18-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D18-new-003 |
| 主题焦点 | MQTT 3.1.1/5 over TLS 连接、重连、QoS、遗嘱与证书验收清单；结合 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 /… · 记录 D18-new-003 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D18-new-003 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D18-new-003 |
| 主验证命令 | `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` · 记录 D18-new-003 |
| 验收指标 | 24 h 在线 · 记录 D18-new-003 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D18-new-003 |

## 协议字段与现象速查：MQTT/TLS 联网验收清单——面向Wi-…（D18-new-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D18-new-003） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8480 示例：帧长 88 B、CRC16=0x0720、RSSI -50 dBm、退避 1 s、输入约 400 token/输出约 440 token（示例单价折算 USD 0.000648） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-new-003 的版本、链接与复查周期 |

## 本页事实清单（D18-new-003）

- **事实 1：** 覆盖 CONNECT/CONNACK、订阅恢复、QoS0/1/2、遗嘱、keepalive、断网重连、证书/时间/ACL 错误。（D18-new-003）
- **事实 2：** 检查 TLS 校验开启、SNI/SAN、时间同步、密码不在日志。（D18-new-003）
- **事实 3：** 验收指标：24 h 在线、断网 30 s 内重连、QoS1 重复只处理一次。（D18-new-003）
- **事实 4：** 每条附抓包字段（tshark）或设备日志与 broker 日志。（D18-new-003）
- **事实 5：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D18-new-003）
- **事实 6：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D18-new-003）
- **事实 7：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D18-new-003）
- **事实 8：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D18-new-003）
- **事实 9：** MQTT 3.1.1/5 over TLS 连接、重连、QoS、遗嘱与证书验收清单：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D18-new-003）
- **事实 10：** 种子 8480 示例：帧长 88 B、CRC16=0x0720、RSSI -50 dBm、退避 1 s、输入约 400 token/输出约 440 token（示例单价折算 USD 0.000648）（D18-new-003）

## 对象拆解与边界：MQTT/TLS 联网验收清单——面向W…（D18-new-003）

对「MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收」而言（D18-new-003），最省时间的顺序是先核对 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按 MQTT/TLS 联网验收清单执行并保留 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 的原始输出。（记录 S8480-4336/1） 风险前置检查：关闭证书校验；同时避免 keepalive 过短且无 PINGREQ。两项都要写成失败注入或回归用例（补充：见「MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收」）。（记录 S8480-4336/2）

在 D18-new-003 的核查（编号 S8480-4336）中，ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D18-new-003）。复核清单第 D18-new-003 项：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D18-new-003）（编号 S8480-4336）。把以下内容写入 D18-new-003 的复现记录：种子 8480 示例：帧长 88 B、CRC16=0x0720、RSSI -50 dBm、退避 1 s、输入约 400 token/输出约 440 token（示例单价折算 USD 0.000648）（D18-new-003）（S8480-4336）。

在 Wi-Fi STA/AP 配网与断连任务里，SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE，随后用 D18-new-003/S8480-4336 的记录对照预期。在 Wi-Fi STA/AP 配网与断连任务里，认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认），随后用 D18-new-003/S8480-4336 的记录对照预期。本页 S8480-4336 复算样例：0x0720（CRC16）、88 B 载荷、-50 dBm、1 s、400/440 token、USD 0.000648，记录于 D18-new-003。

把正常与异常现象都转为可判定条目，并保存到 Wi-Fi STA/AP 配网与断连的证据目录；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…（补充：见「MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收」）。（记录 S8480-4336/3） 记录 D18-new-003 的下一步：按 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 复跑并保存输出；若仍失败，把关闭证书校验写成最小反例。（记录 S8480-4336/4）

把以下内容写入 D18-new-003 的复现记录：典型故障现象：sta 反复 disconnect reason=201/202（S8480-4336）。把上述事实落到 Wi-Fi STA/AP 配网与断连场景：典型故障现象：隐藏 SSID/中文 SSID 配网失败，最终以 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 输出复核（D18-new-003 / S8480-4336）（补充：见「MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收」）。具体到 D18-new-003：日志样例：I (1567) wifi:state: assoc -> run (0x0)。编号 S8480-4336（D18-new-003）的算例条件：CRC16=0x0720，帧长 88 B，信号 -50 dBm，重试退避 1 s，预算 400+440 token（USD 0.000648）。

「MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收」（D18-new-003）不假设读者记住手册细节，先把 Wi-Fi STA/AP 配网与断连的寄存器/协议字段与 MQTT/TLS 联网验收清单的观测点放到同一证据目录。（记录 S8480-4336/5） 示例值核对行（D18-new-003 / S8480-4336）：88 B、CRC16=0x0720、-50 dBm、退避 1 s、token 400/440、费用 USD 0.000648。最终交付包含：证据包、命令记录、种子 8480 示例：帧长 88 B、CRC16=0x0720、RSSI -50 dBm、退避 1 s、输入约 400 token/输出约 440 token（示例单价折算 USD 0.000648） 的预算说明、风险清单与验收签字。（记录 S8480-4336/6）

记录 D18-new-003 的关键前提：keepalive 过短且无 PINGREQ；对应 S8480-4336 的证据文件。从 Wi-Fi STA/AP 配网与断连的观测点出发，准备 Mosquitto + 自签 CA 测试环境；D18-new-003 的复跑结果记入 S8480-4336。工作底稿里应保留这一条：用 tshark 核对关键报文（D18-new-003 / S8480-4336）。

## 方法要点（8 条）（D18-new-003）

1. **范围与完成定义。** 「MQTT/TLS 联网验收清单——面向Wi-Fi 配网的操作与验收」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法 MQTT/TLS 联网验收清单，禁止把示例值当实测，任何范围外优化另立任务。记录 D18-new-003：对象 Wi-Fi STA/AP 配网与断连，方法 MQTT/TLS 联网验收清单，验收命令 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d`。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本、章节与本地 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 checklist-mqtt-tls，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 8480 示例：帧长 88 B、CRC16=0x0720、RSSI -50 dBm、退避 1 s、输入约 400 token/输出约 440 token（示例单价折算 USD 0.000648）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8480 示例：帧长 88 B、CRC16=0x0720、RSSI -50 dBm、退避 1 s、输入约 400 token/输出约 440 token（示例单价折算 USD 0.000648） 仅用于说明计算口径。核验口径 D18-new-003：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D18-new-003：先执行 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 24 h 在线与异常路径；保留 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D18-new-003）：24 h 在线；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D18-new-003）：关闭证书校验；次级风险 keepalive 过短且无 PINGREQ。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 8480 示例：帧长 88 B、CRC16=0x0720、RSSI -50 dBm、退避 1 s、输入约 400 token/输出约 440 token（示例单价折算 USD 0.000648） 记录。边界记录（D18-new-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D18-new-003）：下次重跑 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D18-new-003）

以下命令按 Wi-Fi STA/AP 配网与断连与 MQTT/TLS 联网验收清单的路径改写后执行，输出与版本需保存到证据目录（记录 D18-new-003）。

```bash
mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d
tshark -r mqtt.pcap -Y 'mqtt.msgtype == 2' -V | head -40
openssl s_client -connect broker:8883 -servername broker -showcerts
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
# 证据保存与校验：种子 8480 示例：帧长 88 B、CRC16=0x0720、RSSI -50 dBm、退避 1 s、输入约 400 token/输出约 440 token（示例单价折算 USD 0.000648）
sha256sum evidence_D18-new-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-new-003）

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

## 记录与判定表（D18-new-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「MQTT/TLS 联网验收清单——面向Wi-Fi…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「MQTT/TLS 联网验收清单——面向Wi-Fi…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「MQTT/TLS 联网验收清单——面向Wi-Fi…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「MQTT/TLS 联网验收清单——面向Wi-Fi…」核对：24 h 在线 | 是否满足「24 h 在线」 | 命令 `mosquitto_sub -h broker -p 8883 --cafile… | 通过 / 需复核（D18-new-003） |
| 检查维度 5 | 「MQTT/TLS 联网验收清单——面向Wi-Fi…」核对：断网 30 s 重连 | 是否满足「断网 30 s 重连」 | 命令 `mosquitto_sub -h broker -p 8883 --cafile… | 通过 / 需复核（D18-new-003） |

## 预算、重试与时间口径（D18-new-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 400 token / 输出约 440 token | 按示例单价折算 USD 0.000648；种子 8480 示例：帧长 88 B、CRC16=0x0720、RSSI -50 dBm、退避 1 s、输入约 400 token/输出约 440 token（示例单价折算 USD 0.000648） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -50 dBm，帧长 88 B，CRC16=0x0720 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-new-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D18-new-003）

- **误区 1：** 把「关闭证书校验」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-new-003）。纠正：keepalive 过短且无 PINGREQ（记录 D18-new-003）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D18-new-003）。纠正：重连后未重新订阅（记录 D18-new-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 keepalive 过短且无 PINGREQ，必须保留失败输出与 diff（D18-new-003）。纠正：QoS1 未幂等（记录 D18-new-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8480 示例：帧长 88 B、CRC16=0x0720、RSSI -50 dBm、退避 1 s、输入约 400 token/输出约 440 token（示例单价折算 USD 0.000648） 仅作口径说明，上板需仪器与环境记录（D18-new-003）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D18-new-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-new-003）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D18-new-003）。

## 交付前自查（D18-new-003）

- [ ] 24 h 在线（D18-new-003）
- [ ] 断网 30 s 重连（D18-new-003）
- [ ] 证书/ACL 错误路径正确（D18-new-003）
- [ ] 抓包字段符合规范（D18-new-003）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D18-new-003）
- [ ] 日志无 reason 201/202 连续刷屏（D18-new-003）
- [ ] 已保存 `mosquitto_sub -h broker -p 8883 --cafile ca.crt -q 1 -v -d` 的原始输出、退出码与版本/日期（2026-12-16）（D18-new-003）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D18-new-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-new-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-new-003）

## 关联阅读（D18-new-003）

- 配套深化页：[r05-deepen-003-checklist-mqtt-tls-failure-postmortem.md](r05-deepen-003-checklist-mqtt-tls-failure-postmortem.md)
- 同模块关联：[r05-006-checklist-weaknet-test.md](r05-006-checklist-weaknet-test.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 来源与核验日期（D18-new-003）

以下来源用于「MQTT/TLS 联网验收清单——面向Wi-Fi…」 口径核对（记录 D18-new-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-003）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-003）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-003）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-003）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-003）

---

**上一篇**：[串口 AT 模组与 UART 日志排错场景下的BLE 连接与 GATT 验收清单](./r05-002-checklist-ble-connect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：抓包与证据归档清单（CoAP/Thread）](./r05-004-checklist-packet-capture.md)
