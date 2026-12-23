---
title: "Wi-Fi 配网项目弱网与 Flaky 治理清单"
description: "Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant）的弱网与 Flaky 治理：测试边界、参数化用例…（核验日期 2026-12-16）。"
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

# Wi-Fi 配网项目弱网与 Flaky 治理清单

「Wi-Fi 配网项目弱网与 Flaky 治理清单」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-new-005）。本页按弱网与 Flaky 治理组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%（补充：见「Wi-Fi 配网项目弱网与 Flaky 治理清单」）。」，核验日期 2026-12-16；算例口径种子 6539 示例：帧长 67 B、CRC16=0x5C1B、RSSI -89 dBm、退避 16 s、输入约 1259 token/输出约 419 token（示例单价折算 USD 0.00088）。

## 场景事实卡：Wi-Fi 配网项目弱网与 Flaky…（D06-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D06-new-005 |
| 主题焦点 | Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant… · 记录 D06-new-005 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D06-new-005 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D06-new-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D06-new-005 |
| 验收指标 | 弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。· 记录 D06-new-005 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D06-new-005 |

## 现场速查卡：Wi-Fi 配网项目弱网与 Flaky…（D06-new-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D06-new-005） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6539 示例：帧长 67 B、CRC16=0x5C1B、RSSI -89 dBm、退避 16 s、输入约 1259 token/输出约 419 token（示例单价折算 USD 0.00088） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-new-005 的版本、链接与复查周期 |

## 本页事实清单（D06-new-005）

- **事实 1：** 弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。（D06-new-005）
- **事实 2：** Flaky 测试首先隔离：同一提交重复运行 20 次，统计失败率并保存失败日志/截图/抓包。（D06-new-005）
- **事实 3：** 治理顺序：去除时间/网络/顺序依赖 → 加显式等待条件（轮询事件而非 sleep）→ 固定随机种子/时钟。（D06-new-005）
- **事实 4：** 对确实无法稳定的硬件在环用例标记隔离并每日跑，不计入阻断门禁但单独跟踪。（D06-new-005）
- **事实 5：** 修复后连续 50 次运行 0 失败才移出隔离名单。（D06-new-005）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D06-new-005）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D06-new-005）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D06-new-005）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D06-new-005）
- **事实 10：** 种子 6539 示例：帧长 67 B、CRC16=0x5C1B、RSSI -89 dBm、退避 16 s、输入约 1259 token/输出约 419 token（示例单价折算 USD 0.00088）（D06-new-005）

## 问题背景与适用边界：Wi-Fi 配网项目弱网与 Flaky…（D06-new-005）

围绕「Wi-Fi 配网项目弱网与 Flaky 治理清单」（记录 D06-new-005），工程对象是 Wi-Fi STA/AP 配网与断连，本轮用弱网与 Flaky 治理把现象、证据与验收拆成可复跑步骤，种子 6539 示例：帧长 67 B、CRC16=0x5C1B、RSSI -89 dBm、退避 16 s、输入约 1259 token/输出约 419 token（示例单价折算 USD 0.00088）。（记录 S6539-5839/1） 把正常与异常现象都转为可判定条目，并保存到 Wi-Fi STA/AP 配网与断连的证据目录；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…。（记录 S6539-5839/2）

记录 D06-new-005 的关键前提：定位不稳定来源（时序、端口、共享状态、外部服务）；对应 S6539-5839 的证据文件。现场记录要点：弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。（D06-new-005）；填写时附上 D06-new-005 与编号 S6539-5839。检查 D06-new-005 时不要漏掉：治理顺序：去除时间/网络/顺序依赖 → 加显式等待条件（轮询事件而非 sleep）→ 固定随机种子/时钟。（D06-new-005）；把它对应到编号 S6539-5839 的命令输出。

执行弱网与 Flaky 治理时注意：对确实无法稳定的硬件在环用例标记隔离并每日跑，不计入阻断门禁但单独跟踪。（D06-new-005）；最终由 D06-new-005 的清单核验（S6539-5839）。针对弱网与 Flaky 治理的落地：ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D06-new-005）；把 D06-new-005 的判定结果写入 S6539-5839。本页 S6539-5839 复算样例：0x5C1B（CRC16）、67 B 载荷、-89 dBm、16 s、1259/419 token、USD 0.00088，记录于 D06-new-005（补充：见「Wi-Fi 配网项目弱网与 Flaky 治理清单」）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF ESP32-S3 Wi-Fi 文档的版本与访问日期（补充：见「Wi-Fi 配网项目弱网与 Flaky 治理清单」）。（记录 S6539-5839/3） 本页算例/预算口径：种子 6539 示例：帧长 67 B、CRC16=0x5C1B、RSSI -89 dBm、退避 16 s、输入约 1259 token/输出约 419 token（示例单价折算 USD 0.00088）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S6539-5839/4）

具体到 D06-new-005：2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D06-new-005）。面向 Wi-Fi STA/AP 配网与断连，种子 6539 示例：帧长 67 B、CRC16=0x5C1B、RSSI -89 dBm、退避 16 s、输入约 1259 token/输出约 419 token（示例单价折算 USD 0.00088）（D06-new-005）；若偏差超阈值，按 D06-new-005 的步骤回退（S6539-5839）。将 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps/set_storage 列为 D06-new-005 的必填证据（编号 S6539-5839）。本页 S6539-5839 复算样例：0x5C1B（CRC16）、67 B 载荷、-89 dBm、16 s、1259/419 token、USD 0.00088，记录于 D06-new-005（补充：见「Wi-Fi 配网项目弱网与 Flaky 治理清单」）。

本页 D06-new-005 处理「Wi-Fi 配网项目弱网与 Flaky 治理清单」，对象锁定为 Wi-Fi STA/AP 配网与断连，方法以弱网与 Flaky 治理为主线，先固定种子 6539 示例：帧长 67 B、CRC16=0x5C1B、RSSI -89 dBm、退避 16 s、输入约 1259 token/输出约 419 token（示例单价折算 USD 0.00088）。（记录 S6539-5839/5） 编号 S6539-5839（D06-new-005）的算例条件：CRC16=0x5C1B，帧长 67 B，信号 -89 dBm，重试退避 16 s，预算 1259+419 token（USD 0.00088）。本页 D06-new-005 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S6539-5839/6）

复核 D06-new-005 时逐字确认：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器（S6539-5839）。在执行记录中补充：典型故障现象：拿到 IP 后 DNS 解析失败，并由 D06-new-005 的验收清单核对（S6539-5839）。记录 D06-new-005 的关键前提：日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1；对应 S6539-5839 的证据文件。

## 关键要点（8 条）（D06-new-005）

1. **范围与完成定义。** 处理「Wi-Fi 配网项目弱网与 Flaky 治理清单」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D06-new-005：对象 Wi-Fi STA/AP 配网与断连，方法弱网与 Flaky 治理，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 wifi-provision-weaknet-flaky，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 6539 示例：帧长 67 B、CRC16=0x5C1B、RSSI -89 dBm、退避 16 s、输入约 1259 token/输出约 419 token（示例单价折算 USD 0.00088）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 6539 示例：帧长 67 B、CRC16=0x5C1B、RSSI -89 dBm、退避 16 s、输入约 1259 token/输出约 419 token（示例单价折算 USD 0.00088） 仅用于说明计算口径。核验口径 D06-new-005：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py set-target esp32s3 && idf.py menuconfig` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D06-new-005：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。与异常路径；保留 `idf.py set-target esp32s3 && idf.py menuconfig` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D06-new-005）：弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI；次级风险：目标 AP 仅 5 GHz 或信道不在 1–13 范围。两者都应写成反例/失败注入并加入回归集。反例记录（D06-new-005）：用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI；次级风险目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 6539 示例：帧长 67 B、CRC16=0x5C1B、RSSI -89 dBm、退避 16 s、输入约 1259 token/输出约 419 token（示例单价折算 USD 0.00088） 记录。边界记录（D06-new-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D06-new-005）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 可执行示例与模板（D06-new-005）

以下命令按 Wi-Fi STA/AP 配网与断连与弱网与 Flaky 治理的路径改写后执行，输出与版本需保存到证据目录（记录 D06-new-005）（补充：见「Wi-Fi 配网项目弱网与 Flaky 治理清单」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 6539 示例：帧长 67 B、CRC16=0x5C1B、RSSI -89 dBm、退避 16 s、输入约 1259 token/输出约 419 token（示例单价折算 USD 0.00088）
sha256sum evidence_D06-new-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-new-005）

```python
# 测试方法：弱网与 Flaky 治理；对象：Wi-Fi STA/AP 配网与断连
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

## 检查维度对照（D06-new-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Wi-Fi 配网项目弱网与 Flaky 治理清单」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「Wi-Fi 配网项目弱网与 Flaky 治理清单」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「Wi-Fi 配网项目弱网与 Flaky 治理清单」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「Wi-Fi 配网项目弱网与 Flaky 治理清单」核对：弱网场景用 tc netem 明确参数：延迟 200 ms、抖动… | 是否满足「弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-new-005） |
| 检查维度 5 | 「Wi-Fi 配网项目弱网与 Flaky 治理清单」核对：Flaky 测试首先隔离：同一提交重复运行 20 次… | 是否满足「Flaky 测试首先隔离：同一提交重复运行 20 次，统计失败率并保存失败日志/截图/抓包… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-new-005） |

## 预算与权限边界表（D06-new-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1259 token / 输出约 419 token | 按示例单价折算 USD 0.00088；种子 6539 示例：帧长 67 B、CRC16=0x5C1B、RSSI -89 dBm、退避 16 s、输入约 1259 token/输出约 419 token（示例单价折算 USD 0.00088） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -89 dBm，帧长 67 B，CRC16=0x5C1B | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-new-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D06-new-005）

- **误区 1：** 把「用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-new-005）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-new-005）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D06-new-005）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D06-new-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D06-new-005）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D06-new-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6539 示例：帧长 67 B、CRC16=0x5C1B、RSSI -89 dBm、退避 16 s、输入约 1259 token/输出约 419 token（示例单价折算 USD 0.00088） 仅作口径说明，上板需仪器与环境记录（D06-new-005）。纠正：用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI（记录 D06-new-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-new-005）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-new-005）。

## 核对清单（D06-new-005）

- [ ] 弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。（D06-new-005）
- [ ] Flaky 测试首先隔离：同一提交重复运行 20 次，统计失败率并保存失败日志/截图/抓包。（D06-new-005）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D06-new-005）
- [ ] 日志无 reason 201/202 连续刷屏（D06-new-005）
- [ ] 获取 IP 后 DNS A 记录查询 rcode=0（D06-new-005）
- [ ] SoftAP 页面 3 s 内返回 HTTP 200（D06-new-005）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D06-new-005）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D06-new-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-new-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-new-005）

## 参考与互链（D06-new-005）

- 配套深化页：[r05-deepen-005-wifi-provision-weaknet-flaky-failure-postmortem.md](r05-deepen-005-wifi-provision-weaknet-flaky-failure-postmortem.md)
- 同模块关联：[r05-012-mqtt-tls-tdd-red-green.md](r05-012-mqtt-tls-tdd-red-green.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与核验日期（D06-new-005）

以下来源用于「Wi-Fi 配网项目弱网与 Flaky 治理清单」 口径核对（记录 D06-new-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-005）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-005）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-005）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-005）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-005）

---

**上一篇**：[从用例到证据：Wi-Fi 配网集成测试与抓包回放](./r05-004-wifi-provision-integration-replay.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT/GAP 连接与通知边界值与等价类测试：测试设计](./r05-006-ble-gatt-boundary-equivalence.md)
