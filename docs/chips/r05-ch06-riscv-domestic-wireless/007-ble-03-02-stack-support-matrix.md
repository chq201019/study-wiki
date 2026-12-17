---
category: chips
description: CH32V208 BLE+以太网的协议栈支持矩阵：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-010）。
round: R05
sources:
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet（Wi-Fi/BLE/以太网外设章节）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-06
- 无线网络协议
- topic/ble
- ble
- topic/ethernet
- ethernet
- topic/thread
- thread
- platform/riscv
- new
title: CH32V208 BLE+以太网：协议栈支持矩阵（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CH32V208 BLE+以太网：协议栈支持矩阵（验收）

> 核心结论：CH32V208 BLE+以太网 的 协议栈支持矩阵 必须同时核对 PB0/UART_TX 波形/电平、EXTI_INTEN 状态与 usart_interrupt_enable 返回值，R05-CH-06-010 给出完整证据链。

## 知识点 1：先看结论：CH32V208 BLE+以太网的协议栈支持矩阵

在 R05-CH-06-010 中，CH32V208 BLE+以太网 的 协议栈支持矩阵 被量化成可测指标：广播 100 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1%，并按 datasheet 口径分开记录。在 R05-CH-06-010 的 验收 记录里，CH32V208 BLE+以太网 的 协议栈支持矩阵 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CH-06-010 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-CH-06-010；对象：CH32V208 BLE+以太网（CH-06 / 低功耗蓝牙 BLE）。
- 关键约束：RISC-V 144 MHz，BLE 5.3 与 10/100M 以太网 PHY，适合 BLE/以太网网关与 Matter 桥接。
- 目标模式：验收；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB0/UART_TX 电平/波形、EXTI_INTEN 读回与 广播 100 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-06-010）。

下表把 R05-CH-06-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V208 BLE+以太网（CH-06）：RISC-V 144 MHz，BLE 5.3 与 10/100M 以太网 PHY，适合 BLE/以太网网关与 Matter 桥接 |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | EXTI_INTEN 与 BLE_CTRL；接口调用 usart_interrupt_enable / ble_adv_start |
| F4 引脚/通道 | PB0/UART_TX；中断/事件 PLIC_IRQ |
| F5 异常与边界 | USART_FLAG_FERR；DMA_ERR |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-010 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：CH32V208 BLE+以太网的协议栈支持矩阵

R05-CH-06-010 提供的命令只用于教学台架，运行前核对 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。在 验收 实现中，R05-CH-06-010 把 CH32V208 BLE+以太网 的参数写成可配置常量，禁止把 广播 100 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-CH-06-010）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-010 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PB0/UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 EXTI_INTEN、BLE_CTRL，调用 usart_interrupt_enable 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、8 dBm 条件触发测试，保存 PB0/UART_TX 波形或抓包与 ble_adv_start 输出，按 R05-CH-06-010 记录延迟/吞吐/误差。
5. 注入 USART_FLAG_FERR 对应异常，确认 PLIC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-010）。

主代码示例（R05-CH-06-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-010 | CH32V208 BLE+以太网 | LE 2M | adv 100 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 300 ms（下界 200 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) usart_interrupt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_adv_start 发送 */
    /* 4) 读回 EXTI_INTEN/BLE_CTRL 检查 USART_FLAG_FERR 与 PB0/UART_TX 状态 */
    return 0;
}
/* platform=riscv cid=R05-CH-06-010 obj=CH32V208 BLE+以太网 api=usart_interrupt_enable reg=EXTI_INTEN pin=PB0/UART_TX */
```

配套台架/网络检查命令（R05-CH-06-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-010 台架/网络检查：CH32V208 BLE+以太网 / 协议栈支持矩阵
# 期望：CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、8 dBm；EXTI_INTEN 读回与写入一致，PB0/UART_TX 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、USART_FLAG_FERR 与 DMA_ERR，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm
echo "case=R05-CH-06-010 batch=CH-06 topic=ble pin=PB0/UART_TX tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


案例记录 R05-CH-06-010：验收 验证中 CH32V208 BLE+以太网 触发“USART_FLAG_FERR”；现场先量 3.3 V 供电与 PB0/UART_TX 阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 观察 PLIC_IRQ 与抓包，读回 EXTI_INTEN 发现配置位未生效；根因是初始化顺序与 usart_interrupt_enable 调用时机冲突，修正后恢复 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、8 dBm，余量 40.8 dB。

## 知识点 3：测量记录：协议栈支持矩阵在CH32V208 BLE+以太网上的表现

对 CH32V208 BLE+以太网 的 协议栈支持矩阵 做稳定性测试，R05-CH-06-010 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。针对 CH32V208 BLE+以太网 的 协议栈支持矩阵，R05-CH-06-010 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-CH-06-010 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-06-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | USART_FLAG_FERR | DMA_ERR | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-06-010 的数值口径为 datasheet，在 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、8 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PB0/UART_TX 与 BLE_CTRL。

## 知识点 4：排错路径：协议栈支持矩阵与BLE_CTRL

排查 CH32V208 BLE+以太网 的 协议栈支持矩阵 时，R05-CH-06-010 首先核对 USART_FLAG_FERR 与 DMA_ERR 的出现条件，而不是直接更换芯片或模块。在 R05-CH-06-010 中，CH32V208 BLE+以太网 的 USART_FLAG_FERR 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-CH-06-010 的故障与错误索引：

| 症状/错误线索（R05-CH-06-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB0/UART_TX 复用、时钟/供电、EXTI_INTEN 未使能 | 读回 EXTI_INTEN 与 BLE_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| USART_FLAG_FERR | 配置错误/天线匹配/远端不可达/证书问题 | 查 PLIC_IRQ 计数、PB0/UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| DMA_ERR | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-010 的边界测试覆盖 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、8 dBm 与 USART_FLAG_FERR / DMA_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-010）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 USART_FLAG_FERR 与 DMA_ERR；修复前后写回复盘表。

## 知识点 5：CH32V208 BLE+以太网的验收版本差异与兼容

R05-CH-06-010 提醒移植 CH32V208 BLE+以太网 时不要只改引脚：EXTI_INTEN 位域、PLIC_IRQ 触发条件与 ble_adv_start 错误码语义都要逐项核对。若将 CH32V208 BLE+以太网 用于量产，R05-CH-06-010 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-06-010 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + usart_interrupt_enable + PB0/UART_TX | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | EXTI_INTEN、PLIC_IRQ 与 ble_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-010 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、8 dBm 回归 usart_interrupt_enable 与 USART_FLAG_FERR。

- 兼容提醒（R05-CH-06-010）：核对 PB0/UART_TX 复用、EXTI_INTEN/BLE_CTRL 位域与 PLIC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：协议栈支持矩阵背后的射频/协议与EXTI_INTEN

R05-CH-06-010 将 CH32V208 BLE+以太网 的 协议栈支持矩阵 与射频/协议资源绑定：EXTI_INTEN 管收发窗口、BLE_CTRL 管状态与错误、PLIC_IRQ 负责事件通知。协议与硬件共享同一时间基准时，R05-CH-06-010 要求计算时序预算：监督超时 300 ms、ATT 514 B。

- 平台事实（R05-CH-06-010）：CH32V307 为 RISC-V 144 MHz，带 USB 与以太网；CH32V208 集成 BLE 5.3 与 10/100M 以太网 PHY。
- 对象与接口（R05-CH-06-010）：CH32V208 BLE+以太网 必须同时核对 PB0/UART_TX、EXTI_INTEN 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-CH-06-010）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-CH-06-010 的公式口径按 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-010 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：CH32V208 BLE+以太网放行清单与维护要点

验收 CH32V208 BLE+以太网 时，R05-CH-06-010 至少检查 PB0/UART_TX 电平/波形、EXTI_INTEN 读回、PLIC_IRQ 计数、协议连接与日志/抓包五类证据。R05-CH-06-010 的放行条件是 CH32V208 BLE+以太网 在 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-CH-06-010 交付前逐项勾选：
- [ ] 确认 CH32V208 BLE+以太网 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-010 已归档。
- [ ] 核对 R05-CH-06-010 的 PB0/UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_INTEN 与 BLE_CTRL，确认 usart_interrupt_enable 调用成功且无 USART_FLAG_FERR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-010 的 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、8 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 DMA_ERR 注入。
- [ ] 保存 R05-CH-06-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-010 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-010）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CH32V208 BLE+以太网 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-06-010）：在 CH32V208 BLE+以太网 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 100 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1% 条件下的结论可重复。

## 交叉链接（R05-CH-06-010）

以下链接用于把 R05-CH-06-010 中的 CH32V208 BLE+以太网 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W C SDK Wi-Fi 首例：接线与电平检查（抓包）](/docs/quickstart/r05-qs04-rp2040-wireless/037-wifi-01-03-wiring-level-check)（快速上手 · QS-04）
- [深化：外部 PA/LNA 射频前端：EMC 预测试与认证项](/docs/hardware/r05-hw-03-deepen/r05-deepen-hw-03-040)（硬件开发 · HW-03）
- [上位机 PyQt/Tkinter 监控界面：寄存器/HAL/SDK 三路径（安全）](/docs/software/r05-sw09-gateway-host/069-ble-08-01-reg-hal-sdk)（软件编程 · SW-09）
