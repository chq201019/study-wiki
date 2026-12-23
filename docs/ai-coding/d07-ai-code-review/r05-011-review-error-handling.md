---
title: "错误码/重试/降级审查：BLE GATT 实战"
description: "审查返回值检查、错误码映射、重试策略与降级行为；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4）给出可执行命令…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "ble-gatt", "topic/ble"]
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

# 错误码/重试/降级审查：BLE GATT 实战

「错误码/重试/降级审查：BLE GATT 实战」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-new-011）。本页按错误码/重试/降级审查组织：验收命令为 `grep -rnE 'recv\(|send\(|connect\(' src/ | head -40`，通过标准为「每个错误码有处理分支」，核验日期 2026-12-16；算例口径种子 8130 示例：帧长 98 B、CRC16=0xA722、RSSI -85 dBm、退避 1 s、输入约 1450 token/输出约 570 token（示例单价折算 USD 0.001119）。

## 对象、参数与验收锚点：错误码/重试/降级审查：BLE GATT…（D07-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D07-new-011 |
| 主题焦点 | 审查返回值检查、错误码映射、重试策略与降级行为；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6… · 记录 D07-new-011 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D07-new-011 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D07-new-011 |
| 主验证命令 | `grep -rnE 'recv\(\|send\(\|connect\(' src/ \| head -40` · 记录 D07-new-011 |
| 验收指标 | 每个错误码有处理分支 · 记录 D07-new-011 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D07-new-011 |

## 协议字段与现象速查：错误码/重试/降级审查：BLE GATT…（D07-new-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D07-new-011） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8130 示例：帧长 98 B、CRC16=0xA722、RSSI -85 dBm、退避 1 s、输入约 1450 token/输出约 570 token（示例单价折算 USD 0.001119） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-new-011 的版本、链接与复查周期 |

## 核验事实列表（D07-new-011）

- **事实 1：** 所有阻塞/异步 API 返回值必须检查（socket/connect/recv/send/TLS/OTA），禁止只判断 NULL。（D07-new-011）
- **事实 2：** 错误码映射统一：LwIP errno、MQTT CONNACK、CoAP code、AT ERROR 到内部枚举并带日志。（D07-new-011）
- **事实 3：** 重试区分可重试（超时/临时网络）与不可重试（认证失败/证书错误/参数非法），后者立即失败并告警。（D07-new-011）
- **事实 4：** 重试指数退避加抖动并设上限；幂等操作才可自动重试。（D07-new-011）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D07-new-011）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D07-new-011）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D07-new-011）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D07-new-011）
- **事实 9：** 审查返回值检查、错误码映射、重试策略与降级行为：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D07-new-011）
- **事实 10：** 种子 8130 示例：帧长 98 B、CRC16=0xA722、RSSI -85 dBm、退避 1 s、输入约 1450 token/输出约 570 token（示例单价折算 USD 0.001119）（D07-new-011）

## 场景拆解与适用边界：错误码/重试/降级审查：BLE GATT…（D07-new-011）

本页 D07-new-011 的讨论边界限定在 BLE GATT/GAP 连接与通知：不做无关 refactor，只围绕错误码/重试/降级审查收集可验证证据，种子 8130 示例：帧长 98 B、CRC16=0xA722、RSSI -85 dBm、退避 1 s、输入约 1450 token/输出约 570 token（示例单价折算 USD 0.001119）。（记录 S8130-2593/1） 风险前置检查：忽略 recv/send 返回值导致数据丢失；同时避免对认证失败无限重试。两项都要写成失败注入或回归用例（补充：见「错误码/重试/降级审查：BLE GATT 实战」）。（记录 S8130-2593/2）

围绕 D07-new-011，BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D07-new-011）；该条对应记录编号 S8130-2593（补充：见「错误码/重试/降级审查：BLE GATT 实战」）。围绕 D07-new-011，连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D07-new-011）；该条对应记录编号 S8130-2593（补充：见「错误码/重试/降级审查：BLE GATT 实战」）。具体到 D07-new-011：种子 8130 示例：帧长 98 B、CRC16=0xA722、RSSI -85 dBm、退避 1 s、输入约 1450 token/输出约 570 token（示例单价折算 USD 0.001119）（D07-new-011）。

从风险控制角度，ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；在 D07-new-011 中把它写成失败注入或回归用例（S8130-2593）。另一条可核验信息：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）；它决定 BLE GATT/GAP 连接与通知的排错顺序与回退点（D07-new-011 / S8130-2593）（补充：见「错误码/重试/降级审查：BLE GATT 实战」）。编号 S8130-2593（D07-new-011）的算例条件：CRC16=0xA722，帧长 98 B，信号 -85 dBm，重试退避 1 s，预算 1450+570 token（USD 0.001119）。

把正常与异常现象都转为可判定条目，并保存到 BLE GATT/GAP 连接与通知的证据目录；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节（补充：见「错误码/重试/降级审查：BLE GATT 实战」）。（记录 S8130-2593/3） 验收以「每个错误码有处理分支」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S8130-2593/4）

在 D07-new-011 的核查（编号 S8130-2593）中，典型故障现象：连接后约 30 s 断开。从 BLE GATT/GAP 连接与通知的观测点出发，典型故障现象：notify 不触发或丢包；D07-new-011 的复跑结果记入 S8130-2593。在 D07-new-011 的核查（编号 S8130-2593）中，日志样例：W (15320) bt: supervision timeout, reason=0x08。示例值核对行（D07-new-011 / S8130-2593）：98 B、CRC16=0xA722、-85 dBm、退避 1 s、token 1450/570、费用 USD 0.001119。

D07-new-011 记录的对象为 BLE GATT/GAP 连接与通知，主验证命令 `grep -rnE 'recv\(|send\(|connect\(' src/ | head -40`；本文用错误码/重试/降级审查组织事实、操作与反例，种子 8130 示例：帧长 98 B、CRC16=0xA722、RSSI -85 dBm、退避 1 s、输入约 1450 token/输出约 570 token（示例单价折算 USD 0.001119）。（记录 S8130-2593/5） 对 D07-new-011 的预算口径（S8130-2593）：输入 1450 token、输出 570 token、折算 USD 0.001119；伴随 0xA722/98 B/-85 dBm/1 s 的复算参数。最终交付包含：证据包、命令记录、种子 8130 示例：帧长 98 B、CRC16=0xA722、RSSI -85 dBm、退避 1 s、输入约 1450 token/输出约 570 token（示例单价折算 USD 0.001119） 的预算说明、风险清单与验收签字。（记录 S8130-2593/6）

复核清单第 D07-new-011 项：忽略 recv/send 返回值导致数据丢失（编号 S8130-2593）。面向 BLE GATT/GAP 连接与通知，故障恢复后自动回到正常态；若偏差超阈值，按 D07-new-011 的步骤回退（S8130-2593）。对 D07-new-011 的验收而言，注入 401/404/超时/解析失败/证书错误；核对通过后登记 S8130-2593。

## 关键结论与口径（8 条）（D07-new-011）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `grep -rnE 'recv\(|send\(|connect\(' src/ | head -40` 的退出码/摘要，再决定是否修改配置或代码。记录 D07-new-011：对象 BLE GATT/GAP 连接与通知，方法错误码/重试/降级审查，验收命令 `grep -rnE 'recv\(|send\(|connect\(' src/ | head -40`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 review-error-handling，来源锚点 Bluetooth SIG 规范页，算例/预算种子 8130 示例：帧长 98 B、CRC16=0xA722、RSSI -85 dBm、退避 1 s、输入约 1450 token/输出约 570 token（示例单价折算 USD 0.001119）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8130 示例：帧长 98 B、CRC16=0xA722、RSSI -85 dBm、退避 1 s、输入约 1450 token/输出约 570 token（示例单价折算 USD 0.001119） 仅用于说明计算口径。核验口径 D07-new-011：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D07-new-011：先执行 `grep -rnE 'recv\(|send\(|connect\(' src/ | head -40` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D07-new-011）：每个错误码有处理分支；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D07-new-011）：忽略 recv/send 返回值导致数据丢失；次级风险对认证失败无限重试。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 8130 示例：帧长 98 B、CRC16=0xA722、RSSI -85 dBm、退避 1 s、输入约 1450 token/输出约 570 token（示例单价折算 USD 0.001119） 记录。边界记录（D07-new-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D07-new-011）：下次重跑 `grep -rnE 'recv\(|send\(|connect\(' src/ | head -40`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D07-new-011）

以下命令按 BLE GATT/GAP 连接与通知与错误码/重试/降级审查的路径改写后执行，输出与版本需保存到证据目录（记录 D07-new-011）。

```bash
grep -rnE 'recv\(|send\(|connect\(' src/ | head -40
mqtt client CONNACK 日志与 broker ACL 日志对照
tc netem 注入临时故障验证重试与恢复
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 8130 示例：帧长 98 B、CRC16=0xA722、RSSI -85 dBm、退避 1 s、输入约 1450 token/输出约 570 token（示例单价折算 USD 0.001119）
sha256sum evidence_D07-new-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-new-011）

```json
{
  "topic": "review-error-handling",
  "domain": "ble-gatt",
  "steps": [
    "枚举所有外部调用并检查返回值处理。",
    "注入 401/404/超时/解析失败/证书错误。"
  ],
  "checks": [
    "每个错误码有处理分支",
    "不可重试错误立即失败并告警",
    "重试有退避和上限"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D07-new-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「错误码/重试/降级审查：BLE GATT …」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「错误码/重试/降级审查：BLE GATT …」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「错误码/重试/降级审查：BLE GATT …」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「错误码/重试/降级审查：BLE GATT …」核对：每个错误码有处理分支 | 是否满足「每个错误码有处理分支」 | 命令 `grep -rnE 'recv\(\|send\(\|connect\(' src/ \|… | 通过 / 需复核（D07-new-011） |
| 检查维度 5 | 「错误码/重试/降级审查：BLE GATT …」核对：不可重试错误立即失败并告警 | 是否满足「不可重试错误立即失败并告警」 | 命令 `grep -rnE 'recv\(\|send\(\|connect\(' src/ \|… | 通过 / 需复核（D07-new-011） |

## 成本与时间口径（D07-new-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1450 token / 输出约 570 token | 按示例单价折算 USD 0.001119；种子 8130 示例：帧长 98 B、CRC16=0xA722、RSSI -85 dBm、退避 1 s、输入约 1450 token/输出约 570 token（示例单价折算 USD 0.001119） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -85 dBm，帧长 98 B，CRC16=0xA722 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-new-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D07-new-011）

- **误区 1：** 把「忽略 recv/send 返回值导致数据丢失」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-new-011）。纠正：对认证失败无限重试（记录 D07-new-011）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D07-new-011）。纠正：重试无退避打垮服务端（记录 D07-new-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖对认证失败无限重试，必须保留失败输出与 diff（D07-new-011）。纠正：降级后无法自动恢复（记录 D07-new-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8130 示例：帧长 98 B、CRC16=0xA722、RSSI -85 dBm、退避 1 s、输入约 1450 token/输出约 570 token（示例单价折算 USD 0.001119） 仅作口径说明，上板需仪器与环境记录（D07-new-011）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D07-new-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-new-011）。纠正：CCCD 没有写入或写入了错误句柄（记录 D07-new-011）。

## 放行检查（D07-new-011）

- [ ] 每个错误码有处理分支（D07-new-011）
- [ ] 不可重试错误立即失败并告警（D07-new-011）
- [ ] 重试有退避和上限（D07-new-011）
- [ ] 故障恢复后自动回到正常态（D07-new-011）
- [ ] 连接保持 10 min 无断开（D07-new-011）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D07-new-011）
- [ ] 已保存 `grep -rnE 'recv\(|send\(|connect\(' src/ | head -40` 的原始输出、退出码与版本/日期（2026-12-16）（D07-new-011）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D07-new-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-new-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-new-011）

## 相关条目（D07-new-011）

- 同模块关联：[r05-005-review-tcp-framing.md](r05-005-review-tcp-framing.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 引用来源与核验（D07-new-011）

以下来源用于「错误码/重试/降级审查：BLE GATT 实战」 口径核对（记录 D07-new-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-011）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-011）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-011）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-011）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-011）

---

**上一篇**：[RTOS 网络崩溃项目联网状态机收敛与超时审查指南](./r05-010-review-state-machine.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LoRa/LoRaWAN 入网与距离排错场景下的网络边界测试覆盖审查](./r05-012-review-test-coverage.md)
