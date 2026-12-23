---
title: "深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表」补充 Wi-Fi STA/AP 配网与断连的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-006-context-budget-wifi-provision.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理

「深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-006）。本页按上下文分层与预算组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「列出常驻规则并压缩成要点清单（补充：见「深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理」）。」，核验日期 2026-12-16；算例口径种子 2613 示例：帧长 101 B、CRC16=0x1BA5、RSSI -68 dBm、退避 8 s、输入约 1533 token/输出约 333 token（示例单价折算 USD 0.00086）。

## 本页信息卡：深化：Wi-Fi STA/AP…（D02-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D02-deepen-006 |
| 主题焦点 | 自动化脚本与批处理：围绕「Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表」补充 Wi-Fi STA/AP 配网与断连的失败样例、裁剪前后 token 对比、反例与团队复用清单 · 记录 D02-deepen-006 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D02-deepen-006 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D02-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D02-deepen-006 |
| 验收指标 | 列出常驻规则并压缩成要点清单。· 记录 D02-deepen-006 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D02-deepen-006 |

## 参数、时序与日志速查：深化：Wi-Fi STA/AP…（D02-deepen-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D02-deepen-006） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2613 示例：帧长 101 B、CRC16=0x1BA5、RSSI -68 dBm、退避 8 s、输入约 1533 token/输出约 333 token（示例单价折算 USD 0.00086） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-006 的版本、链接与复查周期 |

## 本页事实清单（D02-deepen-006）

- **事实 1：** 上下文分三层：常驻规则（项目约定/编码规范）、任务输入（需求/日志/抓包摘要）、按需证据（手册章节/源码片段）。（D02-deepen-006）
- **事实 2：** 给路径与行号区间优于粘贴整文件；单次任务建议把 60% 预算留给源码与日志证据，20% 给规则，20% 留输出。（D02-deepen-006）
- **事实 3：** 长日志先按时间窗与关键字过滤，重复行聚合计数，保留首尾各 20 行与错误上下文。（D02-deepen-006）
- **事实 4：** 上下文接近上限时先做摘要/检查点文件，再开新会话，避免模型遗忘早期约束。（D02-deepen-006）
- **事实 5：** 抓包证据给字段摘要（tshark -T fields）而不是整段 hex dump，除非需要逐字节核对。（D02-deepen-006）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D02-deepen-006）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D02-deepen-006）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D02-deepen-006）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D02-deepen-006）
- **事实 10：** 种子 2613 示例：帧长 101 B、CRC16=0x1BA5、RSSI -68 dBm、退避 8 s、输入约 1533 token/输出约 333 token（示例单价折算 USD 0.00086）（D02-deepen-006）

## 工程边界与上下文：深化：Wi-Fi STA/AP…（D02-deepen-006）

阅读「深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理」（D02-deepen-006）前先确认 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按上下文分层与预算收集证据并运行 `idf.py set-target esp32s3 && idf.py menuconfig`（补充：见「深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理」）。（记录 S2613-3418/1） 操作时先读 ESP-IDF ESP32-S3 Wi-Fi 文档的版本与章节，再对照本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出；若结果不符，回到 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 检查配置差异。（记录 S2613-3418/2）

在 D02-deepen-006 的证据表中补一行：种子 2613 示例：帧长 101 B、CRC16=0x1BA5、RSSI -68 dBm、退避 8 s、输入约 1533 token/输出约 333 token（示例单价折算 USD 0.00086）（D02-deepen-006）（编号 S2613-3418）。把以下内容写入 D02-deepen-006 的复现记录：ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps/set_storage（S2613-3418）。记录 D02-deepen-006 的关键前提：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器；对应 S2613-3418 的证据文件。

从风险控制角度，典型故障现象：sta 反复 disconnect reason=201/202；在 D02-deepen-006 中把它写成失败注入或回归用例（S2613-3418）。把上述事实落到 Wi-Fi STA/AP 配网与断连场景：典型故障现象：隐藏 SSID/中文 SSID 配网失败，最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D02-deepen-006 / S2613-3418）（补充：见「深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理」）。对 D02-deepen-006 的预算口径（S2613-3418）：输入 1533 token、输出 333 token、折算 USD 0.00086；伴随 0x1BA5/101 B/-68 dBm/8 s 的复算参数。

操作时先读 ESP-IDF ESP32-S3 Wi-Fi 文档的版本与章节，再对照本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出；若结果不符，回到 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 检查配置差异（补充：见「深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理」）。（记录 S2613-3418/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 Wi-Fi STA/AP 配网与断连故障先读本页清单避免重复踩坑。（记录 S2613-3418/4）

现场记录要点：日志样例：I (1567) wifi:state: assoc -> run (0x0)；填写时附上 D02-deepen-006 与编号 S2613-3418。结合上下文分层与预算，把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳；若与预期不符，按 S2613-3418 回到原始证据定位（D02-deepen-006）。现场核对项（D02-deepen-006）：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性），同时保留 S2613-3418 的原始输出。本页 S2613-3418 复算样例：0x1BA5（CRC16）、101 B 载荷、-68 dBm、8 s、1533/333 token、USD 0.00086，记录于 D02-deepen-006。

阅读「深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理」（D02-deepen-006）前先确认 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按上下文分层与预算收集证据并运行 `idf.py set-target esp32s3 && idf.py menuconfig`（补充：见「深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理」）。（记录 S2613-3418/5） 记录 D02-deepen-006/S2613-3418 的示例参数：101 B 帧、0x1BA5 校验、-68 dBm、8 s 退避、1533/333 token（USD 0.00086）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理」）。（记录 S2613-3418/6）

对 D02-deepen-006 而言，列出常驻规则并压缩成要点清单，这是后续判定与回归的依据（S2613-3418）。面向 Wi-Fi STA/AP 配网与断连的交叉验证：估算 token（中文约 1 字≈0.6–1 token，英文/代码约 4 字符≈1 token）并留出输出余量，与 S2613-3418 对应的日志/抓包时间窗一并归档（D02-deepen-006）。复核清单第 D02-deepen-006 项：上下文分三层：常驻规则（项目约定/编码规范）、任务输入（需求/日志/抓包摘要）、按需证据（手册章节/源码片段）。（D02-deepen-006）（编号 S2613-3418）。

## 核心操作要点（8 条）（D02-deepen-006）

1. **范围与完成定义。** 「深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法上下文分层与预算，禁止把示例值当实测，任何范围外优化另立任务。记录 D02-deepen-006：对象 Wi-Fi STA/AP 配网与断连，方法上下文分层与预算，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。本页输入标识 context-budget-wifi-provision-automation，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 2613 示例：帧长 101 B、CRC16=0x1BA5、RSSI -68 dBm、退避 8 s、输入约 1533 token/输出约 333 token（示例单价折算 USD 0.00086）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF ESP32-S3 Wi-Fi 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D02-deepen-006：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D02-deepen-006：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D02-deepen-006）：列出常驻规则并压缩成要点清单。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳；次级风险：目标 AP 仅 5 GHz 或信道不在 1–13 范围。两者都应写成反例/失败注入并加入回归集。反例记录（D02-deepen-006）：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳；次级风险目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D02-deepen-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py set-target esp32s3 && idf.py menuconfig` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D02-deepen-006）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D02-deepen-006）

以下命令按 Wi-Fi STA/AP 配网与断连与上下文分层与预算的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-006）（补充：见「深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2613 示例：帧长 101 B、CRC16=0x1BA5、RSSI -68 dBm、退避 8 s、输入约 1533 token/输出约 333 token（示例单价折算 USD 0.00086）
sha256sum evidence_D02-deepen-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-006）

```yaml
task_id: D02-deepen-006
objective: "深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理"
domain: "wifi-provision"
method: "上下文分层与预算"
params: "SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "10 次上电自动重连 ≥9 次成功且 <15 s"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 记录与判定表（D02-deepen-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wi-Fi STA/AP 配网与断连场景的上下…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Wi-Fi STA/AP 配网与断连场景的上下…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Wi-Fi STA/AP 配网与断连场景的上下…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Wi-Fi STA/AP 配网与断连场景的上下…」核对：列出常驻规则并压缩成要点清单。| 是否满足「列出常驻规则并压缩成要点清单。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D02-deepen-006） |
| 检查维度 5 | 「深化：Wi-Fi STA/AP 配网与断连场景的上下…」核对：按时间窗裁剪日志/抓包并标注来源文件与行号。| 是否满足「按时间窗裁剪日志/抓包并标注来源文件与行号。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D02-deepen-006） |

## 预算、重试与时间口径（D02-deepen-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1533 token / 输出约 333 token | 按示例单价折算 USD 0.00086；种子 2613 示例：帧长 101 B、CRC16=0x1BA5、RSSI -68 dBm、退避 8 s、输入约 1533 token/输出约 333 token（示例单价折算 USD 0.00086） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -68 dBm，帧长 101 B，CRC16=0x1BA5 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D02-deepen-006）

- **误区 1：** 把「把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-006）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D02-deepen-006）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D02-deepen-006）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D02-deepen-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D02-deepen-006）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D02-deepen-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2613 示例：帧长 101 B、CRC16=0x1BA5、RSSI -68 dBm、退避 8 s、输入约 1533 token/输出约 333 token（示例单价折算 USD 0.00086） 仅作口径说明，上板需仪器与环境记录（D02-deepen-006）。纠正：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳（记录 D02-deepen-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-006）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D02-deepen-006）。

## 交付前自查（D02-deepen-006）

- [ ] 列出常驻规则并压缩成要点清单。（D02-deepen-006）
- [ ] 按时间窗裁剪日志/抓包并标注来源文件与行号。（D02-deepen-006）
- [ ] 估算 token（中文约 1 字≈0.6–1 token，英文/代码约 4 字符≈1 token）并留出输出余量。（D02-deepen-006）
- [ ] 长任务写检查点文件：已完成/待办/关键事实/下一步命令。（D02-deepen-006）
- [ ] 任务书含验收命令与禁止项（D02-deepen-006）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-006）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D02-deepen-006）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D02-deepen-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-006）

## 相关条目（D02-deepen-006）

- 基础页：[r05-006-context-budget-wifi-provision.md](r05-006-context-budget-wifi-provision.md)
- 同模块关联：[r05-deepen-026-template-lib-wifi-provision-upgrade-regression.md](r05-deepen-026-template-lib-wifi-provision-upgrade-regression.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与核验日期（D02-deepen-006）

以下来源用于「深化：Wi-Fi STA/AP 配网与断连场景的上下文分层与预算…」 口径核对（记录 D02-deepen-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-006）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-006）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-006）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-006）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-006）

---

**上一篇**：[任务书五件套——面向抓包分析的上下文与提示设计——弱网与并发压测](./r05-deepen-005-task-brief-packet-capture-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉](./r05-deepen-007-context-budget-ble-gatt-handoff.md)
