---
title: "深化：专题：团队成本分摊与复盘（Wi-Fi 配网）——失败案例复盘"
description: "失败案例复盘：围绕「 专题：团队成本分摊与复盘（Wi-Fi 配网）」补充 Wi-Fi STA/AP 配网与断连场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d12", "成本与配额管理", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d12-cost-quota/r05-009-team-cost-allocation.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：团队成本分摊与复盘（Wi-Fi 配网）——失败案例复盘

「深化：专题：团队成本分摊与复盘（Wi-Fi 配网）——失败案例复盘」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D12-deepen-009）。本页按失败案例复盘组织：验收命令为 `python3 tools/cost_allocate.py --by project --month 2026-12`，通过标准为「调用可归属到项目/缺陷单」，核验日期 2026-12-16；算例口径种子 3021 示例：帧长 29 B、CRC16=0x0DBD、RSSI -91 dBm、退避 2 s、输入约 541 token/输出约 261 token（示例单价折算 USD 0.000476）。

## 场景事实卡：深化：专题：团队成本分摊与复盘…（D12-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D12-deepen-009 |
| 主题焦点 | 失败案例复盘：围绕「 专题：团队成本分摊与复盘（Wi-Fi 配网）」补充 Wi-Fi STA/AP 配网与断连场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D12-deepen-009 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D12-deepen-009 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D12-deepen-009 |
| 主验证命令 | `python3 tools/cost_allocate.py --by project --month 2026-12` · 记录 D12-deepen-009 |
| 验收指标 | 调用可归属到项目/缺陷单 · 记录 D12-deepen-009 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D12-deepen-009 |

## 协议参数与错误码速查：深化：专题：团队成本分摊与复盘…（D12-deepen-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D12-deepen-009） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3021 示例：帧长 29 B、CRC16=0x0DBD、RSSI -91 dBm、退避 2 s、输入约 541 token/输出约 261 token（示例单价折算 USD 0.000476） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D12-deepen-009 的版本、链接与复查周期 |

## 数据与来源事实（D12-deepen-009）

- **事实 1：** 每笔调用带 project/ticket/feature 标签，支持按项目与缺陷单汇总。（D12-deepen-009）
- **事实 2：** 成本指标包括：总费用、成功任务成本、返工成本、节省人工时间估算。（D12-deepen-009）
- **事实 3：** 月度复盘找出高成本低收益任务并调整工具/提示/流程。（D12-deepen-009）
- **事实 4：** 对外/对内报告注明估算口径与计价日期 2026-12-16。（D12-deepen-009）
- **事实 5：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D12-deepen-009）
- **事实 6：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D12-deepen-009）
- **事实 7：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D12-deepen-009）
- **事实 8：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D12-deepen-009）
- **事实 9：** 按项目/缺陷单统计 AI 使用成本并做月度复盘：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D12-deepen-009）
- **事实 10：** 种子 3021 示例：帧长 29 B、CRC16=0x0DBD、RSSI -91 dBm、退避 2 s、输入约 541 token/输出约 261 token（示例单价折算 USD 0.000476）（D12-deepen-009）

## 场景说明与限制条件：深化：专题：团队成本分摊与复盘…（D12-deepen-009）

阅读「深化：专题：团队成本分摊与复盘（Wi-Fi 配网）——失败案例复盘」（D12-deepen-009）前先确认 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按失败案例复盘收集证据并运行 `python3 tools/cost_allocate.py --by project --month 2026-12`。（记录 S3021-1409/1） 如果 ESP-IDF ESP32-S3 Wi-Fi 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S3021-1409/2）

复核 D12-deepen-009 时逐字确认：按项目/缺陷单统计 AI 使用成本并做月度复盘：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D12-deepen-009）（S3021-1409）。把以下内容写入 D12-deepen-009 的复现记录：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE（S3021-1409）。围绕 D12-deepen-009，认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认）；该条对应记录编号 S3021-1409。

把上述事实落到 Wi-Fi STA/AP 配网与断连场景：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器，最终以 `python3 tools/cost_allocate.py --by project --month 2026-12` 输出复核（D12-deepen-009 / S3021-1409）（补充：见「深化：专题：团队成本分摊与复盘（Wi-Fi 配网）——失败案例复盘」）。把上述事实落到 Wi-Fi STA/AP 配网与断连场景：典型故障现象：拿到 IP 后 DNS 解析失败，最终以 `python3 tools/cost_allocate.py --by project --month 2026-12` 输出复核（D12-deepen-009 / S3021-1409）。本页 S3021-1409 复算样例：0x0DBD（CRC16）、29 B 载荷、-91 dBm、2 s、541/261 token、USD 0.000476，记录于 D12-deepen-009（补充：见「深化：专题：团队成本分摊与复盘（Wi-Fi 配网）——失败案例复盘」）。

风险前置检查：标签缺失无法分摊；同时避免只算模型费不算人工复核。两项都要写成失败注入或回归用例（补充：见「深化：专题：团队成本分摊与复盘（Wi-Fi 配网）——失败案例复盘」）。（记录 S3021-1409/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D12-deepen-009 记录不得只留结论。（记录 S3021-1409/4）

围绕 D12-deepen-009，日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1；该条对应记录编号 S3021-1409。在执行记录中补充：日志样例：W (3200) wifi:reason 204 handshake timeout，并由 D12-deepen-009 的验收清单核对（S3021-1409）。对 D12-deepen-009 的验收而言，统一标签规范并接入调用日志；核对通过后登记 S3021-1409。本页 S3021-1409 复算样例：0x0DBD（CRC16）、29 B 载荷、-91 dBm、2 s、541/261 token、USD 0.000476，记录于 D12-deepen-009（补充：见「深化：专题：团队成本分摊与复盘（Wi-Fi 配网）——失败案例复盘」）。

面向 Wi-Fi STA/AP 配网与断连的「深化：专题：团队成本分摊与复盘（Wi-Fi 配网）——失败案例复盘」（D12-deepen-009）：先列失败案例复盘的输入/输出与判定阈值，再运行 `python3 tools/cost_allocate.py --by project --month 2026-12` 对照结果。（记录 S3021-1409/5） 本页 D12-deepen-009 的种子算例（S3021-1409）：帧长 29 B、CRC16=0x0DBD、RSSI -91 dBm、退避 2 s、输入约 541 token/输出约 261 token（USD 0.000476）。遗留项须写清影响范围、临时绕过方式与到期复查日；D12-deepen-009 记录不得只留结论。（记录 S3021-1409/6）

检查 D12-deepen-009 时不要漏掉：每笔调用带 project/ticket/feature 标签，支持按项目与缺陷单汇总。（D12-deepen-009）；把它对应到编号 S3021-1409 的命令输出。面向 Wi-Fi STA/AP 配网与断连的交叉验证：月度复盘找出高成本低收益任务并调整工具/提示/流程。（D12-deepen-009），与 S3021-1409 对应的日志/抓包时间窗一并归档（D12-deepen-009）。本页证据要求写明：ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect（补充：见「深化：专题：团队成本分摊与复盘（Wi-Fi 配网）——失败案例复盘」）。（D12-deepen-009），并据此记录 S3021-1409。

## 核心操作要点（8 条）（D12-deepen-009）

1. **范围与完成定义。** 处理「深化：专题：团队成本分摊与复盘（Wi-Fi 配网）——失败案例复盘」时先固定完成定义：以 `python3 tools/cost_allocate.py --by project --month 2026-12` 复跑并满足「调用可归属到项目/缺陷单」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。记录 D12-deepen-009：对象 Wi-Fi STA/AP 配网与断连，方法失败案例复盘，验收命令 `python3 tools/cost_allocate.py --by project --month 2026-12`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 team-cost-allocation-failure-postmortem，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 3021 示例：帧长 29 B、CRC16=0x0DBD、RSSI -91 dBm、退避 2 s、输入约 541 token/输出约 261 token（示例单价折算 USD 0.000476）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3021 示例：帧长 29 B、CRC16=0x0DBD、RSSI -91 dBm、退避 2 s、输入约 541 token/输出约 261 token（示例单价折算 USD 0.000476） 仅用于说明计算口径。核验口径 D12-deepen-009：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/cost_allocate.py --by project --month 2026-12` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D12-deepen-009：先执行 `python3 tools/cost_allocate.py --by project --month 2026-12` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D12-deepen-009）：调用可归属到项目/缺陷单；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D12-deepen-009）：标签缺失无法分摊；次级风险只算模型费不算人工复核。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3021 示例：帧长 29 B、CRC16=0x0DBD、RSSI -91 dBm、退避 2 s、输入约 541 token/输出约 261 token（示例单价折算 USD 0.000476） 记录。边界记录（D12-deepen-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D12-deepen-009）：下次重跑 `python3 tools/cost_allocate.py --by project --month 2026-12`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D12-deepen-009）

以下命令按 Wi-Fi STA/AP 配网与断连与失败案例复盘的路径改写后执行，输出与版本需保存到证据目录（记录 D12-deepen-009）（补充：见「深化：专题：团队成本分摊与复盘（Wi-Fi 配网）——失败案例复盘」）。

```bash
python3 tools/cost_allocate.py --by project --month 2026-12
python3 tools/cost_allocate.py --by ticket --top 20
python3 tools/cost_trend.py --months 3
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
# 证据保存与校验：种子 3021 示例：帧长 29 B、CRC16=0x0DBD、RSSI -91 dBm、退避 2 s、输入约 541 token/输出约 261 token（示例单价折算 USD 0.000476）
sha256sum evidence_D12-deepen-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D12-deepen-009）

```json
{
  "topic": "team-cost-allocation",
  "domain": "wifi-provision",
  "steps": [
    "统一标签规范并接入调用日志。",
    "生成月度分摊报表。"
  ],
  "checks": [
    "调用可归属到项目/缺陷单",
    "口径与日期透明",
    "改进项有负责人/截止"
  ],
  "source": "ESP-IDF ESP32-S3 Wi-Fi 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D12-deepen-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：专题：团队成本分摊与复盘（Wi-Fi…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：专题：团队成本分摊与复盘（Wi-Fi…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：专题：团队成本分摊与复盘（Wi-Fi…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：专题：团队成本分摊与复盘（Wi-Fi…」核对：调用可归属到项目/缺陷单 | 是否满足「调用可归属到项目/缺陷单」 | 命令 `python3 tools/cost_allocate.py --by project… | 通过 / 需复核（D12-deepen-009） |
| 检查维度 5 | 「深化：专题：团队成本分摊与复盘（Wi-Fi…」核对：口径与日期透明 | 是否满足「口径与日期透明」 | 命令 `python3 tools/cost_allocate.py --by project… | 通过 / 需复核（D12-deepen-009） |

## 时间窗口与预算（D12-deepen-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 541 token / 输出约 261 token | 按示例单价折算 USD 0.000476；种子 3021 示例：帧长 29 B、CRC16=0x0DBD、RSSI -91 dBm、退避 2 s、输入约 541 token/输出约 261 token（示例单价折算 USD 0.000476） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -91 dBm，帧长 29 B，CRC16=0x0DBD | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D12-deepen-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D12-deepen-009）

- **误区 1：** 把「标签缺失无法分摊」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D12-deepen-009）。纠正：只算模型费不算人工复核（记录 D12-deepen-009）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D12-deepen-009）。纠正：口径变化未说明（记录 D12-deepen-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖只算模型费不算人工复核，必须保留失败输出与 diff（D12-deepen-009）。纠正：复盘无行动项（记录 D12-deepen-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3021 示例：帧长 29 B、CRC16=0x0DBD、RSSI -91 dBm、退避 2 s、输入约 541 token/输出约 261 token（示例单价折算 USD 0.000476） 仅作口径说明，上板需仪器与环境记录（D12-deepen-009）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D12-deepen-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D12-deepen-009）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D12-deepen-009）。

## 验收核对表（D12-deepen-009）

- [ ] 调用可归属到项目/缺陷单（D12-deepen-009）
- [ ] 口径与日期透明（D12-deepen-009）
- [ ] 改进项有负责人/截止（D12-deepen-009）
- [ ] 趋势可对比（D12-deepen-009）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D12-deepen-009）
- [ ] 日志无 reason 201/202 连续刷屏（D12-deepen-009）
- [ ] 已保存 `python3 tools/cost_allocate.py --by project --month 2026-12` 的原始输出、退出码与版本/日期（2026-12-16）（D12-deepen-009）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D12-deepen-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D12-deepen-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D12-deepen-009）

## 参考与互链（D12-deepen-009）

- 基础页：[r05-009-team-cost-allocation.md](r05-009-team-cost-allocation.md)
- 同模块关联：[r05-deepen-002-log-compression-budget-capture-perm.md](r05-deepen-002-log-compression-budget-capture-perm.md)
- 跨模块阅读 D15：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)

## 来源与核验日期（D12-deepen-009）

以下来源用于「深化：专题：团队成本分摊与复盘（Wi-Fi 配网…」 口径核对（记录 D12-deepen-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-009）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-009）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-009）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-009）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-009）

---

**上一篇**：[模型路由降本——面向AT/UART的操作与验收——跨工具同任务对照](./r05-deepen-008-model-routing-cost-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CoAP/Thread项目嵌入式 CI 中的 AI 配额控制指南——弱网与并发压测](./r05-deepen-010-ci-embedded-quota-weaknet-stress.md)
