---
title: "深化：Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀"
description: "团队交接与知识沉淀：围绕「Wi-Fi 配网项目测试计划字段与判定表」补充规格变更影响、证据链审计、反例与跨平台迁移检查表（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r05-005-wifi-provision-testplan.md"
manual_ref: "ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps()/set_storage()"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀

「深化：Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-deepen-005）。本页按测试计划组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值（补充：见「深化：Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀」）。」，核验日期 2026-12-16；算例口径种子 3525 示例：帧长 53 B、CRC16=0xA235、RSSI -45 dBm、退避 1 s、输入约 1045 token/输出约 285 token（示例单价折算 USD 0.000655）。

## 对象、参数与验收锚点：深化：Wi-Fi 配网项目测试计划…（D03-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D03-deepen-005 |
| 主题焦点 | 团队交接与知识沉淀：围绕「Wi-Fi 配网项目测试计划字段与判定表」补充规格变更影响、证据链审计、反例与跨平台迁移检查表 · 记录 D03-deepen-005 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D03-deepen-005 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D03-deepen-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D03-deepen-005 |
| 验收指标 | 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。· 记录 D03-deepen-005 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D03-deepen-005 |

## 寄存器与命令速查：深化：Wi-Fi 配网项目测试计划…（D03-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D03-deepen-005） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3525 示例：帧长 53 B、CRC16=0xA235、RSSI -45 dBm、退避 1 s、输入约 1045 token/输出约 285 token（示例单价折算 USD 0.000655） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-deepen-005 的版本、链接与复查周期 |

## 数据与来源事实（D03-deepen-005）

- **事实 1：** 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-deepen-005）
- **事实 2：** 弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss 5%、duplicate 1%、reorder 10%。（D03-deepen-005）
- **事实 3：** 网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-deepen-005）
- **事实 4：** 硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-deepen-005）
- **事实 5：** 退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-deepen-005）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D03-deepen-005）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D03-deepen-005）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D03-deepen-005）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D03-deepen-005）
- **事实 10：** 种子 3525 示例：帧长 53 B、CRC16=0xA235、RSSI -45 dBm、退避 1 s、输入约 1045 token/输出约 285 token（示例单价折算 USD 0.000655）（D03-deepen-005）

## 工程边界与上下文：深化：Wi-Fi 配网项目测试计划…（D03-deepen-005）

「深化：Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀」是 D03-deepen-005 的核心记录：对象 Wi-Fi STA/AP 配网与断连，方法测试计划，所有数值均标注来源/测试条件，种子 3525 示例：帧长 53 B、CRC16=0xA235、RSSI -45 dBm、退避 1 s、输入约 1045 token/输出约 285 token（示例单价折算 USD 0.000655）。（记录 S3525-0294/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF ESP32-S3 Wi-Fi 文档的版本与访问日期。（记录 S3525-0294/2）

具体到 D03-deepen-005：目标 AP 仅 5 GHz 或信道不在 1–13 范围。记录 D03-deepen-005 的关键前提：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值；对应 S3525-0294 的证据文件。复核清单第 D03-deepen-005 项：网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）（编号 S3525-0294）。

在执行记录中补充：硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现，并由 D03-deepen-005 的验收清单核对（S3525-0294）。面向 Wi-Fi STA/AP 配网与断连，填写测试计划字段并标注来源；若偏差超阈值，按 D03-deepen-005 的步骤回退（S3525-0294）。对 D03-deepen-005 的预算口径（S3525-0294）：输入 1045 token、输出 285 token、折算 USD 0.000655；伴随 0xA235/53 B/-45 dBm/1 s 的复算参数。

团队复用时把本页的检查清单和模板放入 Wi-Fi STA/AP 配网与断连的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「深化：Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀」）。（记录 S3525-0294/3） 本页算例/预算口径：种子 3525 示例：帧长 53 B、CRC16=0xA235、RSSI -45 dBm、退避 1 s、输入约 1045 token/输出约 285 token（示例单价折算 USD 0.000655）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S3525-0294/4）

复核清单第 D03-deepen-005 项：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-deepen-005）（编号 S3525-0294）（补充：见「深化：Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀」）。把上述事实落到 Wi-Fi STA/AP 配网与断连场景：网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-deepen-005），最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D03-deepen-005 / S3525-0294）。记录 D03-deepen-005 的关键前提：退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-deepen-005）；对应 S3525-0294 的证据文件。示例值核对行（D03-deepen-005 / S3525-0294）：53 B、CRC16=0xA235、-45 dBm、退避 1 s、token 1045/285、费用 USD 0.000655。

阅读「深化：Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀」（D03-deepen-005）前先确认 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按测试计划收集证据并运行 `idf.py set-target esp32s3 && idf.py menuconfig`。（记录 S3525-0294/5） 对 D03-deepen-005 的预算口径（S3525-0294）：输入 1045 token、输出 285 token、折算 USD 0.000655；伴随 0xA235/53 B/-45 dBm/1 s 的复算参数。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀」）。（记录 S3525-0294/6）

在 D03-deepen-005 的证据表中补一行：ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D03-deepen-005）（编号 S3525-0294）（补充：见「深化：Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀」）。针对测试计划的落地：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D03-deepen-005）；把 D03-deepen-005 的判定结果写入 S3525-0294。具体到 D03-deepen-005：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE。

## 方法要点（8 条）（D03-deepen-005）

1. **范围与完成定义。** 处理「深化：Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D03-deepen-005：对象 Wi-Fi STA/AP 配网与断连，方法测试计划，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。本页输入标识 wifi-provision-testplan-handoff，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 3525 示例：帧长 53 B、CRC16=0xA235、RSSI -45 dBm、退避 1 s、输入约 1045 token/输出约 285 token（示例单价折算 USD 0.000655）。
3. **事实参数与口径。** 参数与寄存器以 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 为准，写清单位、位宽与条件（如 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…）；涉及写 1 清除/只读位需回读确认。核验口径 D03-deepen-005：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D03-deepen-005：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。与异常路径；保留 `idf.py set-target esp32s3 && idf.py menuconfig` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D03-deepen-005）：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D03-deepen-005）：测试计划缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D03-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py set-target esp32s3 && idf.py menuconfig` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D03-deepen-005）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D03-deepen-005）

以下命令按 Wi-Fi STA/AP 配网与断连与测试计划的路径改写后执行，输出与版本需保存到证据目录（记录 D03-deepen-005）（补充：见「深化：Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 3525 示例：帧长 53 B、CRC16=0xA235、RSSI -45 dBm、退避 1 s、输入约 1045 token/输出约 285 token（示例单价折算 USD 0.000655）
sha256sum evidence_D03-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 测试计划字段模板（D03-deepen-005）

```yaml
- field: "测试范围与不在范围"
- field: "测试环境/硬件/仪器/版本"
- field: "测试类型（单元/集成/弱网/压力/安全）"
- field: "用例矩阵与优先级"
- field: "通过/退出标准"
- field: "缺陷跟踪与回归策略"
  source: "ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因…"
  acceptance: "10 次上电自动重连 ≥9 次成功且 <15 s"
  status: draft
```

## 检查维度对照（D03-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wi-Fi 配网项目测试计划…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Wi-Fi 配网项目测试计划…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Wi-Fi 配网项目测试计划…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Wi-Fi 配网项目测试计划…」核对：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈… | 是否满足「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-deepen-005） |
| 检查维度 5 | 「深化：Wi-Fi 配网项目测试计划…」核对：弱网测试用 tc netem 或衰减器设定明确参数：delay… | 是否满足「弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-deepen-005） |

## 预算、重试与时间口径（D03-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1045 token / 输出约 285 token | 按示例单价折算 USD 0.000655；种子 3525 示例：帧长 53 B、CRC16=0xA235、RSSI -45 dBm、退避 1 s、输入约 1045 token/输出约 285 token（示例单价折算 USD 0.000655） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -45 dBm，帧长 53 B，CRC16=0xA235 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D03-deepen-005）

- **误区 1：** 把「测试计划缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-deepen-005）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D03-deepen-005）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D03-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-deepen-005）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D03-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3525 示例：帧长 53 B、CRC16=0xA235、RSSI -45 dBm、退避 1 s、输入约 1045 token/输出约 285 token（示例单价折算 USD 0.000655） 仅作口径说明，上板需仪器与环境记录（D03-deepen-005）。纠正：测试计划缺少可测字段或版本引用（记录 D03-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-deepen-005）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-005）。

## 放行检查（D03-deepen-005）

- [ ] 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-deepen-005）
- [ ] 弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss 5%、duplicate 1%、reorder 10%。（D03-deepen-005）
- [ ] 网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-deepen-005）
- [ ] 硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-deepen-005）
- [ ] 退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-deepen-005）
- [ ] 字段带型号/版本/来源章节（D03-deepen-005）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D03-deepen-005）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D03-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-deepen-005）

## 关联页面（D03-deepen-005）

- 基础页：[r05-005-wifi-provision-testplan.md](r05-005-wifi-provision-testplan.md)
- 同模块关联：[r05-deepen-006-ble-gatt-prd-egress-offline.md](r05-deepen-006-ble-gatt-prd-egress-offline.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与口径核对（D03-deepen-005）

以下来源用于「深化：Wi-Fi 配网项目测试计划字段与判定表——团队交接与…」 口径核对（记录 D03-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）

---

**上一篇**：[从需求到证据：Wi-Fi 配网验收标准——自动化脚本与批处理](./r05-deepen-004-wifi-provision-acceptance-automation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口](./r05-deepen-006-ble-gatt-prd-egress-offline.md)
