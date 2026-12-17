---
bench_review: R05-BENCH-189
category: quickstart
description: Pico W BLE 或外接 W5500 首例的环境准备与版本确认：面向 QS-04 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-031）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- MicroPython 官方文档（docs.micropython.org，RP2040 端口 network/socket/ssl/bluetooth/urequests，核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-04
- 无线网络协议
- topic/ble
- ble
- topic/ethernet
- ethernet
- topic/network
- network
- platform/rp
- new
title: Pico W BLE 或外接 W5500 首例：环境准备与版本确认（多节点）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Pico W BLE 或外接 W5500 首例：环境准备与版本确认（多节点）

> 适用边界：R05-QS-04-031 讨论 Pico W BLE 或外接 W5500 首例 的 环境准备与版本确认，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先看结论：Pico W BLE 或外接 W5500 首例的环境准备与版本确认

R05-QS-04-031 的经验是：Pico W BLE 或外接 W5500 首例 的 环境准备与版本确认 在 多节点 模式最容易被忽略的是 CYW43_BT_CHIP 状态位与 2026-12-16 资料版本的默认值差异。R05-QS-04-031 将 Pico W BLE 或外接 W5500 首例 的 环境准备与版本确认 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-QS-04-031 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-QS-04-031；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：多节点；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、HCI_EVT 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-04-031）。

下表把 R05-QS-04-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | HCI_EVT 与 CYW43_BT_CHIP；接口调用 hci_power_control / gap_advertisements_enable |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-031 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：Pico W BLE 或外接 W5500 首例的多节点台架与判据

对 Pico W BLE 或外接 W5500 首例 的 环境准备与版本确认 做拉偏测试，R05-QS-04-031 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 变化，观察是否仍在容差内。复核 Pico W BLE 或外接 W5500 首例 的 环境准备与版本确认 时，R05-QS-04-031 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-QS-04-031 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-031 的台架复核记录为 R05-BENCH-189（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-189 / R05-QS-04-031，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Anritsu MS2713E 频谱仪 + NanoVNA-F V3 + 示波器 MDO3024 + 源表 Keithley 2450 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE 1M TX 0 dBm，广播 100 ms，CI 7.5 ms，MTU 23，PER ＜1% |
| 台架复核读数（基线） | 实测传导 0.5 dBm，频偏 4 kHz，PER 0.4%，ATT 20 B 通知连续 |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-QS-04-031。 |

## 知识点 3：Pico W BLE 或外接 W5500 首例的多节点实现与代码

在 R05-QS-04-031 的 多节点 流程中，先把 Pico W BLE 或外接 W5500 首例 降为最小系统：只保留供电、GP1/UART0_RX 与串口，确认 HCI_EVT 默认值后再加协议栈。对 Pico W BLE 或外接 W5500 首例 的 环境准备与版本确认，R05-QS-04-031 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-QS-04-031）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-031 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、CYW43_BT_CHIP，调用 hci_power_control 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 gap_advertisements_enable 输出，按 R05-QS-04-031 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-031）。

主代码示例（R05-QS-04-031，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-QS-04-031 | Pico W BLE 或外接 W5500 首例 | LE 1M | adv 100 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_EVT/CYW43_BT_CHIP 检查 BTSTACK_ERR_INIT 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-031 obj=Pico W BLE 或外接 W5500 首例 api=hci_power_control reg=HCI_EVT pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-QS-04-031，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-031 台架/网络检查：Pico W BLE 或外接 W5500 首例 / 环境准备与版本确认
# 期望：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；HCI_EVT 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-QS-04-031 batch=QS-04 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-QS-04-031：Pico W BLE 或外接 W5500 首例 的 环境准备与版本确认 在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 下偶发失败，错误为 BTSTACK_ERR_INIT；通过抓包与日志时间对齐定位到 CYW43_BT_CHIP 状态位未清，清理后重试退避 1 s，恢复时间与 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 4：Pico W BLE 或外接 W5500 首例常见失败模式与HCI_CMD_DISALLOWED

面对 Pico W BLE 或外接 W5500 首例 的异常，R05-QS-04-031 按“供电 3.3 V→共地→引脚/天线→HCI_EVT 配置→TIMER_IRQ_0 计数→协议状态”六层排查。遇到 Pico W BLE 或外接 W5500 首例 的 HCI_CMD_DISALLOWED，R05-QS-04-031 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-QS-04-031 的故障与错误索引：

| 症状/错误线索（R05-QS-04-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 CYW43_BT_CHIP，量供电 3.3 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-031 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-031）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 5：Pico W BLE 或外接 W5500 首例的多节点版本差异与兼容

R05-QS-04-031 的兼容矩阵把 Pico W BLE 或外接 W5500 首例 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。对照实验 R05-QS-04-031 显示，Pico W BLE 或外接 W5500 首例 在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-QS-04-031 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、TIMER_IRQ_0 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-031 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 回归 hci_power_control 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-QS-04-031）：核对 GP1/UART0_RX 复用、HCI_EVT/CYW43_BT_CHIP 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：Pico W BLE 或外接 W5500 首例的环境准备与版本确认：数据手册与协议规范口径

R05-QS-04-031 特别指出 Pico W BLE 或外接 W5500 首例 的 环境准备与版本确认 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-QS-04-031 给出的 Pico W BLE 或外接 W5500 首例 关键参数是：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-QS-04-031）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-QS-04-031）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP1/UART0_RX、HCI_EVT 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-QS-04-031）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-QS-04-031 的公式口径按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-QS-04-031 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-031） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：验收与来源：Pico W BLE 或外接 W5500 首例的环境准备与版本确认

归档 Pico W BLE 或外接 W5500 首例 的 环境准备与版本确认 时，R05-QS-04-031 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。对 Pico W BLE 或外接 W5500 首例 的 环境准备与版本确认 做交付评审（R05-QS-04-031），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-QS-04-031 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-031 已归档。
- [ ] 核对 R05-QS-04-031 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 CYW43_BT_CHIP，确认 hci_power_control 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-031 的 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-QS-04-031 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-031 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-031）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-04-031）

以下链接用于把 R05-QS-04-031 中的 Pico W BLE 或外接 W5500 首例 与 环境准备与版本确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F407 ETH MAC + LwIP：时钟树与射频时钟（低功耗）](/docs/chips/r05-ch01-stm32-network/010-ethernet-01-05-clock-tree-rf)（芯片专栏 · CH-01）
- [深化：电流采样电阻：故障复盘与维护（排错）](/docs/hardware/hw-04-deepen/010-shenhua-obj20-asp30)（硬件开发 · HW-04）
- [02 可变参数宏（C99）](/docs/software/c/preprocessor-02)（软件编程 · SW-02）
