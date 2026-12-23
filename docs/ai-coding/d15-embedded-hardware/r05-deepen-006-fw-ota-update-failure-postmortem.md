---
title: "深化：固件 OTA 升级实现：抓包分析实战——失败案例复盘"
description: "失败案例复盘：围绕「固件 OTA 升级实现：抓包分析实战」补充 Wireshark/tcpdump 抓包与空口分析场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d15-embedded-hardware/r05-006-fw-ota-update.md"
manual_ref: "802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data"
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 固件 OTA 升级实现：抓包分析实战——失败案例复盘

「深化：固件 OTA 升级实现：抓包分析实战——失败案例复盘」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D15-deepen-006）。本页按失败案例复盘组织：验收命令为 `idf.py partition-table`，通过标准为「升级/回滚全流程通过」，核验日期 2026-12-16；算例口径种子 5757 示例：帧长 125 B、CRC16=0xA16D、RSSI -77 dBm、退避 4 s、输入约 477 token/输出约 597 token（示例单价折算 USD 0.000859）。

## 事实与参数锚点：深化：固件 OTA 升级实现：抓包分析…（D15-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D15-deepen-006 |
| 主题焦点 | 失败案例复盘：围绕「固件 OTA 升级实现：抓包分析实战」补充 Wireshark/tcpdump 抓包与空口分析场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D15-deepen-006 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D15-deepen-006 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D15-deepen-006 |
| 主验证命令 | `idf.py partition-table` · 记录 D15-deepen-006 |
| 验收指标 | 升级/回滚全流程通过 · 记录 D15-deepen-006 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D15-deepen-006 |

## 故障现象与参数对照：深化：固件 OTA 升级实现：抓包分析…（D15-deepen-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D15-deepen-006） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5757 示例：帧长 125 B、CRC16=0xA16D、RSSI -77 dBm、退避 4 s、输入约 477 token/输出约 597 token（示例单价折算 USD 0.000859） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D15-deepen-006 的版本、链接与复查周期 |

## 核验事实列表（D15-deepen-006）

- **事实 1：** 确认分区表 ota_0/ota_1/otadata 大小与偏移，镜像大小校验。（D15-deepen-006）
- **事实 2：** HTTPS 下载 + 分块写 flash + esp_ota_end 校验，最后 set_boot_partition。（D15-deepen-006）
- **事实 3：** 启用回滚并完成新固件自检后 mark_valid；失败上报并保留旧固件。（D15-deepen-006）
- **事实 4：** 断电/断网/坏包/错误签名注入验证可恢复。（D15-deepen-006）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D15-deepen-006）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D15-deepen-006）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D15-deepen-006）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D15-deepen-006）
- **事实 9：** 使用 esp_https_ota/自定义 OTA 实现下载、校验、切换启动分区与回滚：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D15-deepen-006）
- **事实 10：** 种子 5757 示例：帧长 125 B、CRC16=0xA16D、RSSI -77 dBm、退避 4 s、输入约 477 token/输出约 597 token（示例单价折算 USD 0.000859）（D15-deepen-006）

## 工程场景与边界条件：深化：固件 OTA 升级实现：抓包分析…（D15-deepen-006）

面向 Wireshark/tcpdump 抓包与空口分析的「深化：固件 OTA 升级实现：抓包分析实战——失败案例复盘」（D15-deepen-006）：先列失败案例复盘的输入/输出与判定阈值，再运行 `idf.py partition-table` 对照结果。（记录 S5757-8326/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S5757-8326/2）

对 D15-deepen-006 而言，检查分区表与 sdkconfig 回滚配置，这是后续判定与回归的依据（S5757-8326）。在 D15-deepen-006 的证据表中补一行：搭建本地 HTTPS OTA 服务器测试（编号 S5757-8326）。复核 D15-deepen-006 时逐字确认：HTTPS 下载 + 分块写 flash + esp_ota_end 校验，最后 set_boot_partition。（D15-deepen-006）（S5757-8326）。

面向 Wireshark/tcpdump 抓包与空口分析的交叉验证：启用回滚并完成新固件自检后 mark_valid；失败上报并保留旧固件。（D15-deepen-006），与 S5757-8326 对应的日志/抓包时间窗一并归档（D15-deepen-006）。把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件（补充：见「深化：固件 OTA 升级实现：抓包分析实战——失败案例复盘」）。（D15-deepen-006），最终以 `idf.py partition-table` 输出复核（D15-deepen-006 / S5757-8326）。记录 D15-deepen-006/S5757-8326 的示例参数：125 B 帧、0xA16D 校验、-77 dBm、4 s 退避、477/597 token（USD 0.000859）。

事实依据来自 tcpdump 手册页与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…（补充：见「深化：固件 OTA 升级实现：抓包分析实战——失败案例复盘」）。（记录 S5757-8326/3） 最终交付包含：证据包、命令记录、种子 5757 示例：帧长 125 B、CRC16=0xA16D、RSSI -77 dBm、退避 4 s、输入约 477 token/输出约 597 token（示例单价折算 USD 0.000859） 的预算说明、风险清单与验收签字。（记录 S5757-8326/4）

在 D15-deepen-006 的证据表中补一行：802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D15-deepen-006）（编号 S5757-8326）。另一条可核验信息：使用 esp_https_ota/自定义 OTA 实现下载、校验、切换启动分区与回滚：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D15-deepen-006）；它决定 Wireshark/tcpdump 抓包与空口分析的排错顺序与回退点（D15-deepen-006 / S5757-8326）。复核清单第 D15-deepen-006 项：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式（编号 S5757-8326）。示例值核对行（D15-deepen-006 / S5757-8326）：125 B、CRC16=0xA16D、-77 dBm、退避 4 s、token 477/597、费用 USD 0.000859。

对「深化：固件 OTA 升级实现：抓包分析实战——失败案例复盘」而言（D15-deepen-006），最省时间的顺序是先核对 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，再按失败案例复盘执行并保留 `idf.py partition-table` 的原始输出。（记录 S5757-8326/5） 编号 S5757-8326（D15-deepen-006）的算例条件：CRC16=0xA16D，帧长 125 B，信号 -77 dBm，重试退避 4 s，预算 477+597 token（USD 0.000859）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：固件 OTA 升级实现：抓包分析实战——失败案例复盘」）。（记录 S5757-8326/6）

记录 D15-deepen-006 的关键前提：抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s；对应 S5757-8326 的证据文件。从 Wireshark/tcpdump 抓包与空口分析的观测点出发，典型故障现象：抓不到目标流量（接口/过滤/加密）；D15-deepen-006 的复跑结果记入 S5757-8326。对 D15-deepen-006 而言，典型故障现象：pcap 丢包（ring buffer 不足），这是后续判定与回归的依据（S5757-8326）。

## 落地步骤要点（8 条）（D15-deepen-006）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py partition-table` 的退出码/摘要，再决定是否修改配置或代码。记录 D15-deepen-006：对象 Wireshark/tcpdump 抓包与空口分析，方法失败案例复盘，验收命令 `idf.py partition-table`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 tcpdump 手册页，噪声日志先裁剪并保留行号。本页输入标识 fw-ota-update-failure-postmortem，来源锚点 tcpdump 手册页，算例/预算种子 5757 示例：帧长 125 B、CRC16=0xA16D、RSSI -77 dBm、退避 4 s、输入约 477 token/输出约 597 token（示例单价折算 USD 0.000859）。
3. **事实参数与口径。** 引用官方来源 tcpdump 手册页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D15-deepen-006：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py partition-table` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D15-deepen-006：先执行 `idf.py partition-table` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D15-deepen-006）：升级/回滚全流程通过；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：未校验镜像哈希/签名；次级风险：未确认有效导致反复回滚。两者都应写成反例/失败注入并加入回归集。反例记录（D15-deepen-006）：未校验镜像哈希/签名；次级风险未确认有效导致反复回滚。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D15-deepen-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py partition-table` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D15-deepen-006）：下次重跑 `idf.py partition-table`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D15-deepen-006）

以下命令按 Wireshark/tcpdump 抓包与空口分析与失败案例复盘的路径改写后执行，输出与版本需保存到证据目录（记录 D15-deepen-006）。

```bash
idf.py partition-table
curl -I https://ota.example/fw.bin
idf.py -p /dev/ttyUSB0 monitor
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 5757 示例：帧长 125 B、CRC16=0xA16D、RSSI -77 dBm、退避 4 s、输入约 477 token/输出约 597 token（示例单价折算 USD 0.000859）
sha256sum evidence_D15-deepen-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D15-deepen-006）

```json
{
  "topic": "fw-ota-update",
  "domain": "packet-capture",
  "steps": [
    "检查分区表与 sdkconfig 回滚配置。",
    "生成 OTA 状态机与错误处理代码。"
  ],
  "checks": [
    "升级/回滚全流程通过",
    "断电注入可恢复",
    "坏签名被拒绝"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D15-deepen-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：固件 OTA 升级实现：抓包分析 …」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「深化：固件 OTA 升级实现：抓包分析 …」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「深化：固件 OTA 升级实现：抓包分析 …」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「深化：固件 OTA 升级实现：抓包分析 …」核对：升级/回滚全流程通过 | 是否满足「升级/回滚全流程通过」 | 命令 `idf.py partition-table` 输出/日志 | 通过 / 需复核（D15-deepen-006） |
| 检查维度 5 | 「深化：固件 OTA 升级实现：抓包分析 …」核对：断电注入可恢复 | 是否满足「断电注入可恢复」 | 命令 `idf.py partition-table` 输出/日志 | 通过 / 需复核（D15-deepen-006） |

## 预算、重试与时间口径（D15-deepen-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 477 token / 输出约 597 token | 按示例单价折算 USD 0.000859；种子 5757 示例：帧长 125 B、CRC16=0xA16D、RSSI -77 dBm、退避 4 s、输入约 477 token/输出约 597 token（示例单价折算 USD 0.000859） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -77 dBm，帧长 125 B，CRC16=0xA16D | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D15-deepen-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D15-deepen-006）

- **误区 1：** 把「未校验镜像哈希/签名」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D15-deepen-006）。纠正：未确认有效导致反复回滚（记录 D15-deepen-006）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D15-deepen-006）。纠正：下载无大小上限/断电损坏（记录 D15-deepen-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未确认有效导致反复回滚，必须保留失败输出与 diff（D15-deepen-006）。纠正：OTA 分区过小（记录 D15-deepen-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5757 示例：帧长 125 B、CRC16=0xA16D、RSSI -77 dBm、退避 4 s、输入约 477 token/输出约 597 token（示例单价折算 USD 0.000859） 仅作口径说明，上板需仪器与环境记录（D15-deepen-006）。纠正：未切换到 monitor mode 或信道不匹配（记录 D15-deepen-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D15-deepen-006）。纠正：过滤表达式把关键握手过滤掉（记录 D15-deepen-006）。

## 核对清单（D15-deepen-006）

- [ ] 升级/回滚全流程通过（D15-deepen-006）
- [ ] 断电注入可恢复（D15-deepen-006）
- [ ] 坏签名被拒绝（D15-deepen-006）
- [ ] 版本上报正确（D15-deepen-006）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D15-deepen-006）
- [ ] 关键握手/重连序列完整呈现（D15-deepen-006）
- [ ] 已保存 `idf.py partition-table` 的原始输出、退出码与版本/日期（2026-12-16）（D15-deepen-006）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D15-deepen-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D15-deepen-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D15-deepen-006）

## 相关页面（D15-deepen-006）

- 基础页：[r05-006-fw-ota-update.md](r05-006-fw-ota-update.md)
- 同模块关联：[r05-deepen-002-fw-ble-gatt-team-seat.md](r05-deepen-002-fw-ble-gatt-team-seat.md)
- 跨模块阅读 D18：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)

## 来源与口径核对（D15-deepen-006）

以下来源用于「深化：固件 OTA 升级实现：抓包分析 …」 口径核对（记录 D15-deepen-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）

---

**上一篇**：[r05-deepen-005-fw-http-client-cross-tool](./r05-deepen-005-fw-http-client-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r05-deepen-007-fw-tls-cert-weaknet-stress](./r05-deepen-007-fw-tls-cert-weaknet-stress.md)
