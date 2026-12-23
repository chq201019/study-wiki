---
title: "任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法"
description: "任务书五件套在 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant）场景的落地：任务书/上下文分层…（核验日期 2026-12-16）。"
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

# 任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法

「任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-new-001）。本页按任务书五件套组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「写目标与完成定义（一条可执行验收命令）（补充：见「任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法」）。」，核验日期 2026-12-16；算例口径种子 2115 示例：帧长 83 B、CRC16=0x6153、RSSI -65 dBm、退避 1 s、输入约 1035 token/输出约 315 token（示例单价折算 USD 0.000688）。

## 对象、参数与验收锚点：任务书五件套：Wi-Fi STA/AP…（D02-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D02-new-001 |
| 主题焦点 | 任务书五件套在 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux… · 记录 D02-new-001 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D02-new-001 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D02-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D02-new-001 |
| 验收指标 | 写目标与完成定义（一条可执行验收命令）。· 记录 D02-new-001 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D02-new-001 |

## 故障现象与参数对照：任务书五件套：Wi-Fi STA/AP…（D02-new-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D02-new-001） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2115 示例：帧长 83 B、CRC16=0x6153、RSSI -65 dBm、退避 1 s、输入约 1035 token/输出约 315 token（示例单价折算 USD 0.000688） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-new-001 的版本、链接与复查周期 |

## 事实与参数记录（D02-new-001）

- **事实 1：** 任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-new-001）
- **事实 2：** 目标必须写成可验证结果（测试通过/日志无错误/时延达标），禁止写「优化一下」这类不可验收目标。（D02-new-001）
- **事实 3：** 输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-new-001）
- **事实 4：** 事实参数写清单位、位宽、协议版本与来源章节，例如 MQTT 3.1.1 Keep Alive 60 s、2.4 GHz 信道 6。（D02-new-001）
- **事实 5：** 边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-new-001）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D02-new-001）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D02-new-001）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D02-new-001）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D02-new-001）
- **事实 10：** 种子 2115 示例：帧长 83 B、CRC16=0x6153、RSSI -65 dBm、退避 1 s、输入约 1035 token/输出约 315 token（示例单价折算 USD 0.000688）（D02-new-001）

## 场景拆解与适用边界：任务书五件套：Wi-Fi STA/AP…（D02-new-001）

D02-new-001 把「任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法」当作可验证工程：对象 Wi-Fi STA/AP 配网与断连，方法任务书五件套，预算口径种子 2115 示例：帧长 83 B、CRC16=0x6153、RSSI -65 dBm、退避 1 s、输入约 1035 token/输出约 315 token（示例单价折算 USD 0.000688）。（记录 S2115-2357/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF ESP32-S3 Wi-Fi 文档的版本与访问日期。（记录 S2115-2357/2）

检查 D02-new-001 时不要漏掉：种子 2115 示例：帧长 83 B、CRC16=0x6153、RSSI -65 dBm、退避 1 s、输入约 1035 token/输出约 315 token（示例单价折算 USD 0.000688）（D02-new-001）；把它对应到编号 S2115-2357 的命令输出。复核清单第 D02-new-001 项：ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps/set_storage（编号 S2115-2357）。记录 D02-new-001 的关键前提：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器；对应 S2115-2357 的证据文件。

面向 Wi-Fi STA/AP 配网与断连的交叉验证：典型故障现象：sta 反复 disconnect reason=201/202，与 S2115-2357 对应的日志/抓包时间窗一并归档（D02-new-001）。面向 Wi-Fi STA/AP 配网与断连，典型故障现象：隐藏 SSID/中文 SSID 配网失败；若偏差超阈值，按 D02-new-001 的步骤回退（S2115-2357）。本页 D02-new-001 的种子算例（S2115-2357）：帧长 83 B、CRC16=0x6153、RSSI -65 dBm、退避 1 s、输入约 1035 token/输出约 315 token（USD 0.000688）。

事实依据来自 ESP-IDF ESP32-S3 Wi-Fi 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…（补充：见「任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法」）。（记录 S2115-2357/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S2115-2357/4）

记录 D02-new-001 的关键前提：日志样例：I (1567) wifi:state: assoc -> run (0x0)；对应 S2115-2357 的证据文件。结合 Wi-Fi STA/AP 配网与断连的现场条件，任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；在 D02-new-001 中以 `idf.py set-target esp32s3 && idf.py menuconfig` 复验并登记 S2115-2357。检查 D02-new-001 时不要漏掉：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）；把它对应到编号 S2115-2357 的命令输出。对 D02-new-001 的预算口径（S2115-2357）：输入 1035 token、输出 315 token、折算 USD 0.000688；伴随 0x6153/83 B/-65 dBm/1 s 的复算参数。

页面 D02-new-001 以 Wi-Fi STA/AP 配网与断连为中心，不做范围外改动；主线任务书五件套，种子 2115 示例：帧长 83 B、CRC16=0x6153、RSSI -65 dBm、退避 1 s、输入约 1035 token/输出约 315 token（示例单价折算 USD 0.000688）。（记录 S2115-2357/5） 本页 S2115-2357 复算样例：0x6153（CRC16）、83 B 载荷、-65 dBm、1 s、1035/315 token、USD 0.000688，记录于 D02-new-001。记录 D02-new-001 的下一步：按 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并保存输出；若仍失败，把任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改写成最小反例。（记录 S2115-2357/6）

把以下内容写入 D02-new-001 的复现记录：写目标与完成定义（一条可执行验收命令）（S2115-2357）。执行任务书五件套时注意：写清允许修改范围与验收/回滚标准；最终由 D02-new-001 的清单核验（S2115-2357）。检查 D02-new-001 时不要漏掉：目标必须写成可验证结果（测试通过/日志无错误/时延达标），禁止写「优化一下」这类不可验收目标。（D02-new-001）；把它对应到编号 S2115-2357 的命令输出。

## 核心操作要点（8 条）（D02-new-001）

1. **范围与完成定义。** 「任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法任务书五件套，禁止把示例值当实测，任何范围外优化另立任务。记录 D02-new-001：对象 Wi-Fi STA/AP 配网与断连，方法任务书五件套，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。本页输入标识 task-brief-wifi-provision，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 2115 示例：帧长 83 B、CRC16=0x6153、RSSI -65 dBm、退避 1 s、输入约 1035 token/输出约 315 token（示例单价折算 USD 0.000688）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF ESP32-S3 Wi-Fi 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D02-new-001：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py set-target esp32s3 && idf.py menuconfig` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D02-new-001：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D02-new-001）：写目标与完成定义（一条可执行验收命令）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D02-new-001）：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；次级风险目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D02-new-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D02-new-001）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D02-new-001）

以下命令按 Wi-Fi STA/AP 配网与断连与任务书五件套的路径改写后执行，输出与版本需保存到证据目录（记录 D02-new-001）（补充：见「任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2115 示例：帧长 83 B、CRC16=0x6153、RSSI -65 dBm、退避 1 s、输入约 1035 token/输出约 315 token（示例单价折算 USD 0.000688）
sha256sum evidence_D02-new-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-new-001）

```yaml
task_id: D02-new-001
objective: "任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法"
domain: "wifi-provision"
method: "任务书五件套"
params: "SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "10 次上电自动重连 ≥9 次成功且 <15 s"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 检查维度对照（D02-new-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「任务书五件套：Wi-Fi STA/AP…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「任务书五件套：Wi-Fi STA/AP…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「任务书五件套：Wi-Fi STA/AP…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「任务书五件套：Wi-Fi STA/AP…」核对：写目标与完成定义（一条可执行验收命令）。| 是否满足「写目标与完成定义（一条可执行验收命令）。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D02-new-001） |
| 检查维度 5 | 「任务书五件套：Wi-Fi STA/AP…」核对：列出输入证据路径与版本。| 是否满足「列出输入证据路径与版本。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D02-new-001） |

## token/重试预算表（D02-new-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1035 token / 输出约 315 token | 按示例单价折算 USD 0.000688；种子 2115 示例：帧长 83 B、CRC16=0x6153、RSSI -65 dBm、退避 1 s、输入约 1035 token/输出约 315 token（示例单价折算 USD 0.000688） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -65 dBm，帧长 83 B，CRC16=0x6153 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-new-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D02-new-001）

- **误区 1：** 把「任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-new-001）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D02-new-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D02-new-001）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D02-new-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D02-new-001）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D02-new-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2115 示例：帧长 83 B、CRC16=0x6153、RSSI -65 dBm、退避 1 s、输入约 1035 token/输出约 315 token（示例单价折算 USD 0.000688） 仅作口径说明，上板需仪器与环境记录（D02-new-001）。纠正：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改（记录 D02-new-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-new-001）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D02-new-001）。

## 签字前检查（D02-new-001）

- [ ] 写目标与完成定义（一条可执行验收命令）。（D02-new-001）
- [ ] 列出输入证据路径与版本。（D02-new-001）
- [ ] 固定事实参数与来源，标注未知项。（D02-new-001）
- [ ] 写清允许修改范围与验收/回滚标准。（D02-new-001）
- [ ] 任务书含验收命令与禁止项（D02-new-001）
- [ ] 上下文先给路径/时间窗再看全文（D02-new-001）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D02-new-001）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D02-new-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-new-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-new-001）

## 延伸阅读（D02-new-001）

- 配套深化页：[r05-deepen-001-task-brief-wifi-provision-audit-license.md](r05-deepen-001-task-brief-wifi-provision-audit-license.md)
- 同模块关联：[r05-026-template-lib-wifi-provision.md](r05-026-template-lib-wifi-provision.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与核验日期（D02-new-001）

以下来源用于「任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写…」 口径核对（记录 D02-new-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-001）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-001）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-001）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-001）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-001）

---

**上一篇**：[围绕Buck/LDO 电源树与纹波的结构化输出 schema写法——团队模板归档](./r04-deepen-023-structured-output-buck-power-template-archive.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[围绕BLE GATT/GAP 连接与通知的任务书五件套指南](./r05-002-task-brief-ble-gatt.md)
