---
title: "BLE GATT/GAP 连接与通知的属性测试与变异测试实战"
description: "BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4）的属性测试与变异测试：测试边界、参数化用例、断言与验收命令（核验日期…（核验日期 2026-12-16）。"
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

# BLE GATT/GAP 连接与通知的属性测试与变异测试实战

「BLE GATT/GAP 连接与通知的属性测试与变异测试实战」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-new-008）。本页按属性测试与变异测试组织：验收命令为 `bluetoothctl`，通过标准为「属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态（补充：见「BLE GATT/GAP 连接与通知的属性测试与变异测试实战」）。」，核验日期 2026-12-16；算例口径种子 6830 示例：帧长 118 B、CRC16=0xB04E、RSSI -50 dBm、退避 1 s、输入约 1550 token/输出约 230 token（示例单价折算 USD 0.000741）。

## 场景锚点与输入事实：BLE GATT/GAP 连接与通知的属…（D06-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D06-new-008 |
| 主题焦点 | BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4）的属性测试与变异测试… · 记录 D06-new-008 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D06-new-008 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D06-new-008 |
| 主验证命令 | `bluetoothctl` · 记录 D06-new-008 |
| 验收指标 | 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。· 记录 D06-new-008 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D06-new-008 |

## 关键字段与命令速查表：BLE GATT/GAP 连接与通知的属性测…（D06-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D06-new-008） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6830 示例：帧长 118 B、CRC16=0xB04E、RSSI -50 dBm、退避 1 s、输入约 1550 token/输出约 230 token（示例单价折算 USD 0.000741） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-new-008 的版本、链接与复查周期 |

## 可核验事实清单（D06-new-008）

- **事实 1：** 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。（D06-new-008）
- **事实 2：** 变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-new-008）
- **事实 3：** 随机种子固定并记录，失败时输出最小反例（shrinking）便于复现。（D06-new-008）
- **事实 4：** 属性测试适合字节编解码、CRC、地址压缩、分片重组与 topic 匹配等纯逻辑。（D06-new-008）
- **事实 5：** 变异存活说明断言不足或缺少边界用例，应补测试而非忽略。（D06-new-008）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D06-new-008）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D06-new-008）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D06-new-008）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D06-new-008）
- **事实 10：** 种子 6830 示例：帧长 118 B、CRC16=0xB04E、RSSI -50 dBm、退避 1 s、输入约 1550 token/输出约 230 token（示例单价折算 USD 0.000741）（D06-new-008）

## 工程场景与边界条件：BLE GATT/GAP 连接与通知的属…（D06-new-008）

本页 D06-new-008 处理「BLE GATT/GAP 连接与通知的属性测试与变异测试实战」，对象锁定为 BLE GATT/GAP 连接与通知，方法以属性测试与变异测试为主线，先固定种子 6830 示例：帧长 118 B、CRC16=0xB04E、RSSI -50 dBm、退避 1 s、输入约 1550 token/输出约 230 token（示例单价折算 USD 0.000741）（补充：见「BLE GATT/GAP 连接与通知的属性测试与变异测试实战」）。（记录 S6830-1576/1） 执行顺序采用单变量：先记录基线 `bluetoothctl`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S6830-1576/2）

复核清单第 D06-new-008 项：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节（编号 S6830-1576）。将连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） 列为 D06-new-008 的必填证据（编号 S6830-1576）。对 D06-new-008 的验收而言，典型故障现象：连接后约 30 s 断开；核对通过后登记 S6830-1576。

执行属性测试与变异测试时注意：典型故障现象：写特征返回 ATT 0x0D；最终由 D06-new-008 的清单核验（S6830-1576）。在 BLE GATT/GAP 连接与通知任务里，日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms，随后用 D06-new-008/S6830-1576 的记录对照预期。记录 D06-new-008/S6830-1576 的示例参数：118 B 帧、0xB04E 校验、-50 dBm、1 s 退避、1550/230 token（USD 0.000741）。

执行顺序采用单变量：先记录基线 `bluetoothctl`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「BLE GATT/GAP 连接与通知的属性测试与变异测试实战」）。（记录 S6830-1576/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S6830-1576/4）

对 D06-new-008 的验收而言，日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024；核对通过后登记 S6830-1576。面向 BLE GATT/GAP 连接与通知的交叉验证：连接参数与手机策略不兼容导致监督超时，与 S6830-1576 对应的日志/抓包时间窗一并归档（D06-new-008）。复核清单第 D06-new-008 项：特征长度/偏移校验缺失返回 0x0D（编号 S6830-1576）。本页 S6830-1576 复算样例：0xB04E（CRC16）、118 B 载荷、-50 dBm、1 s、1550/230 token、USD 0.000741，记录于 D06-new-008。

本页 D06-new-008 处理「BLE GATT/GAP 连接与通知的属性测试与变异测试实战」，对象锁定为 BLE GATT/GAP 连接与通知，方法以属性测试与变异测试为主线，先固定种子 6830 示例：帧长 118 B、CRC16=0xB04E、RSSI -50 dBm、退避 1 s、输入约 1550 token/输出约 230 token（示例单价折算 USD 0.000741）（补充：见「BLE GATT/GAP 连接与通知的属性测试与变异测试实战」）。（记录 S6830-1576/5） 记录 D06-new-008/S6830-1576 的示例参数：118 B 帧、0xB04E 校验、-50 dBm、1 s 退避、1550/230 token（USD 0.000741）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「BLE GATT/GAP 连接与通知的属性测试与变异测试实战」）。（记录 S6830-1576/6）

将变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60% 列为 D06-new-008 的必填证据（编号 S6830-1576）。面向 BLE GATT/GAP 连接与通知，ATT 错误码在异常注入时稳定返回 0x0D；若偏差超阈值，按 D06-new-008 的步骤回退（S6830-1576）。工作底稿里应保留这一条：写属性测试并固定种子运行 1000 次（D06-new-008 / S6830-1576）。

## 关键要点（8 条）（D06-new-008）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `bluetoothctl` 的退出码/摘要，再决定是否修改配置或代码。记录 D06-new-008：对象 BLE GATT/GAP 连接与通知，方法属性测试与变异测试，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 把 Bluetooth SIG 规范页的适用版本、章节与本地 `bluetoothctl` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 ble-gatt-property-mutation，来源锚点 Bluetooth SIG 规范页，算例/预算种子 6830 示例：帧长 118 B、CRC16=0xB04E、RSSI -50 dBm、退避 1 s、输入约 1550 token/输出约 230 token（示例单价折算 USD 0.000741）。
3. **事实参数与口径。** 参数与寄存器以 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 为准，写清单位、位宽与条件（如 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节）；涉及写 1 清除/只读位需回读确认。核验口径 D06-new-008：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `bluetoothctl` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D06-new-008：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D06-new-008）：属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率；次级风险：连接参数与手机策略不兼容导致监督超时。两者都应写成反例/失败注入并加入回归集。反例记录（D06-new-008）：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率；次级风险连接参数与手机策略不兼容导致监督超时。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D06-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D06-new-008）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D06-new-008）

以下命令按 BLE GATT/GAP 连接与通知与属性测试与变异测试的路径改写后执行，输出与版本需保存到证据目录（记录 D06-new-008）（补充：见「BLE GATT/GAP 连接与通知的属性测试与变异测试实战」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 6830 示例：帧长 118 B、CRC16=0xB04E、RSSI -50 dBm、退避 1 s、输入约 1550 token/输出约 230 token（示例单价折算 USD 0.000741）
sha256sum evidence_D06-new-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-new-008）

```python
# 测试方法：属性测试与变异测试；对象：BLE GATT/GAP 连接与通知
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

## 检查维度对照（D06-new-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「BLE GATT/GAP 连接与通知的属性测试与变异…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「BLE GATT/GAP 连接与通知的属性测试与变异…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「BLE GATT/GAP 连接与通知的属性测试与变异…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「BLE GATT/GAP 连接与通知的属性测试与变异…」核对：属性测试用随机输入验证不变量：如 decode(encode(x)… | 是否满足「属性测试用随机输入验证不变量：如 decode(encode(x))==x… | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D06-new-008） |
| 检查维度 5 | 「BLE GATT/GAP 连接与通知的属性测试与变异…」核对：变异测试通过故意改错代码（运算符/边界/常量… | 是否满足「变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率…」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D06-new-008） |

## 预算、重试与时间口径（D06-new-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1550 token / 输出约 230 token | 按示例单价折算 USD 0.000741；种子 6830 示例：帧长 118 B、CRC16=0xB04E、RSSI -50 dBm、退避 1 s、输入约 1550 token/输出约 230 token（示例单价折算 USD 0.000741） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -50 dBm，帧长 118 B，CRC16=0xB04E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-new-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D06-new-008）

- **误区 1：** 把「随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-new-008）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D06-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D06-new-008）。纠正：CCCD 没有写入或写入了错误句柄（记录 D06-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖连接参数与手机策略不兼容导致监督超时，必须保留失败输出与 diff（D06-new-008）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D06-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6830 示例：帧长 118 B、CRC16=0xB04E、RSSI -50 dBm、退避 1 s、输入约 1550 token/输出约 230 token（示例单价折算 USD 0.000741） 仅作口径说明，上板需仪器与环境记录（D06-new-008）。纠正：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率（记录 D06-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-new-008）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D06-new-008）。

## 核对清单（D06-new-008）

- [ ] 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。（D06-new-008）
- [ ] 变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-new-008）
- [ ] 连接保持 10 min 无断开（D06-new-008）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D06-new-008）
- [ ] CCCD 使能后 100 次 notify 收到 ≥99 次（D06-new-008）
- [ ] 广播在 5 m 内 3 s 可发现（D06-new-008）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D06-new-008）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D06-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-new-008）

## 关联页面（D06-new-008）

- 配套深化页：[r05-deepen-008-ble-gatt-property-mutation-handoff.md](r05-deepen-008-ble-gatt-property-mutation-handoff.md)
- 同模块关联：[r05-021-ota-update-boundary-equivalence.md](r05-021-ota-update-boundary-equivalence.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与核验日期（D06-new-008）

以下来源用于「BLE GATT/GAP 连接与通知的属性测试与变异测试实战」 口径核对（记录 D06-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-008）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-008）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-008）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-008）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-008）

---

**上一篇**：[TDD 红绿重构循环模板：BLE GATT验证矩阵](./r05-007-ble-gatt-tdd-red-green.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从用例到证据：BLE GATT 集成测试与抓包回放](./r05-009-ble-gatt-integration-replay.md)
