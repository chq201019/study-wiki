---
title: "深化：Wireshark/tcpdump 抓包与空口分析场景下的重试成本控制——版本升级回归"
description: "版本升级回归：围绕「Wireshark/tcpdump 抓包与空口分析场景下的重试成本控制」补充 Wireshark/tcpdump 抓包与空口分析场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d12", "成本与配额管理", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d12-cost-quota/r05-007-retry-cost-control.md"
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wireshark/tcpdump 抓包与空口分析场景下的重试成本控制——版本升级回归

「深化：Wireshark/tcpdump 抓包与空口分析场景下的重试成本控制——版本升级回归」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D12-deepen-007）。本页按版本升级回归组织：验收命令为 `grep -n 'retry\|backoff' src/client/*.py`，通过标准为「仅可重试错误重试」，核验日期 2026-12-16；算例口径种子 2827 示例：帧长 75 B、CRC16=0xD59B、RSSI -62 dBm、退避 4 s、输入约 347 token/输出约 547 token（示例单价折算 USD 0.00076）。

## 工程锚点表：深化：Wireshark/tcpdump…（D12-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D12-deepen-007 |
| 主题焦点 | 版本升级回归：围绕「Wireshark/tcpdump 抓包与空口分析场景下的重试成本控制」补充 Wireshark/tcpdump 抓包与空口分析场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D12-deepen-007 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D12-deepen-007 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D12-deepen-007 |
| 主验证命令 | `grep -n 'retry\\|backoff' src/client/*.py` · 记录 D12-deepen-007 |
| 验收指标 | 仅可重试错误重试 · 记录 D12-deepen-007 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D12-deepen-007 |

## 协议参数与错误码速查：深化：Wireshark/tcpdump…（D12-deepen-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D12-deepen-007） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2827 示例：帧长 75 B、CRC16=0xD59B、RSSI -62 dBm、退避 4 s、输入约 347 token/输出约 547 token（示例单价折算 USD 0.00076） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D12-deepen-007 的版本、链接与复查周期 |

## 可核验事实（10 条）（D12-deepen-007）

- **事实 1：** 仅对可重试错误（429/5xx/超时）重试，参数错误/鉴权失败立即失败。（D12-deepen-007）
- **事实 2：** 指数退避+抖动，最多 3 次，且总耗时/费用设上限。（D12-deepen-007）
- **事实 3：** 流式输出中途失败不盲目重发长上下文，先保存已生成部分并评估。（D12-deepen-007）
- **事实 4：** 统计重试率与重试成本占比，作为工具/提示质量指标。（D12-deepen-007）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D12-deepen-007）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D12-deepen-007）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D12-deepen-007）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D12-deepen-007）
- **事实 9：** 限制模型/工具失败重试次数与退避，避免账单和延迟放大：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D12-deepen-007）
- **事实 10：** 种子 2827 示例：帧长 75 B、CRC16=0xD59B、RSSI -62 dBm、退避 4 s、输入约 347 token/输出约 547 token（示例单价折算 USD 0.00076）（D12-deepen-007）

## 工程场景与边界条件：深化：Wireshark/tcpdump…（D12-deepen-007）

对「深化：Wireshark/tcpdump 抓包与空口分析场景下的重试成本控制——版本升级回归」而言（D12-deepen-007），最省时间的顺序是先核对 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，再按版本升级回归执行并保留 `grep -n 'retry\|backoff' src/client/*.py` 的原始输出。（记录 S2827-8438/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S2827-8438/2）

工作底稿里应保留这一条：日志样例：tshark: 1234 packets captured（D12-deepen-007 / S2827-8438）。对 D12-deepen-007 的验收而言，固定 1 s 重试打爆限流；核对通过后登记 S2827-8438。对 D12-deepen-007 的验收而言，注入 429/超时验证退避与止损；核对通过后登记 S2827-8438。

面向 Wireshark/tcpdump 抓包与空口分析的交叉验证：仅对可重试错误（429/5xx/超时）重试，参数错误/鉴权失败立即失败。（D12-deepen-007），与 S2827-8438 对应的日志/抓包时间窗一并归档（D12-deepen-007）。执行版本升级回归时注意：流式输出中途失败不盲目重发长上下文，先保存已生成部分并评估。（D12-deepen-007）；最终由 D12-deepen-007 的清单核验（S2827-8438）。示例值核对行（D12-deepen-007 / S2827-8438）：75 B、CRC16=0xD59B、-62 dBm、退避 4 s、token 347/547、费用 USD 0.00076。

如果 tcpdump 手册页的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：Wireshark/tcpdump 抓包与空口分析场景下的重试成本控制——版本升级回归」）。（记录 S2827-8438/3） 本页 D12-deepen-007 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S2827-8438/4）

检查 D12-deepen-007 时不要漏掉：tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D12-deepen-007）；把它对应到编号 S2827-8438 的命令输出。在执行记录中补充：802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D12-deepen-007），并由 D12-deepen-007 的验收清单核对（S2827-8438）。现场记录要点：限制模型/工具失败重试次数与退避，避免账单和延迟放大：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D12-deepen-007）；填写时附上 D12-deepen-007 与编号 S2827-8438。编号 S2827-8438（D12-deepen-007）的算例条件：CRC16=0xD59B，帧长 75 B，信号 -62 dBm，重试退避 4 s，预算 347+547 token（USD 0.00076）。

「深化：Wireshark/tcpdump 抓包与空口分析场景下的重试成本控制——版本升级回归」是 D12-deepen-007 的核心记录：对象 Wireshark/tcpdump 抓包与空口分析，方法版本升级回归，所有数值均标注来源/测试条件，种子 2827 示例：帧长 75 B、CRC16=0xD59B、RSSI -62 dBm、退避 4 s、输入约 347 token/输出约 547 token（示例单价折算 USD 0.00076）。（记录 S2827-8438/5） 本页 S2827-8438 复算样例：0xD59B（CRC16）、75 B 载荷、-62 dBm、4 s、347/547 token、USD 0.00076，记录于 D12-deepen-007。验收以「仅可重试错误重试」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S2827-8438/6）

把以下内容写入 D12-deepen-007 的复现记录：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式（S2827-8438）。结合 Wireshark/tcpdump 抓包与空口分析的现场条件，抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s；在 D12-deepen-007 中以 `grep -n 'retry\|backoff' src/client/*.py` 复验并登记 S2827-8438。复核 D12-deepen-007 时逐字确认：典型故障现象：抓不到目标流量（接口/过滤/加密）（S2827-8438）。

## 操作要点（8 条）（D12-deepen-007）

1. **范围与完成定义。** 处理「深化：Wireshark/tcpdump 抓包与空口分析场景下的重试成本控制——版本升级回归」时先固定完成定义：以 `grep -n 'retry\|backoff' src/client/*.py` 复跑并满足「仅可重试错误重试」，改动范围限定在 Wireshark/tcpdump 抓包与空口分析，不顺手修改无关模块。记录 D12-deepen-007：对象 Wireshark/tcpdump 抓包与空口分析，方法版本升级回归，验收命令 `grep -n 'retry\|backoff' src/client/*.py`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 retry-cost-control-upgrade-regression，来源锚点 tcpdump 手册页，算例/预算种子 2827 示例：帧长 75 B、CRC16=0xD59B、RSSI -62 dBm、退避 4 s、输入约 347 token/输出约 547 token（示例单价折算 USD 0.00076）。
3. **事实参数与口径。** 参数与寄存器以 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8… 为准，写清单位、位宽与条件（如 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…）；涉及写 1 清除/只读位需回读确认。核验口径 D12-deepen-007：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `grep -n 'retry\|backoff' src/client/*.py` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D12-deepen-007：先执行 `grep -n 'retry\|backoff' src/client/*.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D12-deepen-007）：仅可重试错误重试；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：对 4xx 鉴权错误无限重试；次级风险：固定 1 s 重试打爆限流。两者都应写成反例/失败注入并加入回归集。反例记录（D12-deepen-007）：对 4xx 鉴权错误无限重试；次级风险固定 1 s 重试打爆限流。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D12-deepen-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D12-deepen-007）：下次重跑 `grep -n 'retry\|backoff' src/client/*.py`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D12-deepen-007）

以下命令按 Wireshark/tcpdump 抓包与空口分析与版本升级回归的路径改写后执行，输出与版本需保存到证据目录（记录 D12-deepen-007）（补充：见「深化：Wireshark/tcpdump 抓包与空口分析场景下的重试成本控制——版本升级回归」）。

```bash
grep -n 'retry\|backoff' src/client/*.py
python3 tools/retry_stats.py --log requests.log
pytest tests/test_retry_policy.py -q
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 2827 示例：帧长 75 B、CRC16=0xD59B、RSSI -62 dBm、退避 4 s、输入约 347 token/输出约 547 token（示例单价折算 USD 0.00076）
sha256sum evidence_D12-deepen-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D12-deepen-007）

```json
{
  "topic": "retry-cost-control",
  "domain": "packet-capture",
  "steps": [
    "统计当前重试率与失败类型。",
    "配置重试策略与上限。"
  ],
  "checks": [
    "仅可重试错误重试",
    "退避与总上限生效",
    "重试成本纳入看板"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D12-deepen-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wireshark/tcpdump…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「深化：Wireshark/tcpdump…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「深化：Wireshark/tcpdump…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「深化：Wireshark/tcpdump…」核对：仅可重试错误重试 | 是否满足「仅可重试错误重试」 | 命令 `grep -n 'retry\\|backoff' src/client/*.py` 输出… | 通过 / 需复核（D12-deepen-007） |
| 检查维度 5 | 「深化：Wireshark/tcpdump…」核对：退避与总上限生效 | 是否满足「退避与总上限生效」 | 命令 `grep -n 'retry\\|backoff' src/client/*.py` 输出… | 通过 / 需复核（D12-deepen-007） |

## 预算、重试与时间口径（D12-deepen-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 347 token / 输出约 547 token | 按示例单价折算 USD 0.00076；种子 2827 示例：帧长 75 B、CRC16=0xD59B、RSSI -62 dBm、退避 4 s、输入约 347 token/输出约 547 token（示例单价折算 USD 0.00076） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -62 dBm，帧长 75 B，CRC16=0xD59B | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D12-deepen-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D12-deepen-007）

- **误区 1：** 把「对 4xx 鉴权错误无限重试」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D12-deepen-007）。纠正：固定 1 s 重试打爆限流（记录 D12-deepen-007）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D12-deepen-007）。纠正：重试不计预算（记录 D12-deepen-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖固定 1 s 重试打爆限流，必须保留失败输出与 diff（D12-deepen-007）。纠正：长输出重复计费（记录 D12-deepen-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2827 示例：帧长 75 B、CRC16=0xD59B、RSSI -62 dBm、退避 4 s、输入约 347 token/输出约 547 token（示例单价折算 USD 0.00076） 仅作口径说明，上板需仪器与环境记录（D12-deepen-007）。纠正：未切换到 monitor mode 或信道不匹配（记录 D12-deepen-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D12-deepen-007）。纠正：过滤表达式把关键握手过滤掉（记录 D12-deepen-007）。

## 签字前检查（D12-deepen-007）

- [ ] 仅可重试错误重试（D12-deepen-007）
- [ ] 退避与总上限生效（D12-deepen-007）
- [ ] 重试成本纳入看板（D12-deepen-007）
- [ ] 重试率下降（D12-deepen-007）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D12-deepen-007）
- [ ] 关键握手/重连序列完整呈现（D12-deepen-007）
- [ ] 已保存 `grep -n 'retry\|backoff' src/client/*.py` 的原始输出、退出码与版本/日期（2026-12-16）（D12-deepen-007）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D12-deepen-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D12-deepen-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D12-deepen-007）

## 延伸阅读（D12-deepen-007）

- 基础页：[r05-007-retry-cost-control.md](r05-007-retry-cost-control.md)
- 同模块关联：[r05-deepen-006-quota-pool-team-audit-license.md](r05-deepen-006-quota-pool-team-audit-license.md)
- 跨模块阅读 D15：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)

## 引用来源与核验（D12-deepen-007）

以下来源用于「深化：Wireshark/tcpdump…」 口径核对（记录 D12-deepen-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：Wireshark/tcpdump 抓包与空口分析场景下的重试成本控制——版本升级回归」）。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-007）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-007）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-007）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-007）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-007）

---

**上一篇**：[团队配额池与分配：CoAP/Thread 实战——审计证据、合规与许可](./r05-deepen-006-quota-pool-team-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[模型路由降本——面向AT/UART的操作与验收——跨工具同任务对照](./r05-deepen-008-model-routing-cost-cross-tool.md)
