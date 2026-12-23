---
title: "深化：BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表」补充 BLE GATT/GAP 连接与通知的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-012-few-shot-ble-gatt.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表——团队席位、成本与退出迁移

「深化：BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-012）。本页按 Few-shot 与反例组织：验收命令为 `bluetoothctl`，通过标准为「挑 2–3 个覆盖主要分支的真实（脱敏）样例（补充：见「深化：BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表——团队席位、成本与退出迁移」）。」，核验日期 2026-12-16；算例口径种子 3195 示例：帧长 83 B、CRC16=0xC40B、RSSI -45 dBm、退避 1 s、输入约 715 token/输出约 435 token（示例单价折算 USD 0.000736）。

## 场景事实卡：深化：BLE GATT/GAP…（D02-deepen-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D02-deepen-012 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表」补充 BLE GATT/GAP 连接与通知的失败样例、裁剪前后 token 对比、反例与团队复用清单 · 记录 D02-deepen-012 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D02-deepen-012 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D02-deepen-012 |
| 主验证命令 | `bluetoothctl` · 记录 D02-deepen-012 |
| 验收指标 | 挑 2–3 个覆盖主要分支的真实（脱敏）样例。· 记录 D02-deepen-012 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D02-deepen-012 |

## 硬件/网络参数速查：深化：BLE GATT/GAP…（D02-deepen-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D02-deepen-012） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3195 示例：帧长 83 B、CRC16=0xC40B、RSSI -45 dBm、退避 1 s、输入约 715 token/输出约 435 token（示例单价折算 USD 0.000736） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-012 的版本、链接与复查周期 |

## 可核验事实清单（D02-deepen-012）

- **事实 1：** Few-shot 示例选 2–4 个高信息量样例即可，超过 5 个边际收益低且占用大量上下文。（D02-deepen-012）
- **事实 2：** 每个示例包含输入、期望输出与一句判定理由，格式必须与真实输出 schema 完全一致。（D02-deepen-012）
- **事实 3：** 反例（错误输出/日志）比正例更能约束模型避开常见错误，至少配 1 个反例。（D02-deepen-012）
- **事实 4：** 示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-deepen-012）
- **事实 5：** 示例顺序把最接近当前任务的放最后，并明确「按示例格式输出，不解释过程」。（D02-deepen-012）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D02-deepen-012）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D02-deepen-012）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D02-deepen-012）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D02-deepen-012）
- **事实 10：** 种子 3195 示例：帧长 83 B、CRC16=0xC40B、RSSI -45 dBm、退避 1 s、输入约 715 token/输出约 435 token（示例单价折算 USD 0.000736）（D02-deepen-012）

## 问题背景与适用边界：深化：BLE GATT/GAP…（D02-deepen-012）

页面 D02-deepen-012 以 BLE GATT/GAP 连接与通知为中心，不做范围外改动；主线 Few-shot 与反例，种子 3195 示例：帧长 83 B、CRC16=0xC40B、RSSI -45 dBm、退避 1 s、输入约 715 token/输出约 435 token（示例单价折算 USD 0.000736）。（记录 S3195-7569/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S3195-7569/2）

复核 D02-deepen-012 时逐字确认：示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-deepen-012）（S3195-7569）。把以下内容写入 D02-deepen-012 的复现记录：ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D02-deepen-012）（S3195-7569）。对 D02-deepen-012 的验收而言，CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D02-deepen-012）；核对通过后登记 S3195-7569。

面向 BLE GATT/GAP 连接与通知，连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D02-deepen-012）；若偏差超阈值，按 D02-deepen-012 的步骤回退（S3195-7569）。结合 Few-shot 与反例，ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；若与预期不符，按 S3195-7569 回到原始证据定位（D02-deepen-012）。本页 S3195-7569 复算样例：0xC40B（CRC16）、83 B 载荷、-45 dBm、1 s、715/435 token、USD 0.000736，记录于 D02-deepen-012。

若日志或抓包与预期不符，先复核 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 与版本信息，再调整假设（D02-deepen-012）（补充：见「深化：BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表——团队席位、成本与退出迁移」）。（记录 S3195-7569/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 BLE GATT/GAP 连接与通知故障先读本页清单避免重复踩坑。（记录 S3195-7569/4）

在 D02-deepen-012 的证据表中补一行：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）（编号 S3195-7569）。把上述事实落到 BLE GATT/GAP 连接与通知场景：典型故障现象：连接后约 30 s 断开，最终以 `bluetoothctl` 输出复核（D02-deepen-012 / S3195-7569）（补充：见「深化：BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表——团队席位、成本与退出迁移」）。复核清单第 D02-deepen-012 项：典型故障现象：notify 不触发或丢包（编号 S3195-7569）。记录 D02-deepen-012/S3195-7569 的示例参数：83 B 帧、0xC40B 校验、-45 dBm、1 s 退避、715/435 token（USD 0.000736）。

D02-deepen-012 记录的对象为 BLE GATT/GAP 连接与通知，主验证命令 `bluetoothctl`；本文用 Few-shot 与反例组织事实、操作与反例，种子 3195 示例：帧长 83 B、CRC16=0xC40B、RSSI -45 dBm、退避 1 s、输入约 715 token/输出约 435 token（示例单价折算 USD 0.000736）。（记录 S3195-7569/5） 记录 D02-deepen-012/S3195-7569 的示例参数：83 B 帧、0xC40B 校验、-45 dBm、1 s 退避、715/435 token（USD 0.000736）。本页算例/预算口径：种子 3195 示例：帧长 83 B、CRC16=0xC40B、RSSI -45 dBm、退避 1 s、输入约 715 token/输出约 435 token（示例单价折算 USD 0.000736）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S3195-7569/6）

在 D02-deepen-012 的核查（编号 S3195-7569）中，日志样例：W (15320) bt: supervision timeout, reason=0x08。结合 BLE GATT/GAP 连接与通知的现场条件，示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算；在 D02-deepen-012 中以 `bluetoothctl` 复验并登记 S3195-7569。对 D02-deepen-012 的验收而言，CCCD 没有写入或写入了错误句柄；核对通过后登记 S3195-7569。

## 方法要点（8 条）（D02-deepen-012）

1. **范围与完成定义。** 处理「深化：BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表——团队席位…」时先固定完成定义：以 `bluetoothctl` 复跑并满足「挑 2–3 个覆盖主要分支的真实（脱敏）样例。」，改动范围限定在 BLE GATT/GAP 连接与通知，不顺手修改无关模块。记录 D02-deepen-012：对象 BLE GATT/GAP 连接与通知，方法 Few-shot 与反例，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 few-shot-ble-gatt-team-seat，来源锚点 Bluetooth SIG 规范页，算例/预算种子 3195 示例：帧长 83 B、CRC16=0xC40B、RSSI -45 dBm、退避 1 s、输入约 715 token/输出约 435 token（示例单价折算 USD 0.000736）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3195 示例：帧长 83 B、CRC16=0xC40B、RSSI -45 dBm、退避 1 s、输入约 715 token/输出约 435 token（示例单价折算 USD 0.000736） 仅用于说明计算口径。核验口径 D02-deepen-012：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D02-deepen-012：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖挑 2–3 个覆盖主要分支的真实（脱敏）样例。与异常路径；保留 `bluetoothctl` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D02-deepen-012）：挑 2–3 个覆盖主要分支的真实（脱敏）样例。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算；次级风险：连接参数与手机策略不兼容导致监督超时。两者都应写成反例/失败注入并加入回归集。反例记录（D02-deepen-012）：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算；次级风险连接参数与手机策略不兼容导致监督超时。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3195 示例：帧长 83 B、CRC16=0xC40B、RSSI -45 dBm、退避 1 s、输入约 715 token/输出约 435 token（示例单价折算 USD 0.000736） 记录。边界记录（D02-deepen-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D02-deepen-012）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D02-deepen-012）

以下命令按 BLE GATT/GAP 连接与通知与 Few-shot 与反例的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-012）（补充：见「深化：BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表——团队席位、成本与退出迁移」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 3195 示例：帧长 83 B、CRC16=0xC40B、RSSI -45 dBm、退避 1 s、输入约 715 token/输出约 435 token（示例单价折算 USD 0.000736）
sha256sum evidence_D02-deepen-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-012）

```yaml
task_id: D02-deepen-012
objective: "深化：BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表——团队席位、成本与退出迁移"
domain: "ble-gatt"
method: "Few-shot 与反例"
params: "ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "连接保持 10 min 无断开"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 判定矩阵与证据（D02-deepen-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT/GAP 连接与通知场景的Fe…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT/GAP 连接与通知场景的Fe…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT/GAP 连接与通知场景的Fe…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT/GAP 连接与通知场景的Fe…」核对：挑 2–3 个覆盖主要分支的真实（脱敏）样例。| 是否满足「挑 2–3 个覆盖主要分支的真实（脱敏）样例。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D02-deepen-012） |
| 检查维度 5 | 「深化：BLE GATT/GAP 连接与通知场景的Fe…」核对：构造 1 个典型错误输出反例并标注错因。| 是否满足「构造 1 个典型错误输出反例并标注错因。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D02-deepen-012） |

## 资源与成本口径（D02-deepen-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 715 token / 输出约 435 token | 按示例单价折算 USD 0.000736；种子 3195 示例：帧长 83 B、CRC16=0xC40B、RSSI -45 dBm、退避 1 s、输入约 715 token/输出约 435 token（示例单价折算 USD 0.000736） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -45 dBm，帧长 83 B，CRC16=0xC40B | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D02-deepen-012）

- **误区 1：** 把「示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-012）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D02-deepen-012）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D02-deepen-012）。纠正：CCCD 没有写入或写入了错误句柄（记录 D02-deepen-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖连接参数与手机策略不兼容导致监督超时，必须保留失败输出与 diff（D02-deepen-012）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D02-deepen-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3195 示例：帧长 83 B、CRC16=0xC40B、RSSI -45 dBm、退避 1 s、输入约 715 token/输出约 435 token（示例单价折算 USD 0.000736） 仅作口径说明，上板需仪器与环境记录（D02-deepen-012）。纠正：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算（记录 D02-deepen-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-012）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D02-deepen-012）。

## 核对清单（D02-deepen-012）

- [ ] 挑 2–3 个覆盖主要分支的真实（脱敏）样例。（D02-deepen-012）
- [ ] 构造 1 个典型错误输出反例并标注错因。（D02-deepen-012）
- [ ] 统一输入输出格式与字段名。（D02-deepen-012）
- [ ] 在验收样例上测试格式遵循率与内容正确率。（D02-deepen-012）
- [ ] 任务书含验收命令与禁止项（D02-deepen-012）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-012）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D02-deepen-012）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D02-deepen-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-012）

## 参考与互链（D02-deepen-012）

- 基础页：[r05-012-few-shot-ble-gatt.md](r05-012-few-shot-ble-gatt.md)
- 同模块关联：[r05-deepen-019-structured-output-lwip-tcp-handoff.md](r05-deepen-019-structured-output-lwip-tcp-handoff.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与访问日期（D02-deepen-012）

以下来源用于「深化：BLE GATT/GAP 连接与通知场景的Few-shot…」 口径核对（记录 D02-deepen-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-012）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-012）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-012）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-012）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-012）

---

**上一篇**：[Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口](./r05-deepen-011-few-shot-wifi-provision-routing-context.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验](./r05-deepen-013-few-shot-mqtt-tls-audit-license.md)
