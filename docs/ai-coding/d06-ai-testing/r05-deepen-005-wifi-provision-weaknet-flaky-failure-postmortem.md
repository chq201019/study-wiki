---
title: "深化：Wi-Fi 配网项目弱网与 Flaky 治理清单——失败案例复盘"
description: "失败案例复盘：围绕「Wi-Fi 配网项目弱网与 Flaky 治理清单」补边界/变异/弱网用例、稳定性复跑与证据归档（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r05-005-wifi-provision-weaknet-flaky.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi 配网项目弱网与 Flaky 治理清单——失败案例复盘

「深化：Wi-Fi 配网项目弱网与 Flaky 治理清单——失败案例复盘」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-deepen-005）。本页按弱网与 Flaky 治理组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%（补充：见「深化：Wi-Fi 配网项目弱网与 Flaky 治理清单——失败案例复盘」）。」，核验日期 2026-12-16；算例口径种子 6552 示例：帧长 80 B、CRC16=0x8A18、RSSI -47 dBm、退避 4 s、输入约 1272 token/输出约 432 token（示例单价折算 USD 0.0009）。

## 场景锚点与输入事实：深化：Wi-Fi 配网项目弱网与…（D06-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D06-deepen-005 |
| 主题焦点 | 失败案例复盘：围绕「Wi-Fi 配网项目弱网与 Flaky 治理清单」补边界/变异/弱网用例、稳定性复跑与证据归档 · 记录 D06-deepen-005 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D06-deepen-005 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D06-deepen-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D06-deepen-005 |
| 验收指标 | 弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。· 记录 D06-deepen-005 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D06-deepen-005 |

## 故障现象与参数对照：深化：Wi-Fi 配网项目弱网与…（D06-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D06-deepen-005） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6552 示例：帧长 80 B、CRC16=0x8A18、RSSI -47 dBm、退避 4 s、输入约 1272 token/输出约 432 token（示例单价折算 USD 0.0009） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-deepen-005 的版本、链接与复查周期 |

## 数据与来源事实（D06-deepen-005）

- **事实 1：** 弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。（D06-deepen-005）
- **事实 2：** Flaky 测试首先隔离：同一提交重复运行 20 次，统计失败率并保存失败日志/截图/抓包。（D06-deepen-005）
- **事实 3：** 治理顺序：去除时间/网络/顺序依赖 → 加显式等待条件（轮询事件而非 sleep）→ 固定随机种子/时钟。（D06-deepen-005）
- **事实 4：** 对确实无法稳定的硬件在环用例标记隔离并每日跑，不计入阻断门禁但单独跟踪。（D06-deepen-005）
- **事实 5：** 修复后连续 50 次运行 0 失败才移出隔离名单。（D06-deepen-005）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D06-deepen-005）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D06-deepen-005）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D06-deepen-005）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D06-deepen-005）
- **事实 10：** 种子 6552 示例：帧长 80 B、CRC16=0x8A18、RSSI -47 dBm、退避 4 s、输入约 1272 token/输出约 432 token（示例单价折算 USD 0.0009）（D06-deepen-005）

## 场景说明与限制条件：深化：Wi-Fi 配网项目弱网与…（D06-deepen-005）

「深化：Wi-Fi 配网项目弱网与 Flaky 治理清单——失败案例复盘」（D06-deepen-005）不假设读者记住手册细节，先把 Wi-Fi STA/AP 配网与断连的寄存器/协议字段与弱网与 Flaky 治理的观测点放到同一证据目录。（记录 S6552-0674/1） 执行顺序采用单变量：先记录基线 `idf.py set-target esp32s3 && idf.py menuconfig`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S6552-0674/2）

复核 D06-deepen-005 时逐字确认：ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps/set_storage（S6552-0674）。在 D06-deepen-005 的核查（编号 S6552-0674）中，串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器。把以下内容写入 D06-deepen-005 的复现记录：典型故障现象：拿到 IP 后 DNS 解析失败（S6552-0674）。

在 Wi-Fi STA/AP 配网与断连任务里，典型故障现象：隐藏 SSID/中文 SSID 配网失败，随后用 D06-deepen-005/S6552-0674 的记录对照预期。另一条可核验信息：日志样例：I (1567) wifi:state: assoc -> run (0x0)；它决定 Wi-Fi STA/AP 配网与断连的排错顺序与回退点（D06-deepen-005 / S6552-0674）。编号 S6552-0674（D06-deepen-005）的算例条件：CRC16=0x8A18，帧长 80 B，信号 -47 dBm，重试退避 4 s，预算 1272+432 token（USD 0.0009）。

如果 ESP-IDF ESP32-S3 Wi-Fi 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：Wi-Fi 配网项目弱网与 Flaky 治理清单——失败案例复盘」）。（记录 S6552-0674/3） 本页算例/预算口径：种子 6552 示例：帧长 80 B、CRC16=0x8A18、RSSI -47 dBm、退避 4 s、输入约 1272 token/输出约 432 token（示例单价折算 USD 0.0009）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S6552-0674/4）

在 D06-deepen-005 的证据表中补一行：用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI（编号 S6552-0674）。执行弱网与 Flaky 治理时注意：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）；最终由 D06-deepen-005 的清单核验（S6552-0674）。复核 D06-deepen-005 时逐字确认：弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%（S6552-0674）。本页 S6552-0674 复算样例：0x8A18（CRC16）、80 B 载荷、-47 dBm、4 s、1272/432 token、USD 0.0009，记录于 D06-deepen-005。

阅读「深化：Wi-Fi 配网项目弱网与 Flaky 治理清单——失败案例复盘」（D06-deepen-005）前先确认 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按弱网与 Flaky 治理收集证据并运行 `idf.py set-target esp32s3 && idf.py menuconfig`。（记录 S6552-0674/5） 本页 S6552-0674 复算样例：0x8A18（CRC16）、80 B 载荷、-47 dBm、4 s、1272/432 token、USD 0.0009，记录于 D06-deepen-005。记录 D06-deepen-005 的下一步：按 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并保存输出；若仍失败，把用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI 写成最小反例。（记录 S6552-0674/6）

对 D06-deepen-005 的验收而言，10 次上电自动重连 ≥9 次成功且 <15 s；核对通过后登记 S6552-0674。结合 Wi-Fi STA/AP 配网与断连的现场条件，复现 flaky：重复运行并收集失败现场；在 D06-deepen-005 中以 `idf.py set-target esp32s3 && idf.py menuconfig` 复验并登记 S6552-0674。对 D06-deepen-005 的验收而言，改为确定性等待与注入，隔离外部依赖；核对通过后登记 S6552-0674。

## 关键要点（8 条）（D06-deepen-005）

1. **范围与完成定义。** 处理「深化：Wi-Fi 配网项目弱网与 Flaky 治理清单——失败案例复盘」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D06-deepen-005：对象 Wi-Fi STA/AP 配网与断连，方法弱网与 Flaky 治理，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 wifi-provision-weaknet-flaky-failure-postmortem，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 6552 示例：帧长 80 B、CRC16=0x8A18、RSSI -47 dBm、退避 4 s、输入约 1272 token/输出约 432 token（示例单价折算 USD 0.0009）。
3. **事实参数与口径。** 参数与寄存器以 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 为准，写清单位、位宽与条件（如 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…）；涉及写 1 清除/只读位需回读确认。核验口径 D06-deepen-005：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D06-deepen-005：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D06-deepen-005）：弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D06-deepen-005）：用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI；次级风险目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D06-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D06-deepen-005）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 可执行示例与模板（D06-deepen-005）

以下命令按 Wi-Fi STA/AP 配网与断连与弱网与 Flaky 治理的路径改写后执行，输出与版本需保存到证据目录（记录 D06-deepen-005）（补充：见「深化：Wi-Fi 配网项目弱网与 Flaky 治理清单——失败案例复盘」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 6552 示例：帧长 80 B、CRC16=0x8A18、RSSI -47 dBm、退避 4 s、输入约 1272 token/输出约 432 token（示例单价折算 USD 0.0009）
sha256sum evidence_D06-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-deepen-005）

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

## 判定矩阵与证据（D06-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wi-Fi 配网项目弱网与 Flaky 治理…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Wi-Fi 配网项目弱网与 Flaky 治理…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Wi-Fi 配网项目弱网与 Flaky 治理…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Wi-Fi 配网项目弱网与 Flaky 治理…」核对：弱网场景用 tc netem 明确参数：延迟 200 ms、抖动… | 是否满足「弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-deepen-005） |
| 检查维度 5 | 「深化：Wi-Fi 配网项目弱网与 Flaky 治理…」核对：Flaky 测试首先隔离：同一提交重复运行 20 次… | 是否满足「Flaky 测试首先隔离：同一提交重复运行 20 次，统计失败率并保存失败日志/截图/抓包… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-deepen-005） |

## token/重试预算表（D06-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1272 token / 输出约 432 token | 按示例单价折算 USD 0.0009；种子 6552 示例：帧长 80 B、CRC16=0x8A18、RSSI -47 dBm、退避 4 s、输入约 1272 token/输出约 432 token（示例单价折算 USD 0.0009） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -47 dBm，帧长 80 B，CRC16=0x8A18 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D06-deepen-005）

- **误区 1：** 把「用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-deepen-005）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D06-deepen-005）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D06-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D06-deepen-005）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D06-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6552 示例：帧长 80 B、CRC16=0x8A18、RSSI -47 dBm、退避 4 s、输入约 1272 token/输出约 432 token（示例单价折算 USD 0.0009） 仅作口径说明，上板需仪器与环境记录（D06-deepen-005）。纠正：用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI（记录 D06-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-deepen-005）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-deepen-005）。

## 验收核对表（D06-deepen-005）

- [ ] 弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。（D06-deepen-005）
- [ ] Flaky 测试首先隔离：同一提交重复运行 20 次，统计失败率并保存失败日志/截图/抓包。（D06-deepen-005）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D06-deepen-005）
- [ ] 日志无 reason 201/202 连续刷屏（D06-deepen-005）
- [ ] 获取 IP 后 DNS A 记录查询 rcode=0（D06-deepen-005）
- [ ] SoftAP 页面 3 s 内返回 HTTP 200（D06-deepen-005）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D06-deepen-005）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D06-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-deepen-005）

## 延伸阅读（D06-deepen-005）

- 基础页：[r05-005-wifi-provision-weaknet-flaky.md](r05-005-wifi-provision-weaknet-flaky.md)
- 同模块关联：[r05-deepen-015-mqtt-tls-weaknet-flaky-upgrade-regression.md](r05-deepen-015-mqtt-tls-weaknet-flaky-upgrade-regression.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与口径核对（D06-deepen-005）

以下来源用于「深化：Wi-Fi 配网项目弱网与 Flaky 治理…」 口径核对（记录 D06-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-005）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-005）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-005）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-005）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-005）

---

**上一篇**：[从用例到证据：Wi-Fi 配网集成测试与抓包回放——跨工具同任务对照](./r05-deepen-004-wifi-provision-integration-replay-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT/GAP 连接与通知边界值与等价类测试：测试设计——弱网与并发压](./r05-deepen-006-ble-gatt-boundary-equivalence-weaknet-stress.md)
