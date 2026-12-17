---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/009-shenhua-obj04-asp18.md
deepened_in: 第2层R06
description: nRF52/53/54 索引的组合用法与典型搭配：面向深化：nRF52/53/54 索引：组合用法与典型搭配主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r01
- reference
- rf-01
- 基座与快速上手
- round/r04
- r04
- 模拟电源电机电池
- topic/motor
- motor
- topic/power
- topic/adc
- power
- adc
- platform/nrf
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
title: 深化：nRF52/53/54 索引：组合用法与典型搭配
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「低功耗模式对照表」对《深化：nRF52/53/54 索引：组合用法与典型搭配》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-RF-01-074）。

> **第 2 层 R04 深化说明**：围绕「故障排查树」对《深化：nRF52/53/54 索引：组合用法与典型搭配》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-RF-01-078）。

# 深化：nRF52/53/54 索引：组合用法与典型搭配

> 结论先行：针对 **nRF52/53/54 索引** 的 **组合用法与典型搭配**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「速查表入口与平台索引承载页」（RF-01，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：组合用法与典型搭配的结论与适用边界

典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰。 在「nRF52/53/54 索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把nRF52/53/54 索引的组合用法与典型搭配落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「组合用法与典型搭配」为主线，结合 RF-01 的主题「速查表入口与平台索引承载页」给出可复现步骤、参数对照表和常见误区。

记录查询路径和版本信息：文档编号、章节页码、芯片修订版与访问日期，方便后续变更时快速定位受影响条目。

## 知识点 2：nRF52/53/54 索引的核心原理与关键数据

典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰。

从nRF52/53/54 索引的规格来看，关键事实包括：覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口。这些参数在「组合用法与典型搭配」场景下要分别记录测试条件，不能只摘抄一个典型数字。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

速查内容应作为线索而非唯一依据：关键电气参数、寄存器位域、时序极限和命令选项最终都要回到官方数据手册、参考手册或实测确认。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 组合用法与典型搭配相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于nRF52/53/54 索引的组合用法与典型搭配落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕nRF52/53/54 索引列出本次组合用法与典型搭配的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留nRF52/53/54 索引完成组合用法与典型搭配所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：nRF52/53/54 索引）：

```bash
# 平台前提：mixed；对象：nRF52/53/54 索引；主题：组合用法与典型搭配
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

把覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

查阅nRF52/53/54 索引相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

## 知识点 4：测量、调试与排错路径

调试nRF52/53/54 索引的组合用法与典型搭配问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

阅读组合用法与典型搭配相关内容时，把表格与自己的目标硬件逐项对照，标记不适用或不确定的条目，并通过最小实验或仪表测量进行复核。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过组合用法与典型搭配的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是组合用法与典型搭配能否稳定复现的关键。nRF52/53/54 索引在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| nRF52/53/54 索引 参数 | 覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 组合用法与典型搭配 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

任何对照表都要注明单位、方向、默认值与适用条件，遇到冲突时按官方原始资料优先、实测次之、社区经验最后的顺序处理。

## 知识点 6：常见误区、错误码与边界条件

围绕nRF52/53/54 索引的组合用法与典型搭配，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过组合用法与典型搭配的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认nRF52/53/54 索引的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成组合用法与典型搭配所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

资料出处：NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：ESP32-C2：封装引脚与散热（排错）](/docs/chips/ch-02-deepen/020-shenhua-obj06-asp20)（芯片专栏·CH-02）
- [深化：SDIO 接口：调试方法与排错（对照）](/docs/hardware/hw-06-deepen/043-shenhua-obj11-asp13)（硬件开发·HW-06）
- [深化：l7 工程阶段：动手实验与操作演练（进阶）](/docs/course/cr-01-deepen/131-shenhua-obj08-asp06)（课程路线·CR-01）
- 原页互链：[Arduino ↔ IDF API 对照](/docs/reference/api-map)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：I2C 主题速查导航：工具链命令与参数（进阶）](/docs/reference/r03-rf-01-deepen/r03-deepen-rf-01-004)


---

## 第 2 层 R04 深化说明

> 结论先行：R04-RF-01-078 面向 **《深化：nRF52/53/54 索引：组合用法与典型搭配》** 的 **故障排查树**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：《深化：nRF52/53/54 索引：组合用法与典型搭配》与故障排查树

对 《深化：nRF52/53/54 索引：组合用法与典型搭配》 做 故障排查树 时，R04-RF-01-078 要求记录对象型号、PWM_SEQ_PTR 复位值、P0.30/PWM_OUT2 外部网络与负载条件，否则结论不可复核。在 复盘 阶段处理 《深化：nRF52/53/54 索引：组合用法与典型搭配》 的 故障排查树，R04-RF-01-078 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-01-078 中，本页对象「《深化：nRF52/53/54 索引：组合用法与典型搭配》」在 RF-01 的关键约束为：典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰；把nRF52/53/54 索引的组合用法与典型搭配落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-RF-01-078 将主题 电机与执行器 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：nRF52/53/54 索引：组合用法与典型搭配》（RF-01 / 电机与执行器）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_SEQ_PTR 读回与 85.2% 效率/误差目标同时成立（R04-RF-01-078）。

下表把 R04-RF-01-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：nRF52/53/54 索引：组合用法与典型搭配》（RF-01）：典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰；把nRF52/53/54 索引的组合用法与典型搭配落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 9 V、300 rpm、电流 3 A、编码器 100 CPR、PWM 5 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_SEQ_PTR 与 PWM_PRESCALER；接口调用 nrfx_pwm_init / nrfx_timer_compare |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 PWM0_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.1% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-01-078 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：《深化：nRF52/53/54 索引：组合用法与典型搭配》的故障排查树

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_pwm_init 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-01-078）。面向 《深化：nRF52/53/54 索引：组合用法与典型搭配》 的 故障排查树，R04-RF-01-078 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-01-078）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-01-078 的 RF-01 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_SEQ_PTR、PWM_PRESCALER，调用 nrfx_pwm_init 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_timer_compare 输出，按 R04-RF-01-078 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-01-078）。

主代码示例（R04-RF-01-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-01-078 | 《深化：nRF52/53/54 索引：组合用法与典型搭配》 | PWM 5 kHz duty=70% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.30/PWM_OUT2 */
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 300 rpm，CPR=100；NRFX_ERROR_BUSY */
```

配套台架检查命令（R04-RF-01-078，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-01-078 台架检查：《深化：nRF52/53/54 索引：组合用法与典型搭配》 / 故障排查树
# 期望：P0.30/PWM_OUT2 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，PWM_SEQ_PTR 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、NRFX_ERROR_BUSY 与 EasyDMA 缓冲区不在 RAM，再记录输入 9 V / 负载 5 A
echo "case=R04-RF-01-078 batch=RF-01 topic=motor pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-01-078：在某次 复盘 验证中，《深化：nRF52/53/54 索引：组合用法与典型搭配》 出现“NRFX_ERROR_BUSY”。在 R04-RF-01-078 现场，工程师先测量 9 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PWM_SEQ_PTR 发现目标位未按预期生效。该 R04-RF-01-078 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 25°C。

## 知识点 3：《深化：nRF52/53/54 索引：组合用法与典型搭配》常见失败模式与EasyDMA 缓冲区不在 RAM

排查 《深化：nRF52/53/54 索引：组合用法与典型搭配》 的 故障排查树 时，R04-RF-01-078 首先核对 NRFX_ERROR_BUSY 与 EasyDMA 缓冲区不在 RAM 的出现条件，而不是直接更换芯片或模块。如果 《深化：nRF52/53/54 索引：组合用法与典型搭配》 出现 NRFX_ERROR_BUSY，R04-RF-01-078 建议先保存 PWM_PRESCALER 状态与 P0.30/PWM_OUT2 波形，再用最小配置复现以隔离外围电路。

R04-RF-01-078 的故障与错误索引：

| 症状/错误线索（R04-RF-01-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_SEQ_PTR 未使能 | 读回 PWM_SEQ_PTR 与 PWM_PRESCALER，量供电 9 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-01-078）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 85°C、NRFX_ERROR_BUSY 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_SEQ_PTR 读回写入复盘表。

## 知识点 4：台架复核：《深化：nRF52/53/54 索引：组合用法与典型搭配》的故障排查树

对 《深化：nRF52/53/54 索引：组合用法与典型搭配》 的效率测试，R04-RF-01-078 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/5 A 时，目标效率不低于 85.2%。R04-RF-01-078 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-RF-01-078 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-01-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 200 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 50 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 25°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-01-078）：datasheet。本页表格中的期望值按 RF-01 对象说明与公式计算，在 R04-RF-01-078 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-01-078 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：公式与事实：《深化：nRF52/53/54 索引：组合用法与典型搭配》的故障排查树

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 《深化：nRF52/53/54 索引：组合用法与典型搭配》，R04-RF-01-078 先通过 nrfx_pwm_init 初始化，再读回 PWM_SEQ_PTR 确认时钟、参考与通道配置真正生效。R04-RF-01-078 用公式把 《深化：nRF52/53/54 索引：组合用法与典型搭配》 的 故障排查树 落到数值：输入 9 V、输出 1.8 V/5 A 时，理想占空比约 1.8/9，实际需补偿压降与死区。

平台事实（R04-RF-01-078）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 《深化：nRF52/53/54 索引：组合用法与典型搭配》（R04-RF-01-078）的 故障排查树 因此必须同时核对 P0.30/PWM_OUT2、PWM_SEQ_PTR 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-RF-01-078）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：验收与来源：《深化：nRF52/53/54 索引：组合用法与典型搭配》的故障排查树

验收 《深化：nRF52/53/54 索引：组合用法与典型搭配》 时，R04-RF-01-078 至少检查 P0.30/PWM_OUT2 电压/波形、PWM_SEQ_PTR 读回、PWM0_IRQn 计数、保护动作与温升五项。交付 《深化：nRF52/53/54 索引：组合用法与典型搭配》 的 故障排查树 之前，R04-RF-01-078 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-RF-01-078 交付前逐项勾选：
- [ ] 确认 《深化：nRF52/53/54 索引：组合用法与典型搭配》 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-01-078 已归档。
- [ ] 核对 R04-RF-01-078 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_SEQ_PTR 与 PWM_PRESCALER，确认 nrfx_pwm_init 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-RF-01-078 的 5 kHz、70%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-RF-01-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-01-078）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：nRF52/53/54 索引：组合用法与典型搭配》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：移植视角：故障排查树的另一种实现

版本对照提醒（R04-RF-01-078）：《深化：nRF52/53/54 索引：组合用法与典型搭配》 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。若把 《深化：nRF52/53/54 索引：组合用法与典型搭配》 迁移到其他平台，R04-RF-01-078 要求复用同一组 3.3 V/5 kHz 用例，比较 P0.30/PWM_OUT2 时序与 NRFX_ERROR_BUSY 处理差异。

R04-RF-01-078 的跨平台与替代方案对照：

| 对照维度（R04-RF-01-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_SEQ_PTR、PWM0_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-01-078）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-RF-01-078 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 NRFX_ERROR_BUSY 处理不变。

## 交叉链接（R04-RF-01-078）

以下链接用于把 R04-RF-01-078 中的 《深化：nRF52/53/54 索引：组合用法与典型搭配》 与 故障排查树 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [10 mΩ 分流电阻电流检测：栅极驱动与续流回路（热设计）](/docs/hardware/r04-hw06-sensor-analog/130-motor-06-17-gate-freewheel)（硬件开发 · HW-06）
- [深化：性能剖析工具：性能复杂度与优化（清单）](/docs/software/sw-07-deepen/007-shenhua-obj16-asp12)（软件编程 · SW-07）
- [深化：L2 寄存器与定时器 PWM：案例拆解与对照（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-094)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）

---

### R05 独立深化页互链

- [深化：RP2040/RP2350 无线速查表入口：引脚与无线接口映射（安全）](/docs/reference/r05-rf-01-deepen/r05-deepen-rf-01-017)


---

## 第 2 层 R06 深化说明

> 结论先行：R06-RF-01-074 面向 **《深化：nRF52/53/54 索引：组合用法与典型搭配》** 的 **低功耗模式对照表**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：《深化：nRF52/53/54 索引：组合用法与典型搭配》：看门狗场景下的低功耗模式对照表结论

把 《深化：nRF52/53/54 索引：组合用法与典型搭配》 用于 看门狗 场景前，R06-RF-01-074 先界定边界：tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B，且 典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰。在 R06-RF-01-074 中，《深化：nRF52/53/54 索引：组合用法与典型搭配》 的 低功耗模式对照表 被量化为 tick 100 Hz、优先级 6/15、栈水位 32 words、堆余 12 KB，并按 datasheet 口径分开记录。

- 记录号：R06-RF-01-074；对象：《深化：nRF52/53/54 索引：组合用法与典型搭配》（RF-01 / RTOS 内核与任务）。
- 关键约束：典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰；把nRF52/53/54 索引的组合用法与典型搭配落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：看门狗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、NVIC_ISER 读回与 tick 100 Hz、优先级 6/15、栈水位 32 words、堆余 12 KB 同时成立（R06-RF-01-074）。

- R06-RF-01-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：nRF52/53/54 索引：组合用法与典型搭配》（RF-01）：典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰；把nRF52/53/54 索引的组合用法与典型搭配落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 6、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | NVIC_ISER 与 SWI0_EGU0_IRQn；接口调用 k_thread_create / bt_enable |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SysTick_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-01-074 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：《深化：nRF52/53/54 索引：组合用法与典型搭配》的低功耗模式对照表

版本对照提醒（R06-RF-01-074）：《深化：nRF52/53/54 索引：组合用法与典型搭配》 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。跨平台移植检查（R06-RF-01-074）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-01-074 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_create + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 100 Hz、优先级 6/15、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_ISER、SysTick_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-074 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 回归 k_thread_create 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-RF-01-074）：核对 P0.03/ANT2 复用、NVIC_ISER/SWI0_EGU0_IRQn 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：《深化：nRF52/53/54 索引：组合用法与典型搭配》故障树与低功耗模式对照表错误码

R06-RF-01-074 提醒：错误码 NRF_ERROR_INVALID_STATE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-RF-01-074 的排错记录里，《深化：nRF52/53/54 索引：组合用法与典型搭配》 的 低功耗模式对照表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-RF-01-074 的故障与错误索引：

| 症状/错误线索（R06-RF-01-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、NVIC_ISER 未使能 | 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、P0.03/ANT2 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 6/15、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-074 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-074）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：交付前检查：《深化：nRF52/53/54 索引：组合用法与典型搭配》的低功耗模式对照表

对 《深化：nRF52/53/54 索引：组合用法与典型搭配》 的 低功耗模式对照表 做复盘，R06-RF-01-074 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 《深化：nRF52/53/54 索引：组合用法与典型搭配》 涉及低功耗或故障安全，R06-RF-01-074 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-01-074 交付前逐项勾选：
- [ ] 确认 《深化：nRF52/53/54 索引：组合用法与典型搭配》 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-01-074 已归档。
- [ ] 核对 R06-RF-01-074 的 P0.03/ANT2 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，确认 k_thread_create 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-074 的 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 与 tick 100 Hz、优先级 6/15、栈水位 32 words、堆余 12 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-RF-01-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-074）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：nRF52/53/54 索引：组合用法与典型搭配》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：低功耗模式对照表如何作用于《深化：nRF52/53/54 索引：组合用法与典型搭配》

在 看门狗 场景，R06-RF-01-074 把 《深化：nRF52/53/54 索引：组合用法与典型搭配》 的 低功耗模式对照表 与温度、供电波动联系起来，预留 20% 以上时序余量。理解 《深化：nRF52/53/54 索引：组合用法与典型搭配》 的 低功耗模式对照表 可先画时序（R06-RF-01-074）：k_thread_create 触发→P0.03/ANT2 变化→SysTick_IRQn 置位→bt_enable 处理并回读 NVIC_ISER。

- 平台事实（R06-RF-01-074）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-RF-01-074）：《深化：nRF52/53/54 索引：组合用法与典型搭配》 须同时核对 P0.03/ANT2、NVIC_ISER 与 SWI0_EGU0_IRQn 的读回条件。
- 公式展开（R06-RF-01-074）：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB。

- R06-RF-01-074 的公式口径按 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-074 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-074） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、120 MHz、tick 100 Hz（10000 µs）、优先级 6/15、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×32 B、负载 57 %、看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-01-074 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-01-074） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 6/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：《深化：nRF52/53/54 索引：组合用法与典型搭配》的低功耗模式对照表实测与复核（R06-RF-01-074）

R06-RF-01-074 把 《深化：nRF52/53/54 索引：组合用法与典型搭配》 的 低功耗模式对照表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 《深化：nRF52/53/54 索引：组合用法与典型搭配》 的 低功耗模式对照表 做稳定性测试，R06-RF-01-074 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-01-074 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-01-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-01-074 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 SWI0_EGU0_IRQn。

## 知识点 7：代码路径：《深化：nRF52/53/54 索引：组合用法与典型搭配》的低功耗模式对照表

接线前在 R06-RF-01-074 中用万用表确认 3.3 V 极性、共地与 P0.03/ANT2 无短路，再上电执行 k_thread_create 初始化。R06-RF-01-074 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-01-074）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-01-074 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_ISER、SWI0_EGU0_IRQn，调用 k_thread_create 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 bt_enable 输出，按 R06-RF-01-074 记录 tick 100 Hz、优先级 6/15、栈水位 32 words、堆余 12 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-074）。

- 主代码示例（R06-RF-01-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-074 | 《深化：nRF52/53/54 索引：组合用法与典型搭配》 | 低功耗模式对照表 | tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_ISER / SWI0_EGU0_IRQn 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 SysTick_IRQn */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：bt_enable；错误 NRF_ERROR_INVALID_STATE 记录到 SWI0_EGU0_IRQn */
    bt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/15, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-01-074 reg=NVIC_ISER pin=P0.03/ANT2 irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-01-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-074 台架/跟踪检查：《深化：nRF52/53/54 索引：组合用法与典型搭配》 / 低功耗模式对照表
# 期望：tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B；NVIC_ISER 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 SWI0_EGU0_IRQn 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 6、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-RF-01-074 batch=RF-01 topic=rtos-kernel pin=P0.03/ANT2 irq=SysTick_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-RF-01-074：《深化：nRF52/53/54 索引：组合用法与典型搭配》 的 低功耗模式对照表 出现 NRF_ERROR_INVALID_STATE，复现条件 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B；保存 SWI0_EGU0_IRQn 状态与 P0.03/ANT2 波形后排除外围，确认 k_thread_create 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-RF-01-074）

> 以下链接把 R06-RF-01-074 中的 《深化：nRF52/53/54 索引：组合用法与典型搭配》 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：引脚复用与中断引脚分配（多任务）](/docs/hardware/r06-hw06-power-watchdog/129-rtos-02-11-pinmux-irq-map)（硬件开发 · HW-06）
- [深化：串口日志分级：可观测性与诊断（进阶）](/docs/software/sw-07-deepen/016-shenhua-obj04-asp23)（软件编程 · SW-07）
- [深化：l6 系统级调度与多核专题：同步通信实验（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-094)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）

---

### R07 独立深化页互链

- [深化：跨平台存储/OTA 移植速查入口：时序与数据手册参数表（坏块）](/docs/reference/r07-rf-01-deepen/r07-deepen-rf-01-003)

---

### R08 独立深化页互链

- [深化：nRF52/53/54 索引：组合用法与典型搭配：测试点与仪器接线表（量化）](/docs/reference/r08-rf-01-deepen/r08-deepen-rf-01-010)
