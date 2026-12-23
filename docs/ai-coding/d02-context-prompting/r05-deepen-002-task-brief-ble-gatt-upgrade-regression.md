---
title: "深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归"
description: "版本升级回归：围绕「围绕BLE GATT/GAP 连接与通知的任务书五件套指南」补充 BLE GATT/GAP 连接与通知的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-002-task-brief-ble-gatt.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归

「深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-002）。本页按任务书五件套组织：验收命令为 `bluetoothctl`，通过标准为「写目标与完成定义（一条可执行验收命令）（补充：见「深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归」）。」，核验日期 2026-12-16；算例口径种子 2225 示例：帧长 73 B、CRC16=0xAB61、RSSI -65 dBm、退避 1 s、输入约 1145 token/输出约 425 token（示例单价折算 USD 0.000853）。

## 场景事实卡：深化：围绕BLE GATT/GAP…（D02-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D02-deepen-002 |
| 主题焦点 | 版本升级回归：围绕「围绕BLE GATT/GAP 连接与通知的任务书五件套指南」补充 BLE GATT/GAP 连接与通知的失败样例、裁剪前后 token 对比、反例与团队复用清单 · 记录 D02-deepen-002 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D02-deepen-002 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D02-deepen-002 |
| 主验证命令 | `bluetoothctl` · 记录 D02-deepen-002 |
| 验收指标 | 写目标与完成定义（一条可执行验收命令）。· 记录 D02-deepen-002 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D02-deepen-002 |

## 协议字段与现象速查：深化：围绕BLE GATT/GAP…（D02-deepen-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D02-deepen-002） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2225 示例：帧长 73 B、CRC16=0xAB61、RSSI -65 dBm、退避 1 s、输入约 1145 token/输出约 425 token（示例单价折算 USD 0.000853） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-002 的版本、链接与复查周期 |

## 10 条具体事实（D02-deepen-002）

- **事实 1：** 任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-deepen-002）
- **事实 2：** 目标必须写成可验证结果（测试通过/日志无错误/时延达标），禁止写「优化一下」这类不可验收目标。（D02-deepen-002）
- **事实 3：** 输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-deepen-002）
- **事实 4：** 事实参数写清单位、位宽、协议版本与来源章节，例如 MQTT 3.1.1 Keep Alive 60 s、2.4 GHz 信道 6。（D02-deepen-002）
- **事实 5：** 边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-deepen-002）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D02-deepen-002）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D02-deepen-002）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D02-deepen-002）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D02-deepen-002）
- **事实 10：** 种子 2225 示例：帧长 73 B、CRC16=0xAB61、RSSI -65 dBm、退避 1 s、输入约 1145 token/输出约 425 token（示例单价折算 USD 0.000853）（D02-deepen-002）

## 场景说明与限制条件：深化：围绕BLE GATT/GAP…（D02-deepen-002）

面向 BLE GATT/GAP 连接与通知的「深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归」（D02-deepen-002）：先列任务书五件套的输入/输出与判定阈值，再运行 `bluetoothctl` 对照结果（补充：见「深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归」）。（记录 S2225-2805/1） 把正常与异常现象都转为可判定条目，并保存到 BLE GATT/GAP 连接与通知的证据目录；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节。（记录 S2225-2805/2）

围绕 D02-deepen-002，GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F；该条对应记录编号 S2225-2805。本页证据要求写明：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流，并据此记录 S2225-2805。具体到 D02-deepen-002：典型故障现象：写特征返回 ATT 0x0D。

针对任务书五件套的落地：典型故障现象：notify 不触发或丢包；把 D02-deepen-002 的判定结果写入 S2225-2805。执行任务书五件套时注意：日志样例：W (15320) bt: supervision timeout, reason=0x08；最终由 D02-deepen-002 的清单核验（S2225-2805）。本页 S2225-2805 复算样例：0xAB61（CRC16）、73 B 载荷、-65 dBm、1 s、1145/425 token、USD 0.000853，记录于 D02-deepen-002（补充：见「深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归」）。

关键参数包括 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，寄存器/协议字段涉及 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归」）。（记录 S2225-2805/3） 完成后把本页 D02-deepen-002 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S2225-2805/4）

现场核对项（D02-deepen-002）：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改，同时保留 S2225-2805 的原始输出。在执行记录中补充：CCCD 没有写入或写入了错误句柄，并由 D02-deepen-002 的验收清单核对（S2225-2805）。检查 D02-deepen-002 时不要漏掉：写目标与完成定义（一条可执行验收命令）；把它对应到编号 S2225-2805 的命令输出。本页 S2225-2805 复算样例：0xAB61（CRC16）、73 B 载荷、-65 dBm、1 s、1145/425 token、USD 0.000853，记录于 D02-deepen-002（补充：见「深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归」）。

面向 BLE GATT/GAP 连接与通知的「深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归」（D02-deepen-002）：先列任务书五件套的输入/输出与判定阈值，再运行 `bluetoothctl` 对照结果（补充：见「深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归」）。（记录 S2225-2805/5） 记录 D02-deepen-002/S2225-2805 的示例参数：73 B 帧、0xAB61 校验、-65 dBm、1 s 退避、1145/425 token（USD 0.000853）。遗留项须写清影响范围、临时绕过方式与到期复查日；D02-deepen-002 记录不得只留结论。（记录 S2225-2805/6）

复核清单第 D02-deepen-002 项：写清允许修改范围与验收/回滚标准（编号 S2225-2805）。从风险控制角度，目标必须写成可验证结果（测试通过/日志无错误/时延达标），禁止写「优化一下」这类不可验收目标。（D02-deepen-002）；在 D02-deepen-002 中把它写成失败注入或回归用例（S2225-2805）。复核清单第 D02-deepen-002 项：事实参数写清单位、位宽、协议版本与来源章节，例如 MQTT 3.1.1 Keep Alive 60 s、2.4 GHz 信道 6。（D02-deepen-002）（编号 S2225-2805）。

## 操作要点（8 条）（D02-deepen-002）

1. **范围与完成定义。** 「深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归」的第一约束是边界：对象 BLE GATT/GAP 连接与通知，方法任务书五件套，禁止把示例值当实测，任何范围外优化另立任务。记录 D02-deepen-002：对象 BLE GATT/GAP 连接与通知，方法任务书五件套，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 把 Bluetooth SIG 规范页的适用版本、章节与本地 `bluetoothctl` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 task-brief-ble-gatt-upgrade-regression，来源锚点 Bluetooth SIG 规范页，算例/预算种子 2225 示例：帧长 73 B、CRC16=0xAB61、RSSI -65 dBm、退避 1 s、输入约 1145 token/输出约 425 token（示例单价折算 USD 0.000853）。
3. **事实参数与口径。** 参数与寄存器以 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 为准，写清单位、位宽与条件（如 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节）；涉及写 1 清除/只读位需回读确认。核验口径 D02-deepen-002：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `bluetoothctl` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D02-deepen-002：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D02-deepen-002）：写目标与完成定义（一条可执行验收命令）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；次级风险：连接参数与手机策略不兼容导致监督超时。两者都应写成反例/失败注入并加入回归集。反例记录（D02-deepen-002）：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；次级风险连接参数与手机策略不兼容导致监督超时。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2225 示例：帧长 73 B、CRC16=0xAB61、RSSI -65 dBm、退避 1 s、输入约 1145 token/输出约 425 token（示例单价折算 USD 0.000853） 记录。边界记录（D02-deepen-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D02-deepen-002）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D02-deepen-002）

以下命令按 BLE GATT/GAP 连接与通知与任务书五件套的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-002）（补充：见「深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2225 示例：帧长 73 B、CRC16=0xAB61、RSSI -65 dBm、退避 1 s、输入约 1145 token/输出约 425 token（示例单价折算 USD 0.000853）
sha256sum evidence_D02-deepen-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-002）

```yaml
task_id: D02-deepen-002
objective: "深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归"
domain: "ble-gatt"
method: "任务书五件套"
params: "ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "连接保持 10 min 无断开"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 判定矩阵与证据（D02-deepen-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：围绕BLE GATT/GAP…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：围绕BLE GATT/GAP…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：围绕BLE GATT/GAP…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：围绕BLE GATT/GAP…」核对：写目标与完成定义（一条可执行验收命令）。| 是否满足「写目标与完成定义（一条可执行验收命令）。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D02-deepen-002） |
| 检查维度 5 | 「深化：围绕BLE GATT/GAP…」核对：列出输入证据路径与版本。| 是否满足「列出输入证据路径与版本。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D02-deepen-002） |

## token/重试预算表（D02-deepen-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1145 token / 输出约 425 token | 按示例单价折算 USD 0.000853；种子 2225 示例：帧长 73 B、CRC16=0xAB61、RSSI -65 dBm、退避 1 s、输入约 1145 token/输出约 425 token（示例单价折算 USD 0.000853） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -65 dBm，帧长 73 B，CRC16=0xAB61 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D02-deepen-002）

- **误区 1：** 把「任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-002）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D02-deepen-002）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D02-deepen-002）。纠正：CCCD 没有写入或写入了错误句柄（记录 D02-deepen-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖连接参数与手机策略不兼容导致监督超时，必须保留失败输出与 diff（D02-deepen-002）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D02-deepen-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2225 示例：帧长 73 B、CRC16=0xAB61、RSSI -65 dBm、退避 1 s、输入约 1145 token/输出约 425 token（示例单价折算 USD 0.000853） 仅作口径说明，上板需仪器与环境记录（D02-deepen-002）。纠正：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改（记录 D02-deepen-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-002）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D02-deepen-002）。

## 验收核对表（D02-deepen-002）

- [ ] 写目标与完成定义（一条可执行验收命令）。（D02-deepen-002）
- [ ] 列出输入证据路径与版本。（D02-deepen-002）
- [ ] 固定事实参数与来源，标注未知项。（D02-deepen-002）
- [ ] 写清允许修改范围与验收/回滚标准。（D02-deepen-002）
- [ ] 任务书含验收命令与禁止项（D02-deepen-002）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-002）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D02-deepen-002）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D02-deepen-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-002）

## 相关条目（D02-deepen-002）

- 基础页：[r05-002-task-brief-ble-gatt.md](r05-002-task-brief-ble-gatt.md)
- 同模块关联：[r05-deepen-014-few-shot-lwip-tcp-upgrade-regression.md](r05-deepen-014-few-shot-lwip-tcp-upgrade-regression.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与口径核对（D02-deepen-002）

以下来源用于「深化：围绕BLE GATT/GAP 连接与通知的任务书五件套指南…」 口径核对（记录 D02-deepen-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-002）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-002）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-002）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-002）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-002）

---

**上一篇**：[任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可](./r05-deepen-001-task-brief-wifi-provision-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单——跨工](./r05-deepen-003-task-brief-mqtt-tls-cross-tool.md)
