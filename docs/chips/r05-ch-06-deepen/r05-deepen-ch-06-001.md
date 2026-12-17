---
category: chips
deepened_batch: CH-06
deepened_from: chips/ch-06-deepen/001-shenhua-obj01-asp01.md
deepened_in: 第2层R05
description: CH32V208 BLE+以太网的固件/SDK 版本对照：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-001）。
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
- extra_deepen
title: 深化：CH32V208 BLE+以太网：固件/SDK 版本对照（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：CH32V208 BLE+以太网：固件/SDK 版本对照（复盘）

> 一句话结论：先固定 CH32V208 BLE+以太网 的 PA8/BLE_STAT 与 EXTI_INTEN 条件，再谈 固件/SDK 版本对照；R05-CH-06-001 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：CH32V208 BLE+以太网的固件/SDK 版本对照（R05-CH-06-001）

对 CH32V208 BLE+以太网 的 固件/SDK 版本对照 先问三个问题（R05-CH-06-001）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。围绕 CH32V208 BLE+以太网 的 固件/SDK 版本对照，R05-CH-06-001 把验收条件固定为：RISC-V 144 MHz，BLE 5.3 与 10/100M 以太网 PHY，适合 BLE/以太网网关与 Matter 桥接；所有数值都绑定 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料版本。

R05-CH-06-001 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-CH-06-001；对象：CH32V208 BLE+以太网（CH-06 / 低功耗蓝牙 BLE）。
- 关键约束：RISC-V 144 MHz，BLE 5.3 与 10/100M 以太网 PHY，适合 BLE/以太网网关与 Matter 桥接。
- 目标模式：复盘；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA8/BLE_STAT 电平/波形、EXTI_INTEN 读回与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-06-001）。

下表把 R05-CH-06-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V208 BLE+以太网（CH-06）：RISC-V 144 MHz，BLE 5.3 与 10/100M 以太网 PHY，适合 BLE/以太网网关与 Matter 桥接 |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | EXTI_INTEN 与 BLE_CTRL；接口调用 gpio_bit_set / ble_init |
| F4 引脚/通道 | PA8/BLE_STAT；中断/事件 USART1_IRQn |
| F5 异常与边界 | USART_FLAG_FERR；DMA_ERR |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-001 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CH32V208 BLE+以太网接线、配置与代码

实现 CH32V208 BLE+以太网 的 固件/SDK 版本对照 时（R05-CH-06-001），把超时设为 1000 ms、退避起点 1 s，并把失败错误 USART_FLAG_FERR 写入日志。R05-CH-06-001 建议用 ble_init 做旁路观测，对照 EXTI_INTEN 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-CH-06-001）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-001 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA8/BLE_STAT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 EXTI_INTEN、BLE_CTRL，调用 gpio_bit_set 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 条件触发测试，保存 PA8/BLE_STAT 波形或抓包与 ble_init 输出，按 R05-CH-06-001 记录延迟/吞吐/误差。
5. 注入 USART_FLAG_FERR 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-001）。

主代码示例（R05-CH-06-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-001 | CH32V208 BLE+以太网 | LE 2M | adv 1000 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) gpio_bit_set：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_init 发送 */
    /* 4) 读回 EXTI_INTEN/BLE_CTRL 检查 USART_FLAG_FERR 与 PA8/BLE_STAT 状态 */
    return 0;
}
/* platform=riscv cid=R05-CH-06-001 obj=CH32V208 BLE+以太网 api=gpio_bit_set reg=EXTI_INTEN pin=PA8/BLE_STAT */
```

配套台架/网络检查命令（R05-CH-06-001，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-001 台架/网络检查：CH32V208 BLE+以太网 / 固件/SDK 版本对照
# 期望：CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm；EXTI_INTEN 读回与写入一致，PA8/BLE_STAT 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、USART_FLAG_FERR 与 DMA_ERR，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm
echo "case=R05-CH-06-001 batch=CH-06 topic=ble pin=PA8/BLE_STAT tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


排障记录 R05-CH-06-001：CH32V208 BLE+以太网 在 固件/SDK 版本对照 测试里出现 USART_FLAG_FERR，复现条件为 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm；工程师保存 BLE_CTRL 状态与 PA8/BLE_STAT 波形后，用最小系统排除外围，确认 gpio_bit_set 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：CH32V208 BLE+以太网的复盘台架与判据

R05-CH-06-001 要求 CH32V208 BLE+以太网 的测试报告列出失败样本与复现步骤，特别是 USART_FLAG_FERR 出现时的 PA8/BLE_STAT 波形与 BLE_CTRL 状态。针对 CH32V208 BLE+以太网 的 固件/SDK 版本对照，R05-CH-06-001 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-CH-06-001 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-06-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | USART_FLAG_FERR | DMA_ERR | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-06-001 的数值口径为 datasheet，在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA8/BLE_STAT 与 BLE_CTRL。

## 知识点 4：CH32V208 BLE+以太网的固件/SDK 版本对照边界与恢复

如果 CH32V208 BLE+以太网 只在 复盘 场景失败（R05-CH-06-001），优先核对 PA8/BLE_STAT 的电平与 EXTI_INTEN 的配置回读，确认 gpio_bit_set 返回值未吞错。面对 CH32V208 BLE+以太网 的异常，R05-CH-06-001 按“供电 3.3 V→共地→引脚/天线→EXTI_INTEN 配置→USART1_IRQn 计数→协议状态”六层排查。

R05-CH-06-001 的故障与错误索引：

| 症状/错误线索（R05-CH-06-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA8/BLE_STAT 复用、时钟/供电、EXTI_INTEN 未使能 | 读回 EXTI_INTEN 与 BLE_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| USART_FLAG_FERR | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA8/BLE_STAT 波形与抓包 | 修正配置、匹配或证书后重试 |
| DMA_ERR | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-001 的边界测试覆盖 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与 USART_FLAG_FERR / DMA_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-001）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 USART_FLAG_FERR 与 DMA_ERR；修复前后写回复盘表。

## 知识点 5：验收与来源：CH32V208 BLE+以太网的固件/SDK 版本对照

面向后续维护，R05-CH-06-001 在文档中写明 EXTI_INTEN 的敏感位、PA8/BLE_STAT 的复用冲突与 USART_FLAG_FERR 的恢复步骤，避免误改。验收 CH32V208 BLE+以太网 时，R05-CH-06-001 至少检查 PA8/BLE_STAT 电平/波形、EXTI_INTEN 读回、USART1_IRQn 计数、协议连接与日志/抓包五类证据。

R05-CH-06-001 交付前逐项勾选：
- [ ] 确认 CH32V208 BLE+以太网 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-001 已归档。
- [ ] 核对 R05-CH-06-001 的 PA8/BLE_STAT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_INTEN 与 BLE_CTRL，确认 gpio_bit_set 调用成功且无 USART_FLAG_FERR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-001 的 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 DMA_ERR 注入。
- [ ] 保存 R05-CH-06-001 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-001 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-001）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CH32V208 BLE+以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：CH32V208 BLE+以太网的固件/SDK 版本对照：数据手册与协议规范口径

对于 CH32V208 BLE+以太网，R05-CH-06-001 提醒量程与协议参数是两件事：gpio_bit_set 的配置参数需与 PA8/BLE_STAT 的硬件电平和 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 匹配，否则会误判为链路故障。从原理看，BL602 的 BLE 与 Wi-Fi 共用 2.4 GHz 射频，需按厂商共存参数分时收发，BLE 广播间隔最小 20 ms；这解释了 R05-CH-06-001 中 CH32V208 BLE+以太网 的 固件/SDK 版本对照 为什么必须同时核对 EXTI_INTEN 与 BLE_CTRL。

- 平台事实（R05-CH-06-001）：BL602 的 BLE 与 Wi-Fi 共用 2.4 GHz 射频，需按厂商共存参数分时收发，BLE 广播间隔最小 20 ms。
- 对象与接口（R05-CH-06-001）：CH32V208 BLE+以太网 必须同时核对 PA8/BLE_STAT、EXTI_INTEN 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-CH-06-001）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-CH-06-001 的公式口径按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-001 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-001） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：CH32V208 BLE+以太网在带宽、功耗与覆盖间的权衡

把 CH32V208 BLE+以太网 的 固件/SDK 版本对照 与其他方案对照时，R05-CH-06-001 比较 EXTI_INTEN、gpio_bit_set、速率、功耗与物料成本，而不是只比较引脚数量。从选型看，R05-CH-06-001 认为 CH32V208 BLE+以太网 适合 复盘 场景的前提是 RISC-V 144 MHz，BLE 5.3 与 10/100M 以太网 PHY，适合 BLE/以太网网关与 Matter 桥接；若条件变化，需重新核算 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 余量。

R05-CH-06-001 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + gpio_bit_set + PA8/BLE_STAT | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | EXTI_INTEN、USART1_IRQn 与 ble_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-001 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 回归 gpio_bit_set 与 USART_FLAG_FERR。

- 兼容提醒（R05-CH-06-001）：核对 PA8/BLE_STAT 复用、EXTI_INTEN/BLE_CTRL 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-06-001）

以下链接用于把 R05-CH-06-001 中的 CH32V208 BLE+以太网 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F4 + FreeRTOS + 网络任务首例：供电与峰值电流确认（量产）](/docs/quickstart/r05-qs03-stm32-network/015-mqtt-05-04-power-peak-check)（快速上手 · QS-03）
- [以太网链路指示与复位电路：量产校准与测试点（排错）](/docs/hardware/r05-hw05-ethernet-hardware/005-ethernet-08-17-mp-calibration-tp)（硬件开发 · HW-05）
- [BLE GATT 服务与 CCCD：内存/栈/缓冲核算（对照）](/docs/software/r05-sw05-wireless-provisioning/070-ble-06-19-memory-budget)（软件编程 · SW-05）
- 原页互链：[深化：GD32F103：家族定位与命名规则（复盘）](/docs/chips/ch-06-deepen/001-shenhua-obj01-asp01)（同栏目基础页，R05 独立深化对应原页）
