---
title: "嵌入式以太网 PHY 驱动与链路——面向Wi-Fi 配网的操作与验收"
description: "实现/调试 ESP-IDF/STM32 以太网初始化、PHY 地址、RMII 时钟与链路事件；结合 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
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

# 嵌入式以太网 PHY 驱动与链路——面向Wi-Fi 配网的操作与验收

「嵌入式以太网 PHY 驱动与链路——面向Wi-Fi 配网的操作与验收」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D15-new-008）。本页按嵌入式以太网 PHY 驱动与链路组织：验收命令为 `ethtool eth0 | grep -E 'Speed|Duplex|Link detected'`，通过标准为「上电 3 s 内 link up」，核验日期 2026-12-16；算例口径种子 5938 示例：帧长 66 B、CRC16=0xAB92、RSSI -93 dBm、退避 8 s、输入约 658 token/输出约 298 token（示例单价折算 USD 0.000555）。

## 场景事实卡：嵌入式以太网 PHY 驱动与链路——面向…（D15-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D15-new-008 |
| 主题焦点 | 实现/调试 ESP-IDF/STM32 以太网初始化、PHY 地址、RMII 时钟与链路事件；结合 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 /… · 记录 D15-new-008 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D15-new-008 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D15-new-008 |
| 主验证命令 | `ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected'` · 记录 D15-new-008 |
| 验收指标 | 上电 3 s 内 link up · 记录 D15-new-008 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D15-new-008 |

## 硬件/网络参数速查：嵌入式以太网 PHY 驱动与链路——面向Wi…（D15-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D15-new-008） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5938 示例：帧长 66 B、CRC16=0xAB92、RSSI -93 dBm、退避 8 s、输入约 658 token/输出约 298 token（示例单价折算 USD 0.000555） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D15-new-008 的版本、链接与复查周期 |

## 事实与参数记录（D15-new-008）

- **事实 1：** 确认 PHY 地址 strap、RMII 50 MHz 时钟来源（PHY 输出/外部晶振）与 MDIO 读写。（D15-new-008）
- **事实 2：** 初始化 MAC/PHY 后注册 link up/down 事件并启停 DHCP。（D15-new-008）
- **事实 3：** 核对 TX/RX descriptor、DMA 缓冲与内存对齐要求。（D15-new-008）
- **事实 4：** 排查 link down/丢包：示波器看时钟/复位、ethtool -S 看 CRC/丢包。（D15-new-008）
- **事实 5：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D15-new-008）
- **事实 6：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D15-new-008）
- **事实 7：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D15-new-008）
- **事实 8：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D15-new-008）
- **事实 9：** 实现/调试 ESP-IDF/STM32 以太网初始化、PHY 地址、RMII 时钟与链路事件：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D15-new-008）
- **事实 10：** 种子 5938 示例：帧长 66 B、CRC16=0xAB92、RSSI -93 dBm、退避 8 s、输入约 658 token/输出约 298 token（示例单价折算 USD 0.000555）（D15-new-008）

## 场景说明与限制条件：嵌入式以太网 PHY 驱动与链路——面向…（D15-new-008）

「嵌入式以太网 PHY 驱动与链路——面向Wi-Fi 配网的操作与验收」是 D15-new-008 的核心记录：对象 Wi-Fi STA/AP 配网与断连，方法嵌入式以太网 PHY 驱动与链路，所有数值均标注来源/测试条件，种子 5938 示例：帧长 66 B、CRC16=0xAB92、RSSI -93 dBm、退避 8 s、输入约 658 token/输出约 298 token（示例单价折算 USD 0.000555）。（记录 S5938-5816/1） 执行顺序采用单变量：先记录基线 `ethtool eth0 | grep -E 'Speed|Duplex|Link detected'`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S5938-5816/2）

现场记录要点：核对 TX/RX descriptor、DMA 缓冲与内存对齐要求。（D15-new-008）；填写时附上 D15-new-008 与编号 S5938-5816。具体到 D15-new-008：ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D15-new-008）。在 D15-new-008 的证据表中补一行：2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D15-new-008）（编号 S5938-5816）。

针对嵌入式以太网 PHY 驱动与链路的落地：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D15-new-008）；把 D15-new-008 的判定结果写入 S5938-5816。另一条可核验信息：种子 5938 示例：帧长 66 B、CRC16=0xAB92、RSSI -93 dBm、退避 8 s、输入约 658 token/输出约 298 token（示例单价折算 USD 0.000555）（D15-new-008）；它决定 Wi-Fi STA/AP 配网与断连的排错顺序与回退点（D15-new-008 / S5938-5816）。本页 D15-new-008 的种子算例（S5938-5816）：帧长 66 B、CRC16=0xAB92、RSSI -93 dBm、退避 8 s、输入约 658 token/输出约 298 token（USD 0.000555）。

关键参数包括 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，寄存器/协议字段涉及 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「嵌入式以太网 PHY 驱动与链路——面向Wi-Fi 配网的操作与验收」）。（记录 S5938-5816/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S5938-5816/4）

对 D15-new-008 而言，ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps/set_storage，这是后续判定与回归的依据（S5938-5816）。执行嵌入式以太网 PHY 驱动与链路时注意：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器；最终由 D15-new-008 的清单核验（S5938-5816）。把以下内容写入 D15-new-008 的复现记录：典型故障现象：拿到 IP 后 DNS 解析失败（S5938-5816）。编号 S5938-5816（D15-new-008）的算例条件：CRC16=0xAB92，帧长 66 B，信号 -93 dBm，重试退避 8 s，预算 658+298 token（USD 0.000555）。

本页 D15-new-008 的讨论边界限定在 Wi-Fi STA/AP 配网与断连：不做无关 refactor，只围绕嵌入式以太网 PHY 驱动与链路收集可验证证据，种子 5938 示例：帧长 66 B、CRC16=0xAB92、RSSI -93 dBm、退避 8 s、输入约 658 token/输出约 298 token（示例单价折算 USD 0.000555）。（记录 S5938-5816/5） 对 D15-new-008 的预算口径（S5938-5816）：输入 658 token、输出 298 token、折算 USD 0.000555；伴随 0xAB92/66 B/-93 dBm/8 s 的复算参数。完成后把本页 D15-new-008 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S5938-5816/6）

本页证据要求写明：日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1，并据此记录 S5938-5816。从风险控制角度，日志样例：W (3200) wifi:reason 204 handshake timeout；在 D15-new-008 中把它写成失败注入或回归用例（S5938-5816）。把以下内容写入 D15-new-008 的复现记录：DMA 描述符对齐/缓冲不足（S5938-5816）。

## 操作要点（8 条）（D15-new-008）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `ethtool eth0 | grep -E 'Speed|Duplex|Link detected'` 的退出码/摘要，再决定是否修改配置或代码。记录 D15-new-008：对象 Wi-Fi STA/AP 配网与断连，方法嵌入式以太网 PHY 驱动与链路，验收命令 `ethtool eth0 | grep -E 'Speed|Duplex|Link detected'`。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本、章节与本地 `ethtool eth0 | grep -E 'Speed|Duplex|Link detected'` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 fw-eth-link，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 5938 示例：帧长 66 B、CRC16=0xAB92、RSSI -93 dBm、退避 8 s、输入约 658 token/输出约 298 token（示例单价折算 USD 0.000555）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF ESP32-S3 Wi-Fi 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D15-new-008：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `ethtool eth0 | grep -E 'Speed|Duplex|Link detected'` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D15-new-008：先执行 `ethtool eth0 | grep -E 'Speed|Duplex|Link detected'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖上电 3 s 内 link up 与异常路径；保留 `ethtool eth0 | grep -E 'Speed|Duplex|Link detected'` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D15-new-008）：上电 3 s 内 link up；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D15-new-008）：RMII 时钟未启用/频率不对；次级风险 PHY 地址冲突。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 5938 示例：帧长 66 B、CRC16=0xAB92、RSSI -93 dBm、退避 8 s、输入约 658 token/输出约 298 token（示例单价折算 USD 0.000555） 记录。边界记录（D15-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D15-new-008）：下次重跑 `ethtool eth0 | grep -E 'Speed|Duplex|Link detected'`，更新来源日期与遗留项清单。

## 可执行示例与模板（D15-new-008）

以下命令按 Wi-Fi STA/AP 配网与断连与嵌入式以太网 PHY 驱动与链路的路径改写后执行，输出与版本需保存到证据目录（记录 D15-new-008）。

```bash
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -Ei 'err|drop|crc'
idf.py -p /dev/ttyUSB0 monitor
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
# 证据保存与校验：种子 5938 示例：帧长 66 B、CRC16=0xAB92、RSSI -93 dBm、退避 8 s、输入约 658 token/输出约 298 token（示例单价折算 USD 0.000555）
sha256sum evidence_D15-new-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D15-new-008）

```json
{
  "topic": "fw-eth-link",
  "domain": "wifi-provision",
  "steps": [
    "读 PHYID 与 BMCR/BMSR 确认通信。",
    "配置 RMII 引脚与时钟，启用链路事件。"
  ],
  "checks": [
    "上电 3 s 内 link up",
    "1000 包 ping 0 丢包",
    "1 h 无 CRC 增长"
  ],
  "source": "ESP-IDF ESP32-S3 Wi-Fi 文档",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D15-new-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「嵌入式以太网 PHY 驱动与链路——面向Wi-Fi…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「嵌入式以太网 PHY 驱动与链路——面向Wi-Fi…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「嵌入式以太网 PHY 驱动与链路——面向Wi-Fi…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「嵌入式以太网 PHY 驱动与链路——面向Wi-Fi…」核对：上电 3 s 内 link up | 是否满足「上电 3 s 内 link up」 | 命令 `ethtool eth0 \| grep -E 'Speed\|Duplex\|Link… | 通过 / 需复核（D15-new-008） |
| 检查维度 5 | 「嵌入式以太网 PHY 驱动与链路——面向Wi-Fi…」核对：1000 包 ping 0 丢包 | 是否满足「1000 包 ping 0 丢包」 | 命令 `ethtool eth0 \| grep -E 'Speed\|Duplex\|Link… | 通过 / 需复核（D15-new-008） |

## 时间窗口与预算（D15-new-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 658 token / 输出约 298 token | 按示例单价折算 USD 0.000555；种子 5938 示例：帧长 66 B、CRC16=0xAB92、RSSI -93 dBm、退避 8 s、输入约 658 token/输出约 298 token（示例单价折算 USD 0.000555） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -93 dBm，帧长 66 B，CRC16=0xAB92 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D15-new-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D15-new-008）

- **误区 1：** 把「RMII 时钟未启用/频率不对」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D15-new-008）。纠正：PHY 地址冲突（记录 D15-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D15-new-008）。纠正：复位时序/电源噪声（记录 D15-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 PHY 地址冲突，必须保留失败输出与 diff（D15-new-008）。纠正：DMA 描述符对齐/缓冲不足（记录 D15-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5938 示例：帧长 66 B、CRC16=0xAB92、RSSI -93 dBm、退避 8 s、输入约 658 token/输出约 298 token（示例单价折算 USD 0.000555） 仅作口径说明，上板需仪器与环境记录（D15-new-008）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D15-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D15-new-008）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D15-new-008）。

## 验收核对表（D15-new-008）

- [ ] 上电 3 s 内 link up（D15-new-008）
- [ ] 1000 包 ping 0 丢包（D15-new-008）
- [ ] 1 h 无 CRC 增长（D15-new-008）
- [ ] 拔插 10 次自动恢复（D15-new-008）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D15-new-008）
- [ ] 日志无 reason 201/202 连续刷屏（D15-new-008）
- [ ] 已保存 `ethtool eth0 | grep -E 'Speed|Duplex|Link detected'` 的原始输出、退出码与版本/日期（2026-12-16）（D15-new-008）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D15-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D15-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D15-new-008）

## 参考与互链（D15-new-008）

- 配套深化页：[r05-deepen-008-fw-eth-link-automation.md](r05-deepen-008-fw-eth-link-automation.md)
- 同模块关联：[r05-009-fw-lorawan-node.md](r05-009-fw-lorawan-node.md)
- 跨模块阅读 D18：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)

## 来源与核验日期（D15-new-008）

以下来源用于「嵌入式以太网 PHY 驱动与链路——面向Wi-Fi…」 口径核对（记录 D15-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-008）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-008）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-008）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-008）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-008）

---

**上一篇**：[串口 AT 模组与 UART 日志排错场景下的嵌入式 TLS 证书与时间同步](./r05-007-fw-tls-cert.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：LoRaWAN 节点固件实现（CoAP/Thread）](./r05-009-fw-lorawan-node.md)
