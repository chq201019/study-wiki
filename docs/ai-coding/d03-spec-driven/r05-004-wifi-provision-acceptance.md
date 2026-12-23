---
title: "从需求到证据：Wi-Fi 配网验收标准"
description: "为 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant）编写验收标准：字段验收项编号与关联需求…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "wifi-provision", "topic/wifi"]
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

# 从需求到证据：Wi-Fi 配网验收标准

「从需求到证据：Wi-Fi 配网验收标准」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-new-004）。本页按验收标准组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词（补充：见「从需求到证据：Wi-Fi 配网验收标准」）。」，核验日期 2026-12-16；算例口径种子 3415 示例：帧长 63 B、CRC16=0x5827、RSSI -45 dBm、退避 1 s、输入约 935 token/输出约 175 token（示例单价折算 USD 0.00049）。

## 场景事实卡：从需求到证据：Wi-Fi 配网验收标准（D03-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D03-new-004 |
| 主题焦点 | 为 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant… · 记录 D03-new-004 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D03-new-004 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D03-new-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D03-new-004 |
| 验收指标 | 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。· 记录 D03-new-004 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D03-new-004 |

## 参数、时序与日志速查：从需求到证据：Wi-Fi 配网验收标准（D03-new-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D03-new-004） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3415 示例：帧长 63 B、CRC16=0x5827、RSSI -45 dBm、退避 1 s、输入约 935 token/输出约 175 token（示例单价折算 USD 0.00049） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-new-004 的版本、链接与复查周期 |

## 事实与参数记录（D03-new-004）

- **事实 1：** 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。（D03-new-004）
- **事实 2：** 每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则。（D03-new-004）
- **事实 3：** 网络类验收必须包含负面测试：错误密码 CONNACK 0x05、证书过期、断网 30 s 重连。（D03-new-004）
- **事实 4：** 量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。（D03-new-004）
- **事实 5：** 验收证据保存命令、版本、原始输出与时间戳，失败项不勾选。（D03-new-004）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D03-new-004）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D03-new-004）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D03-new-004）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D03-new-004）
- **事实 10：** 种子 3415 示例：帧长 63 B、CRC16=0x5827、RSSI -45 dBm、退避 1 s、输入约 935 token/输出约 175 token（示例单价折算 USD 0.00049）（D03-new-004）

## 工程边界与上下文：从需求到证据：Wi-Fi 配网验收标准（D03-new-004）

「从需求到证据：Wi-Fi 配网验收标准」（D03-new-004）不假设读者记住手册细节，先把 Wi-Fi STA/AP 配网与断连的寄存器/协议字段与验收标准的观测点放到同一证据目录。（记录 S3415-4356/1） 如果 ESP-IDF ESP32-S3 Wi-Fi 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S3415-4356/2）

检查 D03-new-004 时不要漏掉：ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D03-new-004）；把它对应到编号 S3415-4356 的命令输出。本页证据要求写明：2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D03-new-004），并据此记录 S3415-4356。工作底稿里应保留这一条：种子 3415 示例：帧长 63 B、CRC16=0x5827、RSSI -45 dBm、退避 1 s、输入约 935 token/输出约 175 token（示例单价折算 USD 0.00049）（D03-new-004）（D03-new-004 / S3415-4356）。

从 Wi-Fi STA/AP 配网与断连的观测点出发，SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE；D03-new-004 的复跑结果记入 S3415-4356。另一条可核验信息：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认）；它决定 Wi-Fi STA/AP 配网与断连的排错顺序与回退点（D03-new-004 / S3415-4356）（补充：见「从需求到证据：Wi-Fi 配网验收标准」）。记录 D03-new-004/S3415-4356 的示例参数：63 B 帧、0x5827 校验、-45 dBm、1 s 退避、935/175 token（USD 0.00049）。

每条结论都对应 ESP-IDF ESP32-S3 Wi-Fi 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D03-new-004）（补充：见「从需求到证据：Wi-Fi 配网验收标准」）。（记录 S3415-4356/3） 本页 D03-new-004 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3415-4356/4）

对 D03-new-004 而言，典型故障现象：sta 反复 disconnect reason=201/202，这是后续判定与回归的依据（S3415-4356）。在 Wi-Fi STA/AP 配网与断连任务里，典型故障现象：隐藏 SSID/中文 SSID 配网失败，随后用 D03-new-004/S3415-4356 的记录对照预期。本页证据要求写明：日志样例：I (1567) wifi:state: assoc -> run (0x0)，并据此记录 S3415-4356。编号 S3415-4356（D03-new-004）的算例条件：CRC16=0x5827，帧长 63 B，信号 -45 dBm，重试退避 1 s，预算 935+175 token（USD 0.00049）。

把「从需求到证据：Wi-Fi 配网验收标准」当作一次可复跑的小工程（D03-new-004）：对象 Wi-Fi STA/AP 配网与断连，关键约束 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，并用验收标准固定变量。（记录 S3415-4356/5） 本页 D03-new-004 的种子算例（S3415-4356）：帧长 63 B、CRC16=0x5827、RSSI -45 dBm、退避 1 s、输入约 935 token/输出约 175 token（USD 0.00049）。本页 D03-new-004 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3415-4356/6）

本页证据要求写明：验收标准缺少可测字段或版本引用，并据此记录 S3415-4356。在 Wi-Fi STA/AP 配网与断连任务里，目标 AP 仅 5 GHz 或信道不在 1–13 范围，随后用 D03-new-004/S3415-4356 的记录对照预期。复核清单第 D03-new-004 项：验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词（编号 S3415-4356）。

## 交付要点（8 条）（D03-new-004）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py set-target esp32s3 && idf.py menuconfig` 的退出码/摘要，再决定是否修改配置或代码。记录 D03-new-004：对象 Wi-Fi STA/AP 配网与断连，方法验收标准，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 wifi-provision-acceptance，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 3415 示例：帧长 63 B、CRC16=0x5827、RSSI -45 dBm、退避 1 s、输入约 935 token/输出约 175 token（示例单价折算 USD 0.00049）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3415 示例：帧长 63 B、CRC16=0x5827、RSSI -45 dBm、退避 1 s、输入约 935 token/输出约 175 token（示例单价折算 USD 0.00049） 仅用于说明计算口径。核验口径 D03-new-004：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py set-target esp32s3 && idf.py menuconfig` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D03-new-004：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。与异常路径；保留 `idf.py set-target esp32s3 && idf.py menuconfig` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D03-new-004）：验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D03-new-004）：验收标准缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3415 示例：帧长 63 B、CRC16=0x5827、RSSI -45 dBm、退避 1 s、输入约 935 token/输出约 175 token（示例单价折算 USD 0.00049） 记录。边界记录（D03-new-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py set-target esp32s3 && idf.py menuconfig` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D03-new-004）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D03-new-004）

以下命令按 Wi-Fi STA/AP 配网与断连与验收标准的路径改写后执行，输出与版本需保存到证据目录（记录 D03-new-004）（补充：见「从需求到证据：Wi-Fi 配网验收标准」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 3415 示例：帧长 63 B、CRC16=0x5827、RSSI -45 dBm、退避 1 s、输入约 935 token/输出约 175 token（示例单价折算 USD 0.00049）
sha256sum evidence_D03-new-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 验收标准字段模板（D03-new-004）

```yaml
- field: "验收项编号与关联需求"
- field: "前置条件与环境"
- field: "操作步骤/命令"
- field: "期望结果（可观测）"
- field: "判定方式（自动/人工）"
- field: "证据与签字"
  source: "ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因…"
  acceptance: "10 次上电自动重连 ≥9 次成功且 <15 s"
  status: draft
```

## 记录与判定表（D03-new-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「从需求到证据：Wi-Fi 配网验收标准」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「从需求到证据：Wi-Fi 配网验收标准」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「从需求到证据：Wi-Fi 配网验收标准」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「从需求到证据：Wi-Fi 配网验收标准」核对：验收标准使用 Given-When-Then… | 是否满足「验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式…」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-new-004） |
| 检查维度 5 | 「从需求到证据：Wi-Fi 配网验收标准」核对：每条验收项对应一条可执行命令：pytest 用例… | 是否满足「每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言…」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-new-004） |

## token/重试预算表（D03-new-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 935 token / 输出约 175 token | 按示例单价折算 USD 0.00049；种子 3415 示例：帧长 63 B、CRC16=0x5827、RSSI -45 dBm、退避 1 s、输入约 935 token/输出约 175 token（示例单价折算 USD 0.00049） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -45 dBm，帧长 63 B，CRC16=0x5827 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-new-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D03-new-004）

- **误区 1：** 把「验收标准缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-new-004）。纠正：规格与测试/接口契约不一致（记录 D03-new-004）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D03-new-004）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D03-new-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-new-004）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D03-new-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3415 示例：帧长 63 B、CRC16=0x5827、RSSI -45 dBm、退避 1 s、输入约 935 token/输出约 175 token（示例单价折算 USD 0.00049） 仅作口径说明，上板需仪器与环境记录（D03-new-004）。纠正：验收标准缺少可测字段或版本引用（记录 D03-new-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-new-004）。纠正：规格与测试/接口契约不一致（记录 D03-new-004）。

## 核对清单（D03-new-004）

- [ ] 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。（D03-new-004）
- [ ] 每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则。（D03-new-004）
- [ ] 网络类验收必须包含负面测试：错误密码 CONNACK 0x05、证书过期、断网 30 s 重连。（D03-new-004）
- [ ] 量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。（D03-new-004）
- [ ] 验收证据保存命令、版本、原始输出与时间戳，失败项不勾选。（D03-new-004）
- [ ] 字段带型号/版本/来源章节（D03-new-004）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D03-new-004）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D03-new-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-new-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-new-004）

## 关联阅读（D03-new-004）

- 配套深化页：[r05-deepen-004-wifi-provision-acceptance-automation.md](r05-deepen-004-wifi-provision-acceptance-automation.md)
- 同模块关联：[r05-012-mqtt-tls-adr.md](r05-012-mqtt-tls-adr.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 引用来源与核验（D03-new-004）

以下来源用于「从需求到证据：Wi-Fi 配网验收标准」 口径核对（记录 D03-new-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）

---

**上一篇**：[Wi-Fi STA/AP 配网与断连接口契约撰写指南](./r05-003-wifi-provision-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi 配网项目测试计划字段与判定表](./r05-005-wifi-provision-testplan.md)
