---
title: "Wi-Fi STA/AP 配网与断连场景下的ESP-NOW 组网固件实现"
description: "实现 ESP-NOW 点对点/ mesh 通信：peer 管理、信道一致、回调与可靠性；结合 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) /…（核验日期 2026-12-16）。"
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

# Wi-Fi STA/AP 配网与断连场景下的ESP-NOW 组网固件实现

「Wi-Fi STA/AP 配网与断连场景下的ESP-NOW 组网固件实现」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D15-new-012）。本页按 ESP-NOW 组网固件实现组织：验收命令为 `idf.py -p /dev/ttyUSB0 monitor`，通过标准为「两端同信道收发成功」，核验日期 2026-12-16；算例口径种子 6326 示例：帧长 94 B、CRC16=0x1BD6、RSSI -41 dBm、退避 2 s、输入约 1046 token/输出约 206 token（示例单价折算 USD 0.000561）。

## 对象、参数与验收锚点：Wi-Fi STA/AP 配网与断连场景…（D15-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D15-new-012 |
| 主题焦点 | 实现 ESP-NOW 点对点/ mesh 通信：peer 管理、信道一致、回调与可靠性；结合 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 /… · 记录 D15-new-012 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D15-new-012 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D15-new-012 |
| 主验证命令 | `idf.py -p /dev/ttyUSB0 monitor` · 记录 D15-new-012 |
| 验收指标 | 两端同信道收发成功 · 记录 D15-new-012 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D15-new-012 |

## 故障现象与参数对照：Wi-Fi STA/AP 配网与断连场景下的…（D15-new-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D15-new-012） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6326 示例：帧长 94 B、CRC16=0x1BD6、RSSI -41 dBm、退避 2 s、输入约 1046 token/输出约 206 token（示例单价折算 USD 0.000561） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D15-new-012 的版本、链接与复查周期 |

## 数据与来源事实（D15-new-012）

- **事实 1：** 初始化 Wi-Fi（STA/AP 模式不影响射频信道）并设置固定信道，两端一致。（D15-new-012）
- **事实 2：** 添加 peer MAC 与加密（LMK/PMK 可选），处理发送回调状态与重试。（D15-new-012）
- **事实 3：** 接收回调只拷贝数据入队，不阻塞；消息带序号/时间戳做去重与丢包统计。（D15-new-012）
- **事实 4：** 控制包长 ≤250 字节，应用层处理分片与确认重传。（D15-new-012）
- **事实 5：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D15-new-012）
- **事实 6：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D15-new-012）
- **事实 7：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D15-new-012）
- **事实 8：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D15-new-012）
- **事实 9：** 实现 ESP-NOW 点对点/ mesh 通信：peer 管理、信道一致、回调与可靠性：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D15-new-012）
- **事实 10：** 种子 6326 示例：帧长 94 B、CRC16=0x1BD6、RSSI -41 dBm、退避 2 s、输入约 1046 token/输出约 206 token（示例单价折算 USD 0.000561）（D15-new-012）

## 场景拆解与工程边界：Wi-Fi STA/AP 配网与断连场景…（D15-new-012）

阅读「Wi-Fi STA/AP 配网与断连场景下的ESP-NOW 组网固件实现」（D15-new-012）前先确认 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按 ESP-NOW 组网固件实现收集证据并运行 `idf.py -p /dev/ttyUSB0 monitor`。（记录 S6326-2738/1） 每条结论都对应 ESP-IDF ESP32-S3 Wi-Fi 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D15-new-012）。（记录 S6326-2738/2）

检查 D15-new-012 时不要漏掉：添加 peer MAC 与加密（LMK/PMK 可选），处理发送回调状态与重试。（D15-new-012）；把它对应到编号 S6326-2738 的命令输出。现场记录要点：控制包长 ≤250 字节，应用层处理分片与确认重传。（D15-new-012）；填写时附上 D15-new-012 与编号 S6326-2738。现场核对项（D15-new-012）：ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D15-new-012），同时保留 S6326-2738 的原始输出。

从 Wi-Fi STA/AP 配网与断连的观测点出发，2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz（补充：见「Wi-Fi STA/AP 配网与断连场景下的ESP-NOW 组网固件实现」）。（D15-new-012）；D15-new-012 的复跑结果记入 S6326-2738。结合 Wi-Fi STA/AP 配网与断连的现场条件，实现 ESP-NOW 点对点/ mesh 通信：peer 管理、信道一致、回调与可靠性：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D15-new-012）；在 D15-new-012 中以 `idf.py -p /dev/ttyUSB0 monitor` 复验并登记 S6326-2738。编号 S6326-2738（D15-new-012）的算例条件：CRC16=0x1BD6，帧长 94 B，信号 -41 dBm，重试退避 2 s，预算 1046+206 token（USD 0.000561）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「Wi-Fi STA/AP 配网与断连场景下的ESP-NOW 组网固件实现」）。（记录 S6326-2738/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S6326-2738/4）

在 D15-new-012 的证据表中补一行：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE（编号 S6326-2738）。从风险控制角度，认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认）；在 D15-new-012 中把它写成失败注入或回归用例（S6326-2738）。复核清单第 D15-new-012 项：典型故障现象：sta 反复 disconnect reason=201/202（编号 S6326-2738）。记录 D15-new-012/S6326-2738 的示例参数：94 B 帧、0x1BD6 校验、-41 dBm、2 s 退避、1046/206 token（USD 0.000561）。

围绕「Wi-Fi STA/AP 配网与断连场景下的ESP-NOW 组网固件实现」（记录 D15-new-012），工程对象是 Wi-Fi STA/AP 配网与断连，本轮用 ESP-NOW 组网固件实现把现象、证据与验收拆成可复跑步骤，种子 6326 示例：帧长 94 B、CRC16=0x1BD6、RSSI -41 dBm、退避 2 s、输入约 1046 token/输出约 206 token（示例单价折算 USD 0.000561）。（记录 S6326-2738/5） 记录 D15-new-012/S6326-2738 的示例参数：94 B 帧、0x1BD6 校验、-41 dBm、2 s 退避、1046/206 token（USD 0.000561）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「Wi-Fi STA/AP 配网与断连场景下的ESP-NOW 组网固件实现」）。（记录 S6326-2738/6）

对 D15-new-012 的验收而言，典型故障现象：隐藏 SSID/中文 SSID 配网失败；核对通过后登记 S6326-2738。把上述事实落到 Wi-Fi STA/AP 配网与断连场景：日志样例：I (1567) wifi:state: assoc -> run (0x0)，最终以 `idf.py -p /dev/ttyUSB0 monitor` 输出复核（D15-new-012 / S6326-2738）。具体到 D15-new-012：未处理 peer 未添加错误。

## 实践要点速览（8 条）（D15-new-012）

1. **范围与完成定义。** 处理「Wi-Fi STA/AP 配网与断连场景下的ESP-NOW 组网固件实现」时先固定完成定义：以 `idf.py -p /dev/ttyUSB0 monitor` 复跑并满足「两端同信道收发成功」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D15-new-012：对象 Wi-Fi STA/AP 配网与断连，方法 ESP-NOW 组网固件实现，验收命令 `idf.py -p /dev/ttyUSB0 monitor`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 fw-esp-now-mesh，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 6326 示例：帧长 94 B、CRC16=0x1BD6、RSSI -41 dBm、退避 2 s、输入约 1046 token/输出约 206 token（示例单价折算 USD 0.000561）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 6326 示例：帧长 94 B、CRC16=0x1BD6、RSSI -41 dBm、退避 2 s、输入约 1046 token/输出约 206 token（示例单价折算 USD 0.000561） 仅用于说明计算口径。核验口径 D15-new-012：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py -p /dev/ttyUSB0 monitor` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D15-new-012：先执行 `idf.py -p /dev/ttyUSB0 monitor` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D15-new-012）：两端同信道收发成功；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D15-new-012）：两端信道不同；次级风险回调里阻塞/打印过多。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 6326 示例：帧长 94 B、CRC16=0x1BD6、RSSI -41 dBm、退避 2 s、输入约 1046 token/输出约 206 token（示例单价折算 USD 0.000561） 记录。边界记录（D15-new-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D15-new-012）：下次重跑 `idf.py -p /dev/ttyUSB0 monitor`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D15-new-012）

以下命令按 Wi-Fi STA/AP 配网与断连与 ESP-NOW 组网固件实现的路径改写后执行，输出与版本需保存到证据目录（记录 D15-new-012）。

```bash
idf.py -p /dev/ttyUSB0 monitor
python3 tools/espnow_stats.py --port /dev/ttyUSB0
tcpdump -i any -nn 'udp port 67'  # 辅助确认信道
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
# 证据保存与校验：种子 6326 示例：帧长 94 B、CRC16=0x1BD6、RSSI -41 dBm、退避 2 s、输入约 1046 token/输出约 206 token（示例单价折算 USD 0.000561）
sha256sum evidence_D15-new-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D15-new-012）

```json
{
  "topic": "fw-esp-now-mesh",
  "domain": "wifi-provision",
  "steps": [
    "初始化 Wi-Fi 与 ESP-NOW，固定信道。",
    "实现 peer 管理与收发队列。"
  ],
  "checks": [
    "两端同信道收发成功",
    "1000 包丢包 <1%",
    "回调不阻塞"
  ],
  "source": "ESP-IDF ESP32-S3 Wi-Fi 文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D15-new-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Wi-Fi STA/AP 配网与断连场景下的ESP-…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「Wi-Fi STA/AP 配网与断连场景下的ESP-…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「Wi-Fi STA/AP 配网与断连场景下的ESP-…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「Wi-Fi STA/AP 配网与断连场景下的ESP-…」核对：两端同信道收发成功 | 是否满足「两端同信道收发成功」 | 命令 `idf.py -p /dev/ttyUSB0 monitor` 输出/日志 | 通过 / 需复核（D15-new-012） |
| 检查维度 5 | 「Wi-Fi STA/AP 配网与断连场景下的ESP-…」核对：1000 包丢包 <1% | 是否满足「1000 包丢包 <1%」 | 命令 `idf.py -p /dev/ttyUSB0 monitor` 输出/日志 | 通过 / 需复核（D15-new-012） |

## 预算、重试与时间口径（D15-new-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1046 token / 输出约 206 token | 按示例单价折算 USD 0.000561；种子 6326 示例：帧长 94 B、CRC16=0x1BD6、RSSI -41 dBm、退避 2 s、输入约 1046 token/输出约 206 token（示例单价折算 USD 0.000561） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -41 dBm，帧长 94 B，CRC16=0x1BD6 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D15-new-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D15-new-012）

- **误区 1：** 把「两端信道不同」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D15-new-012）。纠正：回调里阻塞/打印过多（记录 D15-new-012）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D15-new-012）。纠正：未处理 peer 未添加错误（记录 D15-new-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖回调里阻塞/打印过多，必须保留失败输出与 diff（D15-new-012）。纠正：无序号无法测丢包（记录 D15-new-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6326 示例：帧长 94 B、CRC16=0x1BD6、RSSI -41 dBm、退避 2 s、输入约 1046 token/输出约 206 token（示例单价折算 USD 0.000561） 仅作口径说明，上板需仪器与环境记录（D15-new-012）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D15-new-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D15-new-012）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D15-new-012）。

## 交付前自查（D15-new-012）

- [ ] 两端同信道收发成功（D15-new-012）
- [ ] 1000 包丢包 <1%（D15-new-012）
- [ ] 回调不阻塞（D15-new-012）
- [ ] 重启/重连恢复（D15-new-012）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D15-new-012）
- [ ] 日志无 reason 201/202 连续刷屏（D15-new-012）
- [ ] 已保存 `idf.py -p /dev/ttyUSB0 monitor` 的原始输出、退出码与版本/日期（2026-12-16）（D15-new-012）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D15-new-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D15-new-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D15-new-012）

## 关联阅读（D15-new-012）

- 同模块关联：[r05-008-fw-eth-link.md](r05-008-fw-eth-link.md)
- 跨模块阅读 D18：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)

## 来源与访问日期（D15-new-012）

以下来源用于「Wi-Fi STA/AP 配网与断连场景下的ESP-NOW…」 口径核对（记录 D15-new-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-012）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-012）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-012）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-012）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-012）

---

**上一篇**：[NFC NDEF 读写固件实现：AT/UART 实战](./r05-011-fw-nfc-ndef.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Thread/Matter 设备固件实现——面向CoAP/Thread的操作与验收](./r05-013-fw-thread-matter.md)
