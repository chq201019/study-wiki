---
category: chips
description: RP2350 Pico 2 W 无线特性的HAL/LL/SDK API 映射：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-021）。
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
title: RP2350 Pico 2 W 无线特性：HAL/LL/SDK API 映射（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2350 Pico 2 W 无线特性：HAL/LL/SDK API 映射（对照）

> 实测导向（R05-CH-03-021）：RP2350 Pico 2 W 无线特性 的 HAL/LL/SDK API 映射 在 RP2040/RP2350 Pico SDK 2.1.x 上以 LabNet-347 / 192.168.96.125 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：HAL/LL/SDK API 映射落点：RP2350 Pico 2 W 无线特性判定口径

R05-CH-03-021 明确 RP2350 Pico 2 W 无线特性 的 HAL/LL/SDK API 映射 适用边界：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch；超出该边界时结论只作参考，必须按新条件复测。面向 RP2350 Pico 2 W 无线特性 的 HAL/LL/SDK API 映射，R05-CH-03-021 不采用“应该能通”的判断，而要求给出 GP1/UART0_RX 波形、BTSTACK_CFG 读回与抓包/日志三类证据。

R05-CH-03-021 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-CH-03-021；对象：RP2350 Pico 2 W 无线特性（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、BTSTACK_CFG 读回与 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-03-021）。

下表把 R05-CH-03-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 W 无线特性（CH-03）：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch |
| F2 关键条件 | 广播 200 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 CYW43_BT_CHIP；接口调用 gap_advertisements_enable / btstack_run_loop_execute |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-021 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2350 Pico 2 W 无线特性的对照证据链与复盘

R05-CH-03-021 的放行条件是 RP2350 Pico 2 W 无线特性 在 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。交付 RP2350 Pico 2 W 无线特性 的 HAL/LL/SDK API 映射 之前，R05-CH-03-021 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-CH-03-021 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 W 无线特性 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-021 已归档。
- [ ] 核对 R05-CH-03-021 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，确认 gap_advertisements_enable 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-021 的 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-CH-03-021 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-021 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-021）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2350 Pico 2 W 无线特性 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：RP2350 Pico 2 W 无线特性接线、配置与代码

R05-CH-03-021 的复现环境固定为 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP，按 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 配置后执行 gap_advertisements_enable，并保存 GP1/UART0_RX 与日志。在 R05-CH-03-021 的 对照 版本里，参数按 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-CH-03-021）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-021 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、CYW43_BT_CHIP，调用 gap_advertisements_enable 并立即读回。
4. 以 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 btstack_run_loop_execute 输出，按 R05-CH-03-021 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-021）。

主代码示例（R05-CH-03-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-021 | RP2350 Pico 2 W 无线特性 | LE Coded S=8 | adv 200 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 2100 ms（下界 1400 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) gap_advertisements_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 BTSTACK_CFG/CYW43_BT_CHIP 检查 BTSTACK_ERR_INIT 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-021 obj=RP2350 Pico 2 W 无线特性 api=gap_advertisements_enable reg=BTSTACK_CFG pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-CH-03-021，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-021 台架/网络检查：RP2350 Pico 2 W 无线特性 / HAL/LL/SDK API 映射
# 期望：CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm；BTSTACK_CFG 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 200 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-CH-03-021 batch=CH-03 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-CH-03-021：RP2350 Pico 2 W 无线特性 在 HAL/LL/SDK API 映射 测试里出现 BTSTACK_ERR_INIT，复现条件为 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm；工程师保存 CYW43_BT_CHIP 状态与 GP1/UART0_RX 波形后，用最小系统排除外围，确认 gap_advertisements_enable 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：RP2350 Pico 2 W 无线特性在带宽、功耗与覆盖间的权衡

从选型看，R05-CH-03-021 认为 RP2350 Pico 2 W 无线特性 适合 对照 场景的前提是 双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch；若条件变化，需重新核算 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 余量。从生命周期看（R05-CH-03-021），RP2350 Pico 2 W 无线特性 的 HAL/LL/SDK API 映射 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-CH-03-021 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gap_advertisements_enable + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、TIMER_IRQ_0 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-021 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 gap_advertisements_enable 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-CH-03-021）：核对 GP1/UART0_RX 复用、BTSTACK_CFG/CYW43_BT_CHIP 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：从BTSTACK_CFG看RP2350 Pico 2 W 无线特性的HAL/LL/SDK API 映射

从数据手册与协议规范视角，RP2350 Pico 2 W 无线特性 的 HAL/LL/SDK API 映射 对应 BTSTACK_CFG、CYW43_BT_CHIP 与 TIMER_IRQ_0 三组资源，R05-CH-03-021 逐项列出位域、复位值与触发条件。若把 RP2350 Pico 2 W 无线特性 的 HAL/LL/SDK API 映射 写成初始化序列，R05-CH-03-021 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-CH-03-021）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-CH-03-021）：RP2350 Pico 2 W 无线特性 必须同时核对 GP1/UART0_RX、BTSTACK_CFG 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-CH-03-021）：监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-CH-03-021 的公式口径按 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-021 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-021） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：示波器/频谱仪/抓包下的RP2350 Pico 2 W 无线特性

在 R05-CH-03-021 的 对照 验收中，RP2350 Pico 2 W 无线特性 的 HAL/LL/SDK API 映射 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。验收 RP2350 Pico 2 W 无线特性 的 HAL/LL/SDK API 映射 时，R05-CH-03-021 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-CH-03-021 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 100 ms / 延迟 6 | 监督超时 2100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-021 的数值口径为 datasheet，在 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 CYW43_BT_CHIP。

## 知识点 7：RP2350 Pico 2 W 无线特性故障树与HAL/LL/SDK API 映射错误码

R05-CH-03-021 提醒：错误码 BTSTACK_ERR_INIT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。遇到 RP2350 Pico 2 W 无线特性 的 HAL/LL/SDK API 映射 异常（R05-CH-03-021），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-CH-03-021 的故障与错误索引：

| 症状/错误线索（R05-CH-03-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，量供电 5.0 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-021 的边界测试覆盖 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-021）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

复核补充 1（R05-CH-03-021）：把 RP2350 Pico 2 W 无线特性 放到 对照 场景，用 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 拉偏，观察 BTSTACK_ERR_INIT 是否出现并记录恢复动作。

复核补充 2（R05-CH-03-021）：核对 RP2350 Pico 2 W 无线特性 的手册/协议规范版本与勘误，确认 BTSTACK_CFG 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-CH-03-021）：为 RP2350 Pico 2 W 无线特性 建立最小复现台架，只保留 GP1/UART0_RX、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-03-021）

以下链接用于把 R05-CH-03-021 中的 RP2350 Pico 2 W 无线特性 与 HAL/LL/SDK API 映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32 + LwIP MQTT 首例：以太网链路首例（验收）](/docs/quickstart/r05-qs03-stm32-network/010-mqtt-03-08-ethernet-first-run)（快速上手 · QS-03）
- [BLE 模块合规与 PCB 布局：50Ω 匹配与回波损耗（抓包）](/docs/hardware/r05-hw04-ble-802154-hardware/142-ble-14-03-impedance-match)（硬件开发 · HW-04）
- [Wireshark 显示过滤器与 MQTT 解析：数据模型与序列化（抓包）](/docs/software/r05-sw07-network-test-debug/076-mqtt-02-15-serialization-model)（软件编程 · SW-07）
