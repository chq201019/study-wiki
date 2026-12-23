---
title: "深化：Wi-Fi 配网项目预算告警与熔断指南——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「Wi-Fi 配网项目预算告警与熔断指南」补充 Wi-Fi STA/AP 配网与断连场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d12", "成本与配额管理", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d12-cost-quota/r05-005-budget-alerts.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi 配网项目预算告警与熔断指南——团队席位、成本与退出迁移

「深化：Wi-Fi 配网项目预算告警与熔断指南——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D12-deepen-005）。本页按团队席位、成本与退出迁移组织：验收命令为 `python3 tools/budget_check.py --project network-dbg --month 20…`，通过标准为「三档告警可触发」，核验日期 2026-12-16；算例口径种子 2633 示例：帧长 121 B、CRC16=0x9D79、RSSI -88 dBm、退避 8 s、输入约 1553 token/输出约 353 token（示例单价折算 USD 0.000889）。

## 场景锚点与输入事实：深化：Wi-Fi 配网项目预算告警与熔断…（D12-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D12-deepen-005 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「Wi-Fi 配网项目预算告警与熔断指南」补充 Wi-Fi STA/AP 配网与断连场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D12-deepen-005 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D12-deepen-005 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D12-deepen-005 |
| 主验证命令 | `python3 tools/budget_check.py --project network-dbg --month 20…` · 记录 D12-deepen-005 |
| 验收指标 | 三档告警可触发 · 记录 D12-deepen-005 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D12-deepen-005 |

## 参数、时序与日志速查：深化：Wi-Fi 配网项目预算告警与熔断指南…（D12-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D12-deepen-005） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2633 示例：帧长 121 B、CRC16=0x9D79、RSSI -88 dBm、退避 8 s、输入约 1553 token/输出约 353 token（示例单价折算 USD 0.000889） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D12-deepen-005 的版本、链接与复查周期 |

## 具体事实（10 项）（D12-deepen-005）

- **事实 1：** 阈值分 50%/80%/100% 三档，告警含项目、当前花费、消耗速率与预估耗尽时间。（D12-deepen-005）
- **事实 2：** 超 100% 自动熔断：停止非必要调用，保留紧急白名单并通知负责人。（D12-deepen-005）
- **事实 3：** 按团队/项目/任务维度聚合，避免个人隐藏消耗。（D12-deepen-005）
- **事实 4：** 每月复核阈值是否合理并调整，记录变更。（D12-deepen-005）
- **事实 5：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D12-deepen-005）
- **事实 6：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D12-deepen-005）
- **事实 7：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D12-deepen-005）
- **事实 8：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D12-deepen-005）
- **事实 9：** 设置日/月/单任务预算阈值、告警渠道与超限熔断策略：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D12-deepen-005）
- **事实 10：** 种子 2633 示例：帧长 121 B、CRC16=0x9D79、RSSI -88 dBm、退避 8 s、输入约 1553 token/输出约 353 token（示例单价折算 USD 0.000889）（D12-deepen-005）

## 问题背景与适用边界：深化：Wi-Fi 配网项目预算告警与熔断…（D12-deepen-005）

「深化：Wi-Fi 配网项目预算告警与熔断指南——团队席位、成本与退出迁移」是 D12-deepen-005 的核心记录：对象 Wi-Fi STA/AP 配网与断连，方法团队席位、成本与退出迁移，所有数值均标注来源/测试条件，种子 2633 示例：帧长 121 B、CRC16=0x9D79、RSSI -88 dBm、退避 8 s、输入约 1553 token/输出约 353 token（示例单价折算 USD 0.000889）。（记录 S2633-2318/1） 团队复用时把本页的检查清单和模板放入 Wi-Fi STA/AP 配网与断连的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S2633-2318/2）

具体到 D12-deepen-005：ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps/set_storage。记录 D12-deepen-005 的关键前提：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器；对应 S2633-2318 的证据文件。将典型故障现象：拿到 IP 后 DNS 解析失败列为 D12-deepen-005 的必填证据（编号 S2633-2318）。

面向 Wi-Fi STA/AP 配网与断连，典型故障现象：隐藏 SSID/中文 SSID 配网失败；若偏差超阈值，按 D12-deepen-005 的步骤回退（S2633-2318）。从 Wi-Fi STA/AP 配网与断连的观测点出发，日志样例：I (1567) wifi:state: assoc -> run (0x0)；D12-deepen-005 的复跑结果记入 S2633-2318。示例值核对行（D12-deepen-005 / S2633-2318）：121 B、CRC16=0x9D79、-88 dBm、退避 8 s、token 1553/353、费用 USD 0.000889。

操作时先读 ESP-IDF ESP32-S3 Wi-Fi 文档的版本与章节，再对照本地 `python3 tools/budget_check.py --project network-dbg --month 20…` 输出；若结果不符，回到 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 检查配置差异（补充：见「深化：Wi-Fi 配网项目预算告警与熔断指南——团队席位、成本与退出迁移」）。（记录 S2633-2318/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S2633-2318/4）

围绕 D12-deepen-005，只按 token 不按金额；该条对应记录编号 S2633-2318。结合团队席位、成本与退出迁移，注入超限场景验证告警与阻断；若与预期不符，按 S2633-2318 回到原始证据定位（D12-deepen-005）。本页证据要求写明：超 100% 自动熔断：停止非必要调用，保留紧急白名单并通知负责人。（D12-deepen-005），并据此记录 S2633-2318。本页 D12-deepen-005 的种子算例（S2633-2318）：帧长 121 B、CRC16=0x9D79、RSSI -88 dBm、退避 8 s、输入约 1553 token/输出约 353 token（USD 0.000889）。

本页 D12-deepen-005 的讨论边界限定在 Wi-Fi STA/AP 配网与断连：不做无关 refactor，只围绕团队席位、成本与退出迁移收集可验证证据，种子 2633 示例：帧长 121 B、CRC16=0x9D79、RSSI -88 dBm、退避 8 s、输入约 1553 token/输出约 353 token（示例单价折算 USD 0.000889）。（记录 S2633-2318/5） 示例值核对行（D12-deepen-005 / S2633-2318）：121 B、CRC16=0x9D79、-88 dBm、退避 8 s、token 1553/353、费用 USD 0.000889。最终交付包含：证据包、命令记录、种子 2633 示例：帧长 121 B、CRC16=0x9D79、RSSI -88 dBm、退避 8 s、输入约 1553 token/输出约 353 token（示例单价折算 USD 0.000889） 的预算说明、风险清单与验收签字。（记录 S2633-2318/6）

对 D12-deepen-005 的验收而言，每月复核阈值是否合理并调整，记录变更。（D12-deepen-005）；核对通过后登记 S2633-2318。从 Wi-Fi STA/AP 配网与断连的观测点出发，ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号（补充：见「深化：Wi-Fi 配网项目预算告警与熔断指南——团队席位、成本与退出迁移」）。（D12-deepen-005）；D12-deepen-005 的复跑结果记入 S2633-2318。现场记录要点：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置（补充：见「深化：Wi-Fi 配网项目预算告警与熔断指南——团队席位、成本与退出迁移」）。（D12-deepen-005）；填写时附上 D12-deepen-005 与编号 S2633-2318。

## 交付要点（8 条）（D12-deepen-005）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/budget_check.py --project network-dbg --month 20…` 的退出码/摘要，再决定是否修改配置或代码。记录 D12-deepen-005：对象 Wi-Fi STA/AP 配网与断连，方法团队席位、成本与退出迁移，验收命令 `python3 tools/budget_check.py --project network-dbg --month 20…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。本页输入标识 budget-alerts-team-seat，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 2633 示例：帧长 121 B、CRC16=0x9D79、RSSI -88 dBm、退避 8 s、输入约 1553 token/输出约 353 token（示例单价折算 USD 0.000889）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF ESP32-S3 Wi-Fi 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D12-deepen-005：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/budget_check.py --project network-dbg --month 20…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D12-deepen-005：先执行 `python3 tools/budget_check.py --project network-dbg --month 20…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D12-deepen-005）：三档告警可触发；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D12-deepen-005）：告警无行动人被忽略；次级风险熔断影响生产紧急任务。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2633 示例：帧长 121 B、CRC16=0x9D79、RSSI -88 dBm、退避 8 s、输入约 1553 token/输出约 353 token（示例单价折算 USD 0.000889） 记录。边界记录（D12-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D12-deepen-005）：下次重跑 `python3 tools/budget_check.py --project network-dbg --month 20…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D12-deepen-005）

以下命令按 Wi-Fi STA/AP 配网与断连与团队席位、成本与退出迁移的路径改写后执行，输出与版本需保存到证据目录（记录 D12-deepen-005）（补充：见「深化：Wi-Fi 配网项目预算告警与熔断指南——团队席位、成本与退出迁移」）。

```bash
python3 tools/budget_check.py --project network-dbg --month 2026-12
curl -s http://localhost:9090/api/budget
jq '.usage' usage.json
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
# 证据保存与校验：种子 2633 示例：帧长 121 B、CRC16=0x9D79、RSSI -88 dBm、退避 8 s、输入约 1553 token/输出约 353 token（示例单价折算 USD 0.000889）
sha256sum evidence_D12-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D12-deepen-005）

```json
{
  "topic": "budget-alerts",
  "domain": "wifi-provision",
  "steps": [
    "配置预算与告警接收人。",
    "实现计量聚合与熔断中间件。"
  ],
  "checks": [
    "三档告警可触发",
    "超限熔断生效",
    "紧急白名单受控"
  ],
  "source": "ESP-IDF ESP32-S3 Wi-Fi 文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D12-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wi-Fi 配网项目预算告警与熔断指南——团队…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Wi-Fi 配网项目预算告警与熔断指南——团队…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Wi-Fi 配网项目预算告警与熔断指南——团队…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Wi-Fi 配网项目预算告警与熔断指南——团队…」核对：三档告警可触发 | 是否满足「三档告警可触发」 | 命令 `python3 tools/budget_check.py --project… | 通过 / 需复核（D12-deepen-005） |
| 检查维度 5 | 「深化：Wi-Fi 配网项目预算告警与熔断指南——团队…」核对：超限熔断生效 | 是否满足「超限熔断生效」 | 命令 `python3 tools/budget_check.py --project… | 通过 / 需复核（D12-deepen-005） |

## 时间窗口与预算（D12-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1553 token / 输出约 353 token | 按示例单价折算 USD 0.000889；种子 2633 示例：帧长 121 B、CRC16=0x9D79、RSSI -88 dBm、退避 8 s、输入约 1553 token/输出约 353 token（示例单价折算 USD 0.000889） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -88 dBm，帧长 121 B，CRC16=0x9D79 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D12-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D12-deepen-005）

- **误区 1：** 把「告警无行动人被忽略」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D12-deepen-005）。纠正：熔断影响生产紧急任务（记录 D12-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D12-deepen-005）。纠正：只按 token 不按金额（记录 D12-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖熔断影响生产紧急任务，必须保留失败输出与 diff（D12-deepen-005）。纠正：阈值从未复核（记录 D12-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2633 示例：帧长 121 B、CRC16=0x9D79、RSSI -88 dBm、退避 8 s、输入约 1553 token/输出约 353 token（示例单价折算 USD 0.000889） 仅作口径说明，上板需仪器与环境记录（D12-deepen-005）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D12-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D12-deepen-005）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D12-deepen-005）。

## 交付前自查（D12-deepen-005）

- [ ] 三档告警可触发（D12-deepen-005）
- [ ] 超限熔断生效（D12-deepen-005）
- [ ] 紧急白名单受控（D12-deepen-005）
- [ ] 月度复核记录（D12-deepen-005）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D12-deepen-005）
- [ ] 日志无 reason 201/202 连续刷屏（D12-deepen-005）
- [ ] 已保存 `python3 tools/budget_check.py --project network-dbg --month 20…` 的原始输出、退出码与版本/日期（2026-12-16…（D12-deepen-005）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D12-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D12-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D12-deepen-005）

## 相关条目（D12-deepen-005）

- 基础页：[r05-005-budget-alerts.md](r05-005-budget-alerts.md)
- 同模块关联：[r05-deepen-011-cost-accounting-formula-automation.md](r05-deepen-011-cost-accounting-formula-automation.md)
- 跨模块阅读 D15：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)

## 引用来源与核验（D12-deepen-005）

以下来源用于「深化：Wi-Fi 配网项目预算告警与熔断指南——团队席位…」 口径核对（记录 D12-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-005）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-005）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-005）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-005）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-005）

---

**上一篇**：[专题：批量调试任务成本（AT/UART）——模型路由、上下文窗口与长日志](./r05-deepen-004-batch-debug-jobs-routing-context.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[团队配额池与分配：CoAP/Thread 实战——审计证据、合规与许可](./r05-deepen-006-quota-pool-team-audit-license.md)
