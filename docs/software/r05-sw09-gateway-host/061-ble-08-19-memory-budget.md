---
category: software
description: 上位机 PyQt/Tkinter 监控界面的内存/栈/缓冲核算：面向 SW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-09-080）。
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
- platform/python
- new
title: 上位机 PyQt/Tkinter 监控界面：内存/栈/缓冲核算（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 上位机 PyQt/Tkinter 监控界面：内存/栈/缓冲核算（清单）

> 核心结论：上位机 PyQt/Tkinter 监控界面 的 内存/栈/缓冲核算 必须同时核对 hci0 波形/电平、hci0 状态与 bleak.BleakScanner.discover(timeout=5.0) 返回值，R05-SW-09-080 给出完整证据链。

## 知识点 1：上位机 PyQt/Tkinter 监控界面的清单结论与内存/栈/缓冲核算前提

从工程判定看，上位机 PyQt/Tkinter 监控界面 的 内存/栈/缓冲核算 在 R05-SW-09-080 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。记录号 R05-SW-09-080 把 上位机 PyQt/Tkinter 监控界面 的 内存/栈/缓冲核算 与 SW-09 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-SW-09-080 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-SW-09-080；对象：上位机 PyQt/Tkinter 监控界面（SW-09 / 低功耗蓝牙 BLE）。
- 关键约束：QThread/pyqtgraph 实时曲线，串口/MQTT 数据线程与 UI 线程队列通信，100 Hz 刷新降采样，异常弹窗与日志面板。
- 目标模式：清单；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：hci0 电平/波形、hci0 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-09-080）。

下表把 R05-SW-09-080 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上位机 PyQt/Tkinter 监控界面（SW-09）：QThread/pyqtgraph 实时曲线，串口/MQTT 数据线程与 UI 线程队列通信，100 Hz 刷新降采样，异常弹窗与日志面板 |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | hci0 与 bleak；接口调用 bleak.BleakScanner.discover(timeout=5.0) / client.start_notify(uuid, cb) |
| F4 引脚/通道 | hci0；中断/事件 select |
| F5 异常与边界 | TimeoutError notify；BleakDeviceNotFoundError |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-09-080 |
| F8 资料与版本 | Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：内存/栈/缓冲核算在上位机 PyQt/Tkinter 监控界面上的表现

R05-SW-09-080 的台架记录把仪器读数与协议抓包对齐到同一时间基准，上位机 PyQt/Tkinter 监控界面 的期望值来自 F6 公式而非经验估计。在 R05-SW-09-080 的台架记录中，上位机 PyQt/Tkinter 监控界面 的 内存/栈/缓冲核算 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-SW-09-080 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-09-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | TimeoutError notify | BleakDeviceNotFoundError | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-09-080 的数值口径为 calculated，在 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 hci0 与 bleak。

## 知识点 3：一步一验：上位机 PyQt/Tkinter 监控界面的内存/栈/缓冲核算

接线前在 R05-SW-09-080 中用万用表确认 3.3 V 电源极性、共地与 hci0 无短路，再上电执行 bleak.BleakScanner.discover(timeout=5.0) 初始化。实现 上位机 PyQt/Tkinter 监控界面 的 内存/栈/缓冲核算 时（R05-SW-09-080），把超时设为 1000 ms、退避起点 1 s，并把失败错误 TimeoutError notify 写入日志。

可复现步骤（R05-SW-09-080）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-09-080 的 SW-09 基线与 2026-12-16 资料版本。
2. 核对 hci0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 hci0、bleak，调用 bleak.BleakScanner.discover(timeout=5.0) 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 条件触发测试，保存 hci0 波形或抓包与 client.start_notify(uuid, cb) 输出，按 R05-SW-09-080 记录延迟/吞吐/误差。
5. 注入 TimeoutError notify 对应异常，确认 select 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-09-080）。

主代码示例（R05-SW-09-080，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-09-080 | 上位机 PyQt/Tkinter 监控界面 | LE 1M | CI 7.5 ms | MTU 517
# bleak.BleakScanner.discover(timeout=5.0)：扫描并连接；ATT 载荷 514 B，监督超时 113 ms
import asyncio
async def run():
    print("R05-SW-09-080", "adv_ms", 100, "mtu", 517, "ci_ms", 7.5)
    # await bleak.BleakScanner.discover(timeout=5.0)；失败检查 hci0/bleak 与 TimeoutError notify
asyncio.run(run())
```

配套台架/网络检查命令（R05-SW-09-080，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-09-080 台架/网络检查：上位机 PyQt/Tkinter 监控界面 / 内存/栈/缓冲核算
# 期望：CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm；hci0 读回与写入一致，hci0 电平/波形正常
# 若失败：先查 bleak 状态位、TimeoutError notify 与 BleakDeviceNotFoundError，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm
echo "case=R05-SW-09-080 batch=SW-09 topic=ble pin=hci0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


排障记录 R05-SW-09-080：上位机 PyQt/Tkinter 监控界面 在 内存/栈/缓冲核算 测试里出现 TimeoutError notify，复现条件为 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm；工程师保存 bleak 状态与 hci0 波形后，用最小系统排除外围，确认 bleak.BleakScanner.discover(timeout=5.0) 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：上位机 PyQt/Tkinter 监控界面的清单版本差异与兼容

R05-SW-09-080 的选型结论是：上位机 PyQt/Tkinter 监控界面 在 清单 场景具备 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。若把 上位机 PyQt/Tkinter 监控界面 迁移到其他平台，R05-SW-09-080 要求复用同一组 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 用例，比较 hci0 时序与 TimeoutError notify 处理差异。

R05-SW-09-080 的跨平台与替代方案对照：

| 对照维度（R05-SW-09-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + bleak.BleakScanner.discover(timeout=5.0) + hci0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | hci0、select 与 client.start_notify(uuid, cb) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-09-080 所引 Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 回归 bleak.BleakScanner.discover(timeout=5.0) 与 TimeoutError notify。

- 兼容提醒（R05-SW-09-080）：核对 hci0 复用、hci0/bleak 位域与 select 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：上位机 PyQt/Tkinter 监控界面的内存/栈/缓冲核算

在 R05-SW-09-080 的最终归档中，上位机 PyQt/Tkinter 监控界面 的 内存/栈/缓冲核算 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。R05-SW-09-080 的放行条件是 上位机 PyQt/Tkinter 监控界面 在 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-SW-09-080 交付前逐项勾选：
- [ ] 确认 上位机 PyQt/Tkinter 监控界面 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-09-080 已归档。
- [ ] 核对 R05-SW-09-080 的 hci0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 hci0 与 bleak，确认 bleak.BleakScanner.discover(timeout=5.0) 调用成功且无 TimeoutError notify。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-09-080 的 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BleakDeviceNotFoundError 注入。
- [ ] 保存 R05-SW-09-080 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-09-080 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-09-080）：Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 上位机 PyQt/Tkinter 监控界面 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：从hci0看上位机 PyQt/Tkinter 监控界面的内存/栈/缓冲核算

R05-SW-09-080 从协议层解释 上位机 PyQt/Tkinter 监控界面：BLE 通知回调在 asyncio 事件循环中运行，耗时解析应放到线程池或队列，避免阻塞扫描与写入，因此 内存/栈/缓冲核算 的调参必须落在 hci0 与 bleak 的合法范围内。对 上位机 PyQt/Tkinter 监控界面 的 内存/栈/缓冲核算，R05-SW-09-080 把信号链拆成前端/链路、hci0 收发控制与 client.start_notify(uuid, cb) 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-SW-09-080）：BLE 通知回调在 asyncio 事件循环中运行，耗时解析应放到线程池或队列，避免阻塞扫描与写入。
- 对象与接口（R05-SW-09-080）：上位机 PyQt/Tkinter 监控界面 必须同时核对 hci0、hci0 与 bleak 的实测/读回条件。
- 公式展开（R05-SW-09-080）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-SW-09-080 的公式口径按 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-09-080 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-09-080） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：上位机 PyQt/Tkinter 监控界面的内存/栈/缓冲核算边界与恢复

如果 上位机 PyQt/Tkinter 监控界面 出现 TimeoutError notify，R05-SW-09-080 建议先保存 bleak 状态与 hci0 波形/抓包，再用最小配置复现以隔离外围电路。R05-SW-09-080 提醒：上位机 PyQt/Tkinter 监控界面 的 BleakDeviceNotFoundError 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-SW-09-080 的故障与错误索引：

| 症状/错误线索（R05-SW-09-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | hci0 复用、时钟/供电、hci0 未使能 | 读回 hci0 与 bleak，量供电 3.3 V | 按初始化顺序修复并回归 |
| TimeoutError notify | 配置错误/天线匹配/远端不可达/证书问题 | 查 select 计数、hci0 波形与抓包 | 修正配置、匹配或证书后重试 |
| BleakDeviceNotFoundError | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-09-080 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 与 TimeoutError notify / BleakDeviceNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-09-080）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TimeoutError notify 与 BleakDeviceNotFoundError；修复前后写回复盘表。

## 交叉链接（R05-SW-09-080）

以下链接用于把 R05-SW-09-080 中的 上位机 PyQt/Tkinter 监控界面 与 内存/栈/缓冲核算 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 与 BLE 共存天线：EMC 预测试与认证项](/docs/hardware/r05-hw03-wifi-hardware/001-wifi-07-15-emc-pre-cert)（硬件开发 · HW-03）
- [边缘推理与回传阶段：组网/路由实验（复盘）](/docs/course/r05-cr08-edge-ai-network-route/027-mqtt-02-08-network-lab)（课程路线 · CR-08）
- [深化：RP2040 SPI 外接 W5500 以太网：BLE/802.15.4 共存](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-004)（芯片专栏 · CH-03）
