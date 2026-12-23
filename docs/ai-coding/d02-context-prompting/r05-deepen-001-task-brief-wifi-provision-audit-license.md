---
title: "深化：任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可"
description: "审计证据、合规与许可：围绕「任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法」补充 Wi-Fi STA/AP 配网与断连的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-001-task-brief-wifi-provision.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可

「深化：任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-001）。本页按任务书五件套组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「写目标与完成定义（一条可执行验收命令）（补充：见「深化：任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可」）。」，核验日期 2026-12-16；算例口径种子 2128 示例：帧长 96 B、CRC16=0x8F50、RSSI -78 dBm、退避 8 s、输入约 1048 token/输出约 328 token（示例单价折算 USD 0.000708）。

## 工程锚点表：深化：任务书五件套：Wi-Fi STA…（D02-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D02-deepen-001 |
| 主题焦点 | 审计证据、合规与许可：围绕「任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法」补充 Wi-Fi STA/AP 配网与断连的失败样例、裁剪前后 token 对比、反例与团队复用清单 · 记录 D02-deepen-001 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D02-deepen-001 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D02-deepen-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D02-deepen-001 |
| 验收指标 | 写目标与完成定义（一条可执行验收命令）。· 记录 D02-deepen-001 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D02-deepen-001 |

## 关键字段与命令速查表：深化：任务书五件套：Wi-Fi STA/AP…（D02-deepen-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D02-deepen-001） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2128 示例：帧长 96 B、CRC16=0x8F50、RSSI -78 dBm、退避 8 s、输入约 1048 token/输出约 328 token（示例单价折算 USD 0.000708） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-001 的版本、链接与复查周期 |

## 核验事实列表（D02-deepen-001）

- **事实 1：** 任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-deepen-001）
- **事实 2：** 目标必须写成可验证结果（测试通过/日志无错误/时延达标），禁止写「优化一下」这类不可验收目标。（D02-deepen-001）
- **事实 3：** 输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-deepen-001）
- **事实 4：** 事实参数写清单位、位宽、协议版本与来源章节，例如 MQTT 3.1.1 Keep Alive 60 s、2.4 GHz 信道 6。（D02-deepen-001）
- **事实 5：** 边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-deepen-001）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D02-deepen-001）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D02-deepen-001）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D02-deepen-001）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D02-deepen-001）
- **事实 10：** 种子 2128 示例：帧长 96 B、CRC16=0x8F50、RSSI -78 dBm、退避 8 s、输入约 1048 token/输出约 328 token（示例单价折算 USD 0.000708）（D02-deepen-001）

## 工程边界与上下文：深化：任务书五件套：Wi-Fi STA…（D02-deepen-001）

把「深化：任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可」当作一次可复跑的小工程（D02-deepen-001）：对象 Wi-Fi STA/AP 配网与断连，关键约束 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，并用任务书五件套固定变量。（记录 S2128-9985/1） 若日志或抓包与预期不符，先复核 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 与版本信息，再调整假设（D02-deepen-001）。（记录 S2128-9985/2）

现场核对项（D02-deepen-001）：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性），同时保留 S2128-9985 的原始输出。现场核对项（D02-deepen-001）：写目标与完成定义（一条可执行验收命令），同时保留 S2128-9985 的原始输出。工作底稿里应保留这一条：写清允许修改范围与验收/回滚标准（D02-deepen-001 / S2128-9985）。

另一条可核验信息：任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-deepen-001）；它决定 Wi-Fi STA/AP 配网与断连的排错顺序与回退点（D02-deepen-001 / S2128-9985）（补充：见「深化：任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可」）。在执行记录中补充：输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-deepen-001），并由 D02-deepen-001 的验收清单核对（S2128-9985）。本页 D02-deepen-001 的种子算例（S2128-9985）：帧长 96 B、CRC16=0x8F50、RSSI -78 dBm、退避 8 s、输入约 1048 token/输出约 328 token（USD 0.000708）。

关键参数包括 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，寄存器/协议字段涉及 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「深化：任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可」）。（记录 S2128-9985/3） 验收以「写目标与完成定义（一条可执行验收命令）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「深化：任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可」）。（记录 S2128-9985/4）

在 D02-deepen-001 的核查（编号 S2128-9985）中，边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-deepen-001）。从风险控制角度，ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D02-deepen-001）；在 D02-deepen-001 中把它写成失败注入或回归用例（S2128-9985）。现场记录要点：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置（补充：见「深化：任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可」）。（D02-deepen-001）；填写时附上 D02-deepen-001 与编号 S2128-9985。对 D02-deepen-001 的预算口径（S2128-9985）：输入 1048 token、输出 328 token、折算 USD 0.000708；伴随 0x8F50/96 B/-78 dBm/8 s 的复算参数。

「深化：任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可」（D02-deepen-001）不假设读者记住手册细节，先把 Wi-Fi STA/AP 配网与断连的寄存器/协议字段与任务书五件套的观测点放到同一证据目录。（记录 S2128-9985/5） 记录 D02-deepen-001/S2128-9985 的示例参数：96 B 帧、0x8F50 校验、-78 dBm、8 s 退避、1048/328 token（USD 0.000708）。完成后把本页 D02-deepen-001 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S2128-9985/6）

将 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE 列为 D02-deepen-001 的必填证据（编号 S2128-9985）。针对任务书五件套的落地：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认）；把 D02-deepen-001 的判定结果写入 S2128-9985。在 D02-deepen-001 的证据表中补一行：典型故障现象：sta 反复 disconnect reason=201/202（编号 S2128-9985）。

## 操作要点（8 条）（D02-deepen-001）

1. **范围与完成定义。** 「深化：任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法任务书五件套，禁止把示例值当实测，任何范围外优化另立任务。记录 D02-deepen-001：对象 Wi-Fi STA/AP 配网与断连，方法任务书五件套，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本、章节与本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 task-brief-wifi-provision-audit-license，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 2128 示例：帧长 96 B、CRC16=0x8F50、RSSI -78 dBm、退避 8 s、输入约 1048 token/输出约 328 token（示例单价折算 USD 0.000708）。
3. **事实参数与口径。** 参数与寄存器以 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 为准，写清单位、位宽与条件（如 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…）；涉及写 1 清除/只读位需回读确认。核验口径 D02-deepen-001：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D02-deepen-001：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D02-deepen-001）：写目标与完成定义（一条可执行验收命令）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D02-deepen-001）：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；次级风险目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2128 示例：帧长 96 B、CRC16=0x8F50、RSSI -78 dBm、退避 8 s、输入约 1048 token/输出约 328 token（示例单价折算 USD 0.000708） 记录。边界记录（D02-deepen-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py set-target esp32s3 && idf.py menuconfig` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D02-deepen-001）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 可执行示例与模板（D02-deepen-001）

以下命令按 Wi-Fi STA/AP 配网与断连与任务书五件套的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-001）（补充：见「深化：任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2128 示例：帧长 96 B、CRC16=0x8F50、RSSI -78 dBm、退避 8 s、输入约 1048 token/输出约 328 token（示例单价折算 USD 0.000708）
sha256sum evidence_D02-deepen-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-001）

```yaml
task_id: D02-deepen-001
objective: "深化：任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可"
domain: "wifi-provision"
method: "任务书五件套"
params: "SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "10 次上电自动重连 ≥9 次成功且 <15 s"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 核对、判定与证据矩阵（D02-deepen-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：任务书五件套：Wi-Fi STA/AP…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：任务书五件套：Wi-Fi STA/AP…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：任务书五件套：Wi-Fi STA/AP…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：任务书五件套：Wi-Fi STA/AP…」核对：写目标与完成定义（一条可执行验收命令）。| 是否满足「写目标与完成定义（一条可执行验收命令）。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D02-deepen-001） |
| 检查维度 5 | 「深化：任务书五件套：Wi-Fi STA/AP…」核对：列出输入证据路径与版本。| 是否满足「列出输入证据路径与版本。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D02-deepen-001） |

## 时间窗口与预算（D02-deepen-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1048 token / 输出约 328 token | 按示例单价折算 USD 0.000708；种子 2128 示例：帧长 96 B、CRC16=0x8F50、RSSI -78 dBm、退避 8 s、输入约 1048 token/输出约 328 token（示例单价折算 USD 0.000708） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -78 dBm，帧长 96 B，CRC16=0x8F50 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D02-deepen-001）

- **误区 1：** 把「任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-001）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D02-deepen-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D02-deepen-001）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D02-deepen-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D02-deepen-001）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D02-deepen-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2128 示例：帧长 96 B、CRC16=0x8F50、RSSI -78 dBm、退避 8 s、输入约 1048 token/输出约 328 token（示例单价折算 USD 0.000708） 仅作口径说明，上板需仪器与环境记录（D02-deepen-001）。纠正：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改（记录 D02-deepen-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-001）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D02-deepen-001）。

## 验收核对表（D02-deepen-001）

- [ ] 写目标与完成定义（一条可执行验收命令）。（D02-deepen-001）
- [ ] 列出输入证据路径与版本。（D02-deepen-001）
- [ ] 固定事实参数与来源，标注未知项。（D02-deepen-001）
- [ ] 写清允许修改范围与验收/回滚标准。（D02-deepen-001）
- [ ] 任务书含验收命令与禁止项（D02-deepen-001）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-001）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D02-deepen-001）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D02-deepen-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-001）

## 关联阅读（D02-deepen-001）

- 基础页：[r05-001-task-brief-wifi-provision.md](r05-001-task-brief-wifi-provision.md)
- 同模块关联：[r05-deepen-011-few-shot-wifi-provision-routing-context.md](r05-deepen-011-few-shot-wifi-provision-routing-context.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与口径核对（D02-deepen-001）

以下来源用于「深化：任务书五件套：Wi-Fi STA/AP…」 口径核对（记录 D02-deepen-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-001）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-001）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-001）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-001）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-001）

---

**上一篇**：[Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表](./r05-030-template-lib-packet-capture.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归](./r05-deepen-002-task-brief-ble-gatt-upgrade-regression.md)
