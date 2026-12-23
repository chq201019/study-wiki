---
title: "围绕Wi-Fi STA/AP 配网与断连的模板库与版本管理指南"
description: "模板库与版本管理在 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant）场景的落地：任务书/上下文分层…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "wifi-provision", "topic/wifi"]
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

# 围绕Wi-Fi STA/AP 配网与断连的模板库与版本管理指南

「围绕Wi-Fi STA/AP 配网与断连的模板库与版本管理指南」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-new-026）。本页按模板库与版本管理组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「把验证有效的提示词/检查表沉淀为模板并编号（补充：见「围绕Wi-Fi STA/AP 配网与断连的模板库与版本管理指南」）。」，核验日期 2026-12-16；算例口径种子 4540 示例：帧长 108 B、CRC16=0x1EFC、RSSI -70 dBm、退避 1 s、输入约 660 token/输出约 340 token（示例单价折算 USD 0.000606）。

## 输入与约束锚点：围绕Wi-Fi STA/AP…（D02-new-026）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D02-new-026 |
| 主题焦点 | 模板库与版本管理在 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux… · 记录 D02-new-026 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D02-new-026 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D02-new-026 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D02-new-026 |
| 验收指标 | 把验证有效的提示词/检查表沉淀为模板并编号。· 记录 D02-new-026 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D02-new-026 |

## 现场速查卡：围绕Wi-Fi STA/AP…（D02-new-026）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D02-new-026） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4540 示例：帧长 108 B、CRC16=0x1EFC、RSSI -70 dBm、退避 1 s、输入约 660 token/输出约 340 token（示例单价折算 USD 0.000606） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-new-026 的版本、链接与复查周期 |

## 核验事实列表（D02-new-026）

- **事实 1：** 模板库按任务类型（配网/抓包/OTA/代码审查）组织，每个模板带版本号、适用 SDK/模型版本与更新日期。（D02-new-026）
- **事实 2：** 模板包含变量替换标记（如 {{log_window}}、{{firmware_sha}}），禁止硬编码个人密钥或临时路径。（D02-new-026）
- **事实 3：** 模板变更与回归样例一起提交审查，旧版本保留可回滚。（D02-new-026）
- **事实 4：** 每季度按易变信息复查（工具版本/价格/API）更新模板，并记录修订原因。（D02-new-026）
- **事实 5：** 模板使用率与失败率纳入评估，低效模板定期淘汰。（D02-new-026）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D02-new-026）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D02-new-026）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D02-new-026）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D02-new-026）
- **事实 10：** 种子 4540 示例：帧长 108 B、CRC16=0x1EFC、RSSI -70 dBm、退避 1 s、输入约 660 token/输出约 340 token（示例单价折算 USD 0.000606）（D02-new-026）

## 场景拆解与适用边界：围绕Wi-Fi STA/AP…（D02-new-026）

把「围绕Wi-Fi STA/AP 配网与断连的模板库与版本管理指南」当作一次可复跑的小工程（D02-new-026）：对象 Wi-Fi STA/AP 配网与断连，关键约束 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，并用模板库与版本管理固定变量。（记录 S4540-1424/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S4540-1424/2）

检查 D02-new-026 时不要漏掉：模板使用率与失败率纳入评估，低效模板定期淘汰。（D02-new-026）；把它对应到编号 S4540-1424 的命令输出。围绕 D02-new-026，ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D02-new-026）；该条对应记录编号 S4540-1424。在 D02-new-026 的证据表中补一行：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D02-new-026）（编号 S4540-1424）。

把上述事实落到 Wi-Fi STA/AP 配网与断连场景：种子 4540 示例：帧长 108 B、CRC16=0x1EFC、RSSI -70 dBm、退避 1 s、输入约 660 token/输出约 340 token（示例单价折算 USD 0.000606）（D02-new-026），最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D02-new-026 / S4540-1424）。把上述事实落到 Wi-Fi STA/AP 配网与断连场景：ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps/set_storage，最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D02-new-026 / S4540-1424）。本页 S4540-1424 复算样例：0x1EFC（CRC16）、108 B 载荷、-70 dBm、1 s、660/340 token、USD 0.000606，记录于 D02-new-026。

如果 ESP-IDF ESP32-S3 Wi-Fi 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「围绕Wi-Fi STA/AP 配网与断连的模板库与版本管理指南」）。（记录 S4540-1424/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S4540-1424/4）

把以下内容写入 D02-new-026 的复现记录：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器（S4540-1424）。在 Wi-Fi STA/AP 配网与断连任务里，典型故障现象：拿到 IP 后 DNS 解析失败，随后用 D02-new-026/S4540-1424 的记录对照预期。复核清单第 D02-new-026 项：日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1（编号 S4540-1424）。编号 S4540-1424（D02-new-026）的算例条件：CRC16=0x1EFC，帧长 108 B，信号 -70 dBm，重试退避 1 s，预算 660+340 token（USD 0.000606）。

页面 D02-new-026 面向需要交付结果的读者：核心是 Wi-Fi STA/AP 配网与断连的模板库与版本管理，参数按 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 核对，种子 4540 示例：帧长 108 B、CRC16=0x1EFC、RSSI -70 dBm、退避 1 s、输入约 660 token/输出约 340 token（示例单价折算 USD 0.000606）。（记录 S4540-1424/5） 编号 S4540-1424（D02-new-026）的算例条件：CRC16=0x1EFC，帧长 108 B，信号 -70 dBm，重试退避 1 s，预算 660+340 token（USD 0.000606）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「围绕Wi-Fi STA/AP 配网与断连的模板库与版本管理指南」）。（记录 S4540-1424/6）

将日志样例：W (3200) wifi:reason 204 handshake timeout 列为 D02-new-026 的必填证据（编号 S4540-1424）。针对模板库与版本管理的落地：目标 AP 仅 5 GHz 或信道不在 1–13 范围；把 D02-new-026 的判定结果写入 S4540-1424。记录 D02-new-026 的关键前提：握手兼容性或信号弱导致 reason 15/204；对应 S4540-1424 的证据文件。

## 实践要点速览（8 条）（D02-new-026）

1. **范围与完成定义。** 处理「围绕Wi-Fi STA/AP 配网与断连的模板库与版本管理指南」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「把验证有效的提示词/检查表沉淀为模板并编号。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D02-new-026：对象 Wi-Fi STA/AP 配网与断连，方法模板库与版本管理，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 template-lib-wifi-provision，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 4540 示例：帧长 108 B、CRC16=0x1EFC、RSSI -70 dBm、退避 1 s、输入约 660 token/输出约 340 token（示例单价折算 USD 0.000606）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF ESP32-S3 Wi-Fi 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D02-new-026：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D02-new-026：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖把验证有效的提示词/检查表沉淀为模板并编号。与异常路径；保留 `idf.py set-target esp32s3 && idf.py menuconfig` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D02-new-026）：把验证有效的提示词/检查表沉淀为模板并编号。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D02-new-026）：模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token；次级风险目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 4540 示例：帧长 108 B、CRC16=0x1EFC、RSSI -70 dBm、退避 1 s、输入约 660 token/输出约 340 token（示例单价折算 USD 0.000606） 记录。边界记录（D02-new-026）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py set-target esp32s3 && idf.py menuconfig` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D02-new-026）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D02-new-026）

以下命令按 Wi-Fi STA/AP 配网与断连与模板库与版本管理的路径改写后执行，输出与版本需保存到证据目录（记录 D02-new-026）（补充：见「围绕Wi-Fi STA/AP 配网与断连的模板库与版本管理指南」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 4540 示例：帧长 108 B、CRC16=0x1EFC、RSSI -70 dBm、退避 1 s、输入约 660 token/输出约 340 token（示例单价折算 USD 0.000606）
sha256sum evidence_D02-new-026.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-new-026）

```yaml
task_id: D02-new-026
objective: "围绕Wi-Fi STA/AP 配网与断连的模板库与版本管理指南"
domain: "wifi-provision"
method: "模板库与版本管理"
params: "SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "10 次上电自动重连 ≥9 次成功且 <15 s"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 风险与证据矩阵（D02-new-026）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「围绕Wi-Fi STA/AP 配网与断连的模板库与版…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「围绕Wi-Fi STA/AP 配网与断连的模板库与版…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「围绕Wi-Fi STA/AP 配网与断连的模板库与版…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「围绕Wi-Fi STA/AP 配网与断连的模板库与版…」核对：把验证有效的提示词/检查表沉淀为模板并编号。| 是否满足「把验证有效的提示词/检查表沉淀为模板并编号。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D02-new-026） |
| 检查维度 5 | 「围绕Wi-Fi STA/AP 配网与断连的模板库与版…」核对：抽取变量替换标记并写清必填项。| 是否满足「抽取变量替换标记并写清必填项。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D02-new-026） |

## token/重试预算表（D02-new-026）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 660 token / 输出约 340 token | 按示例单价折算 USD 0.000606；种子 4540 示例：帧长 108 B、CRC16=0x1EFC、RSSI -70 dBm、退避 1 s、输入约 660 token/输出约 340 token（示例单价折算 USD 0.000606） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -70 dBm，帧长 108 B，CRC16=0x1EFC | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-new-026 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D02-new-026）

- **误区 1：** 把「模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-new-026）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D02-new-026）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D02-new-026）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D02-new-026）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D02-new-026）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D02-new-026）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4540 示例：帧长 108 B、CRC16=0x1EFC、RSSI -70 dBm、退避 1 s、输入约 660 token/输出约 340 token（示例单价折算 USD 0.000606） 仅作口径说明，上板需仪器与环境记录（D02-new-026）。纠正：模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token（记录 D02-new-026）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-new-026）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D02-new-026）。

## 验收检查清单（D02-new-026）

- [ ] 把验证有效的提示词/检查表沉淀为模板并编号。（D02-new-026）
- [ ] 抽取变量替换标记并写清必填项。（D02-new-026）
- [ ] 配 2 个正例与 1 个反例作为模板测试。（D02-new-026）
- [ ] 登记版本、适用范围与复查日期，纳入评审。（D02-new-026）
- [ ] 任务书含验收命令与禁止项（D02-new-026）
- [ ] 上下文先给路径/时间窗再看全文（D02-new-026）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D02-new-026）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D02-new-026）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-new-026）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-new-026）

## 相关条目（D02-new-026）

- 配套深化页：[r05-deepen-026-template-lib-wifi-provision-upgrade-regression.md](r05-deepen-026-template-lib-wifi-provision-upgrade-regression.md)
- 同模块关联：[r05-013-few-shot-mqtt-tls.md](r05-013-few-shot-mqtt-tls.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与口径核对（D02-new-026）

以下来源用于「围绕Wi-Fi STA/AP 配网与断连的模板库与版本管理指南」 口径核对（记录 D02-new-026），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-026）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-026）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-026）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-026）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-026）

---

**上一篇**：[注入隔离与权限约束：Wireshark/tcpdump 抓包与空口分析场景的可验收写法](./r05-025-injection-isolation-packet-capture.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[模板库与版本管理模板：BLE GATT/GAP 连接与通知调试任务单](./r05-027-template-lib-ble-gatt.md)
