---
title: "深化：TDD 红绿重构循环模板：Wi-Fi 配网验证矩阵——审计证据、合规与许可"
description: "审计证据、合规与许可：围绕「TDD 红绿重构循环模板：Wi-Fi 配网验证矩阵」补边界/变异/弱网用例、稳定性复跑与证据归档（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r05-002-wifi-provision-tdd-red-green.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# TDD 红绿重构循环模板：Wi-Fi 配网验证矩阵——审计证据、合规与许可

「深化：TDD 红绿重构循环模板：Wi-Fi 配网验证矩阵——审计证据、合规与许可」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-deepen-002）。本页按 TDD 红绿重构循环组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）（补充：见「深化：TDD 红绿重构循环模板：Wi-Fi 配网验证矩阵——审计证据、合规与许可」）。」，核验日期 2026-12-16；算例口径种子 6261 示例：帧长 29 B、CRC16=0x35E5、RSSI -86 dBm、退避 2 s、输入约 981 token/输出约 141 token（示例单价折算 USD 0.000464）。

## 本页信息卡：深化：TDD 红绿重构循环模板…（D06-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D06-deepen-002 |
| 主题焦点 | 审计证据、合规与许可：围绕「TDD 红绿重构循环模板：Wi-Fi 配网验证矩阵」补边界/变异/弱网用例、稳定性复跑与证据归档 · 记录 D06-deepen-002 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D06-deepen-002 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D06-deepen-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D06-deepen-002 |
| 验收指标 | TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。· 记录 D06-deepen-002 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D06-deepen-002 |

## 寄存器与命令速查：深化：TDD 红绿重构循环模板：Wi-Fi…（D06-deepen-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D06-deepen-002） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6261 示例：帧长 29 B、CRC16=0x35E5、RSSI -86 dBm、退避 2 s、输入约 981 token/输出约 141 token（示例单价折算 USD 0.000464） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-deepen-002 的版本、链接与复查周期 |

## 10 条具体事实（D06-deepen-002）

- **事实 1：** TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-deepen-002）
- **事实 2：** 网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成。（D06-deepen-002）
- **事实 3：** 每次只让一个测试从红变绿，提交粒度小，便于 git bisect 与回滚。（D06-deepen-002）
- **事实 4：** 测试断言具体错误类型/错误码，而非仅断言抛异常，防止错误路径被吞。（D06-deepen-002）
- **事实 5：** 重构阶段保持测试不变且全绿；需要改测试说明行为变化需显式评审。（D06-deepen-002）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D06-deepen-002）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D06-deepen-002）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D06-deepen-002）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D06-deepen-002）
- **事实 10：** 种子 6261 示例：帧长 29 B、CRC16=0x35E5、RSSI -86 dBm、退避 2 s、输入约 981 token/输出约 141 token（示例单价折算 USD 0.000464）（D06-deepen-002）

## 场景说明与限制条件：深化：TDD 红绿重构循环模板…（D06-deepen-002）

页面 D06-deepen-002 以 Wi-Fi STA/AP 配网与断连为中心，不做范围外改动；主线 TDD 红绿重构循环，种子 6261 示例：帧长 29 B、CRC16=0x35E5、RSSI -86 dBm、退避 2 s、输入约 981 token/输出约 141 token（示例单价折算 USD 0.000464）。（记录 S6261-0622/1） 如果 ESP-IDF ESP32-S3 Wi-Fi 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S6261-0622/2）

复核 D06-deepen-002 时逐字确认：目标 AP 仅 5 GHz 或信道不在 1–13 范围（S6261-0622）。现场记录要点：握手兼容性或信号弱导致 reason 15/204；填写时附上 D06-deepen-002 与编号 S6261-0622。对 D06-deepen-002 的验收而言，网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成；核对通过后登记 S6261-0622。

从 Wi-Fi STA/AP 配网与断连的观测点出发，10 次上电自动重连 ≥9 次成功且 <15 s；D06-deepen-002 的复跑结果记入 S6261-0622。面向 Wi-Fi STA/AP 配网与断连的交叉验证：为待修缺陷写最小失败测试并确认失败原因正确，与 S6261-0622 对应的日志/抓包时间窗一并归档（D06-deepen-002）。本页 D06-deepen-002 的种子算例（S6261-0622）：帧长 29 B、CRC16=0x35E5、RSSI -86 dBm、退避 2 s、输入约 981 token/输出约 141 token（USD 0.000464）。

事实依据来自 ESP-IDF ESP32-S3 Wi-Fi 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…（补充：见「深化：TDD 红绿重构循环模板：Wi-Fi 配网验证矩阵——审计证据、合规与许可」）。（记录 S6261-0622/3） 本页 D06-deepen-002 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S6261-0622/4）

在 D06-deepen-002 的证据表中补一行：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-deepen-002）（编号 S6261-0622）。从风险控制角度，每次只让一个测试从红变绿，提交粒度小，便于 git bisect 与回滚。（D06-deepen-002）；在 D06-deepen-002 中把它写成失败注入或回归用例（S6261-0622）。把以下内容写入 D06-deepen-002 的复现记录：重构阶段保持测试不变且全绿；需要改测试说明行为变化需显式评审。（D06-deepen-002）（S6261-0622）。编号 S6261-0622（D06-deepen-002）的算例条件：CRC16=0x35E5，帧长 29 B，信号 -86 dBm，重试退避 2 s，预算 981+141 token（USD 0.000464）。

阅读「深化：TDD 红绿重构循环模板：Wi-Fi 配网验证矩阵——审计证据、合规与许可」（D06-deepen-002）前先确认 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按 TDD 红绿重构循环收集证据并运行 `idf.py set-target esp32s3 && idf.py menuconfig`。（记录 S6261-0622/5） 记录 D06-deepen-002/S6261-0622 的示例参数：29 B 帧、0x35E5 校验、-86 dBm、2 s 退避、981/141 token（USD 0.000464）。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 Wi-Fi STA/AP 配网与断连故障先读本页清单避免重复踩坑（补充：见「深化：TDD 红绿重构循环模板：Wi-Fi 配网验证矩阵——审计证据、合规与许可」）。（记录 S6261-0622/6）

对 D06-deepen-002 而言，ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D06-deepen-002），这是后续判定与回归的依据（S6261-0622）。面向 Wi-Fi STA/AP 配网与断连，WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D06-deepen-002）；若偏差超阈值，按 D06-deepen-002 的步骤回退（S6261-0622）。对 D06-deepen-002 而言，SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE，这是后续判定与回归的依据（S6261-0622）。

## 关键要点（8 条）（D06-deepen-002）

1. **范围与完成定义。** 处理「深化：TDD 红绿重构循环模板：Wi-Fi 配网验证矩阵——审计证据、合规与许可」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D06-deepen-002：对象 Wi-Fi STA/AP 配网与断连，方法 TDD 红绿重构循环，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。本页输入标识 wifi-provision-tdd-red-green-audit-license，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 6261 示例：帧长 29 B、CRC16=0x35E5、RSSI -86 dBm、退避 2 s、输入约 981 token/输出约 141 token（示例单价折算 USD 0.000464）。
3. **事实参数与口径。** 参数与寄存器以 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 为准，写清单位、位宽与条件（如 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…）；涉及写 1 清除/只读位需回读确认。核验口径 D06-deepen-002：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D06-deepen-002：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D06-deepen-002）：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿；次级风险：目标 AP 仅 5 GHz 或信道不在 1–13 范围。两者都应写成反例/失败注入并加入回归集。反例记录（D06-deepen-002）：先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿；次级风险目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D06-deepen-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D06-deepen-002）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D06-deepen-002）

以下命令按 Wi-Fi STA/AP 配网与断连与 TDD 红绿重构循环的路径改写后执行，输出与版本需保存到证据目录（记录 D06-deepen-002）（补充：见「深化：TDD 红绿重构循环模板：Wi-Fi 配网验证矩阵——审计证据、合规与许可」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 6261 示例：帧长 29 B、CRC16=0x35E5、RSSI -86 dBm、退避 2 s、输入约 981 token/输出约 141 token（示例单价折算 USD 0.000464）
sha256sum evidence_D06-deepen-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-deepen-002）

```python
# 测试方法：TDD 红绿重构循环；对象：Wi-Fi STA/AP 配网与断连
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

## 判定矩阵与证据（D06-deepen-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：TDD 红绿重构循环模板：Wi-Fi…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：TDD 红绿重构循环模板：Wi-Fi…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：TDD 红绿重构循环模板：Wi-Fi…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：TDD 红绿重构循环模板：Wi-Fi…」核对：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→… | 是否满足「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构…」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-deepen-002） |
| 检查维度 5 | 「深化：TDD 红绿重构循环模板：Wi-Fi…」核对：网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测… | 是否满足「网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-deepen-002） |

## 预算、重试与时间口径（D06-deepen-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 981 token / 输出约 141 token | 按示例单价折算 USD 0.000464；种子 6261 示例：帧长 29 B、CRC16=0x35E5、RSSI -86 dBm、退避 2 s、输入约 981 token/输出约 141 token（示例单价折算 USD 0.000464） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -86 dBm，帧长 29 B，CRC16=0x35E5 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-deepen-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D06-deepen-002）

- **误区 1：** 把「先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-deepen-002）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-deepen-002）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D06-deepen-002）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D06-deepen-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D06-deepen-002）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D06-deepen-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6261 示例：帧长 29 B、CRC16=0x35E5、RSSI -86 dBm、退避 2 s、输入约 981 token/输出约 141 token（示例单价折算 USD 0.000464） 仅作口径说明，上板需仪器与环境记录（D06-deepen-002）。纠正：先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿（记录 D06-deepen-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-deepen-002）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-deepen-002）。

## 放行检查（D06-deepen-002）

- [ ] TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-deepen-002）
- [ ] 网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成。（D06-deepen-002）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D06-deepen-002）
- [ ] 日志无 reason 201/202 连续刷屏（D06-deepen-002）
- [ ] 获取 IP 后 DNS A 记录查询 rcode=0（D06-deepen-002）
- [ ] SoftAP 页面 3 s 内返回 HTTP 200（D06-deepen-002）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D06-deepen-002）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D06-deepen-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-deepen-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-deepen-002）

## 相关条目（D06-deepen-002）

- 基础页：[r05-002-wifi-provision-tdd-red-green.md](r05-002-wifi-provision-tdd-red-green.md)
- 同模块关联：[r05-deepen-006-ble-gatt-boundary-equivalence-weaknet-stress.md](r05-deepen-006-ble-gatt-boundary-equivalence-weaknet-stress.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与访问日期（D06-deepen-002）

以下来源用于「深化：TDD 红绿重构循环模板：Wi-Fi…」 口径核对（记录 D06-deepen-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-002）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-002）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-002）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-002）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-002）

---

**上一篇**：[Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位、成](./r05-deepen-001-wifi-provision-boundary-equivalence-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战——版本升级回归](./r05-deepen-003-wifi-provision-property-mutation-upgrade-regression.md)
