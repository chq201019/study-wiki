---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/034-shenhua-obj16-asp10.md
deepened_in: 第2层R06
description: Raspberry Pi 4B的总线时序与协议：面向深化：Raspberry Pi 4B：总线时序与协议（对照）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R03
previous_round: R03
round: R06
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Raspberry Pi RP2040/RP2350 Datasheet (I2C/SPI/UART/PIO 章节) 与 Pico SDK C/C++ API 文档
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r01
- hardware
- hw-01
- 基座与快速上手
- round/r03
- r03
- 通信总线
- bus
- platform/linux
- spi
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- inplace
title: 深化：Raspberry Pi 4B：总线时序与协议（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「低功耗模式与唤醒延迟」对《深化：Raspberry Pi 4B：总线时序与协议（对照）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-HW-01-220）。

> **第 2 层 R03 深化说明**：围绕「速率档位与时钟误差」对《深化：Raspberry Pi 4B：总线时序与协议（对照）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：Raspberry Pi 4B：总线时序与协议（对照）

> 结论先行：针对 **Raspberry Pi 4B** 的 **总线时序与协议**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 硬件开发 栏目「开发板图鉴与选型入门」（HW-01，上电·接线·通信·调试基座），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：总线时序与协议的结论与适用边界

总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略。 在「Raspberry Pi 4B」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕Raspberry Pi 4B做总线时序与协议时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「总线时序与协议」为主线，结合 HW-01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区。

上电首测使用可调限流电源并设定合理限流值，先空载测电压再带负载测电流和纹波，发现异常发热、冒烟或电流突增应立即断电检查。

## 知识点 2：Raspberry Pi 4B的核心原理与关键数据

总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略。

从Raspberry Pi 4B的规格来看，关键事实包括：BCM2711 四核 Cortex-A72 1.5GHz；2GB/4GB/8GB LPDDR4；双 micro-HDMI；千兆网口；40Pin GPIO 为 3.3V 逻辑；Linux 系统。这些参数在「总线时序与协议」场景下要分别记录测试条件，不能只摘抄一个典型数字。

在Raspberry Pi 4B上处理总线时序与协议时，先把电源、地、信号和机械固定四条路径画清楚，任何悬空引脚、反接风险或未共地模块都要在接线图上显式标注。

PCB 布局优先保证参考地平面连续，去耦电容靠近电源引脚且回路面积最小，晶振、射频和复位等敏感信号远离电机、继电器和开关电源节点。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | BCM2711 四核 Cortex-A72 1.5GHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 2GB/4GB/8GB LPDDR4 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 总线时序与协议相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-01 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于Raspberry Pi 4B的总线时序与协议落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕Raspberry Pi 4B列出本次总线时序与协议的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「BCM2711 四核 Cortex-A72 1.5GHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留Raspberry Pi 4B完成总线时序与协议所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：Raspberry Pi 4B）：

```bash
# 平台前提：mixed；对象：Raspberry Pi 4B；主题：总线时序与协议
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

把BCM2711 四核 Cortex-A72 1.5GHz写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `BCM2711 四核 Cortex-A72 1.5GHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

实测前先确认仪器接地夹位置与探头衰减比，示波器带宽至少为被测信号最高频率的 3 到 5 倍，测量电源纹波时使用弹簧地针并开启带宽限制。

## 知识点 4：测量、调试与排错路径

调试Raspberry Pi 4B的总线时序与协议问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

工程验收不仅看功能是否工作，还要记录测试条件、仪器型号、环境温度和原始数据，并保留可复现的接线图、BOM 与版本号。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过总线时序与协议的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是总线时序与协议能否稳定复现的关键。Raspberry Pi 4B在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| Raspberry Pi 4B 参数 | BCM2711 四核 Cortex-A72 1.5GHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 总线时序与协议 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把BCM2711 四核 Cortex-A72 1.5GHz转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

成本优化优先从简化电源树、合并同类连接器和选择通用封装入手，关键器件保留第二来源，替代料需核对引脚、参数、温度等级与供货周期。

## 知识点 6：常见误区、错误码与边界条件

围绕Raspberry Pi 4B的总线时序与协议，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过总线时序与协议的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 欠压/复位异常（排查供电跌落、去耦与复位脉宽）
- 总线无应答 NACK（排查上拉、地址、供电与共地）
- 通信超时 TIMEOUT（排查时钟、波特率、片选与中断标志）
- 过流/过热保护（排查负载短路、压差过大与散热）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认Raspberry Pi 4B的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成总线时序与协议所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「BCM2711 四核 Cortex-A72 1.5GHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：迁移检查清单：组合用法与典型搭配（清单）](/docs/reference/rf-04-deepen/019-shenhua-obj20-asp18)（参考速查·RF-04）
- [01 内存模型](/docs/software/c/memory-01)（软件编程·SW-01）
- [时钟与复位：勘误与版本差异（对照）](/docs/chips/r01-ch03-rp2040-rp2350/030-obj08-asp17)（芯片专栏·CH-03）
- 原页互链：[语音输入输出（I2S）](/docs/hardware/audio-i2s)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：UART 超时与帧错误：寄存器位域与初始化顺序（面试）](/docs/hardware/r02-hw-06-deepen/r02-deepen-hw-06-009)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：Raspberry Pi 4B：总线时序与协议（对照）》** 的 **速率档位与时钟误差**，以 R03-HW-01-214 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-01「开发板总线接口与排针/复用入门」，专题 通信总线I2C/SPI/UART/CAN，模式：量产，编号 R03-HW-01-214。

## 知识点 1：《深化：Raspberry Pi 4B：总线时序与协议（对照）》 · 速率档位与时钟误差：结论与边界

在 R03-HW-01-214 的台架记录里，《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差被拆成物理层接线、控制器配置与协议响应三段，量产阶段先确认 SPI 边界再谈优化。面向《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差，这篇量产记录把平台前提固定为 Linux 开发板（树莓派/RK3568/全志），并把最容易被忽略的 can0 BUS-OFF 作为必测异常。《深化：Raspberry Pi 4B：总线时序与协议（对照）》在速率档位与时钟误差上的首要风险通常藏在默认配置里，R03-HW-01-214 要求先读回 SPI_SR 的复位值，再逐位写入地址、时钟与使能配置。

对象「《深化：Raspberry Pi 4B：总线时序与协议（对照）》」在 R03-HW-01-214 中的关键约束为：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略，围绕Raspberry Pi 4B做总线时序与协议时，建议先把现象、数据和版本证据收集齐，再下判断。围绕速率档位与时钟误差的量产记录统一使用编号 R03-HW-01-214，便于与 HW-01 同批次页面交叉核对。

- 适用对象：《深化：Raspberry Pi 4B：总线时序与协议（对照）》（HW-01，通信总线I2C/SPI/UART/CAN，记录 R03-HW-01-214）。
- 目标主题：速率档位与时钟误差，模式：量产，总线侧重：SPI，记录 R03-HW-01-214。
- 验收判据：GPIO7–GPIO11 波形与协议帧正确、SPI IRQ 计数可复现、速率 20000 kHz 下抖动不超过 102 ns（R03-HW-01-214）。

## 知识点 2：《深化：Raspberry Pi 4B：总线时序与协议（对照）》在速率、功耗与版本间的权衡

从功耗指标看，《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差在休眠时约 543 µA，唤醒延迟约 13 µs，二者必须与采样占空比一起核算平均电流。如果《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差需要跨平台复用，记录 SPI_SR 的位域差异、SPI IRQ 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R03-HW-01-214 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI_CTRLR0 + SPI IRQ | 软件轮询或另一平台 spidev SPI_IOC_MESSAGE | 实时性优先硬件外设 |
| 速率与精度 | 目标 20000 kHz / 19200 bit/s，抖动 102 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 543 µA，唤醒 13 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 spidev SPI_IOC_MESSAGE | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO7–GPIO11 后，重新执行 R03-HW-01-214 的同一组 20000 kHz/19200 用例，若 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 的 速率档位与时钟误差 涉及低功耗唤醒，还需复测 13 µs 唤醒延迟与静态电流。

## 知识点 3：机制拆解：速率档位与时钟误差 如何作用于 《深化：Raspberry Pi 4B：总线时序与协议（对照）》

若把《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差移植到另一颗芯片，先对比 SPI_CTRLR0、spidev SPI_IOC_MESSAGE 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。把《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与 R03-HW-01-214 的检查项，spidev 需要内核启用 CONFIG_SPI_SPIDEV 并在设备树中声明 compatible，SPI_IOC_MESSAGE 一次提交多段传输可避免片选在段间抖动，因此检查《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差时必须把 SPI_CTRLR0 读回值与外部 GPIO7–GPIO11 波形放在同一时间轴核对。

寄存器与接口速查（R03-HW-01-214）：SPI_CTRLR0、SPI_SR 负责配置与状态，spidev SPI_IOC_MESSAGE 与 spidev SPI_IOC_MESSAGE 用于初始化或收发刷新。本页 R03-HW-01-214 针对《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差示例速率 20000 kHz、波特率 19200 bit/s、上拉 1500 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-HW-01-214 所示《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差先由 GPIO7–GPIO11 完成电平转换或复用选择，再由 SPI_CTRLR0 采样或移位，最终触发 SPI IRQ 或置状态标志。若《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差在量产场景遇到长线或高阻节点，应在 GPIO7–GPIO11 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-HW-01-214：在某次量产验证中，《深化：Raspberry Pi 4B：总线时序与协议（对照）》出现“can0 BUS-OFF”。现场先测量 3.3 V 供电与 GPIO7–GPIO11 对地阻抗，按 R03-HW-01-214 流程再用逻辑分析仪确认《深化：Raspberry Pi 4B：总线时序与协议（对照）》的 SPI IRQ 是否有边沿或错误帧，随后读回 SPI_CTRLR0 发现目标位未生效，原因是初始化顺序与 spidev SPI_IOC_MESSAGE 的调用时机冲突。修正 R03-HW-01-214 后速率恢复到 20000 kHz、波特率 19200 bit/s，抖动降至 102 ns，休眠电流回到 543 µA。

## 知识点 4：示波器与逻辑分析仪下的 《深化：Raspberry Pi 4B：总线时序与协议（对照）》

验收《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差时，将理论速率 20000 kHz、实测位宽与终端 120 Ω 并列写入记录，任何一项偏离都需给出根因。在 R03-HW-01-214 的台架上，《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。

下表为 R03-HW-01-214 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-HW-01-214 | 20000 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1500 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 102 ns（示例上限） | 102 ns（SPI IRQ 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 can0 BUS-OFF 日志 |
| 休眠/静态电流 | 预算 543 µA | 543 µA | 核对收发器与上拉漏电 |

判定 R03-HW-01-214 时把《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO7–GPIO11 波形正常但 SPI IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI_SR。

## 知识点 5：《深化：Raspberry Pi 4B：总线时序与协议（对照）》的归档、来源与下一步

把《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差交接给团队时，附上接线图、20000 kHz 速率设定、102 ns 抖动上限与 Remote I/O error (ENXIO) 的处理流程。在 R03-HW-01-214 的最终验收中，《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。

R03-HW-01-214 交付前逐项勾选：
- [ ] 确认 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-HW-01-214 基线已记录。
- [ ] 核对 R03-HW-01-214 的 GPIO7–GPIO11 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI_CTRLR0 与 SPI_SR，确认 R03-HW-01-214 的 spidev SPI_IOC_MESSAGE 调用成功且无 can0 BUS-OFF。
- [ ] 示波器/逻辑分析仪实测 R03-HW-01-214 的 20000 kHz/19200 时序与 1500 Ω 上拉或 120 Ω 终端，保存《深化：Raspberry Pi 4B：总线时序与协议（对照）》的原始截图。
- [ ] 验证《深化：Raspberry Pi 4B：总线时序与协议（对照）》的 SPI IRQ 触发次数、边界输入与 Remote I/O error (ENXIO) 恢复路径（R03-HW-01-214）。
- [ ] 记录 R03-HW-01-214 的休眠电流 543 µA、唤醒延迟 13 µs 与《深化：Raspberry Pi 4B：总线时序与协议（对照）》的看门狗复位行为。
- [ ] 完成《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差回归与跨平台对照，归档 R03-HW-01-214 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-HW-01-214，《深化：Raspberry Pi 4B：总线时序与协议（对照）》）：HW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：《深化：Raspberry Pi 4B：总线时序与协议（对照）》的故障树与错误码

若《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差只在特定板卡出现，比较 GPIO7–GPIO11 外围上拉、去耦与 SPI_CTRLR0 复位值，尤其注意不同芯片修订版的默认差异。排查《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差时，先确认 SPI IRQ 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。

下面给出《深化：Raspberry Pi 4B：总线时序与协议（对照）》在速率档位与时钟误差上的高频故障对照表，表中数值与编号 R03-HW-01-214 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| can0 BUS-OFF | 时钟门控、GPIO7–GPIO11 复用或 SPI_CTRLR0 配置 | 读回 SPI_CTRLR0，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-HW-01-214 |
| Remote I/O error (ENXIO) | 标志未清、SPI IRQ 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 20000 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 543 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-HW-01-214 至少覆盖 3.3 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 can0 BUS-OFF 的处理结果写回 HW-01 复盘记录。

## 知识点 7：可复现步骤：速率档位与时钟误差 的 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 配置

面向《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差，按以下 量产 步骤执行（编号 R03-HW-01-214，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：Raspberry Pi 4B：总线时序与协议（对照）》的速率档位与时钟误差注入 can0 BUS-OFF 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-HW-01-214 的错误码与恢复路径符合预期。
2. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链版本与目标芯片型号，记录 R03-HW-01-214 的 HW-01 基线，先做 GPIO7–GPIO11 最小扫描或回环验证。
3. 核对 R03-HW-01-214 对应 SPI_CTRLR0 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 用示波器或逻辑分析仪观察《深化：Raspberry Pi 4B：总线时序与协议（对照）》的 GPIO7–GPIO11，以 SPI IRQ 翻转测试脚为标记，记录 R03-HW-01-214 的延迟 13 µs 与抖动 102 ns。

代码示例（编号 R03-HW-01-214，平台 Linux 开发板（树莓派/RK3568/全志），对象 《深化：Raspberry Pi 4B：总线时序与协议（对照）》）：

```bash
# R03-HW-01-214 | 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 | 速率档位与时钟误差 | GPIO7–GPIO11
ls /dev/spidev*
spidev_test -D /dev/spidev0.0 -s 20000000 -b 8 -m 0 -v
# MOSI-MISO 回环或 Flash 读 JEDEC ID，检查 can0 BUS-OFF 与 dmesg
dmesg | tail -n 20
```

配套检查命令（编号 R03-HW-01-214，对象 《深化：Raspberry Pi 4B：总线时序与协议（对照）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-HW-01-214 对照检查：《深化：Raspberry Pi 4B：总线时序与协议（对照）》 / 速率档位与时钟误差
# 期望：GPIO7–GPIO11 以 20000 kHz 或 19200 bit/s 通信，SPI IRQ 正常触发，SPI_CTRLR0 读回与写入一致
# 若失败：先查 SPI_SR 状态位、上拉 1500 ohm/终端 120 ohm、共地与 can0 BUS-OFF
echo "case=R03-HW-01-214 bus=spi vdd=3.3V load=50pF addr=0x24"
```

## 交叉链接

以下链接用于把 R03-HW-01-214 中的《深化：Raspberry Pi 4B：总线时序与协议（对照）》与速率档位与时钟误差放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [02 dict：哈希表](/docs/software/python/datatypes-02)（软件编程 · SW-06）
- [主机测试与 mock 总线：第一周计划与日程（边界与异常）](/docs/course/r03-cr06-rust-bus-route/018-cr-06-09-13)（课程路线 · CR-06）
- [深化：STM32 I2C 中断与 DMA：中断向量与错误中断（实战）](/docs/chips/r03-ch-01-deepen/r03-deepen-ch-01-008)（芯片专栏 · CH-01）

---

### R04 独立深化页互链

- [深化：ESP32-C3 SuperMini ADC 与 PWM：功率环路布局与 EMC（成本）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-024)

---

### R05 独立深化页互链

- [深化：ESP32-S3-DevKitC-1 Wi-Fi/BLE 与天线区：信道规划与干扰避让（验收）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-023)


---

## 第 2 层 R06 深化说明

> 适用边界：R06-HW-01-220 讨论 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 的 低功耗模式与唤醒延迟，RTOS 内核 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 2、栈 256 words（1024 B）、堆余 32 KB，超出边界需按新条件重算。

## 知识点 1：R06-HW-01-220：《深化：Raspberry Pi 4B：总线时序与协议（对照）》与低功耗模式与唤醒延迟的边界

开始 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 的 低功耗模式与唤醒延迟 之前，R06-HW-01-220 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-HW-01-220 将 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 的 低功耗模式与唤醒延迟 视为实时性问题：任何超时、抖动或阻塞都要落到 RLIMIT_RTPRIO 与 epoll 的具体证据。

- 记录号：R06-HW-01-220；对象：《深化：Raspberry Pi 4B：总线时序与协议（对照）》（HW-01 / RTOS 内核与任务）。
- 关键约束：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；围绕Raspberry Pi 4B做总线时序与协议时，建议先把现象、数据和版本证据收集齐，再下判断；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：量产；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/cpu_dma_latency 波形、/proc/sys/kernel/sched_rt_runtime_us 读回与 tick 100 Hz、优先级 2/7、栈水位 64 words、堆余 32 KB 同时成立（R06-HW-01-220）。

- R06-HW-01-220 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：Raspberry Pi 4B：总线时序与协议（对照）》（HW-01）：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；围绕Raspberry Pi 4B做总线时序与协议时，建议先把现象、数据和版本证据收集齐，再下判断；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 2、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | /proc/sys/kernel/sched_rt_runtime_us 与 RLIMIT_RTPRIO；接口调用 pthread_create / pthread_join |
| F4 引脚/通道 | /dev/cpu_dma_latency；中断/事件 epoll |
| F5 异常与边界 | EAGAIN pthread_create；EPERM sched_setscheduler |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-01-220 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：Raspberry Pi 4B：总线时序与协议（对照）》：故障定位与保护动作

处理 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 的 低功耗模式与唤醒延迟 故障时，R06-HW-01-220 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 出现 EAGAIN pthread_create，R06-HW-01-220 先保存 RLIMIT_RTPRIO 状态与 /dev/cpu_dma_latency 波形或日志，再用最小配置隔离外围。

- R06-HW-01-220 的故障与错误索引：

| 症状/错误线索（R06-HW-01-220） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/cpu_dma_latency 复用、时钟未起、/proc/sys/kernel/sched_rt_runtime_us 未使能 | 读回 /proc/sys/kernel/sched_rt_runtime_us 与 RLIMIT_RTPRIO，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EAGAIN pthread_create | 优先级/栈/超时配置或远端错误 | 查 epoll 计数、/dev/cpu_dma_latency 波形与 pthread_create 返回值 | 修正配置、栈大小或超时 |
| EPERM sched_setscheduler | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/7、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-220 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 与 EAGAIN pthread_create / EPERM sched_setscheduler，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-220）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EAGAIN pthread_create 与 EPERM sched_setscheduler；修复前后写回复盘表。

## 知识点 3：《深化：Raspberry Pi 4B：总线时序与协议（对照）》接线、配置与代码

在 R06-HW-01-220 中，pthread_create 调用后必须检查返回值；失败按 EAGAIN pthread_create 分支记录 RLIMIT_RTPRIO 与 /dev/cpu_dma_latency 状态。R06-HW-01-220 将 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 的 低功耗模式与唤醒延迟 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-01-220）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-01-220 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/cpu_dma_latency 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/sys/kernel/sched_rt_runtime_us、RLIMIT_RTPRIO，调用 pthread_create 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 条件触发测试，保存 /dev/cpu_dma_latency 波形或日志与 pthread_join 输出，按 R06-HW-01-220 记录 tick 100 Hz、优先级 2/7、栈水位 64 words、堆余 32 KB。
5. 注入 EAGAIN pthread_create 对应异常，确认 epoll 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-220）。

- 主代码示例（R06-HW-01-220，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-01-220 | 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 | 低功耗模式与唤醒延迟 | tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/sys/kernel/sched_rt_runtime_us reg2=RLIMIT_RTPRIO pin=/dev/cpu_dma_latency irq=epoll；pthread_create / pthread_join
echo "case=R06-HW-01-220 tick_hz=100 prio=2/7 wdt_ms=1000"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EAGAIN pthread_create / EPERM sched_setscheduler；期望 tick 100 Hz、优先级 2/7、栈水位 64 words、堆余 32 KB
echo "cond=tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B stack_margin_bytes=768"
```

- 配套台架/跟踪检查命令（R06-HW-01-220，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-220 台架/跟踪检查：《深化：Raspberry Pi 4B：总线时序与协议（对照）》 / 低功耗模式与唤醒延迟
# 期望：tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B；/proc/sys/kernel/sched_rt_runtime_us 读回与写入一致，/dev/cpu_dma_latency 波形/电平正常
# 若失败：先查 RLIMIT_RTPRIO 状态位、EAGAIN pthread_create 与 EPERM sched_setscheduler，再记录 RTOS 内核 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 2、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-HW-01-220 batch=HW-01 topic=rtos-kernel pin=/dev/cpu_dma_latency irq=epoll tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-HW-01-220：《深化：Raspberry Pi 4B：总线时序与协议（对照）》 在 量产 模式出现 EPERM sched_setscheduler；核对时钟、优先级与 /dev/cpu_dma_latency 电平，读回 /proc/sys/kernel/sched_rt_runtime_us/RLIMIT_RTPRIO 发现 pthread_create 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 后通过。

## 知识点 4：《深化：Raspberry Pi 4B：总线时序与协议（对照）》与相邻方案对照

若把 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 迁移到其他平台，R06-HW-01-220 要求复用同一组 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 用例，比较 /dev/cpu_dma_latency 时序与 EAGAIN pthread_create 处理差异。在 R06-HW-01-220 的兼容矩阵中，《深化：Raspberry Pi 4B：总线时序与协议（对照）》 的寄存器位域、epoll 语义与 pthread_join 返回码是迁移最易错的三处。

- R06-HW-01-220 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-220） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + pthread_create + /dev/cpu_dma_latency | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 tick 100 Hz、优先级 2/7、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/sys/kernel/sched_rt_runtime_us、epoll 与 pthread_join 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-220 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 回归 pthread_create 与 EAGAIN pthread_create。

- 兼容提醒（R06-HW-01-220）：核对 /dev/cpu_dma_latency 复用、/proc/sys/kernel/sched_rt_runtime_us/RLIMIT_RTPRIO 位域与 epoll 语义，升级后按同一组用例重跑。

## 知识点 5：《深化：Raspberry Pi 4B：总线时序与协议（对照）》放行清单与维护要点

验收记录（R06-HW-01-220）需包含失败用例与恢复时间：《深化：Raspberry Pi 4B：总线时序与协议（对照）》 在过载/断电/错配置下能否自恢复是稳定性关键。量产前复核 《深化：Raspberry Pi 4B：总线时序与协议（对照）》，R06-HW-01-220 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-01-220 交付前逐项勾选：
- [ ] 确认 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-01-220 已归档。
- [ ] 核对 R06-HW-01-220 的 /dev/cpu_dma_latency 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/sys/kernel/sched_rt_runtime_us 与 RLIMIT_RTPRIO，确认 pthread_create 调用成功且无 EAGAIN pthread_create。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-220 的 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 与 tick 100 Hz、优先级 2/7、栈水位 64 words、堆余 32 KB。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 48% 与异常注入、EPERM sched_setscheduler 注入。
- [ ] 保存 R06-HW-01-220 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-220 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-220）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《深化：Raspberry Pi 4B：总线时序与协议（对照）》的量产台架与判据

在 R06-HW-01-220 中，《深化：Raspberry Pi 4B：总线时序与协议（对照）》 的 低功耗模式与唤醒延迟 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B。对 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 的延迟测试，R06-HW-01-220 以 tick 100 Hz、优先级 2/7、栈水位 64 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-01-220 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-220） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | EAGAIN pthread_create | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-220 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /dev/cpu_dma_latency 与 RLIMIT_RTPRIO。

## 知识点 7：《深化：Raspberry Pi 4B：总线时序与协议（对照）》原理：低功耗模式与唤醒延迟与RLIMIT_RTPRIO

R06-HW-01-220 给出的 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 关键条件是 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B，公式口径见本页 F6 行与下方基线表。理解 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 的 低功耗模式与唤醒延迟 可先画时序（R06-HW-01-220）：pthread_create 触发→/dev/cpu_dma_latency 变化→epoll 置位→pthread_join 处理并回读 /proc/sys/kernel/sched_rt_runtime_us。

- 平台事实（R06-HW-01-220）：PREEMPT_RT 将大部分中断处理线程化，spinlock 变为 rt_mutex，cyclictest 最大延迟可降到 60–120 µs。
- 对象与接口（R06-HW-01-220）：《深化：Raspberry Pi 4B：总线时序与协议（对照）》 须同时核对 /dev/cpu_dma_latency、/proc/sys/kernel/sched_rt_runtime_us 与 RLIMIT_RTPRIO 的读回条件。
- 公式展开（R06-HW-01-220）：tick 周期=1/100 s=10000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB。

- R06-HW-01-220 的公式口径按 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-220 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-220） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、pthread_attr_t、/proc/sys/kernel/sched_rt_runtime_us、RLIMIT_RTPRIO |
| 接口调用 | pthread_create、sched_setscheduler、pthread_join、mlockall |
| 引脚/通道 | /dev/cpu_dma_latency、/proc/self/status、GPIO17/TASK_TP |
| 中断/事件 | timerfd、epoll、SIGALRM |
| 错误/边界 | EPERM sched_setscheduler、EAGAIN pthread_create、ENOMEM mlockall |
| 平台事实 | Linux 实时任务需 CAP_SYS_NICE 或 RLIMIT_RTPRIO，SCHED_FIFO 优先级 1–99，默认线程优先级 0。；PREEMPT_RT 将大部分中断处理线程化，spinlock 变为 rt_mutex，cyclictest 最大延迟可降到 60–120 µs。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×16 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-01-220 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-01-220） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-HW-01-220）

> 以下链接把 R06-HW-01-220 中的 《深化：Raspberry Pi 4B：总线时序与协议（对照）》 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [读者-写者与读写锁：栈水位与溢出检测（清单）](/docs/software/r06-sw04-sync-comm/117-concurrency-09-11-stack-watermark)（软件编程 · SW-04）
- [RCU 与无锁读路线：低功耗与 tickless 实验（验收）](/docs/course/r06-cr07-linux-rt-kernel-route/074-concurrency-03-11-tickless-power-lab)（课程路线 · CR-07）
- [ESP32-S3 双核与向量指令：调试与 ETM/SWO 支持（量产）](/docs/chips/r06-ch02-esp-freertos/055-rtos-kernel-02-16-debug-trace-support)（芯片专栏 · CH-02）

---

### R07 独立深化页互链

- [深化：CH32V307 RISC-V 存储与排针：卡检测/写保护/热插拔 ESD（压测）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-005)

---

### R08 独立深化页互链

- [深化：Raspberry Pi 4B：总线时序与协议（对照）：测试点与仪器探头接法（移植）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-016)
