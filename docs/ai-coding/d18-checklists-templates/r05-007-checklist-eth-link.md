---
title: "Wi-Fi STA/AP 配网与断连场景下的以太网链路验收清单"
description: "PHY/RJ45/RMII/链路与吞吐验收清单；结合 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…（核验日期 2026-12-16）。"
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

# Wi-Fi STA/AP 配网与断连场景下的以太网链路验收清单

「Wi-Fi STA/AP 配网与断连场景下的以太网链路验收清单」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-new-007）。本页按以太网链路验收清单组织：验收命令为 `ethtool eth0 | grep -E 'Speed|Duplex|Link'`，通过标准为「PHY 通信/ID 正确」，核验日期 2026-12-16；算例口径种子 8868 示例：帧长 116 B、CRC16=0x7764、RSSI -53 dBm、退避 8 s、输入约 788 token/输出约 348 token（示例单价折算 USD 0.000654）。

## 本页信息卡：Wi-Fi STA/AP 配网与断连场景…（D18-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D18-new-007 |
| 主题焦点 | PHY/RJ45/RMII/链路与吞吐验收清单；结合 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W)… · 记录 D18-new-007 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D18-new-007 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D18-new-007 |
| 主验证命令 | `ethtool eth0 \| grep -E 'Speed\|Duplex\|Link'` · 记录 D18-new-007 |
| 验收指标 | PHY 通信/ID 正确 · 记录 D18-new-007 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D18-new-007 |

## 参数、时序与日志速查：Wi-Fi STA/AP 配网与断连场景下的…（D18-new-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D18-new-007） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8868 示例：帧长 116 B、CRC16=0x7764、RSSI -53 dBm、退避 8 s、输入约 788 token/输出约 348 token（示例单价折算 USD 0.000654） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-new-007 的版本、链接与复查周期 |

## 事实与参数记录（D18-new-007）

- **事实 1：** 检查：PHYID 可读、BMCR/BMSR 状态、link up 时间、速率/双工协商、ping 丢包、CRC 错误、拔插恢复。（D18-new-007）
- **事实 2：** 吞吐/长稳：1 h 大包/小包、1000 包 ping 0 丢包、无 CRC/丢弃增长。（D18-new-007）
- **事实 3：** 硬件检查：50 MHz 时钟、差分对、变压器中心抽头、屏蔽壳接地、供电纹波。（D18-new-007）
- **事实 4：** 每项附命令/读数与判定。（D18-new-007）
- **事实 5：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D18-new-007）
- **事实 6：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D18-new-007）
- **事实 7：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D18-new-007）
- **事实 8：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D18-new-007）
- **事实 9：** PHY/RJ45/RMII/链路与吞吐验收清单：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D18-new-007）
- **事实 10：** 种子 8868 示例：帧长 116 B、CRC16=0x7764、RSSI -53 dBm、退避 8 s、输入约 788 token/输出约 348 token（示例单价折算 USD 0.000654）（D18-new-007）

## 场景拆解与适用边界：Wi-Fi STA/AP 配网与断连场景…（D18-new-007）

对「Wi-Fi STA/AP 配网与断连场景下的以太网链路验收清单」而言（D18-new-007），最省时间的顺序是先核对 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按以太网链路验收清单执行并保留 `ethtool eth0 | grep -E 'Speed|Duplex|Link'` 的原始输出。（记录 S8868-0008/1） 团队复用时把本页的检查清单和模板放入 Wi-Fi STA/AP 配网与断连的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S8868-0008/2）

复核 D18-new-007 时逐字确认：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认）（S8868-0008）。检查 D18-new-007 时不要漏掉：典型故障现象：sta 反复 disconnect reason=201/202；把它对应到编号 S8868-0008 的命令输出。将典型故障现象：隐藏 SSID/中文 SSID 配网失败列为 D18-new-007 的必填证据（编号 S8868-0008）。

在 Wi-Fi STA/AP 配网与断连任务里，日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1，随后用 D18-new-007/S8868-0008 的记录对照预期。从 Wi-Fi STA/AP 配网与断连的观测点出发，日志样例：W (3200) wifi:reason 204 handshake timeout；D18-new-007 的复跑结果记入 S8868-0008。本页 D18-new-007 的种子算例（S8868-0008）：帧长 116 B、CRC16=0x7764、RSSI -53 dBm、退避 8 s、输入约 788 token/输出约 348 token（USD 0.000654）。

事实依据来自 ESP-IDF ESP32-S3 Wi-Fi 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…（补充：见「Wi-Fi STA/AP 配网与断连场景下的以太网链路验收清单」）。（记录 S8868-0008/3） 记录 D18-new-007 的下一步：按 `ethtool eth0 | grep -E 'Speed|Duplex|Link'` 复跑并保存输出；若仍失败，把只测百兆不测千兆协商写成最小反例。（记录 S8868-0008/4）

对 D18-new-007 而言，PHY 通信/ID 正确，这是后续判定与回归的依据（S8868-0008）。执行以太网链路验收清单时注意：1 h 丢包/CRC 为 0；最终由 D18-new-007 的清单核验（S8868-0008）。将上电读取 PHY 寄存器与 link 状态列为 D18-new-007 的必填证据（编号 S8868-0008）。示例值核对行（D18-new-007 / S8868-0008）：116 B、CRC16=0x7764、-53 dBm、退避 8 s、token 788/348、费用 USD 0.000654。

页面 D18-new-007 以 Wi-Fi STA/AP 配网与断连为中心，不做范围外改动；主线以太网链路验收清单，种子 8868 示例：帧长 116 B、CRC16=0x7764、RSSI -53 dBm、退避 8 s、输入约 788 token/输出约 348 token（示例单价折算 USD 0.000654）。（记录 S8868-0008/5） 本页 S8868-0008 复算样例：0x7764（CRC16）、116 B 载荷、-53 dBm、8 s、788/348 token、USD 0.000654，记录于 D18-new-007。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「Wi-Fi STA/AP 配网与断连场景下的以太网链路验收清单」）。（记录 S8868-0008/6）

对 D18-new-007 而言，检查：PHYID 可读、BMCR/BMSR 状态、link up 时间、速率/双工协商、ping 丢包、CRC 错误、拔插恢复。（D18-new-007），这是后续判定与回归的依据（S8868-0008）。结合以太网链路验收清单，硬件检查：50 MHz 时钟、差分对、变压器中心抽头、屏蔽壳接地、供电纹波。（D18-new-007）；若与预期不符，按 S8868-0008 回到原始证据定位（D18-new-007）。具体到 D18-new-007：ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D18-new-007）。

## 核心操作要点（8 条）（D18-new-007）

1. **范围与完成定义。** 处理「Wi-Fi STA/AP 配网与断连场景下的以太网链路验收清单」时先固定完成定义：以 `ethtool eth0 | grep -E 'Speed|Duplex|Link'` 复跑并满足「PHY 通信/ID 正确」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D18-new-007：对象 Wi-Fi STA/AP 配网与断连，方法以太网链路验收清单，验收命令 `ethtool eth0 | grep -E 'Speed|Duplex|Link'`。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本、章节与本地 `ethtool eth0 | grep -E 'Speed|Duplex|Link'` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 checklist-eth-link，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 8868 示例：帧长 116 B、CRC16=0x7764、RSSI -53 dBm、退避 8 s、输入约 788 token/输出约 348 token（示例单价折算 USD 0.000654）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8868 示例：帧长 116 B、CRC16=0x7764、RSSI -53 dBm、退避 8 s、输入约 788 token/输出约 348 token（示例单价折算 USD 0.000654） 仅用于说明计算口径。核验口径 D18-new-007：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D18-new-007：先执行 `ethtool eth0 | grep -E 'Speed|Duplex|Link'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 PHY 通信/ID 正确与异常路径；保留 `ethtool eth0 | grep -E 'Speed|Duplex|Link'` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D18-new-007）：PHY 通信/ID 正确；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D18-new-007）：只测百兆不测千兆协商；次级风险忽略 CRC 错误缓慢增长。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D18-new-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `ethtool eth0 | grep -E 'Speed|Duplex|Link'` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D18-new-007）：下次重跑 `ethtool eth0 | grep -E 'Speed|Duplex|Link'`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D18-new-007）

以下命令按 Wi-Fi STA/AP 配网与断连与以太网链路验收清单的路径改写后执行，输出与版本需保存到证据目录（记录 D18-new-007）。

```bash
ethtool eth0 | grep -E 'Speed|Duplex|Link'
ethtool -S eth0 | grep -Ei 'crc|drop|err'
ip -s link show eth0
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
# 证据保存与校验：种子 8868 示例：帧长 116 B、CRC16=0x7764、RSSI -53 dBm、退避 8 s、输入约 788 token/输出约 348 token（示例单价折算 USD 0.000654）
sha256sum evidence_D18-new-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-new-007）

```json
{
  "topic": "checklist-eth-link",
  "domain": "wifi-provision",
  "steps": [
    "检查原理图/PCB 与时钟。",
    "上电读取 PHY 寄存器与 link 状态。"
  ],
  "checks": [
    "PHY 通信/ID 正确",
    "link up 与速率符合预期",
    "1 h 丢包/CRC 为 0"
  ],
  "source": "ESP-IDF ESP32-S3 Wi-Fi 文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D18-new-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Wi-Fi STA/AP 配网与断连场景下的以太网链…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「Wi-Fi STA/AP 配网与断连场景下的以太网链…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「Wi-Fi STA/AP 配网与断连场景下的以太网链…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「Wi-Fi STA/AP 配网与断连场景下的以太网链…」核对：PHY 通信/ID 正确 | 是否满足「PHY 通信/ID 正确」 | 命令 `ethtool eth0 \| grep -E 'Speed\|Duplex\|Link'`… | 通过 / 需复核（D18-new-007） |
| 检查维度 5 | 「Wi-Fi STA/AP 配网与断连场景下的以太网链…」核对：link up 与速率符合预期 | 是否满足「link up 与速率符合预期」 | 命令 `ethtool eth0 \| grep -E 'Speed\|Duplex\|Link'`… | 通过 / 需复核（D18-new-007） |

## token/重试预算表（D18-new-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 788 token / 输出约 348 token | 按示例单价折算 USD 0.000654；种子 8868 示例：帧长 116 B、CRC16=0x7764、RSSI -53 dBm、退避 8 s、输入约 788 token/输出约 348 token（示例单价折算 USD 0.000654） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -53 dBm，帧长 116 B，CRC16=0x7764 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-new-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D18-new-007）

- **误区 1：** 把「只测百兆不测千兆协商」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-new-007）。纠正：忽略 CRC 错误缓慢增长（记录 D18-new-007）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D18-new-007）。纠正：拔插不稳定（记录 D18-new-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖忽略 CRC 错误缓慢增长，必须保留失败输出与 diff（D18-new-007）。纠正：时钟/电源未实测（记录 D18-new-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8868 示例：帧长 116 B、CRC16=0x7764、RSSI -53 dBm、退避 8 s、输入约 788 token/输出约 348 token（示例单价折算 USD 0.000654） 仅作口径说明，上板需仪器与环境记录（D18-new-007）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D18-new-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-new-007）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D18-new-007）。

## 签字前检查（D18-new-007）

- [ ] PHY 通信/ID 正确（D18-new-007）
- [ ] link up 与速率符合预期（D18-new-007）
- [ ] 1 h 丢包/CRC 为 0（D18-new-007）
- [ ] 拔插 10 次恢复（D18-new-007）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D18-new-007）
- [ ] 日志无 reason 201/202 连续刷屏（D18-new-007）
- [ ] 已保存 `ethtool eth0 | grep -E 'Speed|Duplex|Link'` 的原始输出、退出码与版本/日期（2026-12-16）（D18-new-007）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D18-new-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-new-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-new-007）

## 关联页面（D18-new-007）

- 配套深化页：[r05-deepen-007-checklist-eth-link-egress-offline.md](r05-deepen-007-checklist-eth-link-egress-offline.md)
- 同模块关联：[r05-006-checklist-weaknet-test.md](r05-006-checklist-weaknet-test.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 引用来源与核验（D18-new-007）

以下来源用于「Wi-Fi STA/AP 配网与断连场景下的以太网链路验收清单」 口径核对（记录 D18-new-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-007）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-007）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-007）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-007）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-007）

---

**上一篇**：[弱网/断网测试清单：AT/UART 实战](./r05-006-checklist-weaknet-test.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[日志与数据脱敏清单——面向CoAP/Thread的操作与验收](./r05-008-checklist-log-redaction.md)
