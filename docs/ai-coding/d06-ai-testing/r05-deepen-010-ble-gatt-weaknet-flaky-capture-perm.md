---
title: "深化：BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「BLE GATT项目弱网与 Flaky 治理清单」补边界/变异/弱网用例、稳定性复跑与证据归档（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r05-010-ble-gatt-weaknet-flaky.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱

「深化：BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-deepen-010）。本页按弱网与 Flaky 治理组织：验收命令为 `bluetoothctl`，通过标准为「弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%（补充：见「深化：BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱」）。」，核验日期 2026-12-16；算例口径种子 7037 示例：帧长 85 B、CRC16=0x166D、RSSI -92 dBm、退避 4 s、输入约 357 token/输出约 437 token（示例单价折算 USD 0.000631）。

## 事实与参数锚点：深化：BLE GATT项目弱网与…（D06-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D06-deepen-010 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「BLE GATT项目弱网与 Flaky 治理清单」补边界/变异/弱网用例、稳定性复跑与证据归档 · 记录 D06-deepen-010 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D06-deepen-010 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D06-deepen-010 |
| 主验证命令 | `bluetoothctl` · 记录 D06-deepen-010 |
| 验收指标 | 弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。· 记录 D06-deepen-010 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D06-deepen-010 |

## 寄存器与命令速查：深化：BLE GATT项目弱网与…（D06-deepen-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D06-deepen-010） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7037 示例：帧长 85 B、CRC16=0x166D、RSSI -92 dBm、退避 4 s、输入约 357 token/输出约 437 token（示例单价折算 USD 0.000631） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-deepen-010 的版本、链接与复查周期 |

## 事实与参数记录（D06-deepen-010）

- **事实 1：** 弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。（D06-deepen-010）
- **事实 2：** Flaky 测试首先隔离：同一提交重复运行 20 次，统计失败率并保存失败日志/截图/抓包。（D06-deepen-010）
- **事实 3：** 治理顺序：去除时间/网络/顺序依赖 → 加显式等待条件（轮询事件而非 sleep）→ 固定随机种子/时钟。（D06-deepen-010）
- **事实 4：** 对确实无法稳定的硬件在环用例标记隔离并每日跑，不计入阻断门禁但单独跟踪。（D06-deepen-010）
- **事实 5：** 修复后连续 50 次运行 0 失败才移出隔离名单。（D06-deepen-010）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D06-deepen-010）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D06-deepen-010）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D06-deepen-010）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D06-deepen-010）
- **事实 10：** 种子 7037 示例：帧长 85 B、CRC16=0x166D、RSSI -92 dBm、退避 4 s、输入约 357 token/输出约 437 token（示例单价折算 USD 0.000631）（D06-deepen-010）

## 对象拆解与边界：深化：BLE GATT项目弱网与…（D06-deepen-010）

本页 D06-deepen-010 的讨论边界限定在 BLE GATT/GAP 连接与通知：不做无关 refactor，只围绕弱网与 Flaky 治理收集可验证证据，种子 7037 示例：帧长 85 B、CRC16=0x166D、RSSI -92 dBm、退避 4 s、输入约 357 token/输出约 437 token（示例单价折算 USD 0.000631）。（记录 S7037-6722/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S7037-6722/2）

在 D06-deepen-010 的核查（编号 S7037-6722）中，弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。（D06-deepen-010）。在 D06-deepen-010 的证据表中补一行：治理顺序：去除时间/网络/顺序依赖 → 加显式等待条件（轮询事件而非 sleep）→ 固定随机种子/时钟。（D06-deepen-010）（编号 S7037-6722）。在 D06-deepen-010 的核查（编号 S7037-6722）中，修复后连续 50 次运行 0 失败才移出隔离名单。（D06-deepen-010）。

把上述事实落到 BLE GATT/GAP 连接与通知场景：ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节（补充：见「深化：BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱」）。（D06-deepen-010），最终以 `bluetoothctl` 输出复核（D06-deepen-010 / S7037-6722）。把上述事实落到 BLE GATT/GAP 连接与通知场景：CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要（补充：见「深化：BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱」）。（D06-deepen-010），最终以 `bluetoothctl` 输出复核（D06-deepen-010 / S7037-6722）。本页 D06-deepen-010 的种子算例（S7037-6722）：帧长 85 B、CRC16=0x166D、RSSI -92 dBm、退避 4 s、输入约 357 token/输出约 437 token（USD 0.000631）（补充：见「深化：BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱」）。

每条结论都对应 Bluetooth SIG 规范页的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D06-deepen-010）（补充：见「深化：BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱」）。（记录 S7037-6722/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S7037-6722/4）

具体到 D06-deepen-010：种子 7037 示例：帧长 85 B、CRC16=0x166D、RSSI -92 dBm、退避 4 s、输入约 357 token/输出约 437 token（示例单价折算 USD 0.000631）（D06-deepen-010）。针对弱网与 Flaky 治理的落地：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F；把 D06-deepen-010 的判定结果写入 S7037-6722。将 nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流列为 D06-deepen-010 的必填证据（编号 S7037-6722）。本页 D06-deepen-010 的种子算例（S7037-6722）：帧长 85 B、CRC16=0x166D、RSSI -92 dBm、退避 4 s、输入约 357 token/输出约 437 token（USD 0.000631）（补充：见「深化：BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱」）。

围绕「深化：BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱」（记录 D06-deepen-010），工程对象是 BLE GATT/GAP 连接与通知，本轮用弱网与 Flaky 治理把现象、证据与验收拆成可复跑步骤，种子 7037 示例：帧长 85 B、CRC16=0x166D、RSSI -92 dBm、退避 4 s、输入约 357 token/输出约 437 token（示例单价折算 USD 0.000631）。（记录 S7037-6722/5） 对 D06-deepen-010 的预算口径（S7037-6722）：输入 357 token、输出 437 token、折算 USD 0.000631；伴随 0x166D/85 B/-92 dBm/4 s 的复算参数。遗留项须写清影响范围、临时绕过方式与到期复查日；D06-deepen-010 记录不得只留结论。（记录 S7037-6722/6）

把以下内容写入 D06-deepen-010 的复现记录：典型故障现象：写特征返回 ATT 0x0D（S7037-6722）。面向 BLE GATT/GAP 连接与通知的交叉验证：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms，与 S7037-6722 对应的日志/抓包时间窗一并归档（D06-deepen-010）。围绕 D06-deepen-010，日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024；该条对应记录编号 S7037-6722。

## 交付要点（8 条）（D06-deepen-010）

1. **范围与完成定义。** 「深化：BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱」的第一约束是边界：对象 BLE GATT/GAP 连接与通知，方法弱网与 Flaky 治理，禁止把示例值当实测，任何范围外优化另立任务。记录 D06-deepen-010：对象 BLE GATT/GAP 连接与通知，方法弱网与 Flaky 治理，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 ble-gatt-weaknet-flaky-capture-perm，来源锚点 Bluetooth SIG 规范页，算例/预算种子 7037 示例：帧长 85 B、CRC16=0x166D、RSSI -92 dBm、退避 4 s、输入约 357 token/输出约 437 token（示例单价折算 USD 0.000631）。
3. **事实参数与口径。** 参数与寄存器以 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 为准，写清单位、位宽与条件（如 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节）；涉及写 1 清除/只读位需回读确认。核验口径 D06-deepen-010：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `bluetoothctl` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D06-deepen-010：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D06-deepen-010）：弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D06-deepen-010）：用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI；次级风险连接参数与手机策略不兼容导致监督超时。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D06-deepen-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `bluetoothctl` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D06-deepen-010）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D06-deepen-010）

以下命令按 BLE GATT/GAP 连接与通知与弱网与 Flaky 治理的路径改写后执行，输出与版本需保存到证据目录（记录 D06-deepen-010）（补充：见「深化：BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 7037 示例：帧长 85 B、CRC16=0x166D、RSSI -92 dBm、退避 4 s、输入约 357 token/输出约 437 token（示例单价折算 USD 0.000631）
sha256sum evidence_D06-deepen-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-deepen-010）

```python
# 测试方法：弱网与 Flaky 治理；对象：BLE GATT/GAP 连接与通知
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

## 检查维度对照（D06-deepen-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT项目弱网与 Flaky 治理…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT项目弱网与 Flaky 治理…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT项目弱网与 Flaky 治理…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT项目弱网与 Flaky 治理…」核对：弱网场景用 tc netem 明确参数：延迟 200 ms、抖动… | 是否满足「弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包… | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D06-deepen-010） |
| 检查维度 5 | 「深化：BLE GATT项目弱网与 Flaky 治理…」核对：Flaky 测试首先隔离：同一提交重复运行 20 次… | 是否满足「Flaky 测试首先隔离：同一提交重复运行 20 次，统计失败率并保存失败日志/截图/抓包… | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D06-deepen-010） |

## 预算与权限边界表（D06-deepen-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 357 token / 输出约 437 token | 按示例单价折算 USD 0.000631；种子 7037 示例：帧长 85 B、CRC16=0x166D、RSSI -92 dBm、退避 4 s、输入约 357 token/输出约 437 token（示例单价折算 USD 0.000631） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -92 dBm，帧长 85 B，CRC16=0x166D | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-deepen-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D06-deepen-010）

- **误区 1：** 把「用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-deepen-010）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D06-deepen-010）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D06-deepen-010）。纠正：CCCD 没有写入或写入了错误句柄（记录 D06-deepen-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖连接参数与手机策略不兼容导致监督超时，必须保留失败输出与 diff（D06-deepen-010）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D06-deepen-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7037 示例：帧长 85 B、CRC16=0x166D、RSSI -92 dBm、退避 4 s、输入约 357 token/输出约 437 token（示例单价折算 USD 0.000631） 仅作口径说明，上板需仪器与环境记录（D06-deepen-010）。纠正：用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI（记录 D06-deepen-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-deepen-010）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D06-deepen-010）。

## 签字前检查（D06-deepen-010）

- [ ] 弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。（D06-deepen-010）
- [ ] Flaky 测试首先隔离：同一提交重复运行 20 次，统计失败率并保存失败日志/截图/抓包。（D06-deepen-010）
- [ ] 连接保持 10 min 无断开（D06-deepen-010）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D06-deepen-010）
- [ ] CCCD 使能后 100 次 notify 收到 ≥99 次（D06-deepen-010）
- [ ] 广播在 5 m 内 3 s 可发现（D06-deepen-010）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D06-deepen-010）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D06-deepen-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-deepen-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-deepen-010）

## 参考与互链（D06-deepen-010）

- 基础页：[r05-010-ble-gatt-weaknet-flaky.md](r05-010-ble-gatt-weaknet-flaky.md)
- 同模块关联：[r05-deepen-007-ble-gatt-tdd-red-green-automation.md](r05-deepen-007-ble-gatt-tdd-red-green-automation.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与访问日期（D06-deepen-010）

以下来源用于「深化：BLE GATT项目弱网与 Flaky 治理…」 口径核对（记录 D06-deepen-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-010）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-010）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-010）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-010）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-010）

---

**上一篇**：[从用例到证据：BLE GATT 集成测试与抓包回放——网络出口、代理与离线回退](./r05-deepen-009-ble-gatt-integration-replay-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：测试设](./r05-deepen-011-mqtt-tls-boundary-equivalence-mcp-perm.md)
