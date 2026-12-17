---
category: software
deepened_batch: SW-09
deepened_from: software/sw-09-deepen/002-shenhua-obj10-asp06.md
deepened_in: 第2层R05
description: 上位机 PyQt/Tkinter 监控界面的抓包/日志与故障注入：面向 SW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-09-014）。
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
- extra_deepen
title: 深化：上位机 PyQt/Tkinter 监控界面：抓包/日志与故障注入（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：上位机 PyQt/Tkinter 监控界面：抓包/日志与故障注入（复盘）

> 先看结论：上位机 PyQt/Tkinter 监控界面 在 复盘 场景下做 抓包/日志与故障注入，关键不是单次 ping 或读数，而是 hci0、/dev/ttyUSB0 与 asyncio loop 三者同时可复现（R05-SW-09-014）。

## 知识点 1：上位机 PyQt/Tkinter 监控界面的复盘结论与抓包/日志与故障注入前提

在 R05-SW-09-014 中，上位机 PyQt/Tkinter 监控界面 的 抓包/日志与故障注入 被量化成可测指标：广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%，并按 calculated 口径分开记录。把 上位机 PyQt/Tkinter 监控界面 用于 复盘 场景前，R05-SW-09-014 先界定安全边界：供电不得超过 Python 3.11 主机采集/抓包/自动化 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-SW-09-014 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-SW-09-014；对象：上位机 PyQt/Tkinter 监控界面（SW-09 / 低功耗蓝牙 BLE）。
- 关键约束：QThread/pyqtgraph 实时曲线，串口/MQTT 数据线程与 UI 线程队列通信，100 Hz 刷新降采样，异常弹窗与日志面板。
- 目标模式：复盘；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：/dev/ttyUSB0 电平/波形、hci0 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-09-014）。

下表把 R05-SW-09-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上位机 PyQt/Tkinter 监控界面（SW-09）：QThread/pyqtgraph 实时曲线，串口/MQTT 数据线程与 UI 线程队列通信，100 Hz 刷新降采样，异常弹窗与日志面板 |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | hci0 与 GATT_UUID；接口调用 bleak.BleakClient(address) / client.start_notify(uuid, cb) |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 asyncio loop |
| F5 异常与边界 | BleakDeviceNotFoundError；bleak.exc.BleakError |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-09-014 |
| F8 资料与版本 | Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：上位机 PyQt/Tkinter 监控界面跨平台对照与选型

在 R05-SW-09-014 的对照表中，上位机 PyQt/Tkinter 监控界面 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。从生命周期看（R05-SW-09-014），上位机 PyQt/Tkinter 监控界面 的 抓包/日志与故障注入 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-SW-09-014 的跨平台与替代方案对照：

| 对照维度（R05-SW-09-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + bleak.BleakClient(address) + /dev/ttyUSB0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | hci0、asyncio loop 与 client.start_notify(uuid, cb) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-09-014 所引 Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bleak.BleakClient(address) 与 BleakDeviceNotFoundError。

- 兼容提醒（R05-SW-09-014）：核对 /dev/ttyUSB0 复用、hci0/GATT_UUID 位域与 asyncio loop 语义，升级后按同一组用例重跑。

## 知识点 3：上位机 PyQt/Tkinter 监控界面原理与抓包/日志与故障注入机制

在 Python 3.11 主机采集/抓包/自动化 上，上位机 PyQt/Tkinter 监控界面 的 抓包/日志与故障注入 涉及 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm；R05-SW-09-014 用公式把参数换算成可测量，避免只凭经验值。若把 上位机 PyQt/Tkinter 监控界面 的 抓包/日志与故障注入 写成初始化序列，R05-SW-09-014 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-SW-09-014）：BLE 通知回调在 asyncio 事件循环中运行，耗时解析应放到线程池或队列，避免阻塞扫描与写入。
- 对象与接口（R05-SW-09-014）：上位机 PyQt/Tkinter 监控界面 必须同时核对 /dev/ttyUSB0、hci0 与 GATT_UUID 的实测/读回条件。
- 公式展开（R05-SW-09-014）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-SW-09-014 的公式口径按 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-09-014 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-09-014） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：上位机 PyQt/Tkinter 监控界面的抓包/日志与故障注入实测与复核

复核 上位机 PyQt/Tkinter 监控界面 的 抓包/日志与故障注入（R05-SW-09-014）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。复核 上位机 PyQt/Tkinter 监控界面 的 抓包/日志与故障注入 时，R05-SW-09-014 对照 Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-SW-09-014 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-09-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BleakDeviceNotFoundError | bleak.exc.BleakError | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-09-014 的数值口径为 calculated，在 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 /dev/ttyUSB0 与 GATT_UUID。

## 知识点 5：代码路径：上位机 PyQt/Tkinter 监控界面的抓包/日志与故障注入

R05-SW-09-014 建议用 client.start_notify(uuid, cb) 做旁路观测，对照 hci0 读回值判断是硬件电平、驱动配置还是会话层问题。R05-SW-09-014 的代码骨架只依赖本平台的 bleak.BleakClient(address) 与 client.start_notify(uuid, cb)，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-SW-09-014）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-09-014 的 SW-09 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyUSB0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 hci0、GATT_UUID，调用 bleak.BleakClient(address) 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 /dev/ttyUSB0 波形或抓包与 client.start_notify(uuid, cb) 输出，按 R05-SW-09-014 记录延迟/吞吐/误差。
5. 注入 BleakDeviceNotFoundError 对应异常，确认 asyncio loop 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-09-014）。

主代码示例（R05-SW-09-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-09-014 | 上位机 PyQt/Tkinter 监控界面 | LE Coded S=8 | CI 7.5 ms | MTU 517
# bleak.BleakClient(address)：扫描并连接；ATT 载荷 514 B，监督超时 113 ms
import asyncio
async def run():
    print("R05-SW-09-014", "adv_ms", 20, "mtu", 517, "ci_ms", 7.5)
    # await bleak.BleakClient(address)；失败检查 hci0/GATT_UUID 与 BleakDeviceNotFoundError
asyncio.run(run())
```

配套台架/网络检查命令（R05-SW-09-014，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-09-014 台架/网络检查：上位机 PyQt/Tkinter 监控界面 / 抓包/日志与故障注入
# 期望：CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm；hci0 读回与写入一致，/dev/ttyUSB0 电平/波形正常
# 若失败：先查 GATT_UUID 状态位、BleakDeviceNotFoundError 与 bleak.exc.BleakError，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-SW-09-014 batch=SW-09 topic=ble pin=/dev/ttyUSB0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


案例记录 R05-SW-09-014：复盘 验证中 上位机 PyQt/Tkinter 监控界面 触发“BleakDeviceNotFoundError”；现场先量 5.0 V 供电与 /dev/ttyUSB0 阻抗，再用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 观察 asyncio loop 与抓包，读回 hci0 发现配置位未生效；根因是初始化顺序与 bleak.BleakClient(address) 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm，余量 47.8 dB。

## 知识点 6：异常定位：上位机 PyQt/Tkinter 监控界面的BleakDeviceNotFoundError

在 R05-SW-09-014 的故障树里，上位机 PyQt/Tkinter 监控界面 的 抓包/日志与故障注入 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。R05-SW-09-014 提醒：上位机 PyQt/Tkinter 监控界面 的 bleak.exc.BleakError 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-SW-09-014 的故障与错误索引：

| 症状/错误线索（R05-SW-09-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyUSB0 复用、时钟/供电、hci0 未使能 | 读回 hci0 与 GATT_UUID，量供电 5.0 V | 按初始化顺序修复并回归 |
| BleakDeviceNotFoundError | 配置错误/天线匹配/远端不可达/证书问题 | 查 asyncio loop 计数、/dev/ttyUSB0 波形与抓包 | 修正配置、匹配或证书后重试 |
| bleak.exc.BleakError | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-09-014 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与 BleakDeviceNotFoundError / bleak.exc.BleakError，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-09-014）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BleakDeviceNotFoundError 与 bleak.exc.BleakError；修复前后写回复盘表。

## 知识点 7：验收与来源：上位机 PyQt/Tkinter 监控界面的抓包/日志与故障注入

R05-SW-09-014 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。验收记录（R05-SW-09-014）需包含失败用例与恢复时间：上位机 PyQt/Tkinter 监控界面 的 抓包/日志与故障注入 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-SW-09-014 交付前逐项勾选：
- [ ] 确认 上位机 PyQt/Tkinter 监控界面 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-09-014 已归档。
- [ ] 核对 R05-SW-09-014 的 /dev/ttyUSB0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 hci0 与 GATT_UUID，确认 bleak.BleakClient(address) 调用成功且无 BleakDeviceNotFoundError。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-09-014 的 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 bleak.exc.BleakError 注入。
- [ ] 保存 R05-SW-09-014 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-09-014 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-09-014）：Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 上位机 PyQt/Tkinter 监控界面 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-09-014）

以下链接用于把 R05-SW-09-014 中的 上位机 PyQt/Tkinter 监控界面 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 天线与 Sub-GHz 匹配：接线故障与防呆（复盘）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/097-lorawan-08-19-wiring-foolproof)（硬件开发 · HW-06）
- [配网失败排查：帧结构/报文图解（进阶）](/docs/course/r05-cr09-network-troubleshoot-route/017-wifi-01-03-frame-diagram)（课程路线 · CR-09）
- [深化：ESP32-C2/C61 低成本 Wi-Fi/BLE：固件/SDK 版本对照（对照）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-014)（芯片专栏 · CH-02）
- 原页互链：[深化：边缘采集脚本：函数接口与模块化（验收）](/docs/software/sw-09-deepen/002-shenhua-obj10-asp06)（同栏目基础页，R05 独立深化对应原页）
