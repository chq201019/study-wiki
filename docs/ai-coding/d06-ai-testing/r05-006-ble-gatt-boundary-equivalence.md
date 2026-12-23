---
title: "BLE GATT/GAP 连接与通知边界值与等价类测试：测试设计"
description: "BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4）的边界值与等价类测试：测试边界、参数化用例、断言与验收命令（核验日期…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "ble-gatt", "topic/ble"]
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

# BLE GATT/GAP 连接与通知边界值与等价类测试：测试设计

「BLE GATT/GAP 连接与通知边界值与等价类测试：测试设计」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-new-006）。本页按边界值与等价类测试组织：验收命令为 `bluetoothctl`，通过标准为「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值（补充：见「BLE GATT/GAP 连接与通知边界值与等价类测试：测试设计」）。」，核验日期 2026-12-16；算例口径种子 6636 示例：帧长 44 B、CRC16=0x782C、RSSI -76 dBm、退避 2 s、输入约 1356 token/输出约 516 token（示例单价折算 USD 0.001026）。

## 本页信息卡：BLE GATT/GAP 连接与通知…（D06-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D06-new-006 |
| 主题焦点 | BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4）的边界值与等价类测试… · 记录 D06-new-006 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D06-new-006 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D06-new-006 |
| 主验证命令 | `bluetoothctl` · 记录 D06-new-006 |
| 验收指标 | 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。· 记录 D06-new-006 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D06-new-006 |

## 寄存器与命令速查：BLE GATT/GAP 连接与通知…（D06-new-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D06-new-006） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6636 示例：帧长 44 B、CRC16=0x782C、RSSI -76 dBm、退避 2 s、输入约 1356 token/输出约 516 token（示例单价折算 USD 0.001026） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-new-006 的版本、链接与复查周期 |

## 可核验事实（10 条）（D06-new-006）

- **事实 1：** 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-new-006）
- **事实 2：** 协议边界示例：MQTT Remaining Length 127/128/16383/16384 的 1/2/3 字节编码；ATT MTU 23 与 517。（D06-new-006）
- **事实 3：** 数值边界测试需包含 0、1、最大值、最大值+1、负数与类型上下界（int8/int16/uint32）。（D06-new-006）
- **事实 4：** 每个边界用例写明输入、期望输出/错误码与来源（规范条款或手册章节）。（D06-new-006）
- **事实 5：** 用参数化测试表驱动（pytest.mark.parametrize），失败信息打印具体参数与期望。（D06-new-006）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D06-new-006）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D06-new-006）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D06-new-006）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D06-new-006）
- **事实 10：** 种子 6636 示例：帧长 44 B、CRC16=0x782C、RSSI -76 dBm、退避 2 s、输入约 1356 token/输出约 516 token（示例单价折算 USD 0.001026）（D06-new-006）

## 对象拆解与边界：BLE GATT/GAP 连接与通知…（D06-new-006）

面向 BLE GATT/GAP 连接与通知的「BLE GATT/GAP 连接与通知边界值与等价类测试：测试设计」（D06-new-006）：先列边界值与等价类测试的输入/输出与判定阈值，再运行 `bluetoothctl` 对照结果。（记录 S6636-7777/1） 把正常与异常现象都转为可判定条目，并保存到 BLE GATT/GAP 连接与通知的证据目录；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节。（记录 S6636-7777/2）

在 D06-new-006 的证据表中补一行：数值边界测试需包含 0、1、最大值、最大值+1、负数与类型上下界（int8/int16/uint32）。（D06-new-006）（编号 S6636-7777）。对 D06-new-006 而言，用参数化测试表驱动（pytest.mark.parametrize），失败信息打印具体参数与期望。（D06-new-006），这是后续判定与回归的依据（S6636-7777）。围绕 D06-new-006，BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D06-new-006）；该条对应记录编号 S6636-7777。

针对边界值与等价类测试的落地：CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D06-new-006）；把 D06-new-006 的判定结果写入 S6636-7777。从风险控制角度，种子 6636 示例：帧长 44 B、CRC16=0x782C、RSSI -76 dBm、退避 2 s、输入约 1356 token/输出约 516 token（示例单价折算 USD 0.001026）（D06-new-006）；在 D06-new-006 中把它写成失败注入或回归用例（S6636-7777）。编号 S6636-7777（D06-new-006）的算例条件：CRC16=0x782C，帧长 44 B，信号 -76 dBm，重试退避 2 s，预算 1356+516 token（USD 0.001026）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Bluetooth SIG 规范页的版本与访问日期（补充：见「BLE GATT/GAP 连接与通知边界值与等价类测试：测试设计」）。（记录 S6636-7777/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S6636-7777/4）

具体到 D06-new-006：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F。另一条可核验信息：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流；它决定 BLE GATT/GAP 连接与通知的排错顺序与回退点（D06-new-006 / S6636-7777）（补充：见「BLE GATT/GAP 连接与通知边界值与等价类测试：测试设计」）。把以下内容写入 D06-new-006 的复现记录：典型故障现象：写特征返回 ATT 0x0D（S6636-7777）。记录 D06-new-006/S6636-7777 的示例参数：44 B 帧、0x782C 校验、-76 dBm、2 s 退避、1356/516 token（USD 0.001026）。

阅读「BLE GATT/GAP 连接与通知边界值与等价类测试：测试设计」（D06-new-006）前先确认 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，再按边界值与等价类测试收集证据并运行 `bluetoothctl`。（记录 S6636-7777/5） 记录 D06-new-006/S6636-7777 的示例参数：44 B 帧、0x782C 校验、-76 dBm、2 s 退避、1356/516 token（USD 0.001026）。完成后把本页 D06-new-006 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S6636-7777/6）

记录 D06-new-006 的关键前提：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms；对应 S6636-7777 的证据文件。针对边界值与等价类测试的落地：日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024；把 D06-new-006 的判定结果写入 S6636-7777。将连接参数与手机策略不兼容导致监督超时列为 D06-new-006 的必填证据（编号 S6636-7777）。

## 操作要点（8 条）（D06-new-006）

1. **范围与完成定义。** 处理「BLE GATT/GAP 连接与通知边界值与等价类测试：测试设计」时先固定完成定义：以 `bluetoothctl` 复跑并满足「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。」，改动范围限定在 BLE GATT/GAP 连接与通知，不顺手修改无关模块。记录 D06-new-006：对象 BLE GATT/GAP 连接与通知，方法边界值与等价类测试，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 把 Bluetooth SIG 规范页的适用版本、章节与本地 `bluetoothctl` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 ble-gatt-boundary-equivalence，来源锚点 Bluetooth SIG 规范页，算例/预算种子 6636 示例：帧长 44 B、CRC16=0x782C、RSSI -76 dBm、退避 2 s、输入约 1356 token/输出约 516 token（示例单价折算 USD 0.001026）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D06-new-006：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `bluetoothctl` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D06-new-006：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D06-new-006）：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：只测正常值不测最大/超长/非法；期望值照抄实现而非规范；次级风险：连接参数与手机策略不兼容导致监督超时。两者都应写成反例/失败注入并加入回归集。反例记录（D06-new-006）：只测正常值不测最大/超长/非法；期望值照抄实现而非规范；次级风险连接参数与手机策略不兼容导致监督超时。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 6636 示例：帧长 44 B、CRC16=0x782C、RSSI -76 dBm、退避 2 s、输入约 1356 token/输出约 516 token（示例单价折算 USD 0.001026） 记录。边界记录（D06-new-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `bluetoothctl` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D06-new-006）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D06-new-006）

以下命令按 BLE GATT/GAP 连接与通知与边界值与等价类测试的路径改写后执行，输出与版本需保存到证据目录（记录 D06-new-006）（补充：见「BLE GATT/GAP 连接与通知边界值与等价类测试：测试设计」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 6636 示例：帧长 44 B、CRC16=0x782C、RSSI -76 dBm、退避 2 s、输入约 1356 token/输出约 516 token（示例单价折算 USD 0.001026）
sha256sum evidence_D06-new-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-new-006）

```python
# 测试方法：边界值与等价类测试；对象：BLE GATT/GAP 连接与通知
CASES = [
    ("happy_path", "连接保持 10 min 无断开", True),
    ("boundary_max", "ATT 错误码在异常注入时稳定返回 0x0D", True),
    ("bad_input", "CCCD 使能后 100 次 notify 收到 ≥99 次", False),
    ("weak_net", "把 timeout 设为 100 ms 复现断连 → 可恢复", True),
]
for name, expected, ok in CASES:
    assert run_case(name) == ok, f"{name}: expected {expected}"
print(f"PASS {len(CASES)}/{len(CASES)}")
```

## 记录与判定表（D06-new-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「BLE GATT/GAP 连接与通知…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「BLE GATT/GAP 连接与通知…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「BLE GATT/GAP 连接与通知…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「BLE GATT/GAP 连接与通知…」核对：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节… | 是否满足「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值… | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D06-new-006） |
| 检查维度 5 | 「BLE GATT/GAP 连接与通知…」核对：协议边界示例：MQTT Remaining Length 127… | 是否满足「协议边界示例：MQTT Remaining Length 127/128/16383…」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D06-new-006） |

## 时间窗口与预算（D06-new-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1356 token / 输出约 516 token | 按示例单价折算 USD 0.001026；种子 6636 示例：帧长 44 B、CRC16=0x782C、RSSI -76 dBm、退避 2 s、输入约 1356 token/输出约 516 token（示例单价折算 USD 0.001026） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -76 dBm，帧长 44 B，CRC16=0x782C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-new-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D06-new-006）

- **误区 1：** 把「只测正常值不测最大/超长/非法；期望值照抄实现而非规范」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-new-006）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D06-new-006）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D06-new-006）。纠正：CCCD 没有写入或写入了错误句柄（记录 D06-new-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖连接参数与手机策略不兼容导致监督超时，必须保留失败输出与 diff（D06-new-006）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D06-new-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6636 示例：帧长 44 B、CRC16=0x782C、RSSI -76 dBm、退避 2 s、输入约 1356 token/输出约 516 token（示例单价折算 USD 0.001026） 仅作口径说明，上板需仪器与环境记录（D06-new-006）。纠正：只测正常值不测最大/超长/非法；期望值照抄实现而非规范（记录 D06-new-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-new-006）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D06-new-006）。

## 签字前检查（D06-new-006）

- [ ] 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-new-006）
- [ ] 协议边界示例：MQTT Remaining Length 127/128/16383/16384 的 1/2/3 字节编码；ATT MTU 23 与 517。（D06-new-006）
- [ ] 连接保持 10 min 无断开（D06-new-006）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D06-new-006）
- [ ] CCCD 使能后 100 次 notify 收到 ≥99 次（D06-new-006）
- [ ] 广播在 5 m 内 3 s 可发现（D06-new-006）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D06-new-006）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D06-new-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-new-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-new-006）

## 关联页面（D06-new-006）

- 配套深化页：[r05-deepen-006-ble-gatt-boundary-equivalence-weaknet-stress.md](r05-deepen-006-ble-gatt-boundary-equivalence-weaknet-stress.md)
- 同模块关联：[r05-015-mqtt-tls-weaknet-flaky.md](r05-015-mqtt-tls-weaknet-flaky.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与核验日期（D06-new-006）

以下来源用于「BLE GATT/GAP 连接与通知边界值与等价类测试：…」 口径核对（记录 D06-new-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-006）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-006）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-006）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-006）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-006）

---

**上一篇**：[Wi-Fi 配网项目弱网与 Flaky 治理清单](./r05-005-wifi-provision-weaknet-flaky.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[TDD 红绿重构循环模板：BLE GATT验证矩阵](./r05-007-ble-gatt-tdd-red-green.md)
