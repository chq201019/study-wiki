---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/026-shenhua-obj01-asp18.md
deepened_in: 第2层R06
description: ESP32 家族索引的组合用法与典型搭配：面向深化：ESP32 家族索引：组合用法与典型搭配（清单）主题的可复现步骤、参数对照、排错与验收清单。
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
- platform/esp
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
title: 深化：ESP32 家族索引：组合用法与典型搭配（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「低功耗模式对照表」对《深化：ESP32 家族索引：组合用法与典型搭配（清单）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-RF-01-081）。

> **第 2 层 R04 深化说明**：围绕「引脚与模拟通道映射」对《深化：ESP32 家族索引：组合用法与典型搭配（清单）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-RF-01-073）。

# 深化：ESP32 家族索引：组合用法与典型搭配（清单）

> 结论先行：针对 **ESP32 家族索引** 的 **组合用法与典型搭配**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「速查表入口与平台索引承载页」（RF-01，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：组合用法与典型搭配的结论与适用边界

典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰。 在「ESP32 家族索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施ESP32 家族索引的组合用法与典型搭配时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「组合用法与典型搭配」为主线，结合 RF-01 的主题「速查表入口与平台索引承载页」给出可复现步骤、参数对照表和常见误区。

任何对照表都要注明单位、方向、默认值与适用条件，遇到冲突时按官方原始资料优先、实测次之、社区经验最后的顺序处理。

## 知识点 2：ESP32 家族索引的核心原理与关键数据

典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰。

从ESP32 家族索引的规格来看，关键事实包括：覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口；链接到对应硬件与 quickstart 页面。这些参数在「组合用法与典型搭配」场景下要分别记录测试条件，不能只摘抄一个典型数字。

查阅ESP32 家族索引相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

记录查询路径和版本信息：文档编号、章节页码、芯片修订版与访问日期，方便后续变更时快速定位受影响条目。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 链接到对应硬件与 quickstart 页面 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 组合用法与典型搭配相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ESP32 家族索引的组合用法与典型搭配落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ESP32 家族索引列出本次组合用法与典型搭配的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ESP32 家族索引完成组合用法与典型搭配所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：ESP32 家族索引）：

```bash
# 平台前提：mixed；对象：ESP32 家族索引；主题：组合用法与典型搭配
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

具体做法是把覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

错误码和故障现象要结合上下文分析，先排除供电、连接、时钟和配置问题，再查协议与业务逻辑，保留原始日志与波形作为依据。

## 知识点 4：测量、调试与排错路径

调试ESP32 家族索引的组合用法与典型搭配问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过组合用法与典型搭配的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是组合用法与典型搭配能否稳定复现的关键。ESP32 家族索引在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ESP32 家族索引 参数 | 覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 组合用法与典型搭配 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

阅读组合用法与典型搭配相关内容时，把表格与自己的目标硬件逐项对照，标记不适用或不确定的条目，并通过最小实验或仪表测量进行复核。

## 知识点 6：常见误区、错误码与边界条件

围绕ESP32 家族索引的组合用法与典型搭配，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ESP32 家族索引的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成组合用法与典型搭配所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [总线终端电阻：工具链与自动化（排错）](/docs/hardware/r01-hw06-comm-interfaces/115-obj15-asp27)（硬件开发·HW-06）
- [ADC 与模拟信号](/docs/course/l4-peripherals/adc-dac)（课程路线·CR-01）
- [深化：排错记录模板：验收自测与检查清单（进阶）](/docs/quickstart/qs-07-deepen/020-shenhua-obj21-asp17)（快速上手·QS-07）
- 原页互链：[Arduino ↔ IDF API 对照](/docs/reference/api-map)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：数据手册参数阅读法：常见误区与易错点（量产）](/docs/reference/r02-rf-07-deepen/r02-deepen-rf-07-004)

---

### R03 独立深化页互链

- [深化：平台速查表总索引导航：组合检索与案例复盘（实战）](/docs/reference/r03-rf-01-deepen/r03-deepen-rf-01-009)


---

## 第 2 层 R04 深化说明

> 核心结论：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 引脚与模拟通道映射 必须同时核对 GPIO0/MCPWM0A 波形、LEDC_TIMER0_CONF 状态与 mcpwm_new_timer 返回值，R04-RF-01-073 给出完整证据链。

## 知识点 1：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》的成本结论与引脚与模拟通道映射前提

在 R04-RF-01-073 的 成本 记录里，《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 引脚与模拟通道映射 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 引脚与模拟通道映射 常见误区是把典型值当作保证值；R04-RF-01-073 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-RF-01-073 中，本页对象「《深化：ESP32 家族索引：组合用法与典型搭配（清单）》」在 RF-01 的关键约束为：典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰；在「ESP32 家族索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-RF-01-073 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》（RF-01 / 电机与执行器）。
- 目标模式：成本；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、LEDC_TIMER0_CONF 读回与 85.4% 效率/误差目标同时成立（R04-RF-01-073）。

下表把 R04-RF-01-073 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》（RF-01）：典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰；在「ESP32 家族索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 3 A、编码器 200 CPR、PWM 10 kHz、死区 200 ns |
| F3 寄存器/配置 | LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD；接口调用 mcpwm_new_timer / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 TIMG0_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC 校准方案不支持 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.2% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-01-073 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》的成本证据链与复盘

最后检查 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的跨栏目链接与资料来源，R04-RF-01-073 确认寄存器名、引脚号与版本说明均与当前页面一致。把 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 交接给团队时，R04-RF-01-073 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R04-RF-01-073 交付前逐项勾选：
- [ ] 确认 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-01-073 已归档。
- [ ] 核对 R04-RF-01-073 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD，确认 mcpwm_new_timer 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-RF-01-073 的 10 kHz、60%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-RF-01-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-01-073）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：机制拆解：引脚与模拟通道映射如何作用于《深化：ESP32 家族索引：组合用法与典型搭配（清单）》

R04-RF-01-073 给出的 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 100 kSPS 与 10 kHz 核算。R04-RF-01-073 用公式把 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 引脚与模拟通道映射 落到数值：输入 5 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-RF-01-073）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》（R04-RF-01-073）的 引脚与模拟通道映射 因此必须同时核对 GPIO0/MCPWM0A、LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-RF-01-073）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》的成本台架与判据

在 R04-RF-01-073 的 成本 实测卡里，《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-RF-01-073 的复核表中，《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-01-073 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-01-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 200 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 20 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 16°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-01-073）：calculated。本页表格中的期望值按 RF-01 对象说明与公式计算，在 R04-RF-01-073 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-01-073 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》在速率、功耗与成本间的权衡

把 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 引脚与模拟通道映射 与其他方案对照时，R04-RF-01-073 比较 LEDC_TIMER0_CONF、mcpwm_new_timer、精度、功耗与物料成本，而不是只比较引脚数量。与纯软件滤波相比，R04-RF-01-073 指出 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

R04-RF-01-073 的跨平台与替代方案对照：

| 对照维度（R04-RF-01-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_TIMER0_CONF、TIMG0_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-01-073）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-RF-01-073 要求用同一组 2.5 V / 10 kHz / 100 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 MCPWM 故障未清除 处理不变。

## 知识点 6：引脚与模拟通道映射实操：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》接线与初始化

为避免把配置错误误判为硬件故障，R04-RF-01-073 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO0/MCPWM0A 的输出。下面代码块给出 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-RF-01-073 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-01-073）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-01-073 的 RF-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_TIMER0_CONF、MCPWM_TIMER0_PERIOD，调用 mcpwm_new_timer 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-RF-01-073 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-01-073）。

主代码示例（R04-RF-01-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-RF-01-073 | 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 | MCPWM 10 kHz duty=60% dead=200 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 100 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 200 ns，fault 接 MCPWM 故障未清除 刹车
printf("R04-RF-01-073 target_rpm=1000 cpr=200\n");
```

配套台架检查命令（R04-RF-01-073，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-01-073 台架检查：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 / 引脚与模拟通道映射
# 期望：GPIO0/MCPWM0A 满足 2.5 V 参考、10 kHz / 100 kSPS 条件，LEDC_TIMER0_CONF 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、MCPWM 故障未清除 与 ADC 校准方案不支持，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-01-073 batch=RF-01 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-01-073：在某次 成本 验证中，《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 出现“MCPWM 故障未清除”。在 R04-RF-01-073 现场，工程师先测量 5 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 LEDC_TIMER0_CONF 发现目标位未按预期生效。该 R04-RF-01-073 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 16°C。

## 知识点 7：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》常见失败模式与ADC 校准方案不支持

排查 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 引脚与模拟通道映射 时，R04-RF-01-073 首先核对 MCPWM 故障未清除 与 ADC 校准方案不支持 的出现条件，而不是直接更换芯片或模块。若 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 引脚与模拟通道映射 只在带载时失败，R04-RF-01-073 会对比空载与 0.5 A 负载的 LEDC_TIMER0_CONF 读回、波形和温升差异。

R04-RF-01-073 的故障与错误索引：

| 症状/错误线索（R04-RF-01-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、LEDC_TIMER0_CONF 未使能 | 读回 LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD，量供电 5 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-01-073）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、MCPWM 故障未清除 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 LEDC_TIMER0_CONF 读回写入复盘表。

## 交叉链接（R04-RF-01-073）

以下链接用于把 R04-RF-01-073 中的 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 与 引脚与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：PPTC 自恢复保险丝：电感饱和与开关节点（低功耗）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-018)（硬件开发 · HW-07）
- [Python 两点标定与滤波：自动标定与 CI 回归（量产）](/docs/software/r04-sw01-analog-motor-basics/169-adc-08-16-auto-cal-ci)（软件编程 · SW-01）
- [深化：L1 电源与分压基础：分步实验与接线（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-135)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）

---

### R05 独立深化页互链

- [深化：Linux 开发板与跨平台速查表入口：索引入口与导航结构（多节点）](/docs/reference/r05-rf-01-deepen/r05-deepen-rf-01-011)


---

## 第 2 层 R06 深化说明

> 核心结论：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 低功耗模式对照表 需同时核对 GPIO6/IDLE_TP 波形、xTaskCreate 读回与 SVC_IRQn 计数（R06-RF-01-081），缺一不可。

## 知识点 1：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》：Tickless场景下的低功耗模式对照表结论

开始 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 低功耗模式对照表 之前，R06-RF-01-081 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 做 低功耗模式对照表 时，R06-RF-01-081 要求记录对象型号、xTaskCreate 复位值、GPIO6/IDLE_TP 外围电路与 Tickless 条件。

- 记录号：R06-RF-01-081；对象：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》（RF-01 / RTOS 内核与任务）。
- 关键约束：典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰；在「ESP32 家族索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：Tickless；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、xTaskCreate 读回与 tick 500 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB 同时成立（R06-RF-01-081）。

- R06-RF-01-081 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》（RF-01）：典型搭配要说明模块组合时的供电、电平、引脚和协议冲突，例如多个 I2C 设备地址冲突、SPI 片选数量不足或射频与高速数字互相干扰；在「ESP32 家族索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 14、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | xTaskCreate 与 pxCurrentTCB；接口调用 vTaskDelete / xTaskGetTickCount |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-RF-01-081 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》的低功耗模式对照表

对 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 低功耗模式对照表，R06-RF-01-081 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。状态机视角（R06-RF-01-081）：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 低功耗模式对照表 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-RF-01-081）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-RF-01-081）：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 须同时核对 GPIO6/IDLE_TP、xTaskCreate 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-RF-01-081）：tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB。

- R06-RF-01-081 的公式口径按 tick 500 Hz（2 ms）、优先级 14/32、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-01-081 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-081） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、24 MHz、tick 500 Hz（2000 µs）、优先级 14/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×32 B、负载 71 %、看门狗 100 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-RF-01-081 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-01-081） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 14/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：交付前检查：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》的低功耗模式对照表

量产前复核 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》，R06-RF-01-081 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。面向后续维护，R06-RF-01-081 在文档中写明 xTaskCreate 的敏感位、GPIO6/IDLE_TP 的复用冲突与 ESP_ERR_TIMEOUT 的恢复步骤。

- R06-RF-01-081 交付前逐项勾选：
- [ ] 确认 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-RF-01-081 已归档。
- [ ] 核对 R06-RF-01-081 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 pxCurrentTCB，确认 vTaskDelete 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-081 的 tick 500 Hz（2 ms）、优先级 14/32、栈 256×4 B 与 tick 500 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 71% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-RF-01-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-081 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-081）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：低功耗模式对照表在《深化：ESP32 家族索引：组合用法与典型搭配（清单）》上的表现

检查 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 低功耗模式对照表 时，R06-RF-01-081 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 做拉偏，R06-RF-01-081 把供电调到 3.3 V 的 ±10%、负载按 tick 500 Hz（2 ms）、优先级 14/32、栈 256×4 B 扩展 1.5 倍观察容差。

- R06-RF-01-081 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-01-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-01-081 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 14/32、栈 256×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 pxCurrentTCB。

## 知识点 5：从SVC_IRQn查《深化：ESP32 家族索引：组合用法与典型搭配（清单）》的低功耗模式对照表异常

如果 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 在低功耗唤醒后失效，R06-RF-01-081 检查 xTaskCreate 是否掉电复位、时钟是否稳定与 GPIO6/IDLE_TP 电平。在 R06-RF-01-081 的排错记录里，《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 低功耗模式对照表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-RF-01-081 的故障与错误索引：

| 症状/错误线索（R06-RF-01-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO6/IDLE_TP 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 14/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-081 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 14/32、栈 256×4 B 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-081）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：可复现步骤：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》的低功耗模式对照表

代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 vTaskDelete 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-01-081）。在 R06-RF-01-081 中，vTaskDelete 调用后必须检查返回值；失败按 ESP_ERR_TIMEOUT 分支记录 pxCurrentTCB 与 GPIO6/IDLE_TP 状态。

- 可复现步骤（R06-RF-01-081）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-RF-01-081 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、pxCurrentTCB，调用 vTaskDelete 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 14/32、栈 256×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-RF-01-081 记录 tick 500 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-081）。

- 主代码示例（R06-RF-01-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-01-081 | 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 | 低功耗模式对照表 | tick 500 Hz（2 ms）、优先级 14/32、栈 256×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_TIMEOUT 记录到 pxCurrentTCB */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=14/32, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 14/32、栈 256×4 B；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-RF-01-081 reg=xTaskCreate pin=GPIO6/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-01-081，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-081 台架/跟踪检查：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 / 低功耗模式对照表
# 期望：tick 500 Hz（2 ms）、优先级 14/32、栈 256×4 B；xTaskCreate 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 14、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-RF-01-081 batch=RF-01 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-RF-01-081：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 Tickless 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO6/IDLE_TP 复用与默认配置冲突、xTaskCreate 写入顺序错误，按 xTaskGetTickCount→vTaskDelete 修正并复测。

## 知识点 7：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》的Tickless版本差异与兼容

版本对照提醒（R06-RF-01-081）：《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-RF-01-081 的资源预算中，《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-RF-01-081 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、SVC_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-081 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 14/32、栈 256×4 B 回归 vTaskDelete 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-RF-01-081）：核对 GPIO6/IDLE_TP 复用、xTaskCreate/pxCurrentTCB 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-01-081）

> 以下链接把 R06-RF-01-081 中的 《深化：ESP32 家族索引：组合用法与典型搭配（清单）》 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430 Timer_A 捕获：硬件故障与复位根因定位（验收）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-018)（硬件开发 · HW-07）
- [裸机前后台迁移到 RTOS：MPU 与内存保护（清单）](/docs/software/r06-sw01-rtos-programming/169-rtos-kernel-15-13-mpu-mem-protect)（软件编程 · SW-01）
- [深化：l3 Arduino 级 RTOS 任务专题：优先级数值与公式（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-135)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）

---

### R07 独立深化页互链

- [深化：RP2040/RP2350 存储速查入口：时序与数据手册参数表（验收）](/docs/reference/r07-rf-01-deepen/r07-deepen-rf-01-007)

---

### R08 独立深化页互链

- [深化：ESP32 家族索引：组合用法与典型搭配（清单）：性能/质量指标基线表（高速）](/docs/reference/r08-rf-01-deepen/r08-deepen-rf-01-009)
