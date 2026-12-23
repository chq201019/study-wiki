---
title: "深化：Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema——失败案例复盘"
description: "失败案例复盘：围绕「Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema」补充 Wi-Fi STA/AP 配网与断连的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-016-structured-output-wifi-provision.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema——失败案例复盘

「深化：Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema——失败案例复盘」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-016）。本页按结构化输出 Schema 组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「定义最少字段的 schema 与枚举（补充：见「深化：Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema——失败案例复盘」）。」，核验日期 2026-12-16；算例口径种子 3583 示例：帧长 111 B、CRC16=0x344F、RSSI -48 dBm、退避 8 s、输入约 1103 token/输出约 343 token（示例单价折算 USD 0.000742）。

## 对象、参数与验收锚点：深化：Wi-Fi STA/AP…（D02-deepen-016）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D02-deepen-016 |
| 主题焦点 | 失败案例复盘：围绕「Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema」补充 Wi-Fi STA/AP 配网与断连的失败样例、裁剪前后 token 对比、反例与团队复用清单 · 记录 D02-deepen-016 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D02-deepen-016 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D02-deepen-016 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D02-deepen-016 |
| 验收指标 | 定义最少字段的 schema 与枚举。· 记录 D02-deepen-016 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D02-deepen-016 |

## 参数、时序与日志速查：深化：Wi-Fi STA/AP…（D02-deepen-016）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D02-deepen-016） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3583 示例：帧长 111 B、CRC16=0x344F、RSSI -48 dBm、退避 8 s、输入约 1103 token/输出约 343 token（示例单价折算 USD 0.000742） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-016 的版本、链接与复查周期 |

## 本页事实清单（D02-deepen-016）

- **事实 1：** 优先用 JSON Schema（type/properties/required/additionalProperties:false）或严格表格模板约束输出。（D02-deepen-016）
- **事实 2：** JSON 必须可被 json.loads 解析（RFC 8259），不要输出注释、尾随逗号或 Markdown 代码围栏夹带解释。（D02-deepen-016）
- **事实 3：** 枚举值用固定集合（如 PASS/FAIL/NEED_INFO），数字字段声明单位与范围（如 rssi_dbm: -127..0）。（D02-deepen-016）
- **事实 4：** 要求模型在字段中给出证据引用（文件:行号、命令输出、手册章节），无证据时填 NEED_INFO 而非猜测。（D02-deepen-016）
- **事实 5：** 解析失败时把校验错误信息回传模型修复，最多重试 2 次，仍失败则人工介入。（D02-deepen-016）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D02-deepen-016）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D02-deepen-016）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D02-deepen-016）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D02-deepen-016）
- **事实 10：** 种子 3583 示例：帧长 111 B、CRC16=0x344F、RSSI -48 dBm、退避 8 s、输入约 1103 token/输出约 343 token（示例单价折算 USD 0.000742）（D02-deepen-016）

## 场景拆解与适用边界：深化：Wi-Fi STA/AP…（D02-deepen-016）

把「深化：Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema——失败案例复盘」当作一次可复跑的小工程（D02-deepen-016）：对象 Wi-Fi STA/AP 配网与断连，关键约束 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，并用结构化输出 Schema 固定变量。（记录 S3583-0236/1） 把正常与异常现象都转为可判定条目，并保存到 Wi-Fi STA/AP 配网与断连的证据目录；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…。（记录 S3583-0236/2）

具体到 D02-deepen-016：记录解析失败率并按错误类型迭代 schema。对 D02-deepen-016 而言，JSON 必须可被 json.loads 解析（RFC 8259），不要输出注释、尾随逗号或 Markdown 代码围栏夹带解释。（D02-deepen-016），这是后续判定与回归的依据（S3583-0236）。记录 D02-deepen-016 的关键前提：要求模型在字段中给出证据引用（文件:行号、命令输出、手册章节），无证据时填 NEED_INFO 而非猜测。（D02-deepen-016）；对应 S3583-0236 的证据文件。

结合 Wi-Fi STA/AP 配网与断连的现场条件，解析失败时把校验错误信息回传模型修复，最多重试 2 次，仍失败则人工介入。（D02-deepen-016）；在 D02-deepen-016 中以 `idf.py set-target esp32s3 && idf.py menuconfig` 复验并登记 S3583-0236。从 Wi-Fi STA/AP 配网与断连的观测点出发，ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号（补充：见「深化：Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema——失败案例复盘」）。（D02-deepen-016）；D02-deepen-016 的复跑结果记入 S3583-0236。对 D02-deepen-016 的预算口径（S3583-0236）：输入 1103 token、输出 343 token、折算 USD 0.000742；伴随 0x344F/111 B/-48 dBm/8 s 的复算参数。

如果 ESP-IDF ESP32-S3 Wi-Fi 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema——失败案例复盘」）。（记录 S3583-0236/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S3583-0236/4）

在 D02-deepen-016 的证据表中补一行：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D02-deepen-016）（编号 S3583-0236）。把上述事实落到 Wi-Fi STA/AP 配网与断连场景：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE，最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D02-deepen-016 / S3583-0236）（补充：见「深化：Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema——失败案例复盘」）。现场核对项（D02-deepen-016）：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认），同时保留 S3583-0236 的原始输出。本页 S3583-0236 复算样例：0x344F（CRC16）、111 B 载荷、-48 dBm、8 s、1103/343 token、USD 0.000742，记录于 D02-deepen-016。

本页 D02-deepen-016 处理「深化：Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema——失败案例复盘」，对象锁定为 Wi-Fi STA/AP 配网与断连，方法以结构化输出 Schema 为主线，先固定种子 3583 示例：帧长 111 B、CRC16=0x344F、RSSI -48 dBm、退避 8 s、输入约 1103 token/输出约 343 token（示例单价折算 USD 0.000742）。（记录 S3583-0236/5） 本页 S3583-0236 复算样例：0x344F（CRC16）、111 B 载荷、-48 dBm、8 s、1103/343 token、USD 0.000742，记录于 D02-deepen-016。记录 D02-deepen-016 的下一步：按 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并保存输出；若仍失败，把 schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置写成最小反例。（记录 S3583-0236/6）

围绕 D02-deepen-016，典型故障现象：sta 反复 disconnect reason=201/202；该条对应记录编号 S3583-0236。执行结构化输出 Schema 时注意：典型故障现象：隐藏 SSID/中文 SSID 配网失败；最终由 D02-deepen-016 的清单核验（S3583-0236）。在 D02-deepen-016 的证据表中补一行：日志样例：I (1567) wifi:state: assoc -> run (0x0)（编号 S3583-0236）。

## 落地步骤要点（8 条）（D02-deepen-016）

1. **范围与完成定义。** 处理「深化：Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema——失败案例复盘」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「定义最少字段的 schema 与枚举。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D02-deepen-016：对象 Wi-Fi STA/AP 配网与断连，方法结构化输出 Schema，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本、章节与本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 structured-output-wifi-provision-failure-postmortem，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 3583 示例：帧长 111 B、CRC16=0x344F、RSSI -48 dBm、退避 8 s、输入约 1103 token/输出约 343 token（示例单价折算 USD 0.000742）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF ESP32-S3 Wi-Fi 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D02-deepen-016：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D02-deepen-016：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D02-deepen-016）：定义最少字段的 schema 与枚举。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D02-deepen-016）：schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置；次级风险目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D02-deepen-016）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D02-deepen-016）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 可执行示例与模板（D02-deepen-016）

以下命令按 Wi-Fi STA/AP 配网与断连与结构化输出 Schema 的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-016）（补充：见「深化：Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema——失败案例复盘」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 3583 示例：帧长 111 B、CRC16=0x344F、RSSI -48 dBm、退避 8 s、输入约 1103 token/输出约 343 token（示例单价折算 USD 0.000742）
sha256sum evidence_D02-deepen-016.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-016）

```yaml
task_id: D02-deepen-016
objective: "深化：Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema——失败案例复盘"
domain: "wifi-provision"
method: "结构化输出 Schema"
params: "SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "10 次上电自动重连 ≥9 次成功且 <15 s"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 判定矩阵与证据（D02-deepen-016）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wi-Fi STA/AP 配网与断连项目如何做…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Wi-Fi STA/AP 配网与断连项目如何做…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Wi-Fi STA/AP 配网与断连项目如何做…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Wi-Fi STA/AP 配网与断连项目如何做…」核对：定义最少字段的 schema 与枚举。| 是否满足「定义最少字段的 schema 与枚举。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D02-deepen-016） |
| 检查维度 5 | 「深化：Wi-Fi STA/AP 配网与断连项目如何做…」核对：给 1 个通过示例和 1 个校验失败示例。| 是否满足「给 1 个通过示例和 1 个校验失败示例。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D02-deepen-016） |

## 预算、重试与时间口径（D02-deepen-016）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1103 token / 输出约 343 token | 按示例单价折算 USD 0.000742；种子 3583 示例：帧长 111 B、CRC16=0x344F、RSSI -48 dBm、退避 8 s、输入约 1103 token/输出约 343 token（示例单价折算 USD 0.000742） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -48 dBm，帧长 111 B，CRC16=0x344F | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-016 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D02-deepen-016）

- **误区 1：** 把「schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-016）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D02-deepen-016）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D02-deepen-016）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D02-deepen-016）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D02-deepen-016）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D02-deepen-016）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3583 示例：帧长 111 B、CRC16=0x344F、RSSI -48 dBm、退避 8 s、输入约 1103 token/输出约 343 token（示例单价折算 USD 0.000742） 仅作口径说明，上板需仪器与环境记录（D02-deepen-016）。纠正：schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置（记录 D02-deepen-016）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-016）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D02-deepen-016）。

## 验收核对表（D02-deepen-016）

- [ ] 定义最少字段的 schema 与枚举。（D02-deepen-016）
- [ ] 给 1 个通过示例和 1 个校验失败示例。（D02-deepen-016）
- [ ] 用 json.loads/ajv 校验输出并检查必填与范围。（D02-deepen-016）
- [ ] 记录解析失败率并按错误类型迭代 schema。（D02-deepen-016）
- [ ] 任务书含验收命令与禁止项（D02-deepen-016）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-016）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D02-deepen-016）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D02-deepen-016）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-016）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-016）

## 延伸阅读（D02-deepen-016）

- 基础页：[r05-016-structured-output-wifi-provision.md](r05-016-structured-output-wifi-provision.md)
- 同模块关联：[r05-deepen-005-task-brief-packet-capture-weaknet-stress.md](r05-deepen-005-task-brief-packet-capture-weaknet-stress.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与核验日期（D02-deepen-016）

以下来源用于「深化：Wi-Fi STA/AP 配网与断连项目如何做结构化输出…」 口径核对（记录 D02-deepen-016），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-016）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-016）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-016）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-016）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-016）

---

**上一篇**：[Few-shot 与反例模板：Wireshark/tcpdump 抓包与空口分析调试任务单](./r05-deepen-015-few-shot-packet-capture-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[结构化输出 Schema——面向BLE GATT的上下文与提示设计——弱网与并发压测](./r05-deepen-017-structured-output-ble-gatt-weaknet-stress.md)
