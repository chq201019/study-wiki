---
title: "深化：TDD 红绿重构循环模板：BLE GATT验证矩阵——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「TDD 红绿重构循环模板：BLE GATT验证矩阵」补边界/变异/弱网用例、稳定性复跑与证据归档（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r05-007-ble-gatt-tdd-red-green.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# TDD 红绿重构循环模板：BLE GATT验证矩阵——自动化脚本与批处理

「深化：TDD 红绿重构循环模板：BLE GATT验证矩阵——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-deepen-007）。本页按 TDD 红绿重构循环组织：验收命令为 `bluetoothctl`，通过标准为「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）（补充：见「深化：TDD 红绿重构循环模板：BLE GATT验证矩阵——自动化脚本与批处理」）。」，核验日期 2026-12-16；算例口径种子 6746 示例：帧长 34 B、CRC16=0xC23A、RSSI -76 dBm、退避 2 s、输入约 1466 token/输出约 146 token（示例单价折算 USD 0.000615）。

## 工程锚点表：深化：TDD 红绿重构循环模板：BLE…（D06-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D06-deepen-007 |
| 主题焦点 | 自动化脚本与批处理：围绕「TDD 红绿重构循环模板：BLE GATT验证矩阵」补边界/变异/弱网用例、稳定性复跑与证据归档 · 记录 D06-deepen-007 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D06-deepen-007 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D06-deepen-007 |
| 主验证命令 | `bluetoothctl` · 记录 D06-deepen-007 |
| 验收指标 | TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。· 记录 D06-deepen-007 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D06-deepen-007 |

## 关键字段与命令速查表：深化：TDD 红绿重构循环模板：BLE…（D06-deepen-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D06-deepen-007） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6746 示例：帧长 34 B、CRC16=0xC23A、RSSI -76 dBm、退避 2 s、输入约 1466 token/输出约 146 token（示例单价折算 USD 0.000615） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-deepen-007 的版本、链接与复查周期 |

## 核验事实列表（D06-deepen-007）

- **事实 1：** TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-deepen-007）
- **事实 2：** 网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成。（D06-deepen-007）
- **事实 3：** 每次只让一个测试从红变绿，提交粒度小，便于 git bisect 与回滚。（D06-deepen-007）
- **事实 4：** 测试断言具体错误类型/错误码，而非仅断言抛异常，防止错误路径被吞。（D06-deepen-007）
- **事实 5：** 重构阶段保持测试不变且全绿；需要改测试说明行为变化需显式评审。（D06-deepen-007）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D06-deepen-007）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D06-deepen-007）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D06-deepen-007）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D06-deepen-007）
- **事实 10：** 种子 6746 示例：帧长 34 B、CRC16=0xC23A、RSSI -76 dBm、退避 2 s、输入约 1466 token/输出约 146 token（示例单价折算 USD 0.000615）（D06-deepen-007）

## 场景说明与限制条件：深化：TDD 红绿重构循环模板：BLE…（D06-deepen-007）

「深化：TDD 红绿重构循环模板：BLE GATT验证矩阵——自动化脚本与批处理」（D06-deepen-007）不假设读者记住手册细节，先把 BLE GATT/GAP 连接与通知的寄存器/协议字段与 TDD 红绿重构循环的观测点放到同一证据目录。（记录 S6746-2542/1） 把正常与异常现象都转为可判定条目，并保存到 BLE GATT/GAP 连接与通知的证据目录；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节。（记录 S6746-2542/2）

围绕 D06-deepen-007，连接保持 10 min 无断开；该条对应记录编号 S6746-2542。将为待修缺陷写最小失败测试并确认失败原因正确列为 D06-deepen-007 的必填证据（编号 S6746-2542）。复核 D06-deepen-007 时逐字确认：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-deepen-007）（S6746-2542）。

针对 TDD 红绿重构循环的落地：网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成。（D06-deepen-007）；把 D06-deepen-007 的判定结果写入 S6746-2542。结合 TDD 红绿重构循环，测试断言具体错误类型/错误码，而非仅断言抛异常，防止错误路径被吞。（D06-deepen-007）；若与预期不符，按 S6746-2542 回到原始证据定位（D06-deepen-007）。对 D06-deepen-007 的预算口径（S6746-2542）：输入 1466 token、输出 146 token、折算 USD 0.000615；伴随 0xC23A/34 B/-76 dBm/2 s 的复算参数。

事实依据来自 Bluetooth SIG 规范页与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节（补充：见「深化：TDD 红绿重构循环模板：BLE GATT验证矩阵——自动化脚本与批处理」）。（记录 S6746-2542/3） 记录 D06-deepen-007 的下一步：按 `bluetoothctl` 复跑并保存输出；若仍失败，把先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿写成最小反例。（记录 S6746-2542/4）

具体到 D06-deepen-007：ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D06-deepen-007）。从 BLE GATT/GAP 连接与通知的观测点出发，CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D06-deepen-007）；D06-deepen-007 的复跑结果记入 S6746-2542。工作底稿里应保留这一条：种子 6746 示例：帧长 34 B、CRC16=0xC23A、RSSI -76 dBm、退避 2 s、输入约 1466 token/输出约 146 token（示例单价折算 USD 0.000615）（D06-deepen-007）（D06-deepen-007 / S6746-2542）。示例值核对行（D06-deepen-007 / S6746-2542）：34 B、CRC16=0xC23A、-76 dBm、退避 2 s、token 1466/146、费用 USD 0.000615。

页面 D06-deepen-007 面向需要交付结果的读者：核心是 BLE GATT/GAP 连接与通知的 TDD 红绿重构循环，参数按 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节核对，种子 6746 示例：帧长 34 B、CRC16=0xC23A、RSSI -76 dBm、退避 2 s、输入约 1466 token/输出约 146 token（示例单价折算 USD 0.000615）。（记录 S6746-2542/5） 编号 S6746-2542（D06-deepen-007）的算例条件：CRC16=0xC23A，帧长 34 B，信号 -76 dBm，重试退避 2 s，预算 1466+146 token（USD 0.000615）。本页 D06-deepen-007 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S6746-2542/6）

对 D06-deepen-007 的验收而言，GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F；核对通过后登记 S6746-2542。面向 BLE GATT/GAP 连接与通知，nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流；若偏差超阈值，按 D06-deepen-007 的步骤回退（S6746-2542）。记录 D06-deepen-007 的关键前提：典型故障现象：写特征返回 ATT 0x0D；对应 S6746-2542 的证据文件。

## 交付要点（8 条）（D06-deepen-007）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `bluetoothctl` 的退出码/摘要，再决定是否修改配置或代码。记录 D06-deepen-007：对象 BLE GATT/GAP 连接与通知，方法 TDD 红绿重构循环，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 把 Bluetooth SIG 规范页的适用版本、章节与本地 `bluetoothctl` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 ble-gatt-tdd-red-green-automation，来源锚点 Bluetooth SIG 规范页，算例/预算种子 6746 示例：帧长 34 B、CRC16=0xC23A、RSSI -76 dBm、退避 2 s、输入约 1466 token/输出约 146 token（示例单价折算 USD 0.000615）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 6746 示例：帧长 34 B、CRC16=0xC23A、RSSI -76 dBm、退避 2 s、输入约 1466 token/输出约 146 token（示例单价折算 USD 0.000615） 仅用于说明计算口径。核验口径 D06-deepen-007：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `bluetoothctl` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D06-deepen-007：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。与异常路径；保留 `bluetoothctl` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D06-deepen-007）：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D06-deepen-007）：先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿；次级风险连接参数与手机策略不兼容导致监督超时。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D06-deepen-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `bluetoothctl` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D06-deepen-007）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D06-deepen-007）

以下命令按 BLE GATT/GAP 连接与通知与 TDD 红绿重构循环的路径改写后执行，输出与版本需保存到证据目录（记录 D06-deepen-007）（补充：见「深化：TDD 红绿重构循环模板：BLE GATT验证矩阵——自动化脚本与批处理」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 6746 示例：帧长 34 B、CRC16=0xC23A、RSSI -76 dBm、退避 2 s、输入约 1466 token/输出约 146 token（示例单价折算 USD 0.000615）
sha256sum evidence_D06-deepen-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-deepen-007）

```python
# 测试方法：TDD 红绿重构循环；对象：BLE GATT/GAP 连接与通知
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

## 核对、判定与证据矩阵（D06-deepen-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：TDD 红绿重构循环模板：BLE…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：TDD 红绿重构循环模板：BLE…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：TDD 红绿重构循环模板：BLE…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：TDD 红绿重构循环模板：BLE…」核对：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→… | 是否满足「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构…」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D06-deepen-007） |
| 检查维度 5 | 「深化：TDD 红绿重构循环模板：BLE…」核对：网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测… | 是否满足「网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成… | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D06-deepen-007） |

## 预算与权限边界表（D06-deepen-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1466 token / 输出约 146 token | 按示例单价折算 USD 0.000615；种子 6746 示例：帧长 34 B、CRC16=0xC23A、RSSI -76 dBm、退避 2 s、输入约 1466 token/输出约 146 token（示例单价折算 USD 0.000615） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -76 dBm，帧长 34 B，CRC16=0xC23A | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-deepen-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D06-deepen-007）

- **误区 1：** 把「先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-deepen-007）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D06-deepen-007）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D06-deepen-007）。纠正：CCCD 没有写入或写入了错误句柄（记录 D06-deepen-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖连接参数与手机策略不兼容导致监督超时，必须保留失败输出与 diff（D06-deepen-007）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D06-deepen-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6746 示例：帧长 34 B、CRC16=0xC23A、RSSI -76 dBm、退避 2 s、输入约 1466 token/输出约 146 token（示例单价折算 USD 0.000615） 仅作口径说明，上板需仪器与环境记录（D06-deepen-007）。纠正：先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿（记录 D06-deepen-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-deepen-007）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D06-deepen-007）。

## 验收检查清单（D06-deepen-007）

- [ ] TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-deepen-007）
- [ ] 网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成。（D06-deepen-007）
- [ ] 连接保持 10 min 无断开（D06-deepen-007）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D06-deepen-007）
- [ ] CCCD 使能后 100 次 notify 收到 ≥99 次（D06-deepen-007）
- [ ] 广播在 5 m 内 3 s 可发现（D06-deepen-007）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D06-deepen-007）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D06-deepen-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-deepen-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-deepen-007）

## 相关页面（D06-deepen-007）

- 基础页：[r05-007-ble-gatt-tdd-red-green.md](r05-007-ble-gatt-tdd-red-green.md)
- 同模块关联：[r05-deepen-021-ota-update-boundary-equivalence-egress-offline.md](r05-deepen-021-ota-update-boundary-equivalence-egress-offline.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与口径核对（D06-deepen-007）

以下来源用于「深化：TDD 红绿重构循环模板：BLE GATT验证矩阵——自动…」 口径核对（记录 D06-deepen-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-007）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-007）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-007）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-007）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-007）

---

**上一篇**：[BLE GATT/GAP 连接与通知边界值与等价类测试：测试设计——弱网与并发压](./r05-deepen-006-ble-gatt-boundary-equivalence-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT/GAP 连接与通知的属性测试与变异测试实战——团队交接与知识沉淀](./r05-deepen-008-ble-gatt-property-mutation-handoff.md)
