---
title: "深化：抓包分析项目OTA 发布验收清单指南——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「抓包分析项目OTA 发布验收清单指南」补充 Wireshark/tcpdump 抓包与空口分析场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d18-checklists-templates/r05-005-checklist-ota-release.md"
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 抓包分析项目OTA 发布验收清单指南——自动化脚本与批处理

「深化：抓包分析项目OTA 发布验收清单指南——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-deepen-005）。本页按自动化脚本与批处理组织：验收命令为 `openssl dgst -sha256 build/app.bin`，通过标准为「镜像签名/哈希校验」，核验日期 2026-12-16；算例口径种子 8687 示例：帧长 55 B、CRC16=0x6D3F、RSSI -92 dBm、退避 4 s、输入约 607 token/输出约 167 token（示例单价折算 USD 0.000383）。

## 场景事实卡：深化：抓包分析项目OTA 发布验收清单指…（D18-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D18-deepen-005 |
| 主题焦点 | 自动化脚本与批处理：围绕「抓包分析项目OTA 发布验收清单指南」补充 Wireshark/tcpdump 抓包与空口分析场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D18-deepen-005 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D18-deepen-005 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D18-deepen-005 |
| 主验证命令 | `openssl dgst -sha256 build/app.bin` · 记录 D18-deepen-005 |
| 验收指标 | 镜像签名/哈希校验 · 记录 D18-deepen-005 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D18-deepen-005 |

## 参数、时序与日志速查：深化：抓包分析项目OTA 发布验收清单指南—…（D18-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D18-deepen-005） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8687 示例：帧长 55 B、CRC16=0x6D3F、RSSI -92 dBm、退避 4 s、输入约 607 token/输出约 167 token（示例单价折算 USD 0.000383） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-deepen-005 的版本、链接与复查周期 |

## 数据与来源事实（D18-deepen-005）

- **事实 1：** 发布前：镜像构建可复现、版本号、SHA-256、签名校验、分区大小、HTTPS 证书/域名。（D18-deepen-005）
- **事实 2：** 发布策略：灰度比例、观察窗口、回滚触发阈值。（D18-deepen-005）
- **事实 3：** 验收：升级成功、断电恢复、坏包拒绝、回滚成功、版本上报正确。（D18-deepen-005）
- **事实 4：** 发布记录：镜像哈希、签名人、审批与设备组。（D18-deepen-005）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D18-deepen-005）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D18-deepen-005）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D18-deepen-005）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D18-deepen-005）
- **事实 9：** OTA 版本发布前检查：签名/分区/证书/灰度/回滚/版本上报：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D18-deepen-005）
- **事实 10：** 种子 8687 示例：帧长 55 B、CRC16=0x6D3F、RSSI -92 dBm、退避 4 s、输入约 607 token/输出约 167 token（示例单价折算 USD 0.000383）（D18-deepen-005）

## 适用场景与风险边界：深化：抓包分析项目OTA 发布验收清单指…（D18-deepen-005）

对「深化：抓包分析项目OTA 发布验收清单指南——自动化脚本与批处理」而言（D18-deepen-005），最省时间的顺序是先核对 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，再按自动化脚本与批处理执行并保留 `openssl dgst -sha256 build/app.bin` 的原始输出。（记录 S8687-0604/1） 操作时先读 tcpdump 手册页的版本与章节，再对照本地 `openssl dgst -sha256 build/app.bin` 输出；若结果不符，回到 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8… 检查配置差异。（记录 S8687-0604/2）

复核 D18-deepen-005 时逐字确认：典型故障现象：pcap 丢包（ring buffer 不足）（S8687-0604）。对 D18-deepen-005 的验收而言，日志样例：listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header)；核对通过后登记 S8687-0604。复核 D18-deepen-005 时逐字确认：产出镜像与签名并记录哈希（S8687-0604）。

结合自动化脚本与批处理，在测试设备执行升级/回滚矩阵；若与预期不符，按 S8687-0604 回到原始证据定位（D18-deepen-005）。从风险控制角度，发布前：镜像构建可复现、版本号、SHA-256、签名校验、分区大小、HTTPS 证书/域名。（D18-deepen-005）；在 D18-deepen-005 中把它写成失败注入或回归用例（S8687-0604）。记录 D18-deepen-005/S8687-0604 的示例参数：55 B 帧、0x6D3F 校验、-92 dBm、4 s 退避、607/167 token（USD 0.000383）。

每条结论都对应 tcpdump 手册页的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D18-deepen-005）（补充：见「深化：抓包分析项目OTA 发布验收清单指南——自动化脚本与批处理」）。（记录 S8687-0604/3） 本页算例/预算口径：种子 8687 示例：帧长 55 B、CRC16=0x6D3F、RSSI -92 dBm、退避 4 s、输入约 607 token/输出约 167 token（示例单价折算 USD 0.000383）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S8687-0604/4）

现场核对项（D18-deepen-005）：验收：升级成功、断电恢复、坏包拒绝、回滚成功、版本上报正确。（D18-deepen-005），同时保留 S8687-0604 的原始输出。结合自动化脚本与批处理，tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D18-deepen-005）；若与预期不符，按 S8687-0604 回到原始证据定位（D18-deepen-005）。复核 D18-deepen-005 时逐字确认：802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D18-deepen-005）（S8687-0604）。本页 D18-deepen-005 的种子算例（S8687-0604）：帧长 55 B、CRC16=0x6D3F、RSSI -92 dBm、退避 4 s、输入约 607 token/输出约 167 token（USD 0.000383）。

面向 Wireshark/tcpdump 抓包与空口分析的「深化：抓包分析项目OTA 发布验收清单指南——自动化脚本与批处理」（D18-deepen-005）：先列自动化脚本与批处理的输入/输出与判定阈值，再运行 `openssl dgst -sha256 build/app.bin` 对照结果。（记录 S8687-0604/5） 对 D18-deepen-005 的预算口径（S8687-0604）：输入 607 token、输出 167 token、折算 USD 0.000383；伴随 0x6D3F/55 B/-92 dBm/4 s 的复算参数。验收以「镜像签名/哈希校验」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S8687-0604/6）

将 OTA 版本发布前检查：签名/分区/证书/灰度/回滚/版本上报：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D18-deepen-005） 列为 D18-deepen-005 的必填证据（编号 S8687-0604）。结合自动化脚本与批处理，snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式；若与预期不符，按 S8687-0604 回到原始证据定位（D18-deepen-005）。把以下内容写入 D18-deepen-005 的复现记录：抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s（S8687-0604）。

## 交付要点（8 条）（D18-deepen-005）

1. **范围与完成定义。** 处理「深化：抓包分析项目OTA 发布验收清单指南——自动化脚本与批处理」时先固定完成定义：以 `openssl dgst -sha256 build/app.bin` 复跑并满足「镜像签名/哈希校验」，改动范围限定在 Wireshark/tcpdump 抓包与空口分析，不顺手修改无关模块。记录 D18-deepen-005：对象 Wireshark/tcpdump 抓包与空口分析，方法自动化脚本与批处理，验收命令 `openssl dgst -sha256 build/app.bin`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 tcpdump 手册页，噪声日志先裁剪并保留行号。本页输入标识 checklist-ota-release-automation，来源锚点 tcpdump 手册页，算例/预算种子 8687 示例：帧长 55 B、CRC16=0x6D3F、RSSI -92 dBm、退避 4 s、输入约 607 token/输出约 167 token（示例单价折算 USD 0.000383）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8687 示例：帧长 55 B、CRC16=0x6D3F、RSSI -92 dBm、退避 4 s、输入约 607 token/输出约 167 token（示例单价折算 USD 0.000383） 仅用于说明计算口径。核验口径 D18-deepen-005：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `openssl dgst -sha256 build/app.bin` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D18-deepen-005：先执行 `openssl dgst -sha256 build/app.bin` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D18-deepen-005）：镜像签名/哈希校验；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D18-deepen-005）：跳过签名校验；次级风险未做断电回归。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D18-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D18-deepen-005）：下次重跑 `openssl dgst -sha256 build/app.bin`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D18-deepen-005）

以下命令按 Wireshark/tcpdump 抓包与空口分析与自动化脚本与批处理的路径改写后执行，输出与版本需保存到证据目录（记录 D18-deepen-005）（补充：见「深化：抓包分析项目OTA 发布验收清单指南——自动化脚本与批处理」）。

```bash
openssl dgst -sha256 build/app.bin
curl -I https://ota.example/fw.bin
idf.py -p /dev/ttyUSB0 monitor
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 8687 示例：帧长 55 B、CRC16=0x6D3F、RSSI -92 dBm、退避 4 s、输入约 607 token/输出约 167 token（示例单价折算 USD 0.000383）
sha256sum evidence_D18-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-deepen-005）

```json
{
  "topic": "checklist-ota-release",
  "domain": "packet-capture",
  "steps": [
    "产出镜像与签名并记录哈希。",
    "在测试设备执行升级/回滚矩阵。"
  ],
  "checks": [
    "镜像签名/哈希校验",
    "断电/坏包/回滚全通过",
    "灰度与回滚阈值明确"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D18-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：抓包分析项目OTA 发布验收清单指南——自动化…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「深化：抓包分析项目OTA 发布验收清单指南——自动化…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「深化：抓包分析项目OTA 发布验收清单指南——自动化…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「深化：抓包分析项目OTA 发布验收清单指南——自动化…」核对：镜像签名/哈希校验 | 是否满足「镜像签名/哈希校验」 | 命令 `openssl dgst -sha256 build/app.bin` 输出/日志 | 通过 / 需复核（D18-deepen-005） |
| 检查维度 5 | 「深化：抓包分析项目OTA 发布验收清单指南——自动化…」核对：断电/坏包/回滚全通过 | 是否满足「断电/坏包/回滚全通过」 | 命令 `openssl dgst -sha256 build/app.bin` 输出/日志 | 通过 / 需复核（D18-deepen-005） |

## 资源与成本口径（D18-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 607 token / 输出约 167 token | 按示例单价折算 USD 0.000383；种子 8687 示例：帧长 55 B、CRC16=0x6D3F、RSSI -92 dBm、退避 4 s、输入约 607 token/输出约 167 token（示例单价折算 USD 0.000383） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -92 dBm，帧长 55 B，CRC16=0x6D3F | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D18-deepen-005）

- **误区 1：** 把「跳过签名校验」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-deepen-005）。纠正：未做断电回归（记录 D18-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D18-deepen-005）。纠正：无回滚阈值/预案（记录 D18-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未做断电回归，必须保留失败输出与 diff（D18-deepen-005）。纠正：发布记录缺哈希/审批（记录 D18-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8687 示例：帧长 55 B、CRC16=0x6D3F、RSSI -92 dBm、退避 4 s、输入约 607 token/输出约 167 token（示例单价折算 USD 0.000383） 仅作口径说明，上板需仪器与环境记录（D18-deepen-005）。纠正：未切换到 monitor mode 或信道不匹配（记录 D18-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-deepen-005）。纠正：过滤表达式把关键握手过滤掉（记录 D18-deepen-005）。

## 核对清单（D18-deepen-005）

- [ ] 镜像签名/哈希校验（D18-deepen-005）
- [ ] 断电/坏包/回滚全通过（D18-deepen-005）
- [ ] 灰度与回滚阈值明确（D18-deepen-005）
- [ ] 发布台账完整（D18-deepen-005）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D18-deepen-005）
- [ ] 关键握手/重连序列完整呈现（D18-deepen-005）
- [ ] 已保存 `openssl dgst -sha256 build/app.bin` 的原始输出、退出码与版本/日期（2026-12-16）（D18-deepen-005）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D18-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-deepen-005）

## 参考与互链（D18-deepen-005）

- 基础页：[r05-005-checklist-ota-release.md](r05-005-checklist-ota-release.md)
- 同模块关联：[r05-deepen-003-checklist-mqtt-tls-failure-postmortem.md](r05-deepen-003-checklist-mqtt-tls-failure-postmortem.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 引用来源与核验（D18-deepen-005）

以下来源用于「深化：抓包分析项目OTA 发布验收清单指南——自动化脚本与批处理」 口径核对（记录 D18-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-005）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-005）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-005）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-005）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-005）

---

**上一篇**：[专题：抓包与证据归档清单（CoAP/Thread）——弱网与并发压测](./r05-deepen-004-checklist-packet-capture-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[弱网/断网测试清单：AT/UART 实战——团队交接与知识沉淀](./r05-deepen-006-checklist-weaknet-test-handoff.md)
