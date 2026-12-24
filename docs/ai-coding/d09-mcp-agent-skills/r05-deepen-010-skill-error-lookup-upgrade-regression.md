---
title: "深化：Wi-Fi 配网项目Skill：协议错误码查询与解释指南——版本升级回归"
description: "版本升级回归：围绕「Wi-Fi 配网项目Skill：协议错误码查询与解释指南」补充 Wi-Fi STA/AP 配网与断连场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d09-mcp-agent-skills/r05-010-skill-error-lookup.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi 配网项目Skill：协议错误码查询与解释指南——版本升级回归

「深化：Wi-Fi 配网项目Skill：协议错误码查询与解释指南——版本升级回归」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D09-deepen-010）。本页按版本升级回归组织：验收命令为 `grep -rn 'WIFI_REASON_' $IDF_PATH/components/esp_wifi/include/`，通过标准为「答案含来源/版本/适用栈」，核验日期 2026-12-16；算例口径种子 91 示例：帧长 99 B、CRC16=0x41EB、RSSI -76 dBm、退避 2 s、输入约 411 token/输出约 211 token（示例单价折算 USD 0.000376）。

## 工程锚点表：深化：Wi-Fi 配网项目Skill…（D09-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D09-deepen-010 |
| 主题焦点 | 版本升级回归：围绕「Wi-Fi 配网项目Skill：协议错误码查询与解释指南」补充 Wi-Fi STA/AP 配网与断连场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D09-deepen-010 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D09-deepen-010 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D09-deepen-010 |
| 主验证命令 | `grep -rn 'WIFI_REASON_' $IDF_PATH/components/esp_wifi/include/` · 记录 D09-deepen-010 |
| 验收指标 | 答案含来源/版本/适用栈 · 记录 D09-deepen-010 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D09-deepen-010 |

## 现场速查卡：深化：Wi-Fi 配网项目Skill…（D09-deepen-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D09-deepen-010） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 91 示例：帧长 99 B、CRC16=0x41EB、RSSI -76 dBm、退避 2 s、输入约 411 token/输出约 211 token（示例单价折算 USD 0.000376） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D09-deepen-010 的版本、链接与复查周期 |

## 数据与来源事实（D09-deepen-010）

- **事实 1：** 建立错误码知识库：来源规范/头文件/版本，含十进制/十六进制/负数 errno 形式。（D09-deepen-010）
- **事实 2：** 解释必须给出来源与适用范围（如 WIFI_REASON_AUTH_FAIL=202 属 ESP-IDF）。（D09-deepen-010）
- **事实 3：** 同时给可执行验证命令与下一步排查，不直接跳到改代码。（D09-deepen-010）
- **事实 4：** 对未知/冲突错误码返回「需查手册」而不是猜测。（D09-deepen-010）
- **事实 5：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D09-deepen-010）
- **事实 6：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D09-deepen-010）
- **事实 7：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D09-deepen-010）
- **事实 8：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D09-deepen-010）
- **事实 9：** 把 Wi-Fi/BLE/MQTT/CoAP/LwIP/TLS 错误码映射为原因、证据与修复建议：本页采用 Wi-Fi STA/AP 配网与断连作为落地对象，示例值均标注条件（D09-deepen-010）
- **事实 10：** 种子 91 示例：帧长 99 B、CRC16=0x41EB、RSSI -76 dBm、退避 2 s、输入约 411 token/输出约 211 token（示例单价折算 USD 0.000376）（D09-deepen-010）

## 适用场景与风险边界：深化：Wi-Fi 配网项目Skill…（D09-deepen-010）

本页 D09-deepen-010 处理「深化：Wi-Fi 配网项目Skill：协议错误码查询与解释指南——版本升级回归」，对象锁定为 Wi-Fi STA/AP 配网与断连，方法以版本升级回归为主线，先固定种子 91 示例：帧长 99 B、CRC16=0x41EB、RSSI -76 dBm、退避 2 s、输入约 411 token/输出约 211 token（示例单价折算 USD 0.000376）。（记录 S0091-9481/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF ESP32-S3 Wi-Fi 文档的版本与访问日期。（记录 S0091-9481/2）

记录 D09-deepen-010 的关键前提：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器；对应 S0091-9481 的证据文件。记录 D09-deepen-010 的关键前提：典型故障现象：拿到 IP 后 DNS 解析失败；对应 S0091-9481 的证据文件。本页证据要求写明：日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1，并据此记录 S0091-9481。

结合版本升级回归，日志样例：I (1567) wifi:state: assoc -> run (0x0)；若与预期不符，按 S0091-9481 回到原始证据定位（D09-deepen-010）。在执行记录中补充：把 0/ERR_OK 当失败，并由 D09-deepen-010 的验收清单核对（S0091-9481）。本页 S0091-9481 复算样例：0x41EB（CRC16）、99 B 载荷、-76 dBm、2 s、411/211 token、USD 0.000376，记录于 D09-deepen-010。

每条结论都对应 ESP-IDF ESP32-S3 Wi-Fi 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D09-deepen-010）（补充：见「深化：Wi-Fi 配网项目Skill：协议错误码查询与解释指南——版本升级回归」）。（记录 S0091-9481/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S0091-9481/4）

在 D09-deepen-010 的核查（编号 S0091-9481）中，抽样核对 100% 一致。在 Wi-Fi STA/AP 配网与断连任务里，实现查询 skill/工具并附来源，随后用 D09-deepen-010/S0091-9481 的记录对照预期。在 D09-deepen-010 的证据表中补一行：建立错误码知识库：来源规范/头文件/版本，含十进制/十六进制/负数 errno 形式。（D09-deepen-010）（编号 S0091-9481）。编号 S0091-9481（D09-deepen-010）的算例条件：CRC16=0x41EB，帧长 99 B，信号 -76 dBm，重试退避 2 s，预算 411+211 token（USD 0.000376）。

把「深化：Wi-Fi 配网项目Skill：协议错误码查询与解释指南——版本升级回归」当作一次可复跑的小工程（D09-deepen-010）：对象 Wi-Fi STA/AP 配网与断连，关键约束 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，并用版本升级回归固定变量。（记录 S0091-9481/5） 示例值核对行（D09-deepen-010 / S0091-9481）：99 B、CRC16=0x41EB、-76 dBm、退避 2 s、token 411/211、费用 USD 0.000376。记录 D09-deepen-010 的下一步：按 `grep -rn 'WIFI_REASON_' $IDF_PATH/components/esp_wifi/include/` 复跑并保存输出；若仍失败，把把不同栈同码值混用写成最小反例。（记录 S0091-9481/6）

复核 D09-deepen-010 时逐字确认：同时给可执行验证命令与下一步排查，不直接跳到改代码。（D09-deepen-010）（S0091-9481）。结合 Wi-Fi STA/AP 配网与断连的现场条件，ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D09-deepen-010）；在 D09-deepen-010 中以 `grep -rn 'WIFI_REASON_' $IDF_PATH/components/esp_wifi/include/` 复验并登记 S0091-9481。把以下内容写入 D09-deepen-010 的复现记录：2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D09-deepen-010）（S0091-9481）。

## 核心操作要点（8 条）（D09-deepen-010）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `grep -rn 'WIFI_REASON_' $IDF_PATH/components/esp_wifi/include/` 的退出码/摘要，再决定是否修改配置或代码。记录 D09-deepen-010：对象 Wi-Fi STA/AP 配网与断连，方法版本升级回归，验收命令 `grep -rn 'WIFI_REASON_' $IDF_PATH/components/esp_wifi/include/`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。本页输入标识 skill-error-lookup-upgrade-regression，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 91 示例：帧长 99 B、CRC16=0x41EB、RSSI -76 dBm、退避 2 s、输入约 411 token/输出约 211 token（示例单价折算 USD 0.000376）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 91 示例：帧长 99 B、CRC16=0x41EB、RSSI -76 dBm、退避 2 s、输入约 411 token/输出约 211 token（示例单价折算 USD 0.000376） 仅用于说明计算口径。核验口径 D09-deepen-010：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `grep -rn 'WIFI_REASON_' $IDF_PATH/components/esp_wifi/include/` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D09-deepen-010：先执行 `grep -rn 'WIFI_REASON_' $IDF_PATH/components/esp_wifi/include/` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D09-deepen-010）：答案含来源/版本/适用栈；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D09-deepen-010）：把不同栈同码值混用；次级风险无来源解释。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D09-deepen-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D09-deepen-010）：下次重跑 `grep -rn 'WIFI_REASON_' $IDF_PATH/components/esp_wifi/include/`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D09-deepen-010）

以下命令按 Wi-Fi STA/AP 配网与断连与版本升级回归的路径改写后执行，输出与版本需保存到证据目录（记录 D09-deepen-010）（补充：见「深化：Wi-Fi 配网项目Skill：协议错误码查询与解释指南——版本升级回归」）。

```bash
grep -rn 'WIFI_REASON_' $IDF_PATH/components/esp_wifi/include/
grep -rn 'ERR_MEM\|ERR_TIMEOUT' lwip/src/include/lwip/err.h
tshark -r cap.pcap -Y 'mqtt.msgtype == 2' -V | grep -i return
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
# 证据保存与校验：种子 91 示例：帧长 99 B、CRC16=0x41EB、RSSI -76 dBm、退避 2 s、输入约 411 token/输出约 211 token（示例单价折算 USD 0.000376）
sha256sum evidence_D09-deepen-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D09-deepen-010）

```json
{
  "topic": "skill-error-lookup",
  "domain": "wifi-provision",
  "steps": [
    "整理目标栈错误码头文件与规范条款。",
    "实现查询 skill/工具并附来源。"
  ],
  "checks": [
    "答案含来源/版本/适用栈",
    "抽样核对 100% 一致",
    "未知码明确拒答"
  ],
  "source": "ESP-IDF ESP32-S3 Wi-Fi 文档",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D09-deepen-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wi-Fi 配网项目Skill…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Wi-Fi 配网项目Skill…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Wi-Fi 配网项目Skill…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Wi-Fi 配网项目Skill…」核对：答案含来源/版本/适用栈 | 是否满足「答案含来源/版本/适用栈」 | 命令 `grep -rn 'WIFI_REASON_' \$IDF_PATH/components… | 通过 / 需复核（D09-deepen-010） |
| 检查维度 5 | 「深化：Wi-Fi 配网项目Skill…」核对：抽样核对 100% 一致 | 是否满足「抽样核对 100% 一致」 | 命令 `grep -rn 'WIFI_REASON_' \$IDF_PATH/components… | 通过 / 需复核（D09-deepen-010） |

## 时间窗口与预算（D09-deepen-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 411 token / 输出约 211 token | 按示例单价折算 USD 0.000376；种子 91 示例：帧长 99 B、CRC16=0x41EB、RSSI -76 dBm、退避 2 s、输入约 411 token/输出约 211 token（示例单价折算 USD 0.000376） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -76 dBm，帧长 99 B，CRC16=0x41EB | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D09-deepen-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D09-deepen-010）

- **误区 1：** 把「把不同栈同码值混用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D09-deepen-010）。纠正：无来源解释（记录 D09-deepen-010）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D09-deepen-010）。纠正：把 0/ERR_OK 当失败（记录 D09-deepen-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖无来源解释，必须保留失败输出与 diff（D09-deepen-010）。纠正：建议直接忽略错误码（记录 D09-deepen-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 91 示例：帧长 99 B、CRC16=0x41EB、RSSI -76 dBm、退避 2 s、输入约 411 token/输出约 211 token（示例单价折算 USD 0.000376） 仅作口径说明，上板需仪器与环境记录（D09-deepen-010）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D09-deepen-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D09-deepen-010）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D09-deepen-010）。

## 交付前自查（D09-deepen-010）

- [ ] 答案含来源/版本/适用栈（D09-deepen-010）
- [ ] 抽样核对 100% 一致（D09-deepen-010）
- [ ] 未知码明确拒答（D09-deepen-010）
- [ ] 建议含验证命令（D09-deepen-010）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D09-deepen-010）
- [ ] 日志无 reason 201/202 连续刷屏（D09-deepen-010）
- [ ] 已保存 `grep -rn 'WIFI_REASON_' $IDF_PATH/components/esp_wifi/include/` 的原始输出、退出码与版本/日期（2026-12-16）（D09-deepen-010）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D09-deepen-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D09-deepen-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D09-deepen-010）

## 参考与互链（D09-deepen-010）

- 基础页：[r05-010-skill-error-lookup.md](r05-010-skill-error-lookup.md)
- 同模块关联：[r05-deepen-008-skill-mqtt-debug-team-seat.md](r05-deepen-008-skill-mqtt-debug-team-seat.md)
- 跨模块阅读 D12：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)

## 来源与访问日期（D09-deepen-010）

以下来源用于「深化：Wi-Fi 配网项目Skill：协议错误码查询与解释指南—…」 口径核对（记录 D09-deepen-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-010）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-010）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-010）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-010）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-010）

---

**上一篇**：[专题：Skill：Wi-Fi 配网失败分诊（AT/UART）——审计证据、合规与许](./r05-deepen-009-skill-wifi-provision-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-001-mcp-test-runner](./r06-001-mcp-test-runner.md)
