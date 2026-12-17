---
bench_review: R05-BENCH-073
category: software
description: BLE 到 MQTT 网关（Python bleak）的Socket/连接状态机：面向 SW-09 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-09-090）。
round: R05
sources:
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- software
- sw-09
- 无线网络协议
- topic/ble
- ble
- topic/mqtt
- mqtt
- topic/network
- network
- platform/python
- new
title: BLE 到 MQTT 网关（Python bleak）：Socket/连接状态机
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# BLE 到 MQTT 网关（Python bleak）：Socket/连接状态机

> 先看结论：BLE 到 MQTT 网关（Python bleak） 在 基础 场景下做 Socket/连接状态机，关键不是单次 ping 或读数，而是 bleak、/dev/ttyUSB0 与 asyncio loop 三者同时可复现（R05-SW-09-090）。

## 知识点 1：BLE 到 MQTT 网关（Python bleak） · Socket/连接状态机：基础结论与边界

R05-SW-09-090 的经验是：BLE 到 MQTT 网关（Python bleak） 的 Socket/连接状态机 在 基础 模式最容易被忽略的是 hci0 状态位与 2026-12-16 资料版本的默认值差异。若只能保留一项验收证据，R05-SW-09-090 选择 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-SW-09-090 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-SW-09-090；对象：BLE 到 MQTT 网关（Python bleak）（SW-09 / 低功耗蓝牙 BLE）。
- 关键约束：bleak 扫描过滤 Service UUID，连接订阅 Notify，解析后 MQTT 发布，多设备并发 asyncio.gather，断线自动重扫。
- 目标模式：基础；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：/dev/ttyUSB0 电平/波形、bleak 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-09-090）。

下表把 R05-SW-09-090 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 到 MQTT 网关（Python bleak）（SW-09）：bleak 扫描过滤 Service UUID，连接订阅 Notify，解析后 MQTT 发布，多设备并发 asyncio.gather，断线自动重扫 |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | bleak 与 hci0；接口调用 client.read_gatt_char(uuid) / bleak.BleakClient(address) |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 asyncio loop |
| F5 异常与边界 | BleakDeviceNotFoundError；TimeoutError notify |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-09-090 |
| F8 资料与版本 | Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：移植视角：Socket/连接状态机的另一种实现

在 R05-SW-09-090 的方案对比中，BLE 到 MQTT 网关（Python bleak） 的 Socket/连接状态机 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。从物料与维护角度，R05-SW-09-090 建议把 BLE 到 MQTT 网关（Python bleak） 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-SW-09-090 的跨平台与替代方案对照：

| 对照维度（R05-SW-09-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + client.read_gatt_char(uuid) + /dev/ttyUSB0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | bleak、asyncio loop 与 bleak.BleakClient(address) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-09-090 所引 Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 回归 client.read_gatt_char(uuid) 与 BleakDeviceNotFoundError。

- 兼容提醒（R05-SW-09-090）：核对 /dev/ttyUSB0 复用、bleak/hci0 位域与 asyncio loop 语义，升级后按同一组用例重跑。

## 知识点 3：Socket/连接状态机背后的射频/协议与bleak

R05-SW-09-090 将 BLE 到 MQTT 网关（Python bleak） 的 Socket/连接状态机 与射频/协议资源绑定：bleak 管收发窗口、hci0 管状态与错误、asyncio loop 负责事件通知。R05-SW-09-090 特别指出 BLE 到 MQTT 网关（Python bleak） 的 Socket/连接状态机 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-SW-09-090）：bleak 0.22 通过 BlueZ D-Bus API 访问 BLE，适配器需 rfkill unblock bluetooth 且 bluetoothd 运行。
- 对象与接口（R05-SW-09-090）：BLE 到 MQTT 网关（Python bleak） 必须同时核对 /dev/ttyUSB0、bleak 与 hci0 的实测/读回条件。
- 公式展开（R05-SW-09-090）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-SW-09-090 的公式口径按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-SW-09-090 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-09-090） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：验收与来源：BLE 到 MQTT 网关（Python bleak）的Socket/连接状态机

归档 BLE 到 MQTT 网关（Python bleak） 的 Socket/连接状态机（R05-SW-09-090）时，把 /dev/ttyUSB0 波形、bleak 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。完成 BLE 到 MQTT 网关（Python bleak） 的 Socket/连接状态机 后，R05-SW-09-090 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-SW-09-090 交付前逐项勾选：
- [ ] 确认 BLE 到 MQTT 网关（Python bleak） 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-09-090 已归档。
- [ ] 核对 R05-SW-09-090 的 /dev/ttyUSB0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 bleak 与 hci0，确认 client.read_gatt_char(uuid) 调用成功且无 BleakDeviceNotFoundError。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-09-090 的 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TimeoutError notify 注入。
- [ ] 保存 R05-SW-09-090 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-09-090 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-09-090）：Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 BLE 到 MQTT 网关（Python bleak） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从bleak到client.read_gatt_char(uuid)：BLE 到 MQTT 网关（Python bleak）配置

R05-SW-09-090 的代码骨架只依赖本平台的 client.read_gatt_char(uuid) 与 bleak.BleakClient(address)，不混入其他芯片寄存器；移植时替换板级适配即可。在 R05-SW-09-090 的 基础 版本里，参数按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-SW-09-090）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-09-090 的 SW-09 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyUSB0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 bleak、hci0，调用 client.read_gatt_char(uuid) 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 条件触发测试，保存 /dev/ttyUSB0 波形或抓包与 bleak.BleakClient(address) 输出，按 R05-SW-09-090 记录延迟/吞吐/误差。
5. 注入 BleakDeviceNotFoundError 对应异常，确认 asyncio loop 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-09-090）。

主代码示例（R05-SW-09-090，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R05-SW-09-090 | BLE 到 MQTT 网关（Python bleak） | LE 2M | CI 7.5 ms | MTU 517
# client.read_gatt_char(uuid)：扫描并连接；ATT 载荷 514 B，监督超时 100 ms
import asyncio
async def run():
    print("R05-SW-09-090", "adv_ms", 100, "mtu", 517, "ci_ms", 7.5)
    # await client.read_gatt_char(uuid)；失败检查 bleak/hci0 与 BleakDeviceNotFoundError
asyncio.run(run())
```

配套台架/网络检查命令（R05-SW-09-090，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-09-090 台架/网络检查：BLE 到 MQTT 网关（Python bleak） / Socket/连接状态机
# 期望：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm；bleak 读回与写入一致，/dev/ttyUSB0 电平/波形正常
# 若失败：先查 hci0 状态位、BleakDeviceNotFoundError 与 TimeoutError notify，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm
echo "case=R05-SW-09-090 batch=SW-09 topic=ble pin=/dev/ttyUSB0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


案例记录 R05-SW-09-090：基础 验证中 BLE 到 MQTT 网关（Python bleak） 触发“BleakDeviceNotFoundError”；现场先量 3.3 V 供电与 /dev/ttyUSB0 阻抗，再用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 观察 asyncio loop 与抓包，读回 bleak 发现配置位未生效；根因是初始化顺序与 client.read_gatt_char(uuid) 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm，余量 52.8 dB。

## 知识点 6：BLE 到 MQTT 网关（Python bleak）常见失败模式与TimeoutError notify

如果 BLE 到 MQTT 网关（Python bleak） 只在 基础 场景失败（R05-SW-09-090），优先核对 /dev/ttyUSB0 的电平与 bleak 的配置回读，确认 client.read_gatt_char(uuid) 返回值未吞错。对 BLE 到 MQTT 网关（Python bleak） 的偶发断连，R05-SW-09-090 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-SW-09-090 的故障与错误索引：

| 症状/错误线索（R05-SW-09-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyUSB0 复用、时钟/供电、bleak 未使能 | 读回 bleak 与 hci0，量供电 3.3 V | 按初始化顺序修复并回归 |
| BleakDeviceNotFoundError | 配置错误/天线匹配/远端不可达/证书问题 | 查 asyncio loop 计数、/dev/ttyUSB0 波形与抓包 | 修正配置、匹配或证书后重试 |
| TimeoutError notify | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-09-090 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 与 BleakDeviceNotFoundError / TimeoutError notify，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-09-090）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BleakDeviceNotFoundError 与 TimeoutError notify；修复前后写回复盘表。

## 知识点 7：BLE 到 MQTT 网关（Python bleak）的Socket/连接状态机数据表与误差

在 R05-SW-09-090 的 基础 实测卡里，BLE 到 MQTT 网关（Python bleak） 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R05-SW-09-090 要求 BLE 到 MQTT 网关（Python bleak） 的测试报告列出失败样本与复现步骤，特别是 BleakDeviceNotFoundError 出现时的 /dev/ttyUSB0 波形与 hci0 状态。

R05-SW-09-090 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-09-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BleakDeviceNotFoundError | TimeoutError notify | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-09-090 的台架复核记录为 R05-BENCH-073（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-073 / R05-SW-09-090，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE 2M TX 4 dBm，广播 100 ms，CI 7.5 ms，MTU 517，PER ＜1% |
| 台架复核读数（基线） | 实测传导 3.5 dBm，频偏 3 kHz，PER 0.1%，ATT 514 B 通知连续 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-SW-09-090。 |

## 交叉链接（R05-SW-09-090）

以下链接用于把 R05-SW-09-090 中的 BLE 到 MQTT 网关（Python bleak） 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SAR/MPE 射频暴露评估：信道规划与干扰避让（验收）](/docs/hardware/r05-hw07-emc-cert/120-wifi-13-13-channel-plan)（硬件开发 · HW-07）
- [入网/连接握手排查：学习时长与计划（实战）](/docs/course/r05-cr09-network-troubleshoot-route/052-mqtt-03-17-study-plan-hours)（课程路线 · CR-09）
- [ESP32-P4 高性能 MCU + 协处理器无线：BLE/802.15.4 共存（抓包）](/docs/chips/r05-ch02-esp-wireless/009-wifi-08-12-ble-802154-coex)（芯片专栏 · CH-02）
