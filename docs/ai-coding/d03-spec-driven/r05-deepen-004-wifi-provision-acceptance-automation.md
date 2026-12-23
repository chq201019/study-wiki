---
title: "深化：从需求到证据：Wi-Fi 配网验收标准——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「从需求到证据：Wi-Fi 配网验收标准」补充规格变更影响、证据链审计、反例与跨平台迁移检查表（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r05-004-wifi-provision-acceptance.md"
manual_ref: "ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps()/set_storage()"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从需求到证据：Wi-Fi 配网验收标准——自动化脚本与批处理

「深化：从需求到证据：Wi-Fi 配网验收标准——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-deepen-004）。本页按验收标准组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词（补充：见「深化：从需求到证据：Wi-Fi 配网验收标准——自动化脚本与批处理」）。」，核验日期 2026-12-16；算例口径种子 3428 示例：帧长 76 B、CRC16=0x8624、RSSI -58 dBm、退避 8 s、输入约 948 token/输出约 188 token（示例单价折算 USD 0.00051）。

## 事实速查与参数表：深化：从需求到证据：Wi-Fi 配网…（D03-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D03-deepen-004 |
| 主题焦点 | 自动化脚本与批处理：围绕「从需求到证据：Wi-Fi 配网验收标准」补充规格变更影响、证据链审计、反例与跨平台迁移检查表 · 记录 D03-deepen-004 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D03-deepen-004 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D03-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D03-deepen-004 |
| 验收指标 | 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。· 记录 D03-deepen-004 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D03-deepen-004 |

## 协议字段与现象速查：深化：从需求到证据：Wi-Fi 配网…（D03-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D03-deepen-004） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3428 示例：帧长 76 B、CRC16=0x8624、RSSI -58 dBm、退避 8 s、输入约 948 token/输出约 188 token（示例单价折算 USD 0.00051） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-deepen-004 的版本、链接与复查周期 |

## 本页事实清单（D03-deepen-004）

- **事实 1：** 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。（D03-deepen-004）
- **事实 2：** 每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则。（D03-deepen-004）
- **事实 3：** 网络类验收必须包含负面测试：错误密码 CONNACK 0x05、证书过期、断网 30 s 重连。（D03-deepen-004）
- **事实 4：** 量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。（D03-deepen-004）
- **事实 5：** 验收证据保存命令、版本、原始输出与时间戳，失败项不勾选。（D03-deepen-004）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D03-deepen-004）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D03-deepen-004）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D03-deepen-004）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D03-deepen-004）
- **事实 10：** 种子 3428 示例：帧长 76 B、CRC16=0x8624、RSSI -58 dBm、退避 8 s、输入约 948 token/输出约 188 token（示例单价折算 USD 0.00051）（D03-deepen-004）

## 工程场景与边界条件：深化：从需求到证据：Wi-Fi 配网…（D03-deepen-004）

D03-deepen-004 把「深化：从需求到证据：Wi-Fi 配网验收标准——自动化脚本与批处理」当作可验证工程：对象 Wi-Fi STA/AP 配网与断连，方法验收标准，预算口径种子 3428 示例：帧长 76 B、CRC16=0x8624、RSSI -58 dBm、退避 8 s、输入约 948 token/输出约 188 token（示例单价折算 USD 0.00051）。（记录 S3428-3380/1） 事实依据来自 ESP-IDF ESP32-S3 Wi-Fi 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…。（记录 S3428-3380/2）

复核清单第 D03-deepen-004 项：日志样例：I (1567) wifi:state: assoc -> run (0x0)（编号 S3428-3380）。对 D03-deepen-004 而言，验收标准缺少可测字段或版本引用，这是后续判定与回归的依据（S3428-3380）。围绕 D03-deepen-004，目标 AP 仅 5 GHz 或信道不在 1–13 范围；该条对应记录编号 S3428-3380。

执行验收标准时注意：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）；最终由 D03-deepen-004 的清单核验（S3428-3380）。执行验收标准时注意：每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则；最终由 D03-deepen-004 的清单核验（S3428-3380）。记录 D03-deepen-004/S3428-3380 的示例参数：76 B 帧、0x8624 校验、-58 dBm、8 s 退避、948/188 token（USD 0.00051）。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「深化：从需求到证据：Wi-Fi 配网验收标准——自动化脚本与批处理」）。（记录 S3428-3380/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S3428-3380/4）

工作底稿里应保留这一条：量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s（D03-deepen-004 / S3428-3380）。结合 Wi-Fi STA/AP 配网与断连的现场条件，填写验收标准字段并标注来源；在 D03-deepen-004 中以 `idf.py set-target esp32s3 && idf.py menuconfig` 复验并登记 S3428-3380。现场记录要点：验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词（补充：见「深化：从需求到证据：Wi-Fi 配网验收标准——自动化脚本与批处理」）。（D03-deepen-004）；填写时附上 D03-deepen-004 与编号 S3428-3380。本页 D03-deepen-004 的种子算例（S3428-3380）：帧长 76 B、CRC16=0x8624、RSSI -58 dBm、退避 8 s、输入约 948 token/输出约 188 token（USD 0.00051）。

对「深化：从需求到证据：Wi-Fi 配网验收标准——自动化脚本与批处理」而言（D03-deepen-004），最省时间的顺序是先核对 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按验收标准执行并保留 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出。（记录 S3428-3380/5） 对 D03-deepen-004 的预算口径（S3428-3380）：输入 948 token、输出 188 token、折算 USD 0.00051；伴随 0x8624/76 B/-58 dBm/8 s 的复算参数。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：从需求到证据：Wi-Fi 配网验收标准——自动化脚本与批处理」）。（记录 S3428-3380/6）

记录 D03-deepen-004 的关键前提：网络类验收必须包含负面测试：错误密码 CONNACK 0x05、证书过期、断网 30 s 重连。（D03-deepen-004）；对应 S3428-3380 的证据文件。从 Wi-Fi STA/AP 配网与断连的观测点出发，验收证据保存命令、版本、原始输出与时间戳，失败项不勾选。（D03-deepen-004）；D03-deepen-004 的复跑结果记入 S3428-3380。对 D03-deepen-004 而言，ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D03-deepen-004），这是后续判定与回归的依据（S3428-3380）。

## 关键要点（8 条）（D03-deepen-004）

1. **范围与完成定义。** 处理「深化：从需求到证据：Wi-Fi 配网验收标准——自动化脚本与批处理」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D03-deepen-004：对象 Wi-Fi STA/AP 配网与断连，方法验收标准，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。本页输入标识 wifi-provision-acceptance-automation，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 3428 示例：帧长 76 B、CRC16=0x8624、RSSI -58 dBm、退避 8 s、输入约 948 token/输出约 188 token（示例单价折算 USD 0.00051）。
3. **事实参数与口径。** 参数与寄存器以 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 为准，写清单位、位宽与条件（如 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…）；涉及写 1 清除/只读位需回读确认。核验口径 D03-deepen-004：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py set-target esp32s3 && idf.py menuconfig` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D03-deepen-004：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D03-deepen-004）：验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：验收标准缺少可测字段或版本引用；次级风险：规格与测试/接口契约不一致。两者都应写成反例/失败注入并加入回归集。反例记录（D03-deepen-004）：验收标准缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D03-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D03-deepen-004）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D03-deepen-004）

以下命令按 Wi-Fi STA/AP 配网与断连与验收标准的路径改写后执行，输出与版本需保存到证据目录（记录 D03-deepen-004）（补充：见「深化：从需求到证据：Wi-Fi 配网验收标准——自动化脚本与批处理」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 3428 示例：帧长 76 B、CRC16=0x8624、RSSI -58 dBm、退避 8 s、输入约 948 token/输出约 188 token（示例单价折算 USD 0.00051）
sha256sum evidence_D03-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 验收标准字段模板（D03-deepen-004）

```yaml
- field: "验收项编号与关联需求"
- field: "前置条件与环境"
- field: "操作步骤/命令"
- field: "期望结果（可观测）"
- field: "判定方式（自动/人工）"
- field: "证据与签字"
  source: "ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因…"
  acceptance: "10 次上电自动重连 ≥9 次成功且 <15 s"
  status: draft
```

## 核对、判定与证据矩阵（D03-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：从需求到证据：Wi-Fi 配网…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：从需求到证据：Wi-Fi 配网…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：从需求到证据：Wi-Fi 配网…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：从需求到证据：Wi-Fi 配网…」核对：验收标准使用 Given-When-Then… | 是否满足「验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式…」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-deepen-004） |
| 检查维度 5 | 「深化：从需求到证据：Wi-Fi 配网…」核对：每条验收项对应一条可执行命令：pytest 用例… | 是否满足「每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言…」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-deepen-004） |

## 资源与成本口径（D03-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 948 token / 输出约 188 token | 按示例单价折算 USD 0.00051；种子 3428 示例：帧长 76 B、CRC16=0x8624、RSSI -58 dBm、退避 8 s、输入约 948 token/输出约 188 token（示例单价折算 USD 0.00051） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -58 dBm，帧长 76 B，CRC16=0x8624 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D03-deepen-004）

- **误区 1：** 把「验收标准缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-deepen-004）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D03-deepen-004）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D03-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-deepen-004）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D03-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3428 示例：帧长 76 B、CRC16=0x8624、RSSI -58 dBm、退避 8 s、输入约 948 token/输出约 188 token（示例单价折算 USD 0.00051） 仅作口径说明，上板需仪器与环境记录（D03-deepen-004）。纠正：验收标准缺少可测字段或版本引用（记录 D03-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-deepen-004）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-004）。

## 验收核对表（D03-deepen-004）

- [ ] 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。（D03-deepen-004）
- [ ] 每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则。（D03-deepen-004）
- [ ] 网络类验收必须包含负面测试：错误密码 CONNACK 0x05、证书过期、断网 30 s 重连。（D03-deepen-004）
- [ ] 量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。（D03-deepen-004）
- [ ] 验收证据保存命令、版本、原始输出与时间戳，失败项不勾选。（D03-deepen-004）
- [ ] 字段带型号/版本/来源章节（D03-deepen-004）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D03-deepen-004）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D03-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-deepen-004）

## 延伸阅读（D03-deepen-004）

- 基础页：[r05-004-wifi-provision-acceptance.md](r05-004-wifi-provision-acceptance.md)
- 同模块关联：[r05-deepen-002-wifi-provision-adr-failure-postmortem.md](r05-deepen-002-wifi-provision-adr-failure-postmortem.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与口径核对（D03-deepen-004）

以下来源用于「深化：从需求到证据：Wi-Fi 配网验收标准——自动化脚本与批…」 口径核对（记录 D03-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）

---

**上一篇**：[Wi-Fi STA/AP 配网与断连接口契约撰写指南——弱网与并发压测](./r05-deepen-003-wifi-provision-contract-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀](./r05-deepen-005-wifi-provision-testplan-handoff.md)
