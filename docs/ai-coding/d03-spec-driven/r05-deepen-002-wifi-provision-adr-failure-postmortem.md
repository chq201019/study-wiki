---
title: "深化：架构决策记录 ADR模板：Wi-Fi 配网协议栈规格包——失败案例复盘"
description: "失败案例复盘：围绕「架构决策记录 ADR模板：Wi-Fi 配网协议栈规格包」补充规格变更影响、证据链审计、反例与跨平台迁移检查表（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r05-002-wifi-provision-adr.md"
manual_ref: "ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps()/set_storage()"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 架构决策记录 ADR模板：Wi-Fi 配网协议栈规格包——失败案例复盘

「深化：架构决策记录 ADR模板：Wi-Fi 配网协议栈规格包——失败案例复盘」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-deepen-002）。本页按架构决策记录 ADR 组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因（补充：见「深化：架构决策记录 ADR模板：Wi-Fi 配网协议栈规格包——失败案例复盘」）。」，核验日期 2026-12-16；算例口径种子 3234 示例：帧长 122 B、CRC16=0x4E02、RSSI -84 dBm、退避 16 s、输入约 754 token/输出约 474 token（示例单价折算 USD 0.000795）。

## 对象、参数与验收锚点：深化：架构决策记录 ADR模板…（D03-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D03-deepen-002 |
| 主题焦点 | 失败案例复盘：围绕「架构决策记录 ADR模板：Wi-Fi 配网协议栈规格包」补充规格变更影响、证据链审计、反例与跨平台迁移检查表 · 记录 D03-deepen-002 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D03-deepen-002 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D03-deepen-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D03-deepen-002 |
| 验收指标 | ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。· 记录 D03-deepen-002 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D03-deepen-002 |

## 关键字段与命令速查表：深化：架构决策记录 ADR模板：Wi-Fi…（D03-deepen-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D03-deepen-002） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3234 示例：帧长 122 B、CRC16=0x4E02、RSSI -84 dBm、退避 16 s、输入约 754 token/输出约 474 token（示例单价折算 USD 0.000795） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-deepen-002 的版本、链接与复查周期 |

## 核验事实列表（D03-deepen-002）

- **事实 1：** ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。（D03-deepen-002）
- **事实 2：** 嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）。（D03-deepen-002）
- **事实 3：** ADR 状态可演进：Superseded 时应指向新 ADR 编号，保留历史链接。（D03-deepen-002）
- **事实 4：** ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文。（D03-deepen-002）
- **事实 5：** 协议栈选择 ADR 示例：LwIP vs W5500 硬件栈、Mosquitto 桥接 vs 直连、Thread vs Zigbee。（D03-deepen-002）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D03-deepen-002）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D03-deepen-002）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D03-deepen-002）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D03-deepen-002）
- **事实 10：** 种子 3234 示例：帧长 122 B、CRC16=0x4E02、RSSI -84 dBm、退避 16 s、输入约 754 token/输出约 474 token（示例单价折算 USD 0.000795）（D03-deepen-002）

## 对象拆解与边界：深化：架构决策记录 ADR模板…（D03-deepen-002）

对「深化：架构决策记录 ADR模板：Wi-Fi 配网协议栈规格包——失败案例复盘」而言（D03-deepen-002），最省时间的顺序是先核对 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按架构决策记录 ADR 执行并保留 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出（补充：见「深化：架构决策记录 ADR模板：Wi-Fi 配网协议栈规格包——失败案例复盘」）。（记录 S3234-3555/1） 操作时先读 ESP-IDF ESP32-S3 Wi-Fi 文档的版本与章节，再对照本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出；若结果不符，回到 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 检查配置差异。（记录 S3234-3555/2）

记录 D03-deepen-002 的关键前提：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE；对应 S3234-3555 的证据文件。对 D03-deepen-002 的验收而言，认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认）；核对通过后登记 S3234-3555。现场核对项（D03-deepen-002）：典型故障现象：sta 反复 disconnect reason=201/202，同时保留 S3234-3555 的原始输出。

从 Wi-Fi STA/AP 配网与断连的观测点出发，典型故障现象：拿到 IP 后 DNS 解析失败；D03-deepen-002 的复跑结果记入 S3234-3555。在执行记录中补充：日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1，并由 D03-deepen-002 的验收清单核对（S3234-3555）。本页 S3234-3555 复算样例：0x4E02（CRC16）、122 B 载荷、-84 dBm、16 s、754/474 token、USD 0.000795，记录于 D03-deepen-002。

执行顺序采用单变量：先记录基线 `idf.py set-target esp32s3 && idf.py menuconfig`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「深化：架构决策记录 ADR模板：Wi-Fi 配网协议栈规格包——失败案例复盘」）。（记录 S3234-3555/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S3234-3555/4）

在 D03-deepen-002 的核查（编号 S3234-3555）中，日志样例：W (3200) wifi:reason 204 handshake timeout。把上述事实落到 Wi-Fi STA/AP 配网与断连场景：规格与测试/接口契约不一致，最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D03-deepen-002 / S3234-3555）（补充：见「深化：架构决策记录 ADR模板：Wi-Fi 配网协议栈规格包——失败案例复盘」）。在 D03-deepen-002 的核查（编号 S3234-3555）中，密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。编号 S3234-3555（D03-deepen-002）的算例条件：CRC16=0x4E02，帧长 122 B，信号 -84 dBm，重试退避 16 s，预算 754+474 token（USD 0.000795）。

对「深化：架构决策记录 ADR模板：Wi-Fi 配网协议栈规格包——失败案例复盘」而言（D03-deepen-002），最省时间的顺序是先核对 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按架构决策记录 ADR 执行并保留 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出（补充：见「深化：架构决策记录 ADR模板：Wi-Fi 配网协议栈规格包——失败案例复盘」）。（记录 S3234-3555/5） 编号 S3234-3555（D03-deepen-002）的算例条件：CRC16=0x4E02，帧长 122 B，信号 -84 dBm，重试退避 16 s，预算 754+474 token（USD 0.000795）。记录 D03-deepen-002 的下一步：按 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并保存输出；若仍失败，把 ADR 缺少可测字段或版本引用写成最小反例。（记录 S3234-3555/6）

围绕 D03-deepen-002，嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）；该条对应记录编号 S3234-3555。针对架构决策记录 ADR 的落地：ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文；把 D03-deepen-002 的判定结果写入 S3234-3555。具体到 D03-deepen-002：填写架构决策记录 ADR字段并标注来源。

## 关键结论与口径（8 条）（D03-deepen-002）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py set-target esp32s3 && idf.py menuconfig` 的退出码/摘要，再决定是否修改配置或代码。记录 D03-deepen-002：对象 Wi-Fi STA/AP 配网与断连，方法架构决策记录 ADR，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本、章节与本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 wifi-provision-adr-failure-postmortem，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 3234 示例：帧长 122 B、CRC16=0x4E02、RSSI -84 dBm、退避 16 s、输入约 754 token/输出约 474 token（示例单价折算 USD 0.000795）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3234 示例：帧长 122 B、CRC16=0x4E02、RSSI -84 dBm、退避 16 s、输入约 754 token/输出约 474 token（示例单价折算 USD 0.000795） 仅用于说明计算口径。核验口径 D03-deepen-002：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D03-deepen-002：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D03-deepen-002）：ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：ADR 缺少可测字段或版本引用；次级风险：规格与测试/接口契约不一致。两者都应写成反例/失败注入并加入回归集。反例记录（D03-deepen-002）：ADR 缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3234 示例：帧长 122 B、CRC16=0x4E02、RSSI -84 dBm、退避 16 s、输入约 754 token/输出约 474 token（示例单价折算 USD 0.000795） 记录。边界记录（D03-deepen-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D03-deepen-002）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D03-deepen-002）

以下命令按 Wi-Fi STA/AP 配网与断连与架构决策记录 ADR 的路径改写后执行，输出与版本需保存到证据目录（记录 D03-deepen-002）（补充：见「深化：架构决策记录 ADR模板：Wi-Fi 配网协议栈规格包——失败案例复盘」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 3234 示例：帧长 122 B、CRC16=0x4E02、RSSI -84 dBm、退避 16 s、输入约 754 token/输出约 474 token（示例单价折算 USD 0.000795）
sha256sum evidence_D03-deepen-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 架构决策记录 ADR 字段模板（D03-deepen-002）

```yaml
- field: "标题与状态（Proposed/Accepted/Superseded）"
- field: "背景与约束"
- field: "候选方案（≥2）"
- field: "决策与理由"
- field: "后果与风险"
- field: "复查日期与关联 ADR"
  source: "ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因…"
  acceptance: "10 次上电自动重连 ≥9 次成功且 <15 s"
  status: draft
```

## 记录与判定表（D03-deepen-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：架构决策记录 ADR模板：Wi-Fi…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：架构决策记录 ADR模板：Wi-Fi…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：架构决策记录 ADR模板：Wi-Fi…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：架构决策记录 ADR模板：Wi-Fi…」核对：ADR 记录为什么选 A 不选 B，必须列出至少 2… | 是否满足「ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-deepen-002） |
| 检查维度 5 | 「深化：架构决策记录 ADR模板：Wi-Fi…」核对：嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如… | 是否满足「嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部…」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-deepen-002） |

## 预算、重试与时间口径（D03-deepen-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 754 token / 输出约 474 token | 按示例单价折算 USD 0.000795；种子 3234 示例：帧长 122 B、CRC16=0x4E02、RSSI -84 dBm、退避 16 s、输入约 754 token/输出约 474 token（示例单价折算 USD 0.000795） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -84 dBm，帧长 122 B，CRC16=0x4E02 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-deepen-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D03-deepen-002）

- **误区 1：** 把「ADR 缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-deepen-002）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-002）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D03-deepen-002）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D03-deepen-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-deepen-002）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D03-deepen-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3234 示例：帧长 122 B、CRC16=0x4E02、RSSI -84 dBm、退避 16 s、输入约 754 token/输出约 474 token（示例单价折算 USD 0.000795） 仅作口径说明，上板需仪器与环境记录（D03-deepen-002）。纠正：ADR 缺少可测字段或版本引用（记录 D03-deepen-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-deepen-002）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-002）。

## 核对清单（D03-deepen-002）

- [ ] ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。（D03-deepen-002）
- [ ] 嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）。（D03-deepen-002）
- [ ] ADR 状态可演进：Superseded 时应指向新 ADR 编号，保留历史链接。（D03-deepen-002）
- [ ] ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文。（D03-deepen-002）
- [ ] 协议栈选择 ADR 示例：LwIP vs W5500 硬件栈、Mosquitto 桥接 vs 直连、Thread vs Zigbee。（D03-deepen-002）
- [ ] 字段带型号/版本/来源章节（D03-deepen-002）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D03-deepen-002）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D03-deepen-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-deepen-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-deepen-002）

## 相关页面（D03-deepen-002）

- 基础页：[r05-002-wifi-provision-adr.md](r05-002-wifi-provision-adr.md)
- 同模块关联：[r05-deepen-018-coap-thread-contract-egress-offline.md](r05-deepen-018-coap-thread-contract-egress-offline.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 引用来源与核验（D03-deepen-002）

以下来源用于「深化：架构决策记录 ADR模板：Wi-Fi…」 口径核对（记录 D03-deepen-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）

---

**上一篇**：[Wi-Fi STA/AP 配网与断连产品需求文档 PRD：规格与验收——跨工具同](./r05-deepen-001-wifi-provision-prd-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi STA/AP 配网与断连接口契约撰写指南——弱网与并发压测](./r05-deepen-003-wifi-provision-contract-weaknet-stress.md)
