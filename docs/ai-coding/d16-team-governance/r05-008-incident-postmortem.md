---
title: "联网事故复盘——面向BLE GATT的操作与验收"
description: "对断网/OTA 失败/凭据泄露等事故做无责复盘与改进项跟踪；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "ble-gatt", "topic/ble"]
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

# 联网事故复盘——面向BLE GATT的操作与验收

「联网事故复盘——面向BLE GATT的操作与验收」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D16-new-008）。本页按联网事故复盘组织：验收命令为 `python3 tools/postmortem_check.py pm.md`，通过标准为「时间线/根因/改进项完整」，核验日期 2026-12-16；算例口径种子 6947 示例：帧长 115 B、CRC16=0x4E33、RSSI -57 dBm、退避 4 s、输入约 1667 token/输出约 347 token（示例单价折算 USD 0.000916）。

## 输入与约束锚点：联网事故复盘——面向BLE…（D16-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D16-new-008 |
| 主题焦点 | 对断网/OTA 失败/凭据泄露等事故做无责复盘与改进项跟踪；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 /… · 记录 D16-new-008 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D16-new-008 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D16-new-008 |
| 主验证命令 | `python3 tools/postmortem_check.py pm.md` · 记录 D16-new-008 |
| 验收指标 | 时间线/根因/改进项完整 · 记录 D16-new-008 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D16-new-008 |

## 故障现象与参数对照：联网事故复盘——面向BLE GATT的操作与…（D16-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D16-new-008） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6947 示例：帧长 115 B、CRC16=0x4E33、RSSI -57 dBm、退避 4 s、输入约 1667 token/输出约 347 token（示例单价折算 USD 0.000916） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D16-new-008 的版本、链接与复查周期 |

## 事实与参数记录（D16-new-008）

- **事实 1：** 复盘包含时间线、影响、根因、检测方式、恢复过程、改进项与负责人/截止日期。（D16-new-008）
- **事实 2：** 区分直接原因与系统性原因（测试缺口/监控缺失/流程问题）。（D16-new-008）
- **事实 3：** 改进项必须可验证并进入看板跟踪，逾期升级。（D16-new-008）
- **事实 4：** 涉及安全的按合规要求控制访问与披露。（D16-new-008）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D16-new-008）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D16-new-008）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D16-new-008）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D16-new-008）
- **事实 9：** 对断网/OTA 失败/凭据泄露等事故做无责复盘与改进项跟踪：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D16-new-008）
- **事实 10：** 种子 6947 示例：帧长 115 B、CRC16=0x4E33、RSSI -57 dBm、退避 4 s、输入约 1667 token/输出约 347 token（示例单价折算 USD 0.000916）（D16-new-008）

## 工程边界与上下文：联网事故复盘——面向BLE…（D16-new-008）

「联网事故复盘——面向BLE GATT的操作与验收」是 D16-new-008 的核心记录：对象 BLE GATT/GAP 连接与通知，方法联网事故复盘，所有数值均标注来源/测试条件，种子 6947 示例：帧长 115 B、CRC16=0x4E33、RSSI -57 dBm、退避 4 s、输入约 1667 token/输出约 347 token（示例单价折算 USD 0.000916）。（记录 S6947-3287/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S6947-3287/2）

对 D16-new-008 的验收而言，GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F；核对通过后登记 S6947-3287。具体到 D16-new-008：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流。复核 D16-new-008 时逐字确认：典型故障现象：写特征返回 ATT 0x0D（S6947-3287）。

从风险控制角度，典型故障现象：notify 不触发或丢包；在 D16-new-008 中把它写成失败注入或回归用例（S6947-3287）。在 BLE GATT/GAP 连接与通知任务里，日志样例：W (15320) bt: supervision timeout, reason=0x08，随后用 D16-new-008/S6947-3287 的记录对照预期。记录 D16-new-008/S6947-3287 的示例参数：115 B 帧、0x4E33 校验、-57 dBm、4 s 退避、1667/347 token（USD 0.000916）。

执行顺序采用单变量：先记录基线 `python3 tools/postmortem_check.py pm.md`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「联网事故复盘——面向BLE GATT的操作与验收」）。（记录 S6947-3287/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S6947-3287/4）

围绕 D16-new-008，只有结论没有时间线/证据；该条对应记录编号 S6947-3287。结合联网事故复盘，事故后 48 h 内完成初稿；若与预期不符，按 S6947-3287 回到原始证据定位（D16-new-008）。将复盘包含时间线、影响、根因、检测方式、恢复过程、改进项与负责人/截止日期。（D16-new-008） 列为 D16-new-008 的必填证据（编号 S6947-3287）。对 D16-new-008 的预算口径（S6947-3287）：输入 1667 token、输出 347 token、折算 USD 0.000916；伴随 0x4E33/115 B/-57 dBm/4 s 的复算参数。

把「联网事故复盘——面向BLE GATT的操作与验收」当作一次可复跑的小工程（D16-new-008）：对象 BLE GATT/GAP 连接与通知，关键约束 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，并用联网事故复盘固定变量。（记录 S6947-3287/5） 本页 D16-new-008 的种子算例（S6947-3287）：帧长 115 B、CRC16=0x4E33、RSSI -57 dBm、退避 4 s、输入约 1667 token/输出约 347 token（USD 0.000916）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「联网事故复盘——面向BLE GATT的操作与验收」）。（记录 S6947-3287/6）

把以下内容写入 D16-new-008 的复现记录：改进项必须可验证并进入看板跟踪，逾期升级。（D16-new-008）（S6947-3287）。执行联网事故复盘时注意：ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D16-new-008）；最终由 D16-new-008 的清单核验（S6947-3287）。现场记录要点：CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要（补充：见「联网事故复盘——面向BLE GATT的操作与验收」）。（D16-new-008）；填写时附上 D16-new-008 与编号 S6947-3287。

## 方法要点（8 条）（D16-new-008）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/postmortem_check.py pm.md` 的退出码/摘要，再决定是否修改配置或代码。记录 D16-new-008：对象 BLE GATT/GAP 连接与通知，方法联网事故复盘，验收命令 `python3 tools/postmortem_check.py pm.md`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 incident-postmortem，来源锚点 Bluetooth SIG 规范页，算例/预算种子 6947 示例：帧长 115 B、CRC16=0x4E33、RSSI -57 dBm、退避 4 s、输入约 1667 token/输出约 347 token（示例单价折算 USD 0.000916）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D16-new-008：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/postmortem_check.py pm.md` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D16-new-008：先执行 `python3 tools/postmortem_check.py pm.md` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D16-new-008）：时间线/根因/改进项完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D16-new-008）：复盘变追责导致隐瞒信息；次级风险只有结论没有时间线/证据。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D16-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D16-new-008）：下次重跑 `python3 tools/postmortem_check.py pm.md`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D16-new-008）

以下命令按 BLE GATT/GAP 连接与通知与联网事故复盘的路径改写后执行，输出与版本需保存到证据目录（记录 D16-new-008）。

```bash
python3 tools/postmortem_check.py pm.md
grep -n 'Action\|负责人\|截止' pm.md
python3 tools/action_track.py list --overdue
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 6947 示例：帧长 115 B、CRC16=0x4E33、RSSI -57 dBm、退避 4 s、输入约 1667 token/输出约 347 token（示例单价折算 USD 0.000916）
sha256sum evidence_D16-new-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D16-new-008）

```json
{
  "topic": "incident-postmortem",
  "domain": "ble-gatt",
  "steps": [
    "事故后 48 h 内完成初稿。",
    "相关人评审补充时间线/证据。"
  ],
  "checks": [
    "时间线/根因/改进项完整",
    "改进项有主有期",
    "复查关闭"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D16-new-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「联网事故复盘——面向BLE GATT的操作与验收」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「联网事故复盘——面向BLE GATT的操作与验收」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「联网事故复盘——面向BLE GATT的操作与验收」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「联网事故复盘——面向BLE GATT的操作与验收」核对：时间线/根因/改进项完整 | 是否满足「时间线/根因/改进项完整」 | 命令 `python3 tools/postmortem_check.py pm.md` 输出… | 通过 / 需复核（D16-new-008） |
| 检查维度 5 | 「联网事故复盘——面向BLE GATT的操作与验收」核对：改进项有主有期 | 是否满足「改进项有主有期」 | 命令 `python3 tools/postmortem_check.py pm.md` 输出… | 通过 / 需复核（D16-new-008） |

## 预算、重试与时间口径（D16-new-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1667 token / 输出约 347 token | 按示例单价折算 USD 0.000916；种子 6947 示例：帧长 115 B、CRC16=0x4E33、RSSI -57 dBm、退避 4 s、输入约 1667 token/输出约 347 token（示例单价折算 USD 0.000916） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -57 dBm，帧长 115 B，CRC16=0x4E33 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D16-new-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D16-new-008）

- **误区 1：** 把「复盘变追责导致隐瞒信息」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D16-new-008）。纠正：只有结论没有时间线/证据（记录 D16-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D16-new-008）。纠正：改进项无负责人/期限（记录 D16-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖只有结论没有时间线/证据，必须保留失败输出与 diff（D16-new-008）。纠正：同类事故复发（记录 D16-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6947 示例：帧长 115 B、CRC16=0x4E33、RSSI -57 dBm、退避 4 s、输入约 1667 token/输出约 347 token（示例单价折算 USD 0.000916） 仅作口径说明，上板需仪器与环境记录（D16-new-008）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D16-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D16-new-008）。纠正：CCCD 没有写入或写入了错误句柄（记录 D16-new-008）。

## 验收核对表（D16-new-008）

- [ ] 时间线/根因/改进项完整（D16-new-008）
- [ ] 改进项有主有期（D16-new-008）
- [ ] 复查关闭（D16-new-008）
- [ ] 同类事故下降（D16-new-008）
- [ ] 连接保持 10 min 无断开（D16-new-008）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D16-new-008）
- [ ] 已保存 `python3 tools/postmortem_check.py pm.md` 的原始输出、退出码与版本/日期（2026-12-16）（D16-new-008）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D16-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D16-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D16-new-008）

## 相关页面（D16-new-008）

- 配套深化页：[r05-deepen-008-incident-postmortem-handoff.md](r05-deepen-008-incident-postmortem-handoff.md)
- 同模块关联：[r05-002-pcap-data-management.md](r05-002-pcap-data-management.md)
- 跨模块阅读 D19：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)

## 来源与访问日期（D16-new-008）

以下来源用于「联网事故复盘——面向BLE GATT的操作与验收」 口径核对（记录 D16-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-008）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-008）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-008）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-008）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-008）

---

**上一篇**：[联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享](./r05-007-knowledge-sharing.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：工具/供应商评估与采购（LoRaWAN）](./r05-009-vendor-evaluation.md)
