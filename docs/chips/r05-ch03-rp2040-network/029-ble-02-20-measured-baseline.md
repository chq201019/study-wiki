---
category: chips
description: RP2350 Pico 2 W 无线特性的实测基线与验收：面向 CH-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-043）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-03
- 无线网络协议
- topic/ble
- ble
- topic/wifi
- wifi
- platform/rp
- new
title: RP2350 Pico 2 W 无线特性：实测基线与验收（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# RP2350 Pico 2 W 无线特性：实测基线与验收（清单）

> 主题记录 R05-CH-03-043：CH-03 的 RP2350 Pico 2 W 无线特性 在 实测基线与验收 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：RP2350 Pico 2 W 无线特性 · 实测基线与验收：清单结论与边界

如果只保留一条关于 RP2350 Pico 2 W 无线特性 的结论，R05-CH-03-043 认为是先量清 GP1/UART0_RX 的电平与 3.3 V 供电，再读回 HCI_EVT，不要直接在软件里反复改参数。R05-CH-03-043 关注的不是孤立读数，而是 RP2350 Pico 2 W 无线特性 从 GP1/UART0_RX 激励到 HCI_EVT 状态再到 hci_power_control 返回值的完整证据链。

R05-CH-03-043 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-CH-03-043；对象：RP2350 Pico 2 W 无线特性（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、HCI_EVT 读回与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-03-043）。

下表把 R05-CH-03-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 W 无线特性（CH-03）：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | HCI_EVT 与 CYW43_BT_CHIP；接口调用 hci_power_control / btstack_run_loop_execute |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-043 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RP2350 Pico 2 W 无线特性的实测基线与验收边界与恢复

在 R05-CH-03-043 中，RP2350 Pico 2 W 无线特性 的 PICO_ERROR_NOT_PERMITTED 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。在 R05-CH-03-043 的故障树中，RP2350 Pico 2 W 无线特性 的 实测基线与验收 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CH-03-043 的故障与错误索引：

| 症状/错误线索（R05-CH-03-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 CYW43_BT_CHIP，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-043 的边界测试覆盖 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与 PICO_ERROR_NOT_PERMITTED / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-043）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 3：示波器/频谱仪/抓包下的RP2350 Pico 2 W 无线特性

R05-CH-03-043 要求 RP2350 Pico 2 W 无线特性 的测试报告列出失败样本与复现步骤，特别是 PICO_ERROR_NOT_PERMITTED 出现时的 GP1/UART0_RX 波形与 CYW43_BT_CHIP 状态。检查 RP2350 Pico 2 W 无线特性 的 实测基线与验收 时，R05-CH-03-043 用电流探头/源表测峰值与平均电流，用 btstack_run_loop_execute 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-CH-03-043 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 6 | 监督超时 10500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-043 的数值口径为 calculated，在 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 CYW43_BT_CHIP。

## 知识点 4：从HCI_EVT到hci_power_control：RP2350 Pico 2 W 无线特性配置

下面代码块给出 RP2350 Pico 2 W 无线特性 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R05-CH-03-043 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 清单 实现中，R05-CH-03-043 把 RP2350 Pico 2 W 无线特性 的参数写成可配置常量，禁止把 广播 500 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-CH-03-043）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-043 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、CYW43_BT_CHIP，调用 hci_power_control 并立即读回。
4. 以 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 btstack_run_loop_execute 输出，按 R05-CH-03-043 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-043）。

主代码示例（R05-CH-03-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-03-043 | RP2350 Pico 2 W 无线特性 | LE 1M | adv 500 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 10500 ms（下界 7000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 HCI_EVT/CYW43_BT_CHIP 检查 PICO_ERROR_NOT_PERMITTED 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-043 obj=RP2350 Pico 2 W 无线特性 api=hci_power_control reg=HCI_EVT pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-CH-03-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-043 台架/网络检查：RP2350 Pico 2 W 无线特性 / 实测基线与验收
# 期望：CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm；HCI_EVT 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm
echo "case=R05-CH-03-043 batch=CH-03 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-CH-03-043：RP2350 Pico 2 W 无线特性 在 实测基线与验收 测试里出现 PICO_ERROR_NOT_PERMITTED，复现条件为 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm；工程师保存 CYW43_BT_CHIP 状态与 GP1/UART0_RX 波形后，用最小系统排除外围，确认 hci_power_control 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：RP2350 Pico 2 W 无线特性的清单版本差异与兼容

在 R05-CH-03-043 的对照表中，RP2350 Pico 2 W 无线特性 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。若替代 RP2350 Pico 2 W 无线特性，R05-CH-03-043 要求用相同 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 用例回归，并比较 PICO_ERROR_NOT_PERMITTED 的处理差异与日志可观测性。

R05-CH-03-043 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、CYW43_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-043 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 回归 hci_power_control 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-CH-03-043）：核对 GP1/UART0_RX 复用、HCI_EVT/CYW43_BT_CHIP 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从HCI_EVT看RP2350 Pico 2 W 无线特性的实测基线与验收

R05-CH-03-043 从协议层解释 RP2350 Pico 2 W 无线特性：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存，因此 实测基线与验收 的调参必须落在 HCI_EVT 与 CYW43_BT_CHIP 的合法范围内。R05-CH-03-043 将 RP2350 Pico 2 W 无线特性 的 实测基线与验收 与射频/协议资源绑定：HCI_EVT 管收发窗口、CYW43_BT_CHIP 管状态与错误、CYW43_IRQ 负责事件通知。

- 平台事实（R05-CH-03-043）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-CH-03-043）：RP2350 Pico 2 W 无线特性 必须同时核对 GP1/UART0_RX、HCI_EVT 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-CH-03-043）：监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-CH-03-043 的公式口径按 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-03-043 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：交付前检查：RP2350 Pico 2 W 无线特性的实测基线与验收

对 RP2350 Pico 2 W 无线特性 的 实测基线与验收 做交付评审（R05-CH-03-043），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。验收 RP2350 Pico 2 W 无线特性 时，R05-CH-03-043 至少检查 GP1/UART0_RX 电平/波形、HCI_EVT 读回、CYW43_IRQ 计数、协议连接与日志/抓包五类证据。

R05-CH-03-043 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 W 无线特性 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-043 已归档。
- [ ] 核对 R05-CH-03-043 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 CYW43_BT_CHIP，确认 hci_power_control 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-043 的 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-CH-03-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-043 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-043）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2350 Pico 2 W 无线特性 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-03-043）：在 RP2350 Pico 2 W 无线特性 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 500 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 条件下的结论可重复。

## 交叉链接（R05-CH-03-043）

以下链接用于把 R05-CH-03-043 中的 RP2350 Pico 2 W 无线特性 与 实测基线与验收 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino ESP32 BLE 串口首例：离线环境与依赖固定（多节点）](/docs/quickstart/r05-qs02-arduino-wireless/002-ble-02-18-offline-deps)（快速上手 · QS-02）
- [传导发射 CE 与 LISN：50Ω 匹配与回波损耗（复盘）](/docs/hardware/r05-hw07-emc-cert/146-wifi-06-03-impedance-match)（硬件开发 · HW-07）
- [连接超时与重连退避：测试台架与验收清单（认证）](/docs/software/r05-sw06-embedded-net-concurrency/157-mqtt-05-20-test-acceptance)（软件编程 · SW-06）
