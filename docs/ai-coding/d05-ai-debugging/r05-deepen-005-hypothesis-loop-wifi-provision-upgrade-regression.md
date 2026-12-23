---
title: "深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归"
description: "版本升级回归：围绕「Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归」补充 Wi-Fi STA/AP 配网与断连的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-005-hypothesis-loop-wifi-provision.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归

「深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-005）。本页按假设清单与单变量实验组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）（补充：见「深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归」）。」，核验日期 2026-12-16；算例口径种子 5543 示例：帧长 31 B、CRC16=0xE777、RSSI -83 dBm、退避 8 s、输入约 1663 token/输出约 383 token（示例单价折算 USD 0.000958）。

## 事实与参数锚点：深化：Wi-Fi STA/AP…（D05-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D05-deepen-005 |
| 主题焦点 | 版本升级回归：围绕「Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归」补充 Wi-Fi STA/AP 配网与断连的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-005 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D05-deepen-005 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D05-deepen-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D05-deepen-005 |
| 验收指标 | 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。· 记录 D05-deepen-005 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D05-deepen-005 |

## 关键字段与命令速查表：深化：Wi-Fi STA/AP 配网与断连…（D05-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D05-deepen-005） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5543 示例：帧长 31 B、CRC16=0xE777、RSSI -83 dBm、退避 8 s、输入约 1663 token/输出约 383 token（示例单价折算 USD 0.000958） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-005 的版本、链接与复查周期 |

## 具体事实（10 项）（D05-deepen-005）

- **事实 1：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D05-deepen-005）
- **事实 2：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-deepen-005）
- **事实 3：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D05-deepen-005）
- **事实 4：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-deepen-005）
- **事实 5：** wifi_err_reason_t 定义 201 WIFI_REASON_NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT 与 15 4WAY_HANDSHAKE_TIMEOUT。（D05-deepen-005）
- **事实 6：** 每次只验证一个可证伪假设，假设写成「如果 X 则观察 Y 应变化为 Z」的形式。（D05-deepen-005）
- **事实 7：** 实验前先预测结果并记录，避免事后解释；预测错误也是重要证据。（D05-deepen-005）
- **事实 8：** 优先级按可能性×验证成本排序，先做 5 分钟内可完成的二分实验。（D05-deepen-005）
- **事实 9：** 连续两次实验不收敛就回到最小复现或补充观测，而不是继续猜。（D05-deepen-005）
- **事实 10：** 种子 5543 示例：帧长 31 B、CRC16=0xE777、RSSI -83 dBm、退避 8 s、输入约 1663 token/输出约 383 token（示例单价折算 USD 0.000958）（D05-deepen-005）

## 工程边界与上下文：深化：Wi-Fi STA/AP…（D05-deepen-005）

对「深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归」而言（D05-deepen-005），最省时间的顺序是先核对 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按假设清单与单变量实验执行并保留 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出（补充：见「深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归」）。（记录 S5543-3270/1） 团队复用时把本页的检查清单和模板放入 Wi-Fi STA/AP 配网与断连的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S5543-3270/2）

工作底稿里应保留这一条：收敛到根因后补回归用例，并更新排查手册（D05-deepen-005 / S5543-3270）。在 D05-deepen-005 的证据表中补一行：ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-deepen-005）（编号 S5543-3270）。本页证据要求写明：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置（补充：见「深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归」）。（D05-deepen-005），并据此记录 S5543-3270。

结合假设清单与单变量实验，wifi_err_reason_t 定义 201 WIFI_REASON_NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT 与 15 4WAY_HANDSHAKE_TIMEOUT。（D05-deepen-005）；若与预期不符，按 S5543-3270 回到原始证据定位（D05-deepen-005）（补充：见「深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归」）。结合假设清单与单变量实验，实验前先预测结果并记录，避免事后解释；预测错误也是重要证据。（D05-deepen-005）；若与预期不符，按 S5543-3270 回到原始证据定位（D05-deepen-005）（补充：见「深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归」）。本页 S5543-3270 复算样例：0xE777（CRC16）、31 B 载荷、-83 dBm、8 s、1663/383 token、USD 0.000958，记录于 D05-deepen-005。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF ESP32-S3 Wi-Fi 文档的版本与访问日期（补充：见「深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归」）。（记录 S5543-3270/3） 本页 D05-deepen-005 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S5543-3270/4）

对 D05-deepen-005 的验收而言，连续两次实验不收敛就回到最小复现或补充观测，而不是继续猜。（D05-deepen-005）；核对通过后登记 S5543-3270。从 Wi-Fi STA/AP 配网与断连的观测点出发，SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE；D05-deepen-005 的复跑结果记入 S5543-3270。现场核对项（D05-deepen-005）：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认），同时保留 S5543-3270 的原始输出。记录 D05-deepen-005/S5543-3270 的示例参数：31 B 帧、0xE777 校验、-83 dBm、8 s 退避、1663/383 token（USD 0.000958）。

对「深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归」而言（D05-deepen-005），最省时间的顺序是先核对 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按假设清单与单变量实验执行并保留 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出（补充：见「深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归」）。（记录 S5543-3270/5） 编号 S5543-3270（D05-deepen-005）的算例条件：CRC16=0xE777，帧长 31 B，信号 -83 dBm，重试退避 8 s，预算 1663+383 token（USD 0.000958）。本页算例/预算口径：种子 5543 示例：帧长 31 B、CRC16=0xE777、RSSI -83 dBm、退避 8 s、输入约 1663 token/输出约 383 token（示例单价折算 USD 0.000958）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S5543-3270/6）

记录 D05-deepen-005 的关键前提：典型故障现象：sta 反复 disconnect reason=201/202；对应 S5543-3270 的证据文件。面向 Wi-Fi STA/AP 配网与断连，典型故障现象：隐藏 SSID/中文 SSID 配网失败；若偏差超阈值，按 D05-deepen-005 的步骤回退（S5543-3270）。检查 D05-deepen-005 时不要漏掉：日志样例：I (1567) wifi:state: assoc -> run (0x0)；把它对应到编号 S5543-3270 的命令输出。

## 实践要点速览（8 条）（D05-deepen-005）

1. **范围与完成定义。** 处理「深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D05-deepen-005：对象 Wi-Fi STA/AP 配网与断连，方法假设清单与单变量实验，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 hypothesis-loop-wifi-provision-upgrade-regression，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 5543 示例：帧长 31 B、CRC16=0xE777、RSSI -83 dBm、退避 8 s、输入约 1663 token/输出约 383 token（示例单价折算 USD 0.000958）。
3. **事实参数与口径。** 参数与寄存器以 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 为准，写清单位、位宽与条件（如 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-deepen-005：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-deepen-005：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-deepen-005）：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。两者都应写成反例/失败注入并加入回归集。反例记录（D05-deepen-005）：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 5543 示例：帧长 31 B、CRC16=0xE777、RSSI -83 dBm、退避 8 s、输入约 1663 token/输出约 383 token（示例单价折算 USD 0.000958） 记录。边界记录（D05-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-005）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D05-deepen-005）

以下命令按 Wi-Fi STA/AP 配网与断连与假设清单与单变量实验的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-005）（补充：见「深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回归」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
wpa_supplicant -Dnl80211 -iwlan0 -c /etc/wpa_supplicant.conf -d
# 假设清单与单变量实验 记录：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 5543 示例：帧长 31 B、CRC16=0xE777、RSSI -83 dBm、退避 8 s、输入约 1663 token/输出约 383 token（示例单价折算 USD 0.000958）
sha256sum evidence_D05-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-005）

```text
# 观测点：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器
# 假设 1：目标 AP 仅 5 GHz 或信道不在 1–13 范围
# 假设 2：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）
# 预期日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1
# 注入/回退：关闭 AP 电源 → 采集证据 → 恢复环境
# 判定：10 次上电自动重连 ≥9 次成功且 <15 s
# 方法要点：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；为每个假设设计单变量实验与观测指标（日志/抓包/电流）。
```

## 证据与判定表（D05-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。| 是否满足「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-deepen-005） |
| 检查维度 5 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：为每个假设设计单变量实验与观测指标（日志/抓包/电流）。| 是否满足「为每个假设设计单变量实验与观测指标（日志/抓包/电流）。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-deepen-005） |

## 预算、重试与时间口径（D05-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1663 token / 输出约 383 token | 按示例单价折算 USD 0.000958；种子 5543 示例：帧长 31 B、CRC16=0xE777、RSSI -83 dBm、退避 8 s、输入约 1663 token/输出约 383 token（示例单价折算 USD 0.000958） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -83 dBm，帧长 31 B，CRC16=0xE777 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-deepen-005）

- **误区 1：** 把「目标 AP 仅 5 GHz 或信道不在 1–13 范围」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-005）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D05-deepen-005）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D05-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性），必须保留失败输出与 diff（D05-deepen-005）。纠正：同时改多个变量导致无法归因；凭直觉直接改代码不记录假设（记录 D05-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5543 示例：帧长 31 B、CRC16=0xE777、RSSI -83 dBm、退避 8 s、输入约 1663 token/输出约 383 token（示例单价折算 USD 0.000958） 仅作口径说明，上板需仪器与环境记录（D05-deepen-005）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D05-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-005）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-deepen-005）。

## 交付前自查（D05-deepen-005）

- [ ] 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。（D05-deepen-005）
- [ ] 为每个假设设计单变量实验与观测指标（日志/抓包/电流）。（D05-deepen-005）
- [ ] 执行实验并记录预测 vs 实际；淘汰被证伪假设。（D05-deepen-005）
- [ ] 收敛到根因后补回归用例，并更新排查手册。（D05-deepen-005）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D05-deepen-005）
- [ ] 日志无 reason 201/202 连续刷屏（D05-deepen-005）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-005）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D05-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-005）

## 延伸阅读（D05-deepen-005）

- 基础页：[r05-005-hypothesis-loop-wifi-provision.md](r05-005-hypothesis-loop-wifi-provision.md)
- 同模块关联：[r05-deepen-069-register-diff-packet-capture-automation.md](r05-deepen-069-register-diff-packet-capture-automation.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-deepen-005）

以下来源用于「深化：Wi-Fi STA/AP 配网与断连假设清单与单变量实验…」 口径核对（记录 D05-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-005）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-005）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-005）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-005）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-005）

---

**上一篇**：[AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位—](./r05-deepen-004-git-bisect-wifi-provision-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向Wi-Fi 配网的调试上下文打包与脱敏全流程——跨工具同任务对照](./r05-deepen-006-context-pack-wifi-provision-cross-tool.md)
