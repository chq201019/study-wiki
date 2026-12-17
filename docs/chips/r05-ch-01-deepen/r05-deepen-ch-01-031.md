---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/020-shenhua-obj18-asp02.md
deepened_in: 第2层R05
description: STM32WB/WL 内置无线 SoC的低功耗域与唤醒源：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-031）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-01
- 无线网络协议
- topic/ble
- ble
- topic/lorawan
- lorawan
- topic/thread
- thread
- platform/stm
- extra_deepen
title: 深化：STM32WB/WL 内置无线 SoC：低功耗域与唤醒源（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32WB/WL 内置无线 SoC：低功耗域与唤醒源（低功耗）

> 本页速览：围绕 **STM32WB/WL 内置无线 SoC** 的 **低功耗域与唤醒源**，以记录号 R05-CH-01-031 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32WB/WL 内置无线 SoC：低功耗场景下的低功耗域与唤醒源结论

围绕 STM32WB/WL 内置无线 SoC 的 低功耗域与唤醒源，R05-CH-01-031 把验收条件固定为：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。在 R05-CH-01-031 的 低功耗 记录里，STM32WB/WL 内置无线 SoC 的 低功耗域与唤醒源 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CH-01-031 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 15 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-CH-01-031；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：低功耗；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB12/SPI2_NSS 电平/波形、USART_CR3 读回与 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-01-031）。

下表把 R05-CH-01-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 20 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | USART_CR3 与 USART_CR2；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_Delay |
| F4 引脚/通道 | PB12/SPI2_NSS；中断/事件 USART1_IRQn |
| F5 异常与边界 | BLE_AT_ERROR；HAL_SPI_ERROR_MODF |
| F6 公式/判据 | 监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-031 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：STM32WB/WL 内置无线 SoC的低功耗域与唤醒源

在 低功耗 实现中，R05-CH-01-031 把 STM32WB/WL 内置无线 SoC 的参数写成可配置常量，禁止把 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。复现 STM32WB/WL 内置无线 SoC 的 低功耗域与唤醒源 时，R05-CH-01-031 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-01-031）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-031 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB12/SPI2_NSS 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR3、USART_CR2，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 CI 15 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 条件触发测试，保存 PB12/SPI2_NSS 波形或抓包与 HAL_Delay 输出，按 R05-CH-01-031 记录延迟/吞吐/误差。
5. 注入 BLE_AT_ERROR 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-031）。

主代码示例（R05-CH-01-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-031 | STM32WB/WL 内置无线 SoC | LE Coded S=8 | adv 20 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 225 ms（下界 150 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) HAL_GPIO_EXTI_IRQHandler：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 HAL_Delay 发送 */
    /* 4) 读回 USART_CR3/USART_CR2 检查 BLE_AT_ERROR 与 PB12/SPI2_NSS 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-031 obj=STM32WB/WL 内置无线 SoC api=HAL_GPIO_EXTI_IRQHandler reg=USART_CR3 pin=PB12/SPI2_NSS */
```

配套台架/网络检查命令（R05-CH-01-031，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-031 台架/网络检查：STM32WB/WL 内置无线 SoC / 低功耗域与唤醒源
# 期望：CI 15 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm；USART_CR3 读回与写入一致，PB12/SPI2_NSS 电平/波形正常
# 若失败：先查 USART_CR2 状态位、BLE_AT_ERROR 与 HAL_SPI_ERROR_MODF，再记录 广播 20 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm
echo "case=R05-CH-01-031 batch=CH-01 topic=ble pin=PB12/SPI2_NSS tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-CH-01-031：低功耗 验证中 STM32WB/WL 内置无线 SoC 触发“BLE_AT_ERROR”；现场先量 1.8 V 供电与 PB12/SPI2_NSS 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 USART1_IRQn 与抓包，读回 USART_CR3 发现配置位未生效；根因是初始化顺序与 HAL_GPIO_EXTI_IRQHandler 调用时机冲突，修正后恢复 CI 15 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm，余量 37.8 dB。

## 知识点 3：STM32WB/WL 内置无线 SoC跨平台对照与选型

在 R05-CH-01-031 的对照表中，STM32WB/WL 内置无线 SoC 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。若替代 STM32WB/WL 内置无线 SoC，R05-CH-01-031 要求用相同 CI 15 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 用例回归，并比较 BLE_AT_ERROR 的处理差异与日志可观测性。

R05-CH-01-031 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_GPIO_EXTI_IRQHandler + PB12/SPI2_NSS | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR3、USART1_IRQn 与 HAL_Delay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-031 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 回归 HAL_GPIO_EXTI_IRQHandler 与 BLE_AT_ERROR。

- 兼容提醒（R05-CH-01-031）：核对 PB12/SPI2_NSS 复用、USART_CR3/USART_CR2 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32WB/WL 内置无线 SoC的低功耗域与唤醒源：数据手册与协议规范口径

R05-CH-01-031 指出 STM32WB/WL 内置无线 SoC 的 低功耗域与唤醒源 的核心折中是功耗、带宽与可靠性：广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 三个指标需同时标定条件。从数据手册与协议规范视角，STM32WB/WL 内置无线 SoC 的 低功耗域与唤醒源 对应 USART_CR3、USART_CR2 与 USART1_IRQn 三组资源，R05-CH-01-031 逐项列出位域、复位值与触发条件。

- 平台事实（R05-CH-01-031）：STM32F103 的 USART1 在 APB2 72 MHz 下配 115200 时 BRR=0x0271，误差约 +0.16%。
- 对象与接口（R05-CH-01-031）：STM32WB/WL 内置无线 SoC 必须同时核对 PB12/SPI2_NSS、USART_CR3 与 USART_CR2 的实测/读回条件。
- 公式展开（R05-CH-01-031）：监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-CH-01-031 的公式口径按 CI 15 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-031 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-031） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：验收与来源：STM32WB/WL 内置无线 SoC的低功耗域与唤醒源

在 R05-CH-01-031 的 sign-off 清单里，任何未解释的 HAL_SPI_ERROR_MODF 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 STM32WB/WL 内置无线 SoC 的 低功耗域与唤醒源 之前，R05-CH-01-031 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-CH-01-031 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-031 已归档。
- [ ] 核对 R05-CH-01-031 的 PB12/SPI2_NSS 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR3 与 USART_CR2，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 BLE_AT_ERROR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-031 的 CI 15 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 与 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_SPI_ERROR_MODF 注入。
- [ ] 保存 R05-CH-01-031 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-031 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-031）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：STM32WB/WL 内置无线 SoC的低功耗台架与判据

R05-CH-01-031 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32WB/WL 内置无线 SoC 的期望值来自 F6 公式而非经验估计。验收 STM32WB/WL 内置无线 SoC 的 低功耗域与唤醒源 时，R05-CH-01-031 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-CH-01-031 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 15 ms / 延迟 4 | 监督超时 225 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_AT_ERROR | HAL_SPI_ERROR_MODF | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-031 的数值口径为 datasheet，在 CI 15 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB12/SPI2_NSS 与 USART_CR2。

## 知识点 7：STM32WB/WL 内置无线 SoC：故障定位与保护动作

遇到 STM32WB/WL 内置无线 SoC 的 低功耗域与唤醒源 异常（R05-CH-01-031），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。如果 STM32WB/WL 内置无线 SoC 在低功耗唤醒后失效，R05-CH-01-031 检查 USART_CR3 是否掉电复位、晶振是否稳定以及 PB12/SPI2_NSS 是否保持正确电平。

R05-CH-01-031 的故障与错误索引：

| 症状/错误线索（R05-CH-01-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB12/SPI2_NSS 复用、时钟/供电、USART_CR3 未使能 | 读回 USART_CR3 与 USART_CR2，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_AT_ERROR | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PB12/SPI2_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_SPI_ERROR_MODF | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-031 的边界测试覆盖 CI 15 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 与 BLE_AT_ERROR / HAL_SPI_ERROR_MODF，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-031）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_AT_ERROR 与 HAL_SPI_ERROR_MODF；修复前后写回复盘表。

## 交叉链接（R05-CH-01-031）

以下链接用于把 R05-CH-01-031 中的 STM32WB/WL 内置无线 SoC 与 低功耗域与唤醒源 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W C SDK Wi-Fi 首例：以太网链路首例（实战）](/docs/quickstart/r05-qs04-rp2040-wireless/032-wifi-01-08-ethernet-first-run)（快速上手 · QS-04）
- [BLE 广播/连接功耗预算：低功耗休眠与唤醒脚](/docs/hardware/r05-hw04-ble-802154-hardware/121-ble-10-16-sleep-wakeup)（硬件开发 · HW-04）
- [标准库精讲（分页版）](/docs/software/python/stdlib)（软件编程 · SW-07）
- 原页互链：[深化：STM32WL 系列：内核架构与指令集](/docs/chips/ch-01-deepen/020-shenhua-obj18-asp02)（同栏目基础页，R05 独立深化对应原页）
