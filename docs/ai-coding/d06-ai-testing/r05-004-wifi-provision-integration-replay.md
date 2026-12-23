---
title: "从用例到证据：Wi-Fi 配网集成测试与抓包回放"
description: "Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant）的集成测试与抓包回放：测试边界、参数化用例…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "wifi-provision", "topic/wifi"]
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

# 从用例到证据：Wi-Fi 配网集成测试与抓包回放

「从用例到证据：Wi-Fi 配网集成测试与抓包回放」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-new-004）。本页按集成测试与抓包回放组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚（补充：见「从用例到证据：Wi-Fi 配网集成测试与抓包回放」）。」，核验日期 2026-12-16；算例口径种子 6442 示例：帧长 90 B、CRC16=0x400A、RSSI -47 dBm、退避 4 s、输入约 1162 token/输出约 322 token（示例单价折算 USD 0.000735）。

## 输入与约束锚点：从用例到证据：Wi-Fi 配网…（D06-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D06-new-004 |
| 主题焦点 | Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant… · 记录 D06-new-004 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D06-new-004 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D06-new-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D06-new-004 |
| 验收指标 | 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。· 记录 D06-new-004 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D06-new-004 |

## 现场速查卡：从用例到证据：Wi-Fi 配网…（D06-new-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D06-new-004） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6442 示例：帧长 90 B、CRC16=0x400A、RSSI -47 dBm、退避 4 s、输入约 1162 token/输出约 322 token（示例单价折算 USD 0.000735） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-new-004 的版本、链接与复查周期 |

## 可核验事实清单（D06-new-004）

- **事实 1：** 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-new-004）
- **事实 2：** 抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-new-004）
- **事实 3：** 集成环境用容器跑 Mosquitto/CoAP 服务器与 tc netem 弱网，减少对真实 AP/broker 的依赖。（D06-new-004）
- **事实 4：** 断言不仅看最终结果，还检查抓包字段：MQTT 报文类型、ACK 匹配、TLS SNI、TCP 重传次数。（D06-new-004）
- **事实 5：** 每个集成用例记录环境版本（broker/openssl/SDK）与随机种子，保证可重复。（D06-new-004）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D06-new-004）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D06-new-004）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D06-new-004）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D06-new-004）
- **事实 10：** 种子 6442 示例：帧长 90 B、CRC16=0x400A、RSSI -47 dBm、退避 4 s、输入约 1162 token/输出约 322 token（示例单价折算 USD 0.000735）（D06-new-004）

## 对象拆解与边界：从用例到证据：Wi-Fi 配网…（D06-new-004）

「从用例到证据：Wi-Fi 配网集成测试与抓包回放」是 D06-new-004 的核心记录：对象 Wi-Fi STA/AP 配网与断连，方法集成测试与抓包回放，所有数值均标注来源/测试条件，种子 6442 示例：帧长 90 B、CRC16=0x400A、RSSI -47 dBm、退避 4 s、输入约 1162 token/输出约 322 token（示例单价折算 USD 0.000735）。（记录 S6442-8957/1） 操作时先读 ESP-IDF ESP32-S3 Wi-Fi 文档的版本与章节，再对照本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出；若结果不符，回到 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 检查配置差异。（记录 S6442-8957/2）

对 D06-new-004 而言，抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出，这是后续判定与回归的依据（S6442-8957）。具体到 D06-new-004：日志无 reason 201/202 连续刷屏。记录 D06-new-004 的关键前提：录制正常与异常抓包为夹具；对应 S6442-8957 的证据文件。

在 Wi-Fi STA/AP 配网与断连任务里，编写端到端测试断言应用日志与抓包字段，随后用 D06-new-004/S6442-8957 的记录对照预期。结合 Wi-Fi STA/AP 配网与断连的现场条件，抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-new-004）；在 D06-new-004 中以 `idf.py set-target esp32s3 && idf.py menuconfig` 复验并登记 S6442-8957。记录 D06-new-004/S6442-8957 的示例参数：90 B 帧、0x400A 校验、-47 dBm、4 s 退避、1162/322 token（USD 0.000735）（补充：见「从用例到证据：Wi-Fi 配网集成测试与抓包回放」）。

事实依据来自 ESP-IDF ESP32-S3 Wi-Fi 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…（补充：见「从用例到证据：Wi-Fi 配网集成测试与抓包回放」）。（记录 S6442-8957/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S6442-8957/4）

本页证据要求写明：断言不仅看最终结果，还检查抓包字段：MQTT 报文类型、ACK 匹配、TLS SNI、TCP 重传次数。（D06-new-004），并据此记录 S6442-8957。面向 Wi-Fi STA/AP 配网与断连的交叉验证：ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect（补充：见「从用例到证据：Wi-Fi 配网集成测试与抓包回放」）。（D06-new-004），与 S6442-8957 对应的日志/抓包时间窗一并归档（D06-new-004）。具体到 D06-new-004：2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D06-new-004）。记录 D06-new-004/S6442-8957 的示例参数：90 B 帧、0x400A 校验、-47 dBm、4 s 退避、1162/322 token（USD 0.000735）（补充：见「从用例到证据：Wi-Fi 配网集成测试与抓包回放」）。

本页 D06-new-004 的讨论边界限定在 Wi-Fi STA/AP 配网与断连：不做无关 refactor，只围绕集成测试与抓包回放收集可验证证据，种子 6442 示例：帧长 90 B、CRC16=0x400A、RSSI -47 dBm、退避 4 s、输入约 1162 token/输出约 322 token（示例单价折算 USD 0.000735）。（记录 S6442-8957/5） 编号 S6442-8957（D06-new-004）的算例条件：CRC16=0x400A，帧长 90 B，信号 -47 dBm，重试退避 4 s，预算 1162+322 token（USD 0.000735）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「从用例到证据：Wi-Fi 配网集成测试与抓包回放」）。（记录 S6442-8957/6）

具体到 D06-new-004：种子 6442 示例：帧长 90 B、CRC16=0x400A、RSSI -47 dBm、退避 4 s、输入约 1162 token/输出约 322 token（示例单价折算 USD 0.000735）（D06-new-004）。面向 Wi-Fi STA/AP 配网与断连，ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps/set_storage；若偏差超阈值，按 D06-new-004 的步骤回退（S6442-8957）。检查 D06-new-004 时不要漏掉：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器；把它对应到编号 S6442-8957 的命令输出。

## 交付要点（8 条）（D06-new-004）

1. **范围与完成定义。** 「从用例到证据：Wi-Fi 配网集成测试与抓包回放」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法集成测试与抓包回放，禁止把示例值当实测，任何范围外优化另立任务。记录 D06-new-004：对象 Wi-Fi STA/AP 配网与断连，方法集成测试与抓包回放，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 wifi-provision-integration-replay，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 6442 示例：帧长 90 B、CRC16=0x400A、RSSI -47 dBm、退避 4 s、输入约 1162 token/输出约 322 token（示例单价折算 USD 0.000735）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 6442 示例：帧长 90 B、CRC16=0x400A、RSSI -47 dBm、退避 4 s、输入约 1162 token/输出约 322 token（示例单价折算 USD 0.000735） 仅用于说明计算口径。核验口径 D06-new-004：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D06-new-004：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。与异常路径；保留 `idf.py set-target esp32s3 && idf.py menuconfig` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D06-new-004）：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互；次级风险：目标 AP 仅 5 GHz 或信道不在 1–13 范围。两者都应写成反例/失败注入并加入回归集。反例记录（D06-new-004）：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互；次级风险目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D06-new-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py set-target esp32s3 && idf.py menuconfig` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D06-new-004）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D06-new-004）

以下命令按 Wi-Fi STA/AP 配网与断连与集成测试与抓包回放的路径改写后执行，输出与版本需保存到证据目录（记录 D06-new-004）（补充：见「从用例到证据：Wi-Fi 配网集成测试与抓包回放」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 6442 示例：帧长 90 B、CRC16=0x400A、RSSI -47 dBm、退避 4 s、输入约 1162 token/输出约 322 token（示例单价折算 USD 0.000735）
sha256sum evidence_D06-new-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-new-004）

```python
# 测试方法：集成测试与抓包回放；对象：Wi-Fi STA/AP 配网与断连
CASES = [
    ("happy_path", "10 次上电自动重连 ≥9 次成功且 <15 s", True),
    ("boundary_max", "日志无 reason 201/202 连续刷屏", True),
    ("bad_input", "获取 IP 后 DNS A 记录查询 rcode=0", False),
    ("weak_net", "关闭 AP 电源 → 可恢复", True),
]
for name, expected, ok in CASES:
    assert run_case(name) == ok, f"{name}: expected {expected}"
print(f"PASS {len(CASES)}/{len(CASES)}")
```

## 记录与判定表（D06-new-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「从用例到证据：Wi-Fi 配网集成测试与抓包回放」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「从用例到证据：Wi-Fi 配网集成测试与抓包回放」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「从用例到证据：Wi-Fi 配网集成测试与抓包回放」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「从用例到证据：Wi-Fi 配网集成测试与抓包回放」核对：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS… | 是否满足「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA…」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-new-004） |
| 检查维度 5 | 「从用例到证据：Wi-Fi 配网集成测试与抓包回放」核对：抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序… | 是否满足「抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-new-004） |

## token/重试预算表（D06-new-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1162 token / 输出约 322 token | 按示例单价折算 USD 0.000735；种子 6442 示例：帧长 90 B、CRC16=0x400A、RSSI -47 dBm、退避 4 s、输入约 1162 token/输出约 322 token（示例单价折算 USD 0.000735） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -47 dBm，帧长 90 B，CRC16=0x400A | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-new-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D06-new-004）

- **误区 1：** 把「集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-new-004）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-new-004）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D06-new-004）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D06-new-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D06-new-004）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D06-new-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6442 示例：帧长 90 B、CRC16=0x400A、RSSI -47 dBm、退避 4 s、输入约 1162 token/输出约 322 token（示例单价折算 USD 0.000735） 仅作口径说明，上板需仪器与环境记录（D06-new-004）。纠正：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互（记录 D06-new-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-new-004）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-new-004）。

## 交付前自查（D06-new-004）

- [ ] 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-new-004）
- [ ] 抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-new-004）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D06-new-004）
- [ ] 日志无 reason 201/202 连续刷屏（D06-new-004）
- [ ] 获取 IP 后 DNS A 记录查询 rcode=0（D06-new-004）
- [ ] SoftAP 页面 3 s 内返回 HTTP 200（D06-new-004）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D06-new-004）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D06-new-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-new-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-new-004）

## 参考与互链（D06-new-004）

- 配套深化页：[r05-deepen-004-wifi-provision-integration-replay-cross-tool.md](r05-deepen-004-wifi-provision-integration-replay-cross-tool.md)
- 同模块关联：[r05-009-ble-gatt-integration-replay.md](r05-009-ble-gatt-integration-replay.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 引用来源与核验（D06-new-004）

以下来源用于「从用例到证据：Wi-Fi 配网集成测试与抓包回放」 口径核对（记录 D06-new-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-004）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-004）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-004）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-004）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-004）

---

**上一篇**：[Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战](./r05-003-wifi-provision-property-mutation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi 配网项目弱网与 Flaky 治理清单](./r05-005-wifi-provision-weaknet-flaky.md)
