---
title: "深化：交接与归档清单：Wi-Fi 配网 R05 实战——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「交接与归档清单：Wi-Fi 配网 R05 实战」补充 Wi-Fi STA/AP 配网与断连 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r05", "清单与模板库", "深化", "r05-独立深化", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d18-checklists-templates/r05-011-checklist-handoff.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：交接与归档清单：Wi-Fi 配网 R05 实战——团队席位、成本与退出迁移

「深化：交接与归档清单：Wi-Fi 配网 R05 实战——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-deepen-011）。 本页按 团队席位、成本与退出迁移 组织：验收命令为 `sha256sum handoff/*`，通过标准为「模板字段完整」，核验日期 2026-12-16；算例口径 种子 9269 示例：帧长 37 B、CRC16=0x15A5、RSSI -69 dBm、退避 16 s、输入约 1189 token/输出约 269 token（示例单价折算 USD 0.000679）。

## 事实与参数锚点：深化：交接与归档清单：Wi-Fi 配网…（D18-deepen-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D18-deepen-011 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「交接与归档清单：Wi-Fi 配网 R05 实战」补充 Wi-Fi STA/AP 配网与断连 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D18-deepen-011 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D18-deepen-011 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D18-deepen-011 |
| 主验证命令 | `sha256sum handoff/*` · 记录 D18-deepen-011 |
| 验收指标 | 模板字段完整 · 记录 D18-deepen-011 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D18-deepen-011 |

## 故障现象与参数对照：深化：交接与归档清单：Wi-Fi 配网…（D18-deepen-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D18-deepen-011） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9269 示例：帧长 37 B、CRC16=0x15A5、RSSI -69 dBm、退避 16 s、输入约 1189 token/输出约 269 token（示例单价折算 USD 0.000679） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-deepen-011 的版本、链接与复查周期 |

## 可核验事实（10 条）（D18-deepen-011）

- **事实 1：** 交接包含：目标/现状、复现命令、证据路径与哈希、假设表、待办、权限/预算、风险与截止。（D18-deepen-011）
- **事实 2：** 接手方 10 min 内能复跑基线并确认环境。（D18-deepen-011）
- **事实 3：** 敏感数据脱敏且权限按需授予。（D18-deepen-011）
- **事实 4：** 交接记录归档并关联任务/缺陷单。（D18-deepen-011）
- **事实 5：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D18-deepen-011）
- **事实 6：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D18-deepen-011）
- **事实 7：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D18-deepen-011）
- **事实 8：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D18-deepen-011）
- **事实 9：** 故障排查/开发任务交接时确保信息完整可继续：本页采用 Wi-Fi STA/AP 配网与断连 作为落地对象，示例值均标注条件（D18-deepen-011）
- **事实 10：** 种子 9269 示例：帧长 37 B、CRC16=0x15A5、RSSI -69 dBm、退避 16 s、输入约 1189 token/输出约 269 token（示例单价折算 USD 0.000679）（D18-deepen-011）

## 场景拆解与适用边界：深化：交接与归档清单：Wi-Fi 配网…（D18-deepen-011）

D18-deepen-011 记录的对象为 Wi-Fi STA/AP 配网与断连，主验证命令 `sha256sum handoff/*`；本文用 团队席位、成本与退出迁移 组织事实、操作与反例，种子 9269 示例：帧长 37 B、CRC16=0x15A5、RSSI -69 dBm、退避 16 s、输入约 1189 token/输出约 269 token（示例单价折算 USD 0.000679）。（记录 S9269-2850/1） 风险前置检查：交接缺复现命令/版本；同时避免 证据链接失效。两项都要写成失败注入或回归用例（补充：见「深化：交接与归档清单：Wi-Fi 配网 R05 实战——团队席位、成本与退出迁移」）。（记录 S9269-2850/2）

对 D18-deepen-011 的验收而言，WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D18-deepen-011）；核对通过后登记 S9269-2850。 将 种子 9269 示例：帧长 37 B、CRC16=0x15A5、RSSI -69 dBm、退避 16 s、输入约 1189 token/输出约 269 token（示例单价折算 USD 0.000679）（D18-deepen-011） 列为 D18-deepen-011 的必填证据（编号 S9269-2850）。 检查 D18-deepen-011 时不要漏掉：ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps()/set_storage()；把它对应到编号 S9269-2850 的命令输出。

针对 团队席位、成本与退出迁移 的落地：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认）；把 D18-deepen-011 的判定结果写入 S9269-2850。 针对 团队席位、成本与退出迁移 的落地：典型故障现象：sta 反复 disconnect reason=201/202；把 D18-deepen-011 的判定结果写入 S9269-2850。 示例值核对行（D18-deepen-011 / S9269-2850）：37 B、CRC16=0x15A5、-69 dBm、退避 16 s、token 1189/269、费用 USD 0.000679。

若日志或抓包与预期不符，先复核 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 与版本信息，再调整假设（D18-deepen-011）（补充：见「深化：交接与归档清单：Wi-Fi 配网 R05 实战——团队席位、成本与退出迁移」）。（记录 S9269-2850/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S9269-2850/4）

现场记录要点：典型故障现象：隐藏 SSID/中文 SSID 配网失败；填写时附上 D18-deepen-011 与编号 S9269-2850。 从 Wi-Fi STA/AP 配网与断连 的观测点出发，日志样例：I (1567) wifi:state: assoc -> run (0x0)；D18-deepen-011 的复跑结果记入 S9269-2850。 现场核对项（D18-deepen-011）：填写 handoff 模板，同时保留 S9269-2850 的原始输出。 本页 D18-deepen-011 的种子算例（S9269-2850）：帧长 37 B、CRC16=0x15A5、RSSI -69 dBm、退避 16 s、输入约 1189 token/输出约 269 token（USD 0.000679）。

页面 D18-deepen-011 以 Wi-Fi STA/AP 配网与断连 为中心，不做范围外改动；主线 团队席位、成本与退出迁移，种子 9269 示例：帧长 37 B、CRC16=0x15A5、RSSI -69 dBm、退避 16 s、输入约 1189 token/输出约 269 token（示例单价折算 USD 0.000679）。（记录 S9269-2850/5） 本页 S9269-2850 复算样例：0x15A5（CRC16）、37 B 载荷、-69 dBm、16 s、1189/269 token、USD 0.000679，记录于 D18-deepen-011。 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：交接与归档清单：Wi-Fi 配网 R05 实战——团队席位、成本与退出迁移」）。（记录 S9269-2850/6）

围绕 D18-deepen-011，交接包含：目标/现状、复现命令、证据路径与哈希、假设表、待办、权限/预算、风险与截止。（D18-deepen-011）；该条对应记录编号 S9269-2850。 把上述事实落到 Wi-Fi STA/AP 配网与断连 场景：敏感数据脱敏且权限按需授予。（D18-deepen-011），最终以 `sha256sum handoff/*` 输出复核（D18-deepen-011 / S9269-2850）。 现场记录要点：ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D18-deepen-011）；填写时附上 D18-deepen-011 与编号 S9269-2850。

## 实践要点速览（8 条）（D18-deepen-011）

1. **范围与完成定义。** 处理「深化：交接与归档清单：Wi-Fi 配网 R05 实战——团队席位、成本与退出迁移」时先固定完成定义：以 `sha256sum handoff/*` 复跑并满足「模板字段完整」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。 记录 D18-deepen-011：对象 Wi-Fi STA/AP 配网与断连，方法 团队席位、成本与退出迁移，验收命令 `sha256sum handoff/*`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 checklist-handoff-team-seat，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算 种子 9269 示例：帧长 37 B、CRC16=0x15A5、RSSI -69 dBm、退避 16 s、输入约 1189 token/输出约 269 token（示例单价折算 USD 0.000679）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF ESP32-S3 Wi-Fi 文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D18-deepen-011：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D18-deepen-011：先执行 `sha256sum handoff/*` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D18-deepen-011）：模板字段完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D18-deepen-011）：交接缺复现命令/版本；次级风险 证据链接失效。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D18-deepen-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D18-deepen-011）：下次重跑 `sha256sum handoff/*`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D18-deepen-011）

以下命令按 Wi-Fi STA/AP 配网与断连 与 团队席位、成本与退出迁移 的路径改写后执行，输出与版本需保存到证据目录（记录 D18-deepen-011）（补充：见「深化：交接与归档清单：Wi-Fi 配网 R05 实战——团队席位、成本与退出迁移」）。

```bash
sha256sum handoff/*
python3 tools/handoff_check.py handoff.md
git status --short && git log -1 --oneline
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
# 证据保存与校验：种子 9269 示例：帧长 37 B、CRC16=0x15A5、RSSI -69 dBm、退避 16 s、输入约 1189 token/输出约 269 token（示例单价折算 USD 0.000679）
sha256sum evidence_D18-deepen-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-deepen-011）

```json
{
  "topic": "checklist-handoff",
  "domain": "wifi-provision",
  "steps": [
    "填写 handoff 模板。",
    "附证据与哈希并核对可读。"
  ],
  "checks": [
    "模板字段完整",
    "接手方可复跑",
    "权限受控"
  ],
  "source": "ESP-IDF ESP32-S3 Wi-Fi 文档",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D18-deepen-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：交接与归档清单：Wi-Fi 配网 R05…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：交接与归档清单：Wi-Fi 配网 R05…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：交接与归档清单：Wi-Fi 配网 R05…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：交接与归档清单：Wi-Fi 配网 R05…」核对：模板字段完整 | 是否满足「模板字段完整」 | 命令 `sha256sum handoff/*` 输出/日志 | 通过 / 需复核（D18-deepen-011） |
| 检查维度 5 | 「深化：交接与归档清单：Wi-Fi 配网 R05…」核对：接手方可复跑 | 是否满足「接手方可复跑」 | 命令 `sha256sum handoff/*` 输出/日志 | 通过 / 需复核（D18-deepen-011） |

## 预算与权限边界表（D18-deepen-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1189 token / 输出约 269 token | 按示例单价折算 USD 0.000679；种子 9269 示例：帧长 37 B、CRC16=0x15A5、RSSI -69 dBm、退避 16 s、输入约 1189 token/输出约 269 token（示例单价折算 USD 0.000679） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -69 dBm，帧长 37 B，CRC16=0x15A5 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-deepen-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D18-deepen-011）

- **误区 1：** 把「交接缺复现命令/版本」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-deepen-011）。 纠正：证据链接失效（记录 D18-deepen-011）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节需与 Wi-Fi STA/AP 配网与断连 匹配（D18-deepen-011）。 纠正：权限未回收（记录 D18-deepen-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 证据链接失效，必须保留失败输出与 diff（D18-deepen-011）。 纠正：待办无优先级/截止（记录 D18-deepen-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9269 示例：帧长 37 B、CRC16=0x15A5、RSSI -69 dBm、退避 16 s、输入约 1189 token/输出约 269 token（示例单价折算 USD 0.000679） 仅作口径说明，上板需仪器与环境记录（D18-deepen-011）。 纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D18-deepen-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-deepen-011）。 纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D18-deepen-011）。

## 验收核对表（D18-deepen-011）

- [ ] 模板字段完整（D18-deepen-011）
- [ ] 接手方可复跑（D18-deepen-011）
- [ ] 权限受控（D18-deepen-011）
- [ ] 归档关联任务（D18-deepen-011）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D18-deepen-011）
- [ ] 日志无 reason 201/202 连续刷屏（D18-deepen-011）
- [ ] 已保存 `sha256sum handoff/*` 的原始输出、退出码与版本/日期（2026-12-16）（D18-deepen-011）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节并标注来源（D18-deepen-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-deepen-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-deepen-011）

## 关联阅读（D18-deepen-011）

- R05 基础页：[r05-011-checklist-handoff.md](r05-011-checklist-handoff.md)
- 同模块关联：[r05-deepen-001-checklist-wifi-provision-upgrade-regression.md](r05-deepen-001-checklist-wifi-provision-upgrade-regression.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 来源与口径核对（D18-deepen-011）

以下来源用于「深化：交接与归档清单：Wi-Fi 配网 R05 实战——团队席位…」R05 口径核对（记录 D18-deepen-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-011）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-011）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-011）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-011）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-011）
