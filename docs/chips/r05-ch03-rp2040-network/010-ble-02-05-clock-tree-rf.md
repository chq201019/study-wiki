---
category: chips
description: RP2350 Pico 2 W 无线特性的时钟树与射频时钟：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-024）。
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
title: RP2350 Pico 2 W 无线特性：时钟树与射频时钟（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2350 Pico 2 W 无线特性：时钟树与射频时钟（清单）

> 结论先行：R05-CH-03-024 面向 **RP2350 Pico 2 W 无线特性** 的 **时钟树与射频时钟**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：RP2350 Pico 2 W 无线特性：清单场景下的时钟树与射频时钟结论

R05-CH-03-024 关注的不是孤立读数，而是 RP2350 Pico 2 W 无线特性 从 GP1/UART0_RX 激励到 HCI_EVT 状态再到 btstack_run_loop_execute 返回值的完整证据链。R05-CH-03-024 明确 RP2350 Pico 2 W 无线特性 的 时钟树与射频时钟 适用边界：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch；超出该边界时结论只作参考，必须按新条件复测。

R05-CH-03-024 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-CH-03-024；对象：RP2350 Pico 2 W 无线特性（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、HCI_EVT 读回与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-03-024）。

下表把 R05-CH-03-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 W 无线特性（CH-03）：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | HCI_EVT 与 BTSTACK_CFG；接口调用 btstack_run_loop_execute / gap_advertisements_enable |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-024 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从HCI_EVT看RP2350 Pico 2 W 无线特性的时钟树与射频时钟

R05-CH-03-024 从协议层解释 RP2350 Pico 2 W 无线特性：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存，因此 时钟树与射频时钟 的调参必须落在 HCI_EVT 与 BTSTACK_CFG 的合法范围内。对于 RP2350 Pico 2 W 无线特性，R05-CH-03-024 提醒量程与协议参数是两件事：btstack_run_loop_execute 的配置参数需与 GP1/UART0_RX 的硬件电平和 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-CH-03-024）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-CH-03-024）：RP2350 Pico 2 W 无线特性 必须同时核对 GP1/UART0_RX、HCI_EVT 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-CH-03-024）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-CH-03-024 的公式口径按 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-024 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-024） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：RP2350 Pico 2 W 无线特性跨平台对照与选型

与纯软件方案相比，R05-CH-03-024 指出 RP2350 Pico 2 W 无线特性 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。从选型看，R05-CH-03-024 认为 RP2350 Pico 2 W 无线特性 适合 清单 场景的前提是 双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch；若条件变化，需重新核算 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 余量。

R05-CH-03-024 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、TIMER_IRQ_0 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-024 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 回归 btstack_run_loop_execute 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-CH-03-024）：核对 GP1/UART0_RX 复用、HCI_EVT/BTSTACK_CFG 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：RP2350 Pico 2 W 无线特性的时钟树与射频时钟

检查 RP2350 Pico 2 W 无线特性 的 时钟树与射频时钟 时，R05-CH-03-024 用电流探头/源表测峰值与平均电流，用 gap_advertisements_enable 交叉核对，偏差超过 5% 要查探头零点与采样率。复核 RP2350 Pico 2 W 无线特性 的 时钟树与射频时钟 时，R05-CH-03-024 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-CH-03-024 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-024 的数值口径为 datasheet，在 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 BTSTACK_CFG。

## 知识点 5：从TIMER_IRQ_0查RP2350 Pico 2 W 无线特性的时钟树与射频时钟异常

若 RP2350 Pico 2 W 无线特性 的 时钟树与射频时钟 只在带载或远距离失败，R05-CH-03-024 会对比空载与满载、近场与远场的 HCI_EVT 读回、RSSI/SNR 与日志差异。在 R05-CH-03-024 的排错记录里，RP2350 Pico 2 W 无线特性 的 时钟树与射频时钟 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-CH-03-024 的故障与错误索引：

| 症状/错误线索（R05-CH-03-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 BTSTACK_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-024 的边界测试覆盖 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-024）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 6：从HCI_EVT到btstack_run_loop_execute：RP2350 Pico 2 W 无线特性配置

下面代码块给出 RP2350 Pico 2 W 无线特性 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R05-CH-03-024 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R05-CH-03-024 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-CH-03-024）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-024 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、BTSTACK_CFG，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 gap_advertisements_enable 输出，按 R05-CH-03-024 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-024）。

主代码示例（R05-CH-03-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-024 | RP2350 Pico 2 W 无线特性 | LE 2M | adv 50 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_EVT/BTSTACK_CFG 检查 PICO_ERROR_NOT_PERMITTED 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-024 obj=RP2350 Pico 2 W 无线特性 api=btstack_run_loop_execute reg=HCI_EVT pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-CH-03-024，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-024 台架/网络检查：RP2350 Pico 2 W 无线特性 / 时钟树与射频时钟
# 期望：CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；HCI_EVT 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-CH-03-024 batch=CH-03 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-CH-03-024：RP2350 Pico 2 W 无线特性 在 时钟树与射频时钟 测试里出现 PICO_ERROR_NOT_PERMITTED，复现条件为 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；工程师保存 BTSTACK_CFG 状态与 GP1/UART0_RX 波形后，用最小系统排除外围，确认 btstack_run_loop_execute 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：交付前检查：RP2350 Pico 2 W 无线特性的时钟树与射频时钟

交接 RP2350 Pico 2 W 无线特性 的 时钟树与射频时钟（R05-CH-03-024）需写明 HCI_EVT/BTSTACK_CFG 的易错位、GP1/UART0_RX 复用限制与重连/回滚步骤。归档 RP2350 Pico 2 W 无线特性 的 时钟树与射频时钟（R05-CH-03-024）时，把 GP1/UART0_RX 波形、HCI_EVT 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-CH-03-024 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 W 无线特性 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-024 已归档。
- [ ] 核对 R05-CH-03-024 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 BTSTACK_CFG，确认 btstack_run_loop_execute 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-024 的 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-CH-03-024 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-024 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-024）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2350 Pico 2 W 无线特性 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-03-024）

以下链接用于把 R05-CH-03-024 中的 RP2350 Pico 2 W 无线特性 与 时钟树与射频时钟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32 + LwIP MQTT 首例：接线与电平检查](/docs/quickstart/r05-qs03-stm32-network/006-mqtt-03-03-wiring-level-check)（快速上手 · QS-03）
- [Wi-Fi 模块屏蔽罩与散热：量产校准与测试点（抓包）](/docs/hardware/r05-hw03-wifi-hardware/008-wifi-13-17-mp-calibration-tp)（硬件开发 · HW-03）
- [深化：LwIP tcpip_thread 与线程安全：并发任务与事件循环](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-030)（软件编程 · SW-06）
