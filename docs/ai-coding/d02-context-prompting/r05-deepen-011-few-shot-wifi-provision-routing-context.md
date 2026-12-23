---
title: "深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志"
description: "模型路由、上下文窗口与长日志：围绕「Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计」补充 Wi-Fi STA/AP 配网与断连的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-011-few-shot-wifi-provision.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志

「深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-011）。本页按 Few-shot 与反例组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「挑 2–3 个覆盖主要分支的真实（脱敏）样例（补充：见「深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志」）。」，核验日期 2026-12-16；算例口径种子 3098 示例：帧长 106 B、CRC16=0xA7FA、RSSI -58 dBm、退避 8 s、输入约 618 token/输出约 338 token（示例单价折算 USD 0.000591）。

## 输入与约束锚点：深化：Few-shot 与反例——面向W…（D02-deepen-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D02-deepen-011 |
| 主题焦点 | 模型路由、上下文窗口与长日志：围绕「Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计」补充 Wi-Fi STA/AP 配网与断连的失败样例、裁剪前后 token 对比、反例与团队复用清单 · 记录 D02-deepen-011 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D02-deepen-011 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D02-deepen-011 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D02-deepen-011 |
| 验收指标 | 挑 2–3 个覆盖主要分支的真实（脱敏）样例。· 记录 D02-deepen-011 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D02-deepen-011 |

## 协议字段与现象速查：深化：Few-shot 与反例——面向Wi-…（D02-deepen-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D02-deepen-011） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3098 示例：帧长 106 B、CRC16=0xA7FA、RSSI -58 dBm、退避 8 s、输入约 618 token/输出约 338 token（示例单价折算 USD 0.000591） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-011 的版本、链接与复查周期 |

## 核验事实列表（D02-deepen-011）

- **事实 1：** Few-shot 示例选 2–4 个高信息量样例即可，超过 5 个边际收益低且占用大量上下文。（D02-deepen-011）
- **事实 2：** 每个示例包含输入、期望输出与一句判定理由，格式必须与真实输出 schema 完全一致。（D02-deepen-011）
- **事实 3：** 反例（错误输出/日志）比正例更能约束模型避开常见错误，至少配 1 个反例。（D02-deepen-011）
- **事实 4：** 示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-deepen-011）
- **事实 5：** 示例顺序把最接近当前任务的放最后，并明确「按示例格式输出，不解释过程」。（D02-deepen-011）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D02-deepen-011）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D02-deepen-011）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D02-deepen-011）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D02-deepen-011）
- **事实 10：** 种子 3098 示例：帧长 106 B、CRC16=0xA7FA、RSSI -58 dBm、退避 8 s、输入约 618 token/输出约 338 token（示例单价折算 USD 0.000591）（D02-deepen-011）

## 适用场景与风险边界：深化：Few-shot 与反例——面向W…（D02-deepen-011）

本页 D02-deepen-011 处理「深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志」，对象锁定为 Wi-Fi STA/AP 配网与断连，方法以 Few-shot 与反例为主线，先固定种子 3098 示例：帧长 106 B、CRC16=0xA7FA、RSSI -58 dBm、退避 8 s、输入约 618 token/输出约 338 token（示例单价折算 USD 0.000591）。（记录 S3098-6211/1） 关键参数包括 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，寄存器/协议字段涉及 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S3098-6211/2）

现场记录要点：日志样例：I (1567) wifi:state: assoc -> run (0x0)；填写时附上 D02-deepen-011 与编号 S3098-6211。记录 D02-deepen-011 的关键前提：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算；对应 S3098-6211 的证据文件。检查 D02-deepen-011 时不要漏掉：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）；把它对应到编号 S3098-6211 的命令输出。

把上述事实落到 Wi-Fi STA/AP 配网与断连场景：握手兼容性或信号弱导致 reason 15/204，最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D02-deepen-011 / S3098-6211）。把上述事实落到 Wi-Fi STA/AP 配网与断连场景：构造 1 个典型错误输出反例并标注错因，最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D02-deepen-011 / S3098-6211）。本页 S3098-6211 复算样例：0xA7FA（CRC16）、106 B 载荷、-58 dBm、8 s、618/338 token、USD 0.000591，记录于 D02-deepen-011（补充：见「深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志」）。

每条结论都对应 ESP-IDF ESP32-S3 Wi-Fi 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D02-deepen-011）（补充：见「深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志」）。（记录 S3098-6211/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S3098-6211/4）

具体到 D02-deepen-011：在验收样例上测试格式遵循率与内容正确率。另一条可核验信息：每个示例包含输入、期望输出与一句判定理由，格式必须与真实输出 schema 完全一致。（D02-deepen-011）；它决定 Wi-Fi STA/AP 配网与断连的排错顺序与回退点（D02-deepen-011 / S3098-6211）（补充：见「深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志」）。对 D02-deepen-011 而言，示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-deepen-011），这是后续判定与回归的依据（S3098-6211）。本页 S3098-6211 复算样例：0xA7FA（CRC16）、106 B 载荷、-58 dBm、8 s、618/338 token、USD 0.000591，记录于 D02-deepen-011（补充：见「深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志」）。

阅读「深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志」（D02-deepen-011）前先确认 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按 Few-shot 与反例收集证据并运行 `idf.py set-target esp32s3 && idf.py menuconfig`。（记录 S3098-6211/5） 本页 S3098-6211 复算样例：0xA7FA（CRC16）、106 B 载荷、-58 dBm、8 s、618/338 token、USD 0.000591，记录于 D02-deepen-011。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志」）。（记录 S3098-6211/6）

复核清单第 D02-deepen-011 项：ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D02-deepen-011）（编号 S3098-6211）。结合 Wi-Fi STA/AP 配网与断连的现场条件，2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz（补充：见「深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志」）。（D02-deepen-011）；在 D02-deepen-011 中以 `idf.py set-target esp32s3 && idf.py menuconfig` 复验并登记 S3098-6211。把以下内容写入 D02-deepen-011 的复现记录：种子 3098 示例：帧长 106 B、CRC16=0xA7FA、RSSI -58 dBm、退避 8 s、输入约 618 token/输出约 338 token（示例单价折算 USD 0.000591）（D02-deepen-011）（S3098-6211）。

## 关键结论与口径（8 条）（D02-deepen-011）

1. **范围与完成定义。** 「深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法 Few-shot 与反例，禁止把示例值当实测，任何范围外优化另立任务。记录 D02-deepen-011：对象 Wi-Fi STA/AP 配网与断连，方法 Few-shot 与反例，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本、章节与本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 few-shot-wifi-provision-routing-context，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 3098 示例：帧长 106 B、CRC16=0xA7FA、RSSI -58 dBm、退避 8 s、输入约 618 token/输出约 338 token（示例单价折算 USD 0.000591）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF ESP32-S3 Wi-Fi 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D02-deepen-011：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D02-deepen-011：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖挑 2–3 个覆盖主要分支的真实（脱敏）样例。与异常路径；保留 `idf.py set-target esp32s3 && idf.py menuconfig` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D02-deepen-011）：挑 2–3 个覆盖主要分支的真实（脱敏）样例。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D02-deepen-011）：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算；次级风险目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D02-deepen-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D02-deepen-011）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D02-deepen-011）

以下命令按 Wi-Fi STA/AP 配网与断连与 Few-shot 与反例的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-011）（补充：见「深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 3098 示例：帧长 106 B、CRC16=0xA7FA、RSSI -58 dBm、退避 8 s、输入约 618 token/输出约 338 token（示例单价折算 USD 0.000591）
sha256sum evidence_D02-deepen-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-011）

```yaml
task_id: D02-deepen-011
objective: "深化：Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口与长日志"
domain: "wifi-provision"
method: "Few-shot 与反例"
params: "SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "10 次上电自动重连 ≥9 次成功且 <15 s"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 风险与证据矩阵（D02-deepen-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Few-shot 与反例——面向Wi-Fi…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Few-shot 与反例——面向Wi-Fi…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Few-shot 与反例——面向Wi-Fi…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Few-shot 与反例——面向Wi-Fi…」核对：挑 2–3 个覆盖主要分支的真实（脱敏）样例。| 是否满足「挑 2–3 个覆盖主要分支的真实（脱敏）样例。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D02-deepen-011） |
| 检查维度 5 | 「深化：Few-shot 与反例——面向Wi-Fi…」核对：构造 1 个典型错误输出反例并标注错因。| 是否满足「构造 1 个典型错误输出反例并标注错因。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D02-deepen-011） |

## 资源与成本口径（D02-deepen-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 618 token / 输出约 338 token | 按示例单价折算 USD 0.000591；种子 3098 示例：帧长 106 B、CRC16=0xA7FA、RSSI -58 dBm、退避 8 s、输入约 618 token/输出约 338 token（示例单价折算 USD 0.000591） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -58 dBm，帧长 106 B，CRC16=0xA7FA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D02-deepen-011）

- **误区 1：** 把「示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-011）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D02-deepen-011）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D02-deepen-011）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D02-deepen-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D02-deepen-011）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D02-deepen-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3098 示例：帧长 106 B、CRC16=0xA7FA、RSSI -58 dBm、退避 8 s、输入约 618 token/输出约 338 token（示例单价折算 USD 0.000591） 仅作口径说明，上板需仪器与环境记录（D02-deepen-011）。纠正：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算（记录 D02-deepen-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-011）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D02-deepen-011）。

## 交付前自查（D02-deepen-011）

- [ ] 挑 2–3 个覆盖主要分支的真实（脱敏）样例。（D02-deepen-011）
- [ ] 构造 1 个典型错误输出反例并标注错因。（D02-deepen-011）
- [ ] 统一输入输出格式与字段名。（D02-deepen-011）
- [ ] 在验收样例上测试格式遵循率与内容正确率。（D02-deepen-011）
- [ ] 任务书含验收命令与禁止项（D02-deepen-011）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-011）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D02-deepen-011）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D02-deepen-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-011）

## 相关条目（D02-deepen-011）

- 基础页：[r05-011-few-shot-wifi-provision.md](r05-011-few-shot-wifi-provision.md)
- 同模块关联：[r05-deepen-016-structured-output-wifi-provision-failure-postmortem.md](r05-deepen-016-structured-output-wifi-provision-failure-postmortem.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与口径核对（D02-deepen-011）

以下来源用于「深化：Few-shot 与反例——面向Wi-Fi…」 口径核对（记录 D02-deepen-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-011）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-011）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-011）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-011）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-011）

---

**上一篇**：[Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算——MCP 工](./r05-deepen-010-context-budget-packet-capture-mcp-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表——团队席位、成本](./r05-deepen-012-few-shot-ble-gatt-team-seat.md)
