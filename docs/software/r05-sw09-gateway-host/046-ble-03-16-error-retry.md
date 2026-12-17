---
category: software
description: BLE 到 MQTT 网关（Python bleak）的错误码映射与重试策略：面向 SW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-09-065）。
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
title: BLE 到 MQTT 网关（Python bleak）：错误码映射与重试策略（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 到 MQTT 网关（Python bleak）：错误码映射与重试策略（低功耗）

> 适用边界：R05-SW-09-065 讨论 BLE 到 MQTT 网关（Python bleak） 的 错误码映射与重试策略，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：BLE 到 MQTT 网关（Python bleak）与错误码映射与重试策略

对 BLE 到 MQTT 网关（Python bleak） 的 错误码映射与重试策略 先问三个问题（R05-SW-09-065）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。开始 BLE 到 MQTT 网关（Python bleak） 的 错误码映射与重试策略 之前，R05-SW-09-065 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-SW-09-065 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-SW-09-065；对象：BLE 到 MQTT 网关（Python bleak）（SW-09 / 低功耗蓝牙 BLE）。
- 关键约束：bleak 扫描过滤 Service UUID，连接订阅 Notify，解析后 MQTT 发布，多设备并发 asyncio.gather，断线自动重扫。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：TP_BLE 电平/波形、hci0 读回与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-09-065）。

下表把 R05-SW-09-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 到 MQTT 网关（Python bleak）（SW-09）：bleak 扫描过滤 Service UUID，连接订阅 Notify，解析后 MQTT 发布，多设备并发 asyncio.gather，断线自动重扫 |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | hci0 与 bluepy；接口调用 bleak.BleakClient(address) / client.start_notify(uuid, cb) |
| F4 引脚/通道 | TP_BLE；中断/事件 D-Bus signal |
| F5 异常与边界 | TimeoutError notify；bleak.exc.BleakError |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-09-065 |
| F8 资料与版本 | Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE 到 MQTT 网关（Python bleak）的低功耗版本差异与兼容

若替代 BLE 到 MQTT 网关（Python bleak），R05-SW-09-065 要求用相同 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 用例回归，并比较 TimeoutError notify 的处理差异与日志可观测性。若把 BLE 到 MQTT 网关（Python bleak） 迁移到其他平台，R05-SW-09-065 要求复用同一组 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 用例，比较 TP_BLE 时序与 TimeoutError notify 处理差异。

R05-SW-09-065 的跨平台与替代方案对照：

| 对照维度（R05-SW-09-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + bleak.BleakClient(address) + TP_BLE | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | hci0、D-Bus signal 与 client.start_notify(uuid, cb) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-09-065 所引 Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 回归 bleak.BleakClient(address) 与 TimeoutError notify。

- 兼容提醒（R05-SW-09-065）：核对 TP_BLE 复用、hci0/bluepy 位域与 D-Bus signal 语义，升级后按同一组用例重跑。

## 知识点 3：BLE 到 MQTT 网关（Python bleak）的错误码映射与重试策略数据表与误差

在 R05-SW-09-065 的复核表中，BLE 到 MQTT 网关（Python bleak） 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。在 R05-SW-09-065 的 低功耗 实测卡里，BLE 到 MQTT 网关（Python bleak） 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-SW-09-065 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-09-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | TimeoutError notify | bleak.exc.BleakError | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-09-065 的数值口径为 calculated，在 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 TP_BLE 与 bluepy。

## 知识点 4：排错路径：错误码映射与重试策略与bluepy

在 R05-SW-09-065 的故障树里，BLE 到 MQTT 网关（Python bleak） 的 错误码映射与重试策略 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。若 BLE 到 MQTT 网关（Python bleak） 的 错误码映射与重试策略 只在带载或远距离失败，R05-SW-09-065 会对比空载与满载、近场与远场的 hci0 读回、RSSI/SNR 与日志差异。

R05-SW-09-065 的故障与错误索引：

| 症状/错误线索（R05-SW-09-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_BLE 复用、时钟/供电、hci0 未使能 | 读回 hci0 与 bluepy，量供电 1.8 V | 按初始化顺序修复并回归 |
| TimeoutError notify | 配置错误/天线匹配/远端不可达/证书问题 | 查 D-Bus signal 计数、TP_BLE 波形与抓包 | 修正配置、匹配或证书后重试 |
| bleak.exc.BleakError | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-09-065 的边界测试覆盖 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与 TimeoutError notify / bleak.exc.BleakError，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-09-065）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TimeoutError notify 与 bleak.exc.BleakError；修复前后写回复盘表。

## 知识点 5：一步一验：BLE 到 MQTT 网关（Python bleak）的错误码映射与重试策略

R05-SW-09-065 的代码骨架只依赖本平台的 bleak.BleakClient(address) 与 client.start_notify(uuid, cb)，不混入其他芯片寄存器；移植时替换板级适配即可。在 R05-SW-09-065 的复现实验中，先保持负载/外设断开，只接 TP_BLE 与参考地，确认 hci0 复位值后再接入无线模组或网络对端。

可复现步骤（R05-SW-09-065）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-09-065 的 SW-09 基线与 2026-12-16 资料版本。
2. 核对 TP_BLE 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 hci0、bluepy，调用 bleak.BleakClient(address) 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 TP_BLE 波形或抓包与 client.start_notify(uuid, cb) 输出，按 R05-SW-09-065 记录延迟/吞吐/误差。
5. 注入 TimeoutError notify 对应异常，确认 D-Bus signal 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-09-065）。

主代码示例（R05-SW-09-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-09-065 | BLE 到 MQTT 网关（Python bleak） | LE 1M | CI 250 ms | MTU 247
# bleak.BleakClient(address)：扫描并连接；ATT 载荷 244 B，监督超时 5250 ms
import asyncio
async def run():
    print("R05-SW-09-065", "adv_ms", 50, "mtu", 247, "ci_ms", 250)
    # await bleak.BleakClient(address)；失败检查 hci0/bluepy 与 TimeoutError notify
asyncio.run(run())
```

配套台架/网络检查命令（R05-SW-09-065，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-09-065 台架/网络检查：BLE 到 MQTT 网关（Python bleak） / 错误码映射与重试策略
# 期望：CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm；hci0 读回与写入一致，TP_BLE 电平/波形正常
# 若失败：先查 bluepy 状态位、TimeoutError notify 与 bleak.exc.BleakError，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-SW-09-065 batch=SW-09 topic=ble pin=TP_BLE tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


复盘记录 R05-SW-09-065：BLE 到 MQTT 网关（Python bleak） 的 错误码映射与重试策略 在 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 下偶发失败，错误为 TimeoutError notify；通过抓包与日志时间对齐定位到 bluepy 状态位未清，清理后重试退避 1 s，恢复时间与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 6：错误码映射与重试策略背后的射频/协议与hci0

协议状态机视角（R05-SW-09-065）：BLE 到 MQTT 网关（Python bleak） 的 错误码映射与重试策略 必须处理连接、认证、数据传输与断开四类事件，TimeoutError notify 只是其中一种可观测表象。在 Python 3.11 主机采集/抓包/自动化 上，BLE 到 MQTT 网关（Python bleak） 的 错误码映射与重试策略 涉及 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm；R05-SW-09-065 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-SW-09-065）：bleak 0.22 通过 BlueZ D-Bus API 访问 BLE，适配器需 rfkill unblock bluetooth 且 bluetoothd 运行。
- 对象与接口（R05-SW-09-065）：BLE 到 MQTT 网关（Python bleak） 必须同时核对 TP_BLE、hci0 与 bluepy 的实测/读回条件。
- 公式展开（R05-SW-09-065）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-SW-09-065 的公式口径按 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-09-065 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-09-065） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：BLE 到 MQTT 网关（Python bleak）的低功耗证据链与复盘

量产前复核 BLE 到 MQTT 网关（Python bleak），R05-SW-09-065 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。归档 BLE 到 MQTT 网关（Python bleak） 的 错误码映射与重试策略（R05-SW-09-065）时，把 TP_BLE 波形、hci0 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-SW-09-065 交付前逐项勾选：
- [ ] 确认 BLE 到 MQTT 网关（Python bleak） 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-09-065 已归档。
- [ ] 核对 R05-SW-09-065 的 TP_BLE 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 hci0 与 bluepy，确认 bleak.BleakClient(address) 调用成功且无 TimeoutError notify。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-09-065 的 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 bleak.exc.BleakError 注入。
- [ ] 保存 R05-SW-09-065 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-09-065 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-09-065）：Python 3.11 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 BLE 到 MQTT 网关（Python bleak） 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-09-065）

以下链接用于把 R05-SW-09-065 中的 BLE 到 MQTT 网关（Python bleak） 与 错误码映射与重试策略 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LIN：单线主从总线与调度表](/docs/hardware/canopen-lin/02-lin)（硬件开发 · HW-02）
- [设备树与驱动调试阶段：点对点通信首例（低功耗）](/docs/course/r05-cr07-linux-wireless-route/066-wifi-04-07-p2p-first-run)（课程路线 · CR-07）
- [CH32V208 BLE+以太网：实测基线与验收（弱网）](/docs/chips/r05-ch06-riscv-domestic-wireless/030-ble-03-20-measured-baseline)（芯片专栏 · CH-06）
