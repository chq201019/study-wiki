---
title: "结构化输出 Schema——面向BLE GATT的上下文与提示设计"
description: "结构化输出 Schema在 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4）场景的落地：任务书/上下文分层、模板…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 结构化输出 Schema——面向BLE GATT的上下文与提示设计

「结构化输出 Schema——面向BLE GATT的上下文与提示设计」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-new-017）。本页按结构化输出 Schema 组织：验收命令为 `bluetoothctl`，通过标准为「定义最少字段的 schema 与枚举（补充：见「结构化输出 Schema——面向BLE GATT的上下文与提示设计」）。」，核验日期 2026-12-16；算例口径种子 3667 示例：帧长 75 B、CRC16=0x2263、RSSI -77 dBm、退避 4 s、输入约 1187 token/输出约 427 token（示例单价折算 USD 0.000868）。

## 本页信息卡：结构化输出 Schema——面向BLE…（D02-new-017）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D02-new-017 |
| 主题焦点 | 结构化输出 Schema在 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 +… · 记录 D02-new-017 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D02-new-017 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D02-new-017 |
| 主验证命令 | `bluetoothctl` · 记录 D02-new-017 |
| 验收指标 | 定义最少字段的 schema 与枚举。· 记录 D02-new-017 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D02-new-017 |

## 故障现象与参数对照：结构化输出 Schema——面向BLE…（D02-new-017）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D02-new-017） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3667 示例：帧长 75 B、CRC16=0x2263、RSSI -77 dBm、退避 4 s、输入约 1187 token/输出约 427 token（示例单价折算 USD 0.000868） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-new-017 的版本、链接与复查周期 |

## 事实与参数记录（D02-new-017）

- **事实 1：** 优先用 JSON Schema（type/properties/required/additionalProperties:false）或严格表格模板约束输出。（D02-new-017）
- **事实 2：** JSON 必须可被 json.loads 解析（RFC 8259），不要输出注释、尾随逗号或 Markdown 代码围栏夹带解释。（D02-new-017）
- **事实 3：** 枚举值用固定集合（如 PASS/FAIL/NEED_INFO），数字字段声明单位与范围（如 rssi_dbm: -127..0）。（D02-new-017）
- **事实 4：** 要求模型在字段中给出证据引用（文件:行号、命令输出、手册章节），无证据时填 NEED_INFO 而非猜测。（D02-new-017）
- **事实 5：** 解析失败时把校验错误信息回传模型修复，最多重试 2 次，仍失败则人工介入。（D02-new-017）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D02-new-017）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D02-new-017）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D02-new-017）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D02-new-017）
- **事实 10：** 种子 3667 示例：帧长 75 B、CRC16=0x2263、RSSI -77 dBm、退避 4 s、输入约 1187 token/输出约 427 token（示例单价折算 USD 0.000868）（D02-new-017）

## 问题背景与适用边界：结构化输出 Schema——面向BLE…（D02-new-017）

阅读「结构化输出 Schema——面向BLE GATT的上下文与提示设计」（D02-new-017）前先确认 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，再按结构化输出 Schema 收集证据并运行 `bluetoothctl`。（记录 S3667-1391/1） 执行顺序采用单变量：先记录基线 `bluetoothctl`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S3667-1391/2）

对 D02-new-017 的验收而言，记录解析失败率并按错误类型迭代 schema；核对通过后登记 S3667-1391。现场核对项（D02-new-017）：JSON 必须可被 json.loads 解析（RFC 8259），不要输出注释、尾随逗号或 Markdown 代码围栏夹带解释。（D02-new-017），同时保留 S3667-1391 的原始输出。在 D02-new-017 的核查（编号 S3667-1391）中，要求模型在字段中给出证据引用（文件:行号、命令输出、手册章节），无证据时填 NEED_INFO 而非猜测。（D02-new-017）。

把上述事实落到 BLE GATT/GAP 连接与通知场景：解析失败时把校验错误信息回传模型修复，最多重试 2 次，仍失败则人工介入。（D02-new-017），最终以 `bluetoothctl` 输出复核（D02-new-017 / S3667-1391）。在执行记录中补充：BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持（补充：见「结构化输出 Schema——面向BLE GATT的上下文与提示设计」）。（D02-new-017），并由 D02-new-017 的验收清单核对（S3667-1391）。本页 S3667-1391 复算样例：0x2263（CRC16）、75 B 载荷、-77 dBm、4 s、1187/427 token、USD 0.000868，记录于 D02-new-017。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Bluetooth SIG 规范页的版本与访问日期（补充：见「结构化输出 Schema——面向BLE GATT的上下文与提示设计」）。（记录 S3667-1391/3） 本页 D02-new-017 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3667-1391/4）

在 D02-new-017 的核查（编号 S3667-1391）中，连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D02-new-017）。结合结构化输出 Schema，ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；若与预期不符，按 S3667-1391 回到原始证据定位（D02-new-017）。记录 D02-new-017 的关键前提：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）；对应 S3667-1391 的证据文件。记录 D02-new-017/S3667-1391 的示例参数：75 B 帧、0x2263 校验、-77 dBm、4 s 退避、1187/427 token（USD 0.000868）。

本页 D02-new-017 的讨论边界限定在 BLE GATT/GAP 连接与通知：不做无关 refactor，只围绕结构化输出 Schema 收集可验证证据，种子 3667 示例：帧长 75 B、CRC16=0x2263、RSSI -77 dBm、退避 4 s、输入约 1187 token/输出约 427 token（示例单价折算 USD 0.000868）。（记录 S3667-1391/5） 本页 D02-new-017 的种子算例（S3667-1391）：帧长 75 B、CRC16=0x2263、RSSI -77 dBm、退避 4 s、输入约 1187 token/输出约 427 token（USD 0.000868）。遗留项须写清影响范围、临时绕过方式与到期复查日；D02-new-017 记录不得只留结论。（记录 S3667-1391/6）

现场记录要点：典型故障现象：连接后约 30 s 断开；填写时附上 D02-new-017 与编号 S3667-1391。从风险控制角度，典型故障现象：notify 不触发或丢包；在 D02-new-017 中把它写成失败注入或回归用例（S3667-1391）。现场核对项（D02-new-017）：日志样例：W (15320) bt: supervision timeout, reason=0x08，同时保留 S3667-1391 的原始输出。

## 实践要点速览（8 条）（D02-new-017）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `bluetoothctl` 的退出码/摘要，再决定是否修改配置或代码。记录 D02-new-017：对象 BLE GATT/GAP 连接与通知，方法结构化输出 Schema，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 structured-output-ble-gatt，来源锚点 Bluetooth SIG 规范页，算例/预算种子 3667 示例：帧长 75 B、CRC16=0x2263、RSSI -77 dBm、退避 4 s、输入约 1187 token/输出约 427 token（示例单价折算 USD 0.000868）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3667 示例：帧长 75 B、CRC16=0x2263、RSSI -77 dBm、退避 4 s、输入约 1187 token/输出约 427 token（示例单价折算 USD 0.000868） 仅用于说明计算口径。核验口径 D02-new-017：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `bluetoothctl` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D02-new-017：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖定义最少字段的 schema 与枚举。与异常路径；保留 `bluetoothctl` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D02-new-017）：定义最少字段的 schema 与枚举。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D02-new-017）：schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置；次级风险连接参数与手机策略不兼容导致监督超时。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D02-new-017）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D02-new-017）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 可执行示例与模板（D02-new-017）

以下命令按 BLE GATT/GAP 连接与通知与结构化输出 Schema 的路径改写后执行，输出与版本需保存到证据目录（记录 D02-new-017）（补充：见「结构化输出 Schema——面向BLE GATT的上下文与提示设计」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 3667 示例：帧长 75 B、CRC16=0x2263、RSSI -77 dBm、退避 4 s、输入约 1187 token/输出约 427 token（示例单价折算 USD 0.000868）
sha256sum evidence_D02-new-017.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-new-017）

```yaml
task_id: D02-new-017
objective: "结构化输出 Schema——面向BLE GATT的上下文与提示设计"
domain: "ble-gatt"
method: "结构化输出 Schema"
params: "ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "连接保持 10 min 无断开"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 记录与判定表（D02-new-017）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「结构化输出 Schema——面向BLE…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「结构化输出 Schema——面向BLE…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「结构化输出 Schema——面向BLE…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「结构化输出 Schema——面向BLE…」核对：定义最少字段的 schema 与枚举。| 是否满足「定义最少字段的 schema 与枚举。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D02-new-017） |
| 检查维度 5 | 「结构化输出 Schema——面向BLE…」核对：给 1 个通过示例和 1 个校验失败示例。| 是否满足「给 1 个通过示例和 1 个校验失败示例。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D02-new-017） |

## 资源与成本口径（D02-new-017）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1187 token / 输出约 427 token | 按示例单价折算 USD 0.000868；种子 3667 示例：帧长 75 B、CRC16=0x2263、RSSI -77 dBm、退避 4 s、输入约 1187 token/输出约 427 token（示例单价折算 USD 0.000868） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -77 dBm，帧长 75 B，CRC16=0x2263 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-new-017 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D02-new-017）

- **误区 1：** 把「schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-new-017）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D02-new-017）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D02-new-017）。纠正：CCCD 没有写入或写入了错误句柄（记录 D02-new-017）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖连接参数与手机策略不兼容导致监督超时，必须保留失败输出与 diff（D02-new-017）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D02-new-017）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3667 示例：帧长 75 B、CRC16=0x2263、RSSI -77 dBm、退避 4 s、输入约 1187 token/输出约 427 token（示例单价折算 USD 0.000868） 仅作口径说明，上板需仪器与环境记录（D02-new-017）。纠正：schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置（记录 D02-new-017）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-new-017）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D02-new-017）。

## 签字前检查（D02-new-017）

- [ ] 定义最少字段的 schema 与枚举。（D02-new-017）
- [ ] 给 1 个通过示例和 1 个校验失败示例。（D02-new-017）
- [ ] 用 json.loads/ajv 校验输出并检查必填与范围。（D02-new-017）
- [ ] 记录解析失败率并按错误类型迭代 schema。（D02-new-017）
- [ ] 任务书含验收命令与禁止项（D02-new-017）
- [ ] 上下文先给路径/时间窗再看全文（D02-new-017）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D02-new-017）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D02-new-017）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-new-017）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-new-017）

## 关联阅读（D02-new-017）

- 配套深化页：[r05-deepen-017-structured-output-ble-gatt-weaknet-stress.md](r05-deepen-017-structured-output-ble-gatt-weaknet-stress.md)
- 同模块关联：[r05-015-few-shot-packet-capture.md](r05-015-few-shot-packet-capture.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与核验日期（D02-new-017）

以下来源用于「结构化输出 Schema——面向BLE GATT的上下文与提示设…」 口径核对（记录 D02-new-017），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-017）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-017）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-017）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-017）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-017）

---

**上一篇**：[Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema](./r05-016-structured-output-wifi-provision.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT 3.1.1/5 over TLS 联网与重连场景的结构化输出 Schema核对表](./r05-018-structured-output-mqtt-tls.md)
