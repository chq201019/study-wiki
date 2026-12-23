---
title: " 专题：固件 LwIP Socket 服务（Wi-Fi 配网）"
description: "实现 TCP/UDP 客户端/服务端：socket 生命周期、超时、组帧与并发；结合 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) /…（核验日期 2026-12-16）。"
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

# 专题：固件 LwIP Socket 服务（Wi-Fi 配网）

「 专题：固件 LwIP Socket 服务（Wi-Fi 配网）」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D15-new-004）。本页按固件 LwIP Socket 服务组织：验收命令为 `ss -tanp | head -20`，通过标准为「分片/粘包测试通过」，核验日期 2026-12-16；算例口径种子 5550 示例：帧长 38 B、CRC16=0x3B4E、RSSI -90 dBm、退避 1 s、输入约 1670 token/输出约 390 token（示例单价折算 USD 0.000969）。

## 工程锚点表：专题：固件 LwIP…（D15-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D15-new-004 |
| 主题焦点 | 实现 TCP/UDP 客户端/服务端：socket 生命周期、超时、组帧与并发；结合 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 /… · 记录 D15-new-004 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D15-new-004 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D15-new-004 |
| 主验证命令 | `ss -tanp \| head -20` · 记录 D15-new-004 |
| 验收指标 | 分片/粘包测试通过 · 记录 D15-new-004 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D15-new-004 |

## 现场速查卡：专题：固件 LwIP Socket…（D15-new-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D15-new-004） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5550 示例：帧长 38 B、CRC16=0x3B4E、RSSI -90 dBm、退避 1 s、输入约 1670 token/输出约 390 token（示例单价折算 USD 0.000969） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D15-new-004 的版本、链接与复查周期 |

## 10 条具体事实（D15-new-004）

- **事实 1：** 每个 socket 设置 recv/send 超时或使用 poll/select；错误路径关闭 fd。（D15-new-004）
- **事实 2：** TCP 流按长度/分隔符组帧，限制单帧与总缓冲大小；部分写循环发送。（D15-new-004）
- **事实 3：** 多连接需限制最大并发与每连接缓冲，防止内存耗尽。（D15-new-004）
- **事实 4：** LwIP 配置核对 MAX_SOCKETS/TCP_MSS/TCP_WND 与 TLS 内存需求。（D15-new-004）
- **事实 5：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D15-new-004）
- **事实 6：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D15-new-004）
- **事实 7：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D15-new-004）
- **事实 8：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D15-new-004）
- **事实 9：** 实现 TCP/UDP 客户端/服务端：socket 生命周期、超时、组帧与并发：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D15-new-004）
- **事实 10：** 种子 5550 示例：帧长 38 B、CRC16=0x3B4E、RSSI -90 dBm、退避 1 s、输入约 1670 token/输出约 390 token（示例单价折算 USD 0.000969）（D15-new-004）

## 场景拆解与适用边界：专题：固件 LwIP…（D15-new-004）

页面 D15-new-004 面向需要交付结果的读者：核心是 Wi-Fi STA/AP 配网与断连的固件 LwIP Socket 服务，参数按 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 核对，种子 5550 示例：帧长 38 B、CRC16=0x3B4E、RSSI -90 dBm、退避 1 s、输入约 1670 token/输出约 390 token（示例单价折算 USD 0.000969）（补充：见「 专题：固件 LwIP Socket 服务（Wi-Fi 配网）」）。（记录 S5550-7759/1） 把正常与异常现象都转为可判定条目，并保存到 Wi-Fi STA/AP 配网与断连的证据目录；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…。（记录 S5550-7759/2）

复核清单第 D15-new-004 项：2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D15-new-004）（编号 S5550-7759）（补充：见「 专题：固件 LwIP Socket 服务（Wi-Fi 配网）」）。将实现 TCP/UDP 客户端/服务端：socket 生命周期、超时、组帧与并发：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D15-new-004） 列为 D15-new-004 的必填证据（编号 S5550-7759）。在 D15-new-004 的核查（编号 S5550-7759）中，SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE。

从风险控制角度，ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps/set_storage；在 D15-new-004 中把它写成失败注入或回归用例（S5550-7759）。把上述事实落到 Wi-Fi STA/AP 配网与断连场景：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器，最终以 `ss -tanp | head -20` 输出复核（D15-new-004 / S5550-7759）（补充：见「 专题：固件 LwIP Socket 服务（Wi-Fi 配网）」）。示例值核对行（D15-new-004 / S5550-7759）：38 B、CRC16=0x3B4E、-90 dBm、退避 1 s、token 1670/390、费用 USD 0.000969。

每条结论都对应 ESP-IDF ESP32-S3 Wi-Fi 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D15-new-004）（补充：见「 专题：固件 LwIP Socket 服务（Wi-Fi 配网）」）。（记录 S5550-7759/3） 最终交付包含：证据包、命令记录、种子 5550 示例：帧长 38 B、CRC16=0x3B4E、RSSI -90 dBm、退避 1 s、输入约 1670 token/输出约 390 token（示例单价折算 USD 0.000969） 的预算说明、风险清单与验收签字。（记录 S5550-7759/4）

在 D15-new-004 的证据表中补一行：典型故障现象：拿到 IP 后 DNS 解析失败（编号 S5550-7759）。在 Wi-Fi STA/AP 配网与断连任务里，日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1，随后用 D15-new-004/S5550-7759 的记录对照预期。对 D15-new-004 的验收而言，日志样例：W (3200) wifi:reason 204 handshake timeout；核对通过后登记 S5550-7759。编号 S5550-7759（D15-new-004）的算例条件：CRC16=0x3B4E，帧长 38 B，信号 -90 dBm，重试退避 1 s，预算 1670+390 token（USD 0.000969）。

页面 D15-new-004 面向需要交付结果的读者：核心是 Wi-Fi STA/AP 配网与断连的固件 LwIP Socket 服务，参数按 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 核对，种子 5550 示例：帧长 38 B、CRC16=0x3B4E、RSSI -90 dBm、退避 1 s、输入约 1670 token/输出约 390 token（示例单价折算 USD 0.000969）（补充：见「 专题：固件 LwIP Socket 服务（Wi-Fi 配网）」）。（记录 S5550-7759/5） 记录 D15-new-004/S5550-7759 的示例参数：38 B 帧、0x3B4E 校验、-90 dBm、1 s 退避、1670/390 token（USD 0.000969）。最终交付包含：证据包、命令记录、种子 5550 示例：帧长 38 B、CRC16=0x3B4E、RSSI -90 dBm、退避 1 s、输入约 1670 token/输出约 390 token（示例单价折算 USD 0.000969） 的预算说明、风险清单与验收签字。（记录 S5550-7759/6）

在 D15-new-004 的证据表中补一行：TLS+大缓冲导致内存不足（编号 S5550-7759）。针对固件 LwIP Socket 服务的落地：边界/分片/并发注入测试；把 D15-new-004 的判定结果写入 S5550-7759。在 D15-new-004 的证据表中补一行：TCP 流按长度/分隔符组帧，限制单帧与总缓冲大小；部分写循环发送。（D15-new-004）（编号 S5550-7759）（补充：见「 专题：固件 LwIP Socket 服务（Wi-Fi 配网）」）。

## 核心操作要点（8 条）（D15-new-004）

1. **范围与完成定义。** 「 专题：固件 LwIP Socket 服务（Wi-Fi 配网）」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法固件 LwIP Socket 服务，禁止把示例值当实测，任何范围外优化另立任务。记录 D15-new-004：对象 Wi-Fi STA/AP 配网与断连，方法固件 LwIP Socket 服务，验收命令 `ss -tanp | head -20`。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本、章节与本地 `ss -tanp | head -20` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 fw-lwip-socket，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 5550 示例：帧长 38 B、CRC16=0x3B4E、RSSI -90 dBm、退避 1 s、输入约 1670 token/输出约 390 token（示例单价折算 USD 0.000969）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF ESP32-S3 Wi-Fi 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D15-new-004：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `ss -tanp | head -20` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D15-new-004：先执行 `ss -tanp | head -20` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖分片/粘包测试通过与异常路径；保留 `ss -tanp | head -20` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D15-new-004）：分片/粘包测试通过；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D15-new-004）：recv 返回 0/EAGAIN 当错误重连；次级风险缓冲无限增长。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D15-new-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D15-new-004）：下次重跑 `ss -tanp | head -20`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D15-new-004）

以下命令按 Wi-Fi STA/AP 配网与断连与固件 LwIP Socket 服务的路径改写后执行，输出与版本需保存到证据目录（记录 D15-new-004）。

```bash
ss -tanp | head -20
tcpdump -i any -nn 'tcp port 8080' -w lwip.pcap
idf.py size-components && idf.py monitor
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
# 证据保存与校验：种子 5550 示例：帧长 38 B、CRC16=0x3B4E、RSSI -90 dBm、退避 1 s、输入约 1670 token/输出约 390 token（示例单价折算 USD 0.000969）
sha256sum evidence_D15-new-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D15-new-004）

```json
{
  "topic": "fw-lwip-socket",
  "domain": "wifi-provision",
  "steps": [
    "定义连接状态与缓冲上限。",
    "生成 accept/recv 组帧/发送代码。"
  ],
  "checks": [
    "分片/粘包测试通过",
    "fd/heap 稳定",
    "超时与关闭路径正确"
  ],
  "source": "ESP-IDF ESP32-S3 Wi-Fi 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D15-new-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「 专题：固件 LwIP Socket 服务…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「 专题：固件 LwIP Socket 服务…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「 专题：固件 LwIP Socket 服务…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「 专题：固件 LwIP Socket 服务…」核对：分片/粘包测试通过 | 是否满足「分片/粘包测试通过」 | 命令 `ss -tanp \| head -20` 输出/日志 | 通过 / 需复核（D15-new-004） |
| 检查维度 5 | 「 专题：固件 LwIP Socket 服务…」核对：fd/heap 稳定 | 是否满足「fd/heap 稳定」 | 命令 `ss -tanp \| head -20` 输出/日志 | 通过 / 需复核（D15-new-004） |

## token/重试预算表（D15-new-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1670 token / 输出约 390 token | 按示例单价折算 USD 0.000969；种子 5550 示例：帧长 38 B、CRC16=0x3B4E、RSSI -90 dBm、退避 1 s、输入约 1670 token/输出约 390 token（示例单价折算 USD 0.000969） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -90 dBm，帧长 38 B，CRC16=0x3B4E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D15-new-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D15-new-004）

- **误区 1：** 把「recv 返回 0/EAGAIN 当错误重连」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D15-new-004）。纠正：缓冲无限增长（记录 D15-new-004）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D15-new-004）。纠正：并发超限无拒绝（记录 D15-new-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖缓冲无限增长，必须保留失败输出与 diff（D15-new-004）。纠正：TLS+大缓冲导致内存不足（记录 D15-new-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5550 示例：帧长 38 B、CRC16=0x3B4E、RSSI -90 dBm、退避 1 s、输入约 1670 token/输出约 390 token（示例单价折算 USD 0.000969） 仅作口径说明，上板需仪器与环境记录（D15-new-004）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D15-new-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D15-new-004）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D15-new-004）。

## 签字前检查（D15-new-004）

- [ ] 分片/粘包测试通过（D15-new-004）
- [ ] fd/heap 稳定（D15-new-004）
- [ ] 超时与关闭路径正确（D15-new-004）
- [ ] 并发上限生效（D15-new-004）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D15-new-004）
- [ ] 日志无 reason 201/202 连续刷屏（D15-new-004）
- [ ] 已保存 `ss -tanp | head -20` 的原始输出、退出码与版本/日期（2026-12-16）（D15-new-004）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D15-new-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D15-new-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D15-new-004）

## 相关页面（D15-new-004）

- 配套深化页：[r05-deepen-004-fw-lwip-socket-upgrade-regression.md](r05-deepen-004-fw-lwip-socket-upgrade-regression.md)
- 同模块关联：[r05-009-fw-lorawan-node.md](r05-009-fw-lorawan-node.md)
- 跨模块阅读 D18：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)

## 引用来源与核验（D15-new-004）

以下来源用于「 专题：固件 LwIP Socket 服务（Wi-Fi…」 口径核对（记录 D15-new-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-004）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-004）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-004）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-004）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-004）

---

**上一篇**：[固件 MQTT 客户端实现——面向AT/UART的操作与验收](./r05-003-fw-mqtt-client.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CoAP/Thread项目固件 HTTP/HTTPS 客户端指南](./r05-005-fw-http-client.md)
