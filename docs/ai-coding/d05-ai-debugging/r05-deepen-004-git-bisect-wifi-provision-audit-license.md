---
title: "深化：AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据、合规与许可"
description: "审计证据、合规与许可：围绕「AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位」补充 Wi-Fi STA/AP 配网与断连的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-004-git-bisect-wifi-provision.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据、合规与许可

「深化：AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据、合规与许可」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-004）。本页按 Git Bisect 二分定位组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「找到最近可用的 good 标签/提交与当前 bad 提交（补充：见「深化：AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据、合规与许可」）。」，核验日期 2026-12-16；算例口径种子 5446 示例：帧长 54 B、CRC16=0xCB66、RSSI -41 dBm、退避 2 s、输入约 1566 token/输出约 286 token（示例单价折算 USD 0.000813）。

## 对象、参数与验收锚点：深化：AI 辅助调试——Wi-Fi…（D05-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D05-deepen-004 |
| 主题焦点 | 审计证据、合规与许可：围绕「AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位」补充 Wi-Fi STA/AP 配网与断连的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-004 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D05-deepen-004 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D05-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D05-deepen-004 |
| 验收指标 | 找到最近可用的 good 标签/提交与当前 bad 提交。· 记录 D05-deepen-004 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D05-deepen-004 |

## 协议字段与现象速查：深化：AI 辅助调试——Wi-Fi STA…（D05-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D05-deepen-004） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5446 示例：帧长 54 B、CRC16=0xCB66、RSSI -41 dBm、退避 2 s、输入约 1566 token/输出约 286 token（示例单价折算 USD 0.000813） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-004 的版本、链接与复查周期 |

## 可核验事实（10 条）（D05-deepen-004）

- **事实 1：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D05-deepen-004）
- **事实 2：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-deepen-004）
- **事实 3：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D05-deepen-004）
- **事实 4：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-deepen-004）
- **事实 5：** wifi_err_reason_t 定义 201 WIFI_REASON_NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT 与 15 4WAY_HANDSHAKE_TIMEOUT。（D05-deepen-004）
- **事实 6：** git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-deepen-004）
- **事实 7：** 自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-deepen-004）
- **事实 8：** 验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-deepen-004）
- **事实 9：** 二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-deepen-004）
- **事实 10：** 种子 5446 示例：帧长 54 B、CRC16=0xCB66、RSSI -41 dBm、退避 2 s、输入约 1566 token/输出约 286 token（示例单价折算 USD 0.000813）（D05-deepen-004）

## 问题背景与适用边界：深化：AI 辅助调试——Wi-Fi…（D05-deepen-004）

阅读「深化：AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据…」（D05-deepen-004）前先确认 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按 Git Bisect 二分定位收集证据并运行 `idf.py set-target esp32s3 && idf.py menuconfig`。（记录 S5446-6498/1） 把正常与异常现象都转为可判定条目，并保存到 Wi-Fi STA/AP 配网与断连的证据目录；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…。（记录 S5446-6498/2）

检查 D05-deepen-004 时不要漏掉：典型故障现象：sta 反复 disconnect reason=201/202；把它对应到编号 S5446-6498 的命令输出。现场核对项（D05-deepen-004）：典型故障现象：隐藏 SSID/中文 SSID 配网失败，同时保留 S5446-6498 的原始输出。现场记录要点：日志样例：I (1567) wifi:state: assoc -> run (0x0)；填写时附上 D05-deepen-004 与编号 S5446-6498。

另一条可核验信息：日志样例：W (3200) wifi:reason 204 handshake timeout；它决定 Wi-Fi STA/AP 配网与断连的排错顺序与回退点（D05-deepen-004 / S5446-6498）（补充：见「深化：AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据、合规与许可」）。另一条可核验信息：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）；它决定 Wi-Fi STA/AP 配网与断连的排错顺序与回退点（D05-deepen-004 / S5446-6498）（补充：见「深化：AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据、合规与许可」）。对 D05-deepen-004 的预算口径（S5446-6498）：输入 1566 token、输出 286 token、折算 USD 0.000813；伴随 0xCB66/54 B/-41 dBm/2 s 的复算参数。

把正常与异常现象都转为可判定条目，并保存到 Wi-Fi STA/AP 配网与断连的证据目录；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…（补充：见「深化：AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据、合规与许可」）。（记录 S5446-6498/3） 本页算例/预算口径：种子 5446 示例：帧长 54 B、CRC16=0xCB66、RSSI -41 dBm、退避 2 s、输入约 1566 token/输出约 286 token（示例单价折算 USD 0.000813）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S5446-6498/4）

现场记录要点：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去；填写时附上 D05-deepen-004 与编号 S5446-6498。在 Wi-Fi STA/AP 配网与断连任务里，编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码，随后用 D05-deepen-004/S5446-6498 的记录对照预期。记录 D05-deepen-004 的关键前提：查看该提交 diff 与测试，修复并在同用例上回归；对应 S5446-6498 的证据文件。本页 S5446-6498 复算样例：0xCB66（CRC16）、54 B 载荷、-41 dBm、2 s、1566/286 token、USD 0.000813，记录于 D05-deepen-004。

「深化：AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据…」（D05-deepen-004）不假设读者记住手册细节，先把 Wi-Fi STA/AP 配网与断连的寄存器/协议字段与 Git Bisect 二分定位的观测点放到同一证据目录。（记录 S5446-6498/5） 本页 D05-deepen-004 的种子算例（S5446-6498）：帧长 54 B、CRC16=0xCB66、RSSI -41 dBm、退避 2 s、输入约 1566 token/输出约 286 token（USD 0.000813）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据、合规与许可」）。（记录 S5446-6498/6）

工作底稿里应保留这一条：ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号（补充：见「深化：AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据、合规与许可」）。（D05-deepen-004）（D05-deepen-004 / S5446-6498）。在 Wi-Fi STA/AP 配网与断连任务里，WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置（补充：见「深化：AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据、合规与许可」）。（D05-deepen-004），随后用 D05-deepen-004/S5446-6498 的记录对照预期。把以下内容写入 D05-deepen-004 的复现记录：git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-deepen-004）（S5446-6498）。

## 交付要点（8 条）（D05-deepen-004）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py set-target esp32s3 && idf.py menuconfig` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-deepen-004：对象 Wi-Fi STA/AP 配网与断连，方法 Git Bisect 二分定位，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。本页输入标识 git-bisect-wifi-provision-audit-license，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 5446 示例：帧长 54 B、CRC16=0xCB66、RSSI -41 dBm、退避 2 s、输入约 1566 token/输出约 286 token（示例单价折算 USD 0.000813）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF ESP32-S3 Wi-Fi 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-004：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py set-target esp32s3 && idf.py menuconfig` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-deepen-004：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-deepen-004）：找到最近可用的 good 标签/提交与当前 bad 提交。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-004）：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-deepen-004）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-deepen-004）

以下命令按 Wi-Fi STA/AP 配网与断连与 Git Bisect 二分定位的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-004）（补充：见「深化：AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据、合规与许可」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
wpa_supplicant -Dnl80211 -iwlan0 -c /etc/wpa_supplicant.conf -d
# Git Bisect 二分定位 记录：找到最近可用的 good 标签/提交与当前 bad 提交。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 5446 示例：帧长 54 B、CRC16=0xCB66、RSSI -41 dBm、退避 2 s、输入约 1566 token/输出约 286 token（示例单价折算 USD 0.000813）
sha256sum evidence_D05-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-004）

```text
# 观测点：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器
# 假设 1：目标 AP 仅 5 GHz 或信道不在 1–13 范围
# 假设 2：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）
# 预期日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1
# 注入/回退：关闭 AP 电源 → 采集证据 → 恢复环境
# 判定：10 次上电自动重连 ≥9 次成功且 <15 s
# 方法要点：找到最近可用的 good 标签/提交与当前 bad 提交。；编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。
```

## 判定矩阵与证据（D05-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：AI 辅助调试——Wi-Fi STA/AP…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：AI 辅助调试——Wi-Fi STA/AP…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：AI 辅助调试——Wi-Fi STA/AP…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：AI 辅助调试——Wi-Fi STA/AP…」核对：找到最近可用的 good 标签/提交与当前 bad 提交。| 是否满足「找到最近可用的 good 标签/提交与当前 bad 提交。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-deepen-004） |
| 检查维度 5 | 「深化：AI 辅助调试——Wi-Fi STA/AP…」核对：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本… | 是否满足「编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-deepen-004） |

## token/重试预算表（D05-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1566 token / 输出约 286 token | 按示例单价折算 USD 0.000813；种子 5446 示例：帧长 54 B、CRC16=0xCB66、RSSI -41 dBm、退避 2 s、输入约 1566 token/输出约 286 token（示例单价折算 USD 0.000813） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -41 dBm，帧长 54 B，CRC16=0xCB66 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-deepen-004）

- **误区 1：** 把「目标 AP 仅 5 GHz 或信道不在 1–13 范围」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-004）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D05-deepen-004）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D05-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性），必须保留失败输出与 diff（D05-deepen-004）。纠正：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去（记录 D05-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5446 示例：帧长 54 B、CRC16=0xCB66、RSSI -41 dBm、退避 2 s、输入约 1566 token/输出约 286 token（示例单价折算 USD 0.000813） 仅作口径说明，上板需仪器与环境记录（D05-deepen-004）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D05-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-004）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-deepen-004）。

## 核对清单（D05-deepen-004）

- [ ] 找到最近可用的 good 标签/提交与当前 bad 提交。（D05-deepen-004）
- [ ] 编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。（D05-deepen-004）
- [ ] 运行 git bisect run 自动定位首个坏提交。（D05-deepen-004）
- [ ] 查看该提交 diff 与测试，修复并在同用例上回归。（D05-deepen-004）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D05-deepen-004）
- [ ] 日志无 reason 201/202 连续刷屏（D05-deepen-004）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-004）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D05-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-004）

## 参考与互链（D05-deepen-004）

- 基础页：[r05-004-git-bisect-wifi-provision.md](r05-004-git-bisect-wifi-provision.md)
- 同模块关联：[r05-deepen-066-context-pack-packet-capture-cross-tool.md](r05-deepen-066-context-pack-packet-capture-cross-tool.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-deepen-004）

以下来源用于「深化：AI 辅助调试——Wi-Fi STA/AP…」 口径核对（记录 D05-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：AI 辅助调试——Wi-Fi STA/AP 配网与断连×Git Bisect 二分定位——审计证据、合规与许可」）。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-004）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-004）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-004）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-004）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-004）

---

**上一篇**：[Core Dump 与回溯分析：Wi-Fi STA/AP 配网与断连场景的操作与验收——团](./r05-deepen-003-core-dump-wifi-provision-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi STA/AP 配网与断连假设清单与单变量实验：证据、命令与回归——版本升级回](./r05-deepen-005-hypothesis-loop-wifi-provision-upgrade-regression.md)
