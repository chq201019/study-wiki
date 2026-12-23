---
title: "深化：从用例到证据：BLE GATT 集成测试与抓包回放——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「从用例到证据：BLE GATT 集成测试与抓包回放」补边界/变异/弱网用例、稳定性复跑与证据归档（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r05-009-ble-gatt-integration-replay.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从用例到证据：BLE GATT 集成测试与抓包回放——网络出口、代理与离线回退

「深化：从用例到证据：BLE GATT 集成测试与抓包回放——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-deepen-009）。本页按集成测试与抓包回放组织：验收命令为 `bluetoothctl`，通过标准为「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚（补充：见「深化：从用例到证据：BLE GATT 集成测试与抓包回放——网络出口、代理与离线回退」）。」，核验日期 2026-12-16；算例口径种子 6940 示例：帧长 108 B、CRC16=0xFA5C、RSSI -50 dBm、退避 1 s、输入约 1660 token/输出约 340 token（示例单价折算 USD 0.000906）。

## 输入与约束锚点：深化：从用例到证据：BLE GATT…（D06-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D06-deepen-009 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「从用例到证据：BLE GATT 集成测试与抓包回放」补边界/变异/弱网用例、稳定性复跑与证据归档 · 记录 D06-deepen-009 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D06-deepen-009 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D06-deepen-009 |
| 主验证命令 | `bluetoothctl` · 记录 D06-deepen-009 |
| 验收指标 | 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。· 记录 D06-deepen-009 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D06-deepen-009 |

## 硬件/网络参数速查：深化：从用例到证据：BLE GATT…（D06-deepen-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D06-deepen-009） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6940 示例：帧长 108 B、CRC16=0xFA5C、RSSI -50 dBm、退避 1 s、输入约 1660 token/输出约 340 token（示例单价折算 USD 0.000906） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-deepen-009 的版本、链接与复查周期 |

## 可核验事实清单（D06-deepen-009）

- **事实 1：** 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-deepen-009）
- **事实 2：** 抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-deepen-009）
- **事实 3：** 集成环境用容器跑 Mosquitto/CoAP 服务器与 tc netem 弱网，减少对真实 AP/broker 的依赖。（D06-deepen-009）
- **事实 4：** 断言不仅看最终结果，还检查抓包字段：MQTT 报文类型、ACK 匹配、TLS SNI、TCP 重传次数。（D06-deepen-009）
- **事实 5：** 每个集成用例记录环境版本（broker/openssl/SDK）与随机种子，保证可重复。（D06-deepen-009）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D06-deepen-009）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D06-deepen-009）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D06-deepen-009）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D06-deepen-009）
- **事实 10：** 种子 6940 示例：帧长 108 B、CRC16=0xFA5C、RSSI -50 dBm、退避 1 s、输入约 1660 token/输出约 340 token（示例单价折算 USD 0.000906）（D06-deepen-009）

## 工程边界与上下文：深化：从用例到证据：BLE GATT…（D06-deepen-009）

把「深化：从用例到证据：BLE GATT 集成测试与抓包回放——网络出口、代理与离线回退」当作一次可复跑的小工程（D06-deepen-009）：对象 BLE GATT/GAP 连接与通知，关键约束 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，并用集成测试与抓包回放固定变量。（记录 S6940-8847/1） 执行顺序采用单变量：先记录基线 `bluetoothctl`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S6940-8847/2）

复核清单第 D06-deepen-009 项：ATT 错误码在异常注入时稳定返回 0x0D（编号 S6940-8847）。本页证据要求写明：录制正常与异常抓包为夹具，并据此记录 S6940-8847。对 D06-deepen-009 的验收而言，集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-deepen-009）；核对通过后登记 S6940-8847。

面向 BLE GATT/GAP 连接与通知的交叉验证：抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-deepen-009），与 S6940-8847 对应的日志/抓包时间窗一并归档（D06-deepen-009）。把上述事实落到 BLE GATT/GAP 连接与通知场景：断言不仅看最终结果，还检查抓包字段：MQTT 报文类型、ACK 匹配、TLS SNI、TCP 重传次数。（D06-deepen-009），最终以 `bluetoothctl` 输出复核（D06-deepen-009 / S6940-8847）。编号 S6940-8847（D06-deepen-009）的算例条件：CRC16=0xFA5C，帧长 108 B，信号 -50 dBm，重试退避 1 s，预算 1660+340 token（USD 0.000906）。

如果 Bluetooth SIG 规范页的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：从用例到证据：BLE GATT 集成测试与抓包回放——网络出口、代理与离线回退」）。（记录 S6940-8847/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S6940-8847/4）

围绕 D06-deepen-009，ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D06-deepen-009）；该条对应记录编号 S6940-8847。面向 BLE GATT/GAP 连接与通知，CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要（补充：见「深化：从用例到证据：BLE GATT 集成测试与抓包回放——网络出口、代理与离线回退」）。（D06-deepen-009）；若偏差超阈值，按 D06-deepen-009 的步骤回退（S6940-8847）。复核 D06-deepen-009 时逐字确认：种子 6940 示例：帧长 108 B、CRC16=0xFA5C、RSSI -50 dBm、退避 1 s、输入约 1660 token/输出约 340 token（示例单价折算 USD 0.000906）（D06-deepen-009）（S6940-8847）。记录 D06-deepen-009/S6940-8847 的示例参数：108 B 帧、0xFA5C 校验、-50 dBm、1 s 退避、1660/340 token（USD 0.000906）。

「深化：从用例到证据：BLE GATT 集成测试与抓包回放——网络出口、代理与离线回退」是 D06-deepen-009 的核心记录：对象 BLE GATT/GAP 连接与通知，方法集成测试与抓包回放，所有数值均标注来源/测试条件，种子 6940 示例：帧长 108 B、CRC16=0xFA5C、RSSI -50 dBm、退避 1 s、输入约 1660 token/输出约 340 token（示例单价折算 USD 0.000906）。（记录 S6940-8847/5） 本页 D06-deepen-009 的种子算例（S6940-8847）：帧长 108 B、CRC16=0xFA5C、RSSI -50 dBm、退避 1 s、输入约 1660 token/输出约 340 token（USD 0.000906）。完成后把本页 D06-deepen-009 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S6940-8847/6）

把以下内容写入 D06-deepen-009 的复现记录：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F（S6940-8847）。从 BLE GATT/GAP 连接与通知的观测点出发，nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流；D06-deepen-009 的复跑结果记入 S6940-8847。现场记录要点：典型故障现象：写特征返回 ATT 0x0D；填写时附上 D06-deepen-009 与编号 S6940-8847。

## 核心操作要点（8 条）（D06-deepen-009）

1. **范围与完成定义。** 「深化：从用例到证据：BLE GATT 集成测试与抓包回放——网络出口、代理与离线回退」的第一约束是边界：对象 BLE GATT/GAP 连接与通知，方法集成测试与抓包回放，禁止把示例值当实测，任何范围外优化另立任务。记录 D06-deepen-009：对象 BLE GATT/GAP 连接与通知，方法集成测试与抓包回放，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 ble-gatt-integration-replay-egress-offline，来源锚点 Bluetooth SIG 规范页，算例/预算种子 6940 示例：帧长 108 B、CRC16=0xFA5C、RSSI -50 dBm、退避 1 s、输入约 1660 token/输出约 340 token（示例单价折算 USD 0.000906）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D06-deepen-009：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D06-deepen-009：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D06-deepen-009）：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互；次级风险：连接参数与手机策略不兼容导致监督超时。两者都应写成反例/失败注入并加入回归集。反例记录（D06-deepen-009）：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互；次级风险连接参数与手机策略不兼容导致监督超时。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D06-deepen-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `bluetoothctl` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D06-deepen-009）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D06-deepen-009）

以下命令按 BLE GATT/GAP 连接与通知与集成测试与抓包回放的路径改写后执行，输出与版本需保存到证据目录（记录 D06-deepen-009）（补充：见「深化：从用例到证据：BLE GATT 集成测试与抓包回放——网络出口、代理与离线回退」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 6940 示例：帧长 108 B、CRC16=0xFA5C、RSSI -50 dBm、退避 1 s、输入约 1660 token/输出约 340 token（示例单价折算 USD 0.000906）
sha256sum evidence_D06-deepen-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-deepen-009）

```python
# 测试方法：集成测试与抓包回放；对象：BLE GATT/GAP 连接与通知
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

## 检查维度对照（D06-deepen-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：从用例到证据：BLE GATT…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：从用例到证据：BLE GATT…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：从用例到证据：BLE GATT…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：从用例到证据：BLE GATT…」核对：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS… | 是否满足「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA…」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D06-deepen-009） |
| 检查维度 5 | 「深化：从用例到证据：BLE GATT…」核对：抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序… | 是否满足「抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D06-deepen-009） |

## 预算、重试与时间口径（D06-deepen-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1660 token / 输出约 340 token | 按示例单价折算 USD 0.000906；种子 6940 示例：帧长 108 B、CRC16=0xFA5C、RSSI -50 dBm、退避 1 s、输入约 1660 token/输出约 340 token（示例单价折算 USD 0.000906） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -50 dBm，帧长 108 B，CRC16=0xFA5C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-deepen-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D06-deepen-009）

- **误区 1：** 把「集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-deepen-009）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D06-deepen-009）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D06-deepen-009）。纠正：CCCD 没有写入或写入了错误句柄（记录 D06-deepen-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖连接参数与手机策略不兼容导致监督超时，必须保留失败输出与 diff（D06-deepen-009）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D06-deepen-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6940 示例：帧长 108 B、CRC16=0xFA5C、RSSI -50 dBm、退避 1 s、输入约 1660 token/输出约 340 token（示例单价折算 USD 0.000906） 仅作口径说明，上板需仪器与环境记录（D06-deepen-009）。纠正：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互（记录 D06-deepen-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-deepen-009）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D06-deepen-009）。

## 交付前自查（D06-deepen-009）

- [ ] 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-deepen-009）
- [ ] 抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-deepen-009）
- [ ] 连接保持 10 min 无断开（D06-deepen-009）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D06-deepen-009）
- [ ] CCCD 使能后 100 次 notify 收到 ≥99 次（D06-deepen-009）
- [ ] 广播在 5 m 内 3 s 可发现（D06-deepen-009）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D06-deepen-009）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D06-deepen-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-deepen-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-deepen-009）

## 关联页面（D06-deepen-009）

- 基础页：[r05-009-ble-gatt-integration-replay.md](r05-009-ble-gatt-integration-replay.md)
- 同模块关联：[r05-deepen-004-wifi-provision-integration-replay-cross-tool.md](r05-deepen-004-wifi-provision-integration-replay-cross-tool.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 引用来源与核验（D06-deepen-009）

以下来源用于「深化：从用例到证据：BLE GATT 集成测试与抓包回放——网络…」 口径核对（记录 D06-deepen-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-009）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-009）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-009）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-009）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-009）

---

**上一篇**：[BLE GATT/GAP 连接与通知的属性测试与变异测试实战——团队交接与知识沉淀](./r05-deepen-008-ble-gatt-property-mutation-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱](./r05-deepen-010-ble-gatt-weaknet-flaky-capture-perm.md)
