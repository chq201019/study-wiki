---
title: "Wi-Fi STA/AP 配网与断连 接口契约撰写指南"
description: "为 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant）编写 接口契约：字段 接口/协议名称与版本…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r05", "规格驱动开发", "新写", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps()/set_storage()"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi STA/AP 配网与断连 接口契约撰写指南

「Wi-Fi STA/AP 配网与断连 接口契约撰写指南」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-new-003）。 本页按 接口契约 组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON…」，核验日期 2026-12-16；算例口径 种子 3318 示例：帧长 86 B、CRC16=0x3C16、RSSI -58 dBm、退避 8 s、输入约 838 token/输出约 558 token（示例单价折算 USD 0.000921）。

## 事实速查与参数表：Wi-Fi STA/AP 配网与断连…（D03-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D03-new-003 |
| 主题焦点 | 为 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant… · 记录 D03-new-003 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D03-new-003 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D03-new-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D03-new-003 |
| 验收指标 | 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON… · 记录 D03-new-003 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D03-new-003 |

## 寄存器与命令速查：Wi-Fi STA/AP 配网与断连…（D03-new-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D03-new-003） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3318 示例：帧长 86 B、CRC16=0x3C16、RSSI -58 dBm、退避 8 s、输入约 838 token/输出约 558 token（示例单价折算 USD 0.000921） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-new-003 的版本、链接与复查周期 |

## 可核验事实清单（D03-new-003）

- **事实 1：** 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON schema 字段与类型。（D03-new-003）
- **事实 2：** 错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理。（D03-new-003）
- **事实 3：** 契约声明超时与重试：如连接 10 s、请求 5 s、重试最多 3 次、退避 1/2/4 s，幂等键为 packet_id。（D03-new-003）
- **事实 4：** 寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-new-003）
- **事实 5：** 版本变更遵循兼容原则：新增字段可选，删除/改名需升版本并保留过渡期。（D03-new-003）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D03-new-003）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D03-new-003）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D03-new-003）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D03-new-003）
- **事实 10：** 种子 3318 示例：帧长 86 B、CRC16=0x3C16、RSSI -58 dBm、退避 8 s、输入约 838 token/输出约 558 token（示例单价折算 USD 0.000921）（D03-new-003）

## 场景拆解与工程边界：Wi-Fi STA/AP 配网与断连…（D03-new-003）

D03-new-003 记录的对象为 Wi-Fi STA/AP 配网与断连，主验证命令 `idf.py set-target esp32s3 && idf.py menuconfig`；本文用 接口契约 组织事实、操作与反例，种子 3318 示例：帧长 86 B、CRC16=0x3C16、RSSI -58 dBm、退避 8 s、输入约 838 token/输出约 558 token（示例单价折算 USD 0.000921）。（记录 S3318-4075/1） 事实依据来自 ESP-IDF ESP32-S3 Wi-Fi 文档 与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…。（记录 S3318-4075/2）

在 D03-new-003 的核查（编号 S3318-4075）中，错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理。（D03-new-003）。 检查 D03-new-003 时不要漏掉：寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-new-003）；把它对应到编号 S3318-4075 的命令输出。 具体到 D03-new-003：ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D03-new-003）。

从 Wi-Fi STA/AP 配网与断连 的观测点出发，ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号（补充：见「Wi-Fi STA/AP 配网与断连 接口契约撰写指南」）。（D03-new-003）；D03-new-003 的复跑结果记入 S3318-4075。 在 Wi-Fi STA/AP 配网与断连 任务里，WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置（补充：见「Wi-Fi STA/AP 配网与断连 接口契约撰写指南」）。（D03-new-003），随后用 D03-new-003/S3318-4075 的记录对照预期。 编号 S3318-4075（D03-new-003）的算例条件：CRC16=0x3C16，帧长 86 B，信号 -58 dBm，重试退避 8 s，预算 838+558 token（USD 0.000921）。

操作时先读 ESP-IDF ESP32-S3 Wi-Fi 文档 的版本与章节，再对照本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出；若结果不符，回到 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 检查配置差异（补充：见「Wi-Fi STA/AP 配网与断连 接口契约撰写指南」）。（记录 S3318-4075/3） 本页 D03-new-003 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3318-4075/4）

复核清单第 D03-new-003 项：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE（编号 S3318-4075）。 把上述事实落到 Wi-Fi STA/AP 配网与断连 场景：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认），最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D03-new-003 / S3318-4075）（补充：见「Wi-Fi STA/AP 配网与断连 接口契约撰写指南」）。 把以下内容写入 D03-new-003 的复现记录：典型故障现象：sta 反复 disconnect reason=201/202（S3318-4075）。 本页 S3318-4075 复算样例：0x3C16（CRC16）、86 B 载荷、-58 dBm、8 s、838/558 token、USD 0.000921，记录于 D03-new-003。

「Wi-Fi STA/AP 配网与断连 接口契约撰写指南」（D03-new-003）不假设读者记住手册细节，先把 Wi-Fi STA/AP 配网与断连 的寄存器/协议字段与 接口契约 的观测点放到同一证据目录。（记录 S3318-4075/5） 本页 S3318-4075 复算样例：0x3C16（CRC16）、86 B 载荷、-58 dBm、8 s、838/558 token、USD 0.000921，记录于 D03-new-003。 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「Wi-Fi STA/AP 配网与断连 接口契约撰写指南」）。（记录 S3318-4075/6）

在 D03-new-003 的证据表中补一行：典型故障现象：隐藏 SSID/中文 SSID 配网失败（编号 S3318-4075）。 从 Wi-Fi STA/AP 配网与断连 的观测点出发，日志样例：I (1567) wifi:state: assoc -> run (0x0)；D03-new-003 的复跑结果记入 S3318-4075。 现场核对项（D03-new-003）：接口契约 缺少可测字段或版本引用，同时保留 S3318-4075 的原始输出。

## 落地步骤要点（8 条）（D03-new-003）

1. **范围与完成定义。** 「Wi-Fi STA/AP 配网与断连 接口契约撰写指南」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法 接口契约，禁止把示例值当实测，任何范围外优化另立任务。 记录 D03-new-003：对象 Wi-Fi STA/AP 配网与断连，方法 接口契约，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本、章节与本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 wifi-provision-contract，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算 种子 3318 示例：帧长 86 B、CRC16=0x3C16、RSSI -58 dBm、退避 8 s、输入约 838 token/输出约 558 token（示例单价折算 USD 0.000921）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 3318 示例：帧长 86 B、CRC16=0x3C16、RSSI -58 dBm、退避 8 s、输入约 838 token/输出约 558 token（示例单价折算 USD 0.000921） 仅用于说明计算口径。 核验口径 D03-new-003：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D03-new-003：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D03-new-003）：接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON…；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D03-new-003）：接口契约 缺少可测字段或版本引用；次级风险 规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D03-new-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D03-new-003）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D03-new-003）

以下命令按 Wi-Fi STA/AP 配网与断连 与 接口契约 的路径改写后执行，输出与版本需保存到证据目录（记录 D03-new-003）（补充：见「Wi-Fi STA/AP 配网与断连 接口契约撰写指南」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 3318 示例：帧长 86 B、CRC16=0x3C16、RSSI -58 dBm、退避 8 s、输入约 838 token/输出约 558 token（示例单价折算 USD 0.000921）
sha256sum evidence_D03-new-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 接口契约 字段模板（D03-new-003）

```yaml
- field: "接口/协议名称与版本"
- field: "端点/主题/资源/寄存器地址"
- field: "字段/参数/单位/范围"
- field: "错误码与重试语义"
- field: "超时/重连/QoS/幂等"
- field: "示例请求与响应"
  source: "ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因…"
  acceptance: "10 次上电自动重连 ≥9 次成功且 <15 s"
  status: draft
```

## 检查维度对照（D03-new-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Wi-Fi STA/AP 配网与断连…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「Wi-Fi STA/AP 配网与断连…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「Wi-Fi STA/AP 配网与断连…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「Wi-Fi STA/AP 配网与断连…」核对：接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS… | 是否满足「接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain…」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-new-003） |
| 检查维度 5 | 「Wi-Fi STA/AP 配网与断连…」核对：错误语义必须列全：CONNACK 0x04/0x05、ATT… | 是否满足「错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-new-003） |

## 资源与成本口径（D03-new-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 838 token / 输出约 558 token | 按示例单价折算 USD 0.000921；种子 3318 示例：帧长 86 B、CRC16=0x3C16、RSSI -58 dBm、退避 8 s、输入约 838 token/输出约 558 token（示例单价折算 USD 0.000921） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -58 dBm，帧长 86 B，CRC16=0x3C16 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-new-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D03-new-003）

- **误区 1：** 把「接口契约 缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-new-003）。 纠正：规格与测试/接口契约不一致（记录 D03-new-003）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节需与 Wi-Fi STA/AP 配网与断连 匹配（D03-new-003）。 纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D03-new-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-new-003）。 纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D03-new-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3318 示例：帧长 86 B、CRC16=0x3C16、RSSI -58 dBm、退避 8 s、输入约 838 token/输出约 558 token（示例单价折算 USD 0.000921） 仅作口径说明，上板需仪器与环境记录（D03-new-003）。 纠正：接口契约 缺少可测字段或版本引用（记录 D03-new-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-new-003）。 纠正：规格与测试/接口契约不一致（记录 D03-new-003）。

## 放行检查（D03-new-003）

- [ ] 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON schema 字段与类型。（D03-new-003）
- [ ] 错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理。（D03-new-003）
- [ ] 契约声明超时与重试：如连接 10 s、请求 5 s、重试最多 3 次、退避 1/2/4 s，幂等键为 packet_id。（D03-new-003）
- [ ] 寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-new-003）
- [ ] 版本变更遵循兼容原则：新增字段可选，删除/改名需升版本并保留过渡期。（D03-new-003）
- [ ] 字段带型号/版本/来源章节（D03-new-003）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D03-new-003）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节并标注来源（D03-new-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-new-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-new-003）

## 关联阅读（D03-new-003）

- R05 配套深化页：[r05-deepen-003-wifi-provision-contract-weaknet-stress.md](r05-deepen-003-wifi-provision-contract-weaknet-stress.md)
- R05 原位补强原页：[r01-009-template-spec-tools.md](r01-009-template-spec-tools.md)
- 同模块关联：[r05-009-ble-gatt-acceptance.md](r05-009-ble-gatt-acceptance.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与访问日期（D03-new-003）

以下来源用于「Wi-Fi STA/AP 配网与断连 接口契约撰写指南」R05 口径核对（记录 D03-new-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）
