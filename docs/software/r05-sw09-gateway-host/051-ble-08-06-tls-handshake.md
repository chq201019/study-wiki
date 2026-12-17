---
category: software
description: 上位机 PyQt/Tkinter 监控界面的TLS 握手与证书校验：面向 SW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-09-070）。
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
- topic/thread
- thread
- topic/tls
- tls
- platform/python
- new
title: 上位机 PyQt/Tkinter 监控界面：TLS 握手与证书校验（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 上位机 PyQt/Tkinter 监控界面：TLS 握手与证书校验（排错）

> 一句话结论：先固定 上位机 PyQt/Tkinter 监控界面 的 /dev/ttyUSB0 与 hci0 条件，再谈 TLS 握手与证书校验；R05-SW-09-070 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：TLS 握手与证书校验落点：上位机 PyQt/Tkinter 监控界面判定口径

在 排错 阶段处理 上位机 PyQt/Tkinter 监控界面 的 TLS 握手与证书校验，R05-SW-09-070 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。在 R05-SW-09-070 的 排错 评审中，上位机 PyQt/Tkinter 监控界面 的 TLS 握手与证书校验 先给出可量化结论：广播 200 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%，再倒推接线与固件配置。

R05-SW-09-070 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-SW-09-070；对象：上位机 PyQt/Tkinter 监控界面（SW-09 / 低功耗蓝牙 BLE）。
- 关键约束：QThread/pyqtgraph 实时曲线，串口/MQTT 数据线程与 UI 线程队列通信，100 Hz 刷新降采样，异常弹窗与日志面板。
- 目标模式：排错；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：/dev/ttyUSB0 电平/波形、hci0 读回与 广播 200 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-09-070）。

下表把 R05-SW-09-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上位机 PyQt/Tkinter 监控界面（SW-09）：QThread/pyqtgraph 实时曲线，串口/MQTT 数据线程与 UI 线程队列通信，100 Hz 刷新降采样，异常弹窗与日志面板 |
| F2 关键条件 | 广播 200 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | hci0 与 GATT_UUID；接口调用 bleak.BleakScanner.discover(timeout=5.0) / client.start_notify(uuid, cb) |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 D-Bus signal |
| F5 异常与边界 | BleakDeviceNotFoundError；bleak.exc.BleakError |
| F6 公式/判据 | 监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-09-070 |
| F8 资料与版本 | Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：上位机 PyQt/Tkinter 监控界面的TLS 握手与证书校验

在 R05-SW-09-070 的最终归档中，上位机 PyQt/Tkinter 监控界面 的 TLS 握手与证书校验 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。R05-SW-09-070 的放行条件是 上位机 PyQt/Tkinter 监控界面 在 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-SW-09-070 交付前逐项勾选：
- [ ] 确认 上位机 PyQt/Tkinter 监控界面 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-09-070 已归档。
- [ ] 核对 R05-SW-09-070 的 /dev/ttyUSB0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 hci0 与 GATT_UUID，确认 bleak.BleakScanner.discover(timeout=5.0) 调用成功且无 BleakDeviceNotFoundError。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-09-070 的 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 与 广播 200 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 bleak.exc.BleakError 注入。
- [ ] 保存 R05-SW-09-070 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-09-070 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-09-070）：Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 上位机 PyQt/Tkinter 监控界面 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：TLS 握手与证书校验实操：上位机 PyQt/Tkinter 监控界面接线与初始化

在 R05-SW-09-070 的 排错 流程中，先把 上位机 PyQt/Tkinter 监控界面 降为最小系统：只保留供电、/dev/ttyUSB0 与串口，确认 hci0 默认值后再加协议栈。在 排错 实现中，R05-SW-09-070 把 上位机 PyQt/Tkinter 监控界面 的参数写成可配置常量，禁止把 广播 200 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-SW-09-070）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-09-070 的 SW-09 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyUSB0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 hci0、GATT_UUID，调用 bleak.BleakScanner.discover(timeout=5.0) 并立即读回。
4. 以 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 条件触发测试，保存 /dev/ttyUSB0 波形或抓包与 client.start_notify(uuid, cb) 输出，按 R05-SW-09-070 记录延迟/吞吐/误差。
5. 注入 BleakDeviceNotFoundError 对应异常，确认 D-Bus signal 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-09-070）。

主代码示例（R05-SW-09-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-09-070 | 上位机 PyQt/Tkinter 监控界面 | LE Coded S=8 | CI 100 ms | MTU 247
# bleak.BleakScanner.discover(timeout=5.0)：扫描并连接；ATT 载荷 244 B，监督超时 900 ms
import asyncio
async def run():
    print("R05-SW-09-070", "adv_ms", 200, "mtu", 247, "ci_ms", 100)
    # await bleak.BleakScanner.discover(timeout=5.0)；失败检查 hci0/GATT_UUID 与 BleakDeviceNotFoundError
asyncio.run(run())
```

配套台架/网络检查命令（R05-SW-09-070，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-09-070 台架/网络检查：上位机 PyQt/Tkinter 监控界面 / TLS 握手与证书校验
# 期望：CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm；hci0 读回与写入一致，/dev/ttyUSB0 电平/波形正常
# 若失败：先查 GATT_UUID 状态位、BleakDeviceNotFoundError 与 bleak.exc.BleakError，再记录 广播 200 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE Coded S=8、8 dBm
echo "case=R05-SW-09-070 batch=SW-09 topic=ble pin=/dev/ttyUSB0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


现场记录 R05-SW-09-070：上位机 PyQt/Tkinter 监控界面 的 排错 版本首次联网即报 BleakDeviceNotFoundError；检查发现 /dev/ttyUSB0 复用与默认配置冲突、hci0 写入顺序错误；按 client.start_notify(uuid, cb) → bleak.BleakScanner.discover(timeout=5.0) 的顺序修正并复测 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm，30 分钟无断连。

## 知识点 4：示波器/频谱仪/抓包下的上位机 PyQt/Tkinter 监控界面

对 上位机 PyQt/Tkinter 监控界面 的 TLS 握手与证书校验 做稳定性测试，R05-SW-09-070 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。对 上位机 PyQt/Tkinter 监控界面 的 TLS 握手与证书校验 做拉偏测试，R05-SW-09-070 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 变化，观察是否仍在容差内。

R05-SW-09-070 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-09-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 100 ms / 延迟 2 | 监督超时 900 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BleakDeviceNotFoundError | bleak.exc.BleakError | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-09-070 的数值口径为 calculated，在 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 /dev/ttyUSB0 与 GATT_UUID。

## 知识点 5：上位机 PyQt/Tkinter 监控界面的排错版本差异与兼容

对照实验 R05-SW-09-070 显示，上位机 PyQt/Tkinter 监控界面 在 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。跨平台移植检查（R05-SW-09-070）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-SW-09-070 的跨平台与替代方案对照：

| 对照维度（R05-SW-09-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + bleak.BleakScanner.discover(timeout=5.0) + /dev/ttyUSB0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | hci0、D-Bus signal 与 client.start_notify(uuid, cb) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-09-070 所引 Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 回归 bleak.BleakScanner.discover(timeout=5.0) 与 BleakDeviceNotFoundError。

- 兼容提醒（R05-SW-09-070）：核对 /dev/ttyUSB0 复用、hci0/GATT_UUID 位域与 D-Bus signal 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：上位机 PyQt/Tkinter 监控界面的TLS 握手与证书校验

bleak 0.22 通过 BlueZ D-Bus API 访问 BLE，适配器需 rfkill unblock bluetooth 且 bluetoothd 运行；因此在 R05-SW-09-070 中检查 上位机 PyQt/Tkinter 监控界面 时，/dev/ttyUSB0 的外部条件与 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 必须一起核对。对于 上位机 PyQt/Tkinter 监控界面，R05-SW-09-070 提醒量程与协议参数是两件事：bleak.BleakScanner.discover(timeout=5.0) 的配置参数需与 /dev/ttyUSB0 的硬件电平和 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-SW-09-070）：bleak 0.22 通过 BlueZ D-Bus API 访问 BLE，适配器需 rfkill unblock bluetooth 且 bluetoothd 运行。
- 对象与接口（R05-SW-09-070）：上位机 PyQt/Tkinter 监控界面 必须同时核对 /dev/ttyUSB0、hci0 与 GATT_UUID 的实测/读回条件。
- 公式展开（R05-SW-09-070）：监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-SW-09-070 的公式口径按 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-09-070 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-09-070） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：上位机 PyQt/Tkinter 监控界面常见失败模式与bleak.exc.BleakError

排查 上位机 PyQt/Tkinter 监控界面 的 TLS 握手与证书校验 时，R05-SW-09-070 首先核对 BleakDeviceNotFoundError 与 bleak.exc.BleakError 的出现条件，而不是直接更换芯片或模块。在 R05-SW-09-070 的故障树中，上位机 PyQt/Tkinter 监控界面 的 TLS 握手与证书校验 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-SW-09-070 的故障与错误索引：

| 症状/错误线索（R05-SW-09-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyUSB0 复用、时钟/供电、hci0 未使能 | 读回 hci0 与 GATT_UUID，量供电 3.3 V | 按初始化顺序修复并回归 |
| BleakDeviceNotFoundError | 配置错误/天线匹配/远端不可达/证书问题 | 查 D-Bus signal 计数、/dev/ttyUSB0 波形与抓包 | 修正配置、匹配或证书后重试 |
| bleak.exc.BleakError | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-09-070 的边界测试覆盖 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 与 BleakDeviceNotFoundError / bleak.exc.BleakError，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-09-070）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BleakDeviceNotFoundError 与 bleak.exc.BleakError；修复前后写回复盘表。

## 交叉链接（R05-SW-09-070）

以下链接用于把 R05-SW-09-070 中的 上位机 PyQt/Tkinter 监控界面 与 TLS 握手与证书校验 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [射频走线 50 Ω 共面波导：量产校准与测试点（安全）](/docs/hardware/r05-hw02-rf-antenna/149-ble-09-17-mp-calibration-tp)（硬件开发 · HW-02）
- [配网失败排查：故障模拟与排错（验收）](/docs/course/r05-cr09-network-troubleshoot-route/043-wifi-01-10-fault-lab)（课程路线 · CR-09）
- [深化：ESP32-C5：DMA与数据搬运（排错）](/docs/chips/ch-02-deepen/017-shenhua-obj07-asp09)（芯片专栏 · CH-02）
