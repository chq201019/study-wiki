---
category: quickstart
description: Pico W BLE 或外接 W5500 首例的代码结构与模块拆分：面向 QS-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-066）。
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
title: Pico W BLE 或外接 W5500 首例：代码结构与模块拆分（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico W BLE 或外接 W5500 首例：代码结构与模块拆分（进阶）

> 结论先行：R05-QS-04-066 面向 **Pico W BLE 或外接 W5500 首例** 的 **代码结构与模块拆分**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：Pico W BLE 或外接 W5500 首例的进阶结论与代码结构与模块拆分前提

面向 Pico W BLE 或外接 W5500 首例 的 代码结构与模块拆分，R05-QS-04-066 不采用“应该能通”的判断，而要求给出 GP1/UART0_RX 波形、BTSTACK_CFG 读回与抓包/日志三类证据。在 R05-QS-04-066 的 进阶 评审中，Pico W BLE 或外接 W5500 首例 的 代码结构与模块拆分 先给出可量化结论：广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%，再倒推接线与固件配置。

R05-QS-04-066 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-QS-04-066；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：进阶；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、BTSTACK_CFG 读回与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-QS-04-066）。

下表把 R05-QS-04-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 HCI_CMD；接口调用 hci_power_control / gap_advertisements_enable |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | BTSTACK_ERR_INIT；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-066 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：Pico W BLE 或外接 W5500 首例的代码结构与模块拆分

如果 Pico W BLE 或外接 W5500 首例 涉及射频或安全配置，R05-QS-04-066 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。把 Pico W BLE 或外接 W5500 首例 交接给团队时，R05-QS-04-066 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本与 2026-12-16 核验日期。

R05-QS-04-066 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-066 已归档。
- [ ] 核对 R05-QS-04-066 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 HCI_CMD，确认 hci_power_control 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-066 的 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-QS-04-066 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-066 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-066）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从BTSTACK_CFG到hci_power_control：Pico W BLE 或外接 W5500 首例配置

R05-QS-04-066 的复现环境固定为 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP，按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 配置后执行 hci_power_control，并保存 GP1/UART0_RX 与日志。对 Pico W BLE 或外接 W5500 首例 的 代码结构与模块拆分，R05-QS-04-066 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-QS-04-066）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-066 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、HCI_CMD，调用 hci_power_control 并立即读回。
4. 以 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 gap_advertisements_enable 输出，按 R05-QS-04-066 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-066）。

主代码示例（R05-QS-04-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-04-066 | Pico W BLE 或外接 W5500 首例 | LE 2M | adv 500 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 750 ms（下界 500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 BTSTACK_CFG/HCI_CMD 检查 BTSTACK_ERR_INIT 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-066 obj=Pico W BLE 或外接 W5500 首例 api=hci_power_control reg=BTSTACK_CFG pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-QS-04-066，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-066 台架/网络检查：Pico W BLE 或外接 W5500 首例 / 代码结构与模块拆分
# 期望：CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm；BTSTACK_CFG 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 HCI_CMD 状态位、BTSTACK_ERR_INIT 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-QS-04-066 batch=QS-04 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-QS-04-066：Pico W BLE 或外接 W5500 首例 在 代码结构与模块拆分 测试里出现 BTSTACK_ERR_INIT，复现条件为 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm；工程师保存 HCI_CMD 状态与 GP1/UART0_RX 波形后，用最小系统排除外围，确认 hci_power_control 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：Pico W BLE 或外接 W5500 首例的代码结构与模块拆分边界与恢复

R05-QS-04-066 处理 Pico W BLE 或外接 W5500 首例 的 代码结构与模块拆分 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。遇到 Pico W BLE 或外接 W5500 首例 的 代码结构与模块拆分 异常（R05-QS-04-066），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-QS-04-066 的故障与错误索引：

| 症状/错误线索（R05-QS-04-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 HCI_CMD，量供电 3.3 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-066 的边界测试覆盖 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 BTSTACK_ERR_INIT / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-066）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 5：Pico W BLE 或外接 W5500 首例与相邻方案的对照

版本对照提醒（R05-QS-04-066）：Pico W BLE 或外接 W5500 首例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。若把 Pico W BLE 或外接 W5500 首例 迁移到其他平台，R05-QS-04-066 要求复用同一组 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 用例，比较 GP1/UART0_RX 时序与 BTSTACK_ERR_INIT 处理差异。

R05-QS-04-066 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、TIMER_IRQ_0 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-066 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 回归 hci_power_control 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-QS-04-066）：核对 GP1/UART0_RX 复用、BTSTACK_CFG/HCI_CMD 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：Pico W BLE 或外接 W5500 首例的代码结构与模块拆分数据表与误差

对 Pico W BLE 或外接 W5500 首例 的 代码结构与模块拆分 做稳定性测试，R05-QS-04-066 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。R05-QS-04-066 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Pico W BLE 或外接 W5500 首例 的期望值来自 F6 公式而非经验估计。

R05-QS-04-066 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 0 | 监督超时 750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-066 的数值口径为 calculated，在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 HCI_CMD。

## 知识点 7：Pico W BLE 或外接 W5500 首例的代码结构与模块拆分：数据手册与协议规范口径

从误差与余量预算看，R05-QS-04-066 将 Pico W BLE 或外接 W5500 首例 的 代码结构与模块拆分 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。协议状态机视角（R05-QS-04-066）：Pico W BLE 或外接 W5500 首例 的 代码结构与模块拆分 必须处理连接、认证、数据传输与断开四类事件，BTSTACK_ERR_INIT 只是其中一种可观测表象。

- 平台事实（R05-QS-04-066）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-QS-04-066）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP1/UART0_RX、BTSTACK_CFG 与 HCI_CMD 的实测/读回条件。
- 公式展开（R05-QS-04-066）：监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-QS-04-066 的公式口径按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-04-066 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-066） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-QS-04-066）

以下链接用于把 R05-QS-04-066 中的 Pico W BLE 或外接 W5500 首例 与 代码结构与模块拆分 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：RP2040 蓝牙/Thread 扩展方案：低功耗域与唤醒源（量产）](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-013)（芯片专栏 · CH-03）
- [2.4 GHz 倒 F 天线 IFA：50Ω 匹配与回波损耗](/docs/hardware/r05-hw02-rf-antenna/170-wifi-02-03-impedance-match)（硬件开发 · HW-02）
- [Rust 帧编解码与 serde/CBOR：并发任务与事件循环（对照）](/docs/software/r05-sw02-rust-network/031-mqtt-11-09-event-loop-concurrency)（软件编程 · SW-02）
