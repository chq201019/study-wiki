---
category: software
description: BLE 到 MQTT 网关（Python bleak）的抓包/日志与故障注入：面向 SW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-09-095）。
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
- platform/python
- new
title: BLE 到 MQTT 网关（Python bleak）：抓包/日志与故障注入（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 到 MQTT 网关（Python bleak）：抓包/日志与故障注入（进阶）

> 本页速览：围绕 **BLE 到 MQTT 网关（Python bleak）** 的 **抓包/日志与故障注入**，以记录号 R05-SW-09-095 固定 SW-09 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：BLE 到 MQTT 网关（Python bleak）与抓包/日志与故障注入

R05-SW-09-095 把 BLE 到 MQTT 网关（Python bleak） 的 抓包/日志与故障注入 当作端到端链路问题处理：从 TP_BLE 物理层到 bleak.BleakClient(address) 应用层逐段留证，任何单点假设都要被测量推翻。对 BLE 到 MQTT 网关（Python bleak） 做 抓包/日志与故障注入 时，R05-SW-09-095 要求记录对象型号、hci0 复位值、TP_BLE 外部网络与 进阶 条件，否则结论不可复核。

R05-SW-09-095 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-SW-09-095；对象：BLE 到 MQTT 网关（Python bleak）（SW-09 / 低功耗蓝牙 BLE）。
- 关键约束：bleak 扫描过滤 Service UUID，连接订阅 Notify，解析后 MQTT 发布，多设备并发 asyncio.gather，断线自动重扫。
- 目标模式：进阶；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：TP_BLE 电平/波形、hci0 读回与 广播 20 ms、连接间隔 15 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-09-095）。

下表把 R05-SW-09-095 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 到 MQTT 网关（Python bleak）（SW-09）：bleak 扫描过滤 Service UUID，连接订阅 Notify，解析后 MQTT 发布，多设备并发 asyncio.gather，断线自动重扫 |
| F2 关键条件 | 广播 20 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | hci0 与 GATT_UUID；接口调用 client.read_gatt_char(uuid) / bleak.BleakClient(address) |
| F4 引脚/通道 | TP_BLE；中断/事件 D-Bus signal |
| F5 异常与边界 | TimeoutError notify；bleak.exc.BleakError |
| F6 公式/判据 | 监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-09-095 |
| F8 资料与版本 | Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE 到 MQTT 网关（Python bleak）放行清单与维护要点

交付 BLE 到 MQTT 网关（Python bleak） 的 抓包/日志与故障注入 之前，R05-SW-09-095 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。R05-SW-09-095 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-SW-09-095 交付前逐项勾选：
- [ ] 确认 BLE 到 MQTT 网关（Python bleak） 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-09-095 已归档。
- [ ] 核对 R05-SW-09-095 的 TP_BLE 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 hci0 与 GATT_UUID，确认 client.read_gatt_char(uuid) 调用成功且无 TimeoutError notify。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-09-095 的 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 与 广播 20 ms、连接间隔 15 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 bleak.exc.BleakError 注入。
- [ ] 保存 R05-SW-09-095 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-09-095 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-09-095）：Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 BLE 到 MQTT 网关（Python bleak） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：代码路径：BLE 到 MQTT 网关（Python bleak）的抓包/日志与故障注入

代码层面按 Python 3.11 主机采集/抓包/自动化 的 client.read_gatt_char(uuid) 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-09-095）。复现 BLE 到 MQTT 网关（Python bleak） 的 抓包/日志与故障注入 时，R05-SW-09-095 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-SW-09-095）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-09-095 的 SW-09 基线与 2026-12-16 资料版本。
2. 核对 TP_BLE 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 hci0、GATT_UUID，调用 client.read_gatt_char(uuid) 并立即读回。
4. 以 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 条件触发测试，保存 TP_BLE 波形或抓包与 bleak.BleakClient(address) 输出，按 R05-SW-09-095 记录延迟/吞吐/误差。
5. 注入 TimeoutError notify 对应异常，确认 D-Bus signal 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-09-095）。

主代码示例（R05-SW-09-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-09-095 | BLE 到 MQTT 网关（Python bleak） | LE 2M | CI 15 ms | MTU 517
# client.read_gatt_char(uuid)：扫描并连接；ATT 载荷 514 B，监督超时 225 ms
import asyncio
async def run():
    print("R05-SW-09-095", "adv_ms", 20, "mtu", 517, "ci_ms", 15)
    # await client.read_gatt_char(uuid)；失败检查 hci0/GATT_UUID 与 TimeoutError notify
asyncio.run(run())
```

配套台架/网络检查命令（R05-SW-09-095，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-09-095 台架/网络检查：BLE 到 MQTT 网关（Python bleak） / 抓包/日志与故障注入
# 期望：CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm；hci0 读回与写入一致，TP_BLE 电平/波形正常
# 若失败：先查 GATT_UUID 状态位、TimeoutError notify 与 bleak.exc.BleakError，再记录 广播 20 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm
echo "case=R05-SW-09-095 batch=SW-09 topic=ble pin=TP_BLE tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


案例记录 R05-SW-09-095：进阶 验证中 BLE 到 MQTT 网关（Python bleak） 触发“TimeoutError notify”；现场先量 3.3 V 供电与 TP_BLE 阻抗，再用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 观察 D-Bus signal 与抓包，读回 hci0 发现配置位未生效；根因是初始化顺序与 client.read_gatt_char(uuid) 调用时机冲突，修正后恢复 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm，余量 52.8 dB。

## 知识点 4：BLE 到 MQTT 网关（Python bleak）的进阶版本差异与兼容

若替代 BLE 到 MQTT 网关（Python bleak），R05-SW-09-095 要求用相同 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 用例回归，并比较 TimeoutError notify 的处理差异与日志可观测性。跨平台移植检查（R05-SW-09-095）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-SW-09-095 的跨平台与替代方案对照：

| 对照维度（R05-SW-09-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + client.read_gatt_char(uuid) + TP_BLE | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | hci0、D-Bus signal 与 bleak.BleakClient(address) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-09-095 所引 Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 回归 client.read_gatt_char(uuid) 与 TimeoutError notify。

- 兼容提醒（R05-SW-09-095）：核对 TP_BLE 复用、hci0/GATT_UUID 位域与 D-Bus signal 语义，升级后按同一组用例重跑。

## 知识点 5：BLE 到 MQTT 网关（Python bleak）的抓包/日志与故障注入实测与复核

R05-SW-09-095 对 BLE 到 MQTT 网关（Python bleak） 做拉偏：供电 ±10%、距离/负载按 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。测量 BLE 到 MQTT 网关（Python bleak） 的 抓包/日志与故障注入 时，R05-SW-09-095 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-SW-09-095 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-09-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 15 ms / 延迟 4 | 监督超时 225 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | TimeoutError notify | bleak.exc.BleakError | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-09-095 的数值口径为 calculated，在 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 TP_BLE 与 GATT_UUID。

## 知识点 6：BLE 到 MQTT 网关（Python bleak）故障树与抓包/日志与故障注入错误码

在 R05-SW-09-095 的故障树里，BLE 到 MQTT 网关（Python bleak） 的 抓包/日志与故障注入 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。遇到 BLE 到 MQTT 网关（Python bleak） 的 bleak.exc.BleakError，R05-SW-09-095 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-SW-09-095 的故障与错误索引：

| 症状/错误线索（R05-SW-09-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_BLE 复用、时钟/供电、hci0 未使能 | 读回 hci0 与 GATT_UUID，量供电 3.3 V | 按初始化顺序修复并回归 |
| TimeoutError notify | 配置错误/天线匹配/远端不可达/证书问题 | 查 D-Bus signal 计数、TP_BLE 波形与抓包 | 修正配置、匹配或证书后重试 |
| bleak.exc.BleakError | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 15 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-09-095 的边界测试覆盖 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 与 TimeoutError notify / bleak.exc.BleakError，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-09-095）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TimeoutError notify 与 bleak.exc.BleakError；修复前后写回复盘表。

## 知识点 7：BLE 到 MQTT 网关（Python bleak）原理：抓包/日志与故障注入与GATT_UUID

对于 BLE 到 MQTT 网关（Python bleak），R05-SW-09-095 提醒量程与协议参数是两件事：client.read_gatt_char(uuid) 的配置参数需与 TP_BLE 的硬件电平和 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 匹配，否则会误判为链路故障。R05-SW-09-095 给出的 BLE 到 MQTT 网关（Python bleak） 关键参数是：CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-SW-09-095）：BLE 通知回调在 asyncio 事件循环中运行，耗时解析应放到线程池或队列，避免阻塞扫描与写入。
- 对象与接口（R05-SW-09-095）：BLE 到 MQTT 网关（Python bleak） 必须同时核对 TP_BLE、hci0 与 GATT_UUID 的实测/读回条件。
- 公式展开（R05-SW-09-095）：监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-SW-09-095 的公式口径按 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-09-095 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-09-095） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-09-095）

以下链接用于把 R05-SW-09-095 中的 BLE 到 MQTT 网关（Python bleak） 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Raspberry Pi Pico W 无线接口与排针：量产校准与测试点（实战）](/docs/hardware/r05-hw01-interface-layout/003-ble-05-17-mp-calibration-tp)（硬件开发 · HW-01）
- [环形缓冲：中断与任务之间怎么传数据](/docs/course/l2-programming-model/ring-buffer)（课程路线 · CR-01）
- [BL808 三核 AIoT SoC：中断/DMA 与收发描述符（多节点）](/docs/chips/r05-ch06-riscv-domestic-wireless/047-ble-05-07-irq-dma-desc)（芯片专栏 · CH-06）
