---
title: "Wi-Fi STA/AP 配网与断连场景下的MCP 串口日志工具"
description: "把串口读取/发送封装为 MCP：波特率校验、行缓冲、URC 识别与脱敏；结合 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "wifi-provision", "topic/wifi"]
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

# Wi-Fi STA/AP 配网与断连场景下的MCP 串口日志工具

「Wi-Fi STA/AP 配网与断连场景下的MCP 串口日志工具」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D09-new-002）。本页按 MCP 串口日志工具组织：验收命令为 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，通过标准为「只读/写工具权限分离」，核验日期 2026-12-16；算例口径种子 9275 示例：帧长 43 B、CRC16=0xEFCB、RSSI -75 dBm、退避 1 s、输入约 1195 token/输出约 275 token（示例单价折算 USD 0.000689）。

## 场景锚点与输入事实：Wi-Fi STA/AP 配网与断连场景…（D09-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D09-new-002 |
| 主题焦点 | 把串口读取/发送封装为 MCP：波特率校验、行缓冲、URC 识别与脱敏；结合 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 /… · 记录 D09-new-002 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D09-new-002 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D09-new-002 |
| 主验证命令 | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` · 记录 D09-new-002 |
| 验收指标 | 只读/写工具权限分离 · 记录 D09-new-002 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D09-new-002 |

## 现场速查卡：Wi-Fi STA/AP 配网与断连场景下的…（D09-new-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D09-new-002） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9275 示例：帧长 43 B、CRC16=0xEFCB、RSSI -75 dBm、退避 1 s、输入约 1195 token/输出约 275 token（示例单价折算 USD 0.000689） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D09-new-002 的版本、链接与复查周期 |

## 核验事实列表（D09-new-002）

- **事实 1：** 串口工具只允许配置的端口与波特率白名单（115200/9600 等），禁止任意设备路径。（D09-new-002）
- **事实 2：** 返回按时间窗截取的最后 N 行日志并标注行号/时间戳；不返回无限流。（D09-new-002）
- **事实 3：** 区分命令响应与 URC（+IPD/+CWJAP/+MQTT），对二进制/长行做截断标记。（D09-new-002）
- **事实 4：** 写串口（AT 命令/固件烧录）需独立工具并强制审批，不与只读日志工具混用。（D09-new-002）
- **事实 5：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D09-new-002）
- **事实 6：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D09-new-002）
- **事实 7：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D09-new-002）
- **事实 8：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D09-new-002）
- **事实 9：** 把串口读取/发送封装为 MCP：波特率校验、行缓冲、URC 识别与脱敏：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D09-new-002）
- **事实 10：** 种子 9275 示例：帧长 43 B、CRC16=0xEFCB、RSSI -75 dBm、退避 1 s、输入约 1195 token/输出约 275 token（示例单价折算 USD 0.000689）（D09-new-002）

## 场景拆解与工程边界：Wi-Fi STA/AP 配网与断连场景…（D09-new-002）

本页 D09-new-002 处理「Wi-Fi STA/AP 配网与断连场景下的MCP 串口日志工具」，对象锁定为 Wi-Fi STA/AP 配网与断连，方法以 MCP 串口日志工具为主线，先固定种子 9275 示例：帧长 43 B、CRC16=0xEFCB、RSSI -75 dBm、退避 1 s、输入约 1195 token/输出约 275 token（示例单价折算 USD 0.000689）。（记录 S9275-0494/1） 关键参数包括 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，寄存器/协议字段涉及 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S9275-0494/2）

记录 D09-new-002 的关键前提：日志样例：W (3200) wifi:reason 204 handshake timeout；对应 S9275-0494 的证据文件。本页证据要求写明：二进制数据破坏 JSON 结构，并据此记录 S9275-0494。对 D09-new-002 而言，定义 read_log/write_at 两个独立 tool，这是后续判定与回归的依据（S9275-0494）。

把上述事实落到 Wi-Fi STA/AP 配网与断连场景：实现行缓存、超时、最大返回行数，最终以 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 输出复核（D09-new-002 / S9275-0494）。执行 MCP 串口日志工具时注意：串口工具只允许配置的端口与波特率白名单（115200/9600 等），禁止任意设备路径。（D09-new-002）；最终由 D09-new-002 的清单核验（S9275-0494）。记录 D09-new-002/S9275-0494 的示例参数：43 B 帧、0xEFCB 校验、-75 dBm、1 s 退避、1195/275 token（USD 0.000689）。

若日志或抓包与预期不符，先复核 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 与版本信息，再调整假设（D09-new-002）（补充：见「Wi-Fi STA/AP 配网与断连场景下的MCP 串口日志工具」）。（记录 S9275-0494/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S9275-0494/4）

本页证据要求写明：区分命令响应与 URC（+IPD/+CWJAP/+MQTT），对二进制/长行做截断标记。（D09-new-002），并据此记录 S9275-0494。另一条可核验信息：ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D09-new-002）；它决定 Wi-Fi STA/AP 配网与断连的排错顺序与回退点（D09-new-002 / S9275-0494）（补充：见「Wi-Fi STA/AP 配网与断连场景下的MCP 串口日志工具」）。检查 D09-new-002 时不要漏掉：2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D09-new-002）；把它对应到编号 S9275-0494 的命令输出。本页 S9275-0494 复算样例：0xEFCB（CRC16）、43 B 载荷、-75 dBm、1 s、1195/275 token、USD 0.000689，记录于 D09-new-002。

对「Wi-Fi STA/AP 配网与断连场景下的MCP 串口日志工具」而言（D09-new-002），最省时间的顺序是先核对 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按 MCP 串口日志工具执行并保留 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 的原始输出。（记录 S9275-0494/5） 本页 S9275-0494 复算样例：0xEFCB（CRC16）、43 B 载荷、-75 dBm、1 s、1195/275 token、USD 0.000689，记录于 D09-new-002。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 Wi-Fi STA/AP 配网与断连故障先读本页清单避免重复踩坑（补充：见「Wi-Fi STA/AP 配网与断连场景下的MCP 串口日志工具」）。（记录 S9275-0494/6）

检查 D09-new-002 时不要漏掉：把串口读取/发送封装为 MCP：波特率校验、行缓冲、URC 识别与脱敏：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D09-new-002）；把它对应到编号 S9275-0494 的命令输出。另一条可核验信息：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE；它决定 Wi-Fi STA/AP 配网与断连的排错顺序与回退点（D09-new-002 / S9275-0494）（补充：见「Wi-Fi STA/AP 配网与断连场景下的MCP 串口日志工具」）。现场记录要点：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认）；填写时附上 D09-new-002 与编号 S9275-0494。

## 关键要点（8 条）（D09-new-002）

1. **范围与完成定义。** 处理「Wi-Fi STA/AP 配网与断连场景下的MCP 串口日志工具」时先固定完成定义：以 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 复跑并满足「只读/写工具权限分离」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D09-new-002：对象 Wi-Fi STA/AP 配网与断连，方法 MCP 串口日志工具，验收命令 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 mcp-serial-monitor，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 9275 示例：帧长 43 B、CRC16=0xEFCB、RSSI -75 dBm、退避 1 s、输入约 1195 token/输出约 275 token（示例单价折算 USD 0.000689）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 9275 示例：帧长 43 B、CRC16=0xEFCB、RSSI -75 dBm、退避 1 s、输入约 1195 token/输出约 275 token（示例单价折算 USD 0.000689） 仅用于说明计算口径。核验口径 D09-new-002：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D09-new-002：先执行 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D09-new-002）：只读/写工具权限分离；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：返回无限日志导致上下文爆炸；次级风险：二进制数据破坏 JSON 结构。两者都应写成反例/失败注入并加入回归集。反例记录（D09-new-002）：返回无限日志导致上下文爆炸；次级风险二进制数据破坏 JSON 结构。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 9275 示例：帧长 43 B、CRC16=0xEFCB、RSSI -75 dBm、退避 1 s、输入约 1195 token/输出约 275 token（示例单价折算 USD 0.000689） 记录。边界记录（D09-new-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D09-new-002）：下次重跑 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D09-new-002）

以下命令按 Wi-Fi STA/AP 配网与断连与 MCP 串口日志工具的路径改写后执行，输出与版本需保存到证据目录（记录 D09-new-002）（补充：见「Wi-Fi STA/AP 配网与断连场景下的MCP 串口日志工具」）。

```bash
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
tshark -r cap.pcap -Y 'mqtt' -T fields -e mqtt.topic
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
# 证据保存与校验：种子 9275 示例：帧长 43 B、CRC16=0xEFCB、RSSI -75 dBm、退避 1 s、输入约 1195 token/输出约 275 token（示例单价折算 USD 0.000689）
sha256sum evidence_D09-new-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D09-new-002）

```json
{
  "topic": "mcp-serial-monitor",
  "domain": "wifi-provision",
  "steps": [
    "定义 read_log/write_at 两个独立 tool。",
    "实现行缓存、超时、最大返回行数。"
  ],
  "checks": [
    "只读/写工具权限分离",
    "返回行数上限生效",
    "二进制/超长行安全截断"
  ],
  "source": "ESP-IDF ESP32-S3 Wi-Fi 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D09-new-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Wi-Fi STA/AP 配网与断连场景下的MCP…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「Wi-Fi STA/AP 配网与断连场景下的MCP…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「Wi-Fi STA/AP 配网与断连场景下的MCP…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「Wi-Fi STA/AP 配网与断连场景下的MCP…」核对：只读/写工具权限分离 | 是否满足「只读/写工具权限分离」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D09-new-002） |
| 检查维度 5 | 「Wi-Fi STA/AP 配网与断连场景下的MCP…」核对：返回行数上限生效 | 是否满足「返回行数上限生效」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D09-new-002） |

## 预算、重试与时间口径（D09-new-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1195 token / 输出约 275 token | 按示例单价折算 USD 0.000689；种子 9275 示例：帧长 43 B、CRC16=0xEFCB、RSSI -75 dBm、退避 1 s、输入约 1195 token/输出约 275 token（示例单价折算 USD 0.000689） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -75 dBm，帧长 43 B，CRC16=0xEFCB | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D09-new-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D09-new-002）

- **误区 1：** 把「返回无限日志导致上下文爆炸」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D09-new-002）。纠正：二进制数据破坏 JSON 结构（记录 D09-new-002）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D09-new-002）。纠正：写 AT 命令无审批（记录 D09-new-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖二进制数据破坏 JSON 结构，必须保留失败输出与 diff（D09-new-002）。纠正：日志含 Wi-Fi 密码/密钥（记录 D09-new-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9275 示例：帧长 43 B、CRC16=0xEFCB、RSSI -75 dBm、退避 1 s、输入约 1195 token/输出约 275 token（示例单价折算 USD 0.000689） 仅作口径说明，上板需仪器与环境记录（D09-new-002）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D09-new-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D09-new-002）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D09-new-002）。

## 验收检查清单（D09-new-002）

- [ ] 只读/写工具权限分离（D09-new-002）
- [ ] 返回行数上限生效（D09-new-002）
- [ ] 二进制/超长行安全截断（D09-new-002）
- [ ] 脱敏与审计齐全（D09-new-002）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D09-new-002）
- [ ] 日志无 reason 201/202 连续刷屏（D09-new-002）
- [ ] 已保存 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 的原始输出、退出码与版本/日期（2026-12-16…（D09-new-002）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D09-new-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D09-new-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D09-new-002）

## 参考与互链（D09-new-002）

- 配套深化页：[r05-deepen-002-mcp-serial-monitor-automation.md](r05-deepen-002-mcp-serial-monitor-automation.md)
- 同模块关联：[r05-009-skill-wifi-provision.md](r05-009-skill-wifi-provision.md)
- 跨模块阅读 D12：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)

## 来源与访问日期（D09-new-002）

以下来源用于「Wi-Fi STA/AP 配网与断连场景下的MCP 串口日志工具」 口径核对（记录 D09-new-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）

---

**上一篇**：[MCP 抓包工具设计：AT/UART 实战](./r05-001-mcp-tcpdump-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP 数据手册检索工具——面向CoAP/Thread的操作与验收](./r05-003-mcp-datasheet-search.md)
