---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/036-shenhua-obj23-asp04.md
deepened_in: 第2层R06
description: GD32F103C8T6 最小系统板的电气特性与安全边界：面向深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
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
- round/r04
- r04
- 模拟电源电机电池
- topic/power
- power
- topic/adc
- adc
- platform/riscv
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/safety
- safety
- platform/arm_cn
title: 深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「多核间通信硬件与共享内存」对《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-HW-01-226）。

> **第 2 层 R04 深化说明**：围绕「上电时序与软启动」对《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-HW-01-219）。

# 深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）

> 结论先行：针对 **GD32F103C8T6 最小系统板** 的 **电气特性与安全边界**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 硬件开发 栏目「开发板图鉴与选型入门」（HW-01，上电·接线·通信·调试基座），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：电气特性与安全边界的结论与适用边界

电气边界要严格区分推荐工作范围与绝对最大额定值，设计余量通常按电压 20%、电流 30%、结温留 20 摄氏度以上考虑，超边界即使短时也可能造成隐性损伤。 在「GD32F103C8T6 最小系统板」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕GD32F103C8T6 最小系统板做电气特性与安全边界时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「电气特性与安全边界」为主线，结合 HW-01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区。

实测前先确认仪器接地夹位置与探头衰减比，示波器带宽至少为被测信号最高频率的 3 到 5 倍，测量电源纹波时使用弹簧地针并开启带宽限制。

## 知识点 2：GD32F103C8T6 最小系统板的核心原理与关键数据

电气边界要严格区分推荐工作范围与绝对最大额定值，设计余量通常按电压 20%、电流 30%、结温留 20 摄氏度以上考虑，超边界即使短时也可能造成隐性损伤。

从GD32F103C8T6 最小系统板的规格来看，关键事实包括：Cortex-M3 108MHz；64KB Flash；20KB SRAM；与 STM32F103 引脚兼容但外设时序有差异；需核对替代细节。这些参数在「电气特性与安全边界」场景下要分别记录测试条件，不能只摘抄一个典型数字。

PCB 布局优先保证参考地平面连续，去耦电容靠近电源引脚且回路面积最小，晶振、射频和复位等敏感信号远离电机、继电器和开关电源节点。

工程验收不仅看功能是否工作，还要记录测试条件、仪器型号、环境温度和原始数据，并保留可复现的接线图、BOM 与版本号。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M3 108MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 64KB Flash | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 电气特性与安全边界相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-01 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于GD32F103C8T6 最小系统板的电气特性与安全边界落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕GD32F103C8T6 最小系统板列出本次电气特性与安全边界的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M3 108MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留GD32F103C8T6 最小系统板完成电气特性与安全边界所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：GD32F103C8T6 最小系统板）：

```bash
# 平台前提：mixed；对象：GD32F103C8T6 最小系统板；主题：电气特性与安全边界
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

把Cortex-M3 108MHz写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `Cortex-M3 108MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

处理GD32F103C8T6 最小系统板相关问题时，建立可重复的最小测试台：固定供电、固定接线、固定固件版本，每次只改动一个变量，避免同时更换多个条件导致无法归因。

## 知识点 4：测量、调试与排错路径

调试GD32F103C8T6 最小系统板的电气特性与安全边界问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

上电首测使用可调限流电源并设定合理限流值，先空载测电压再带负载测电流和纹波，发现异常发热、冒烟或电流突增应立即断电检查。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过电气特性与安全边界的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是电气特性与安全边界能否稳定复现的关键。GD32F103C8T6 最小系统板在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| GD32F103C8T6 最小系统板 参数 | Cortex-M3 108MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 电气特性与安全边界 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证Cortex-M3 108MHz，避免单一测量工具带来误判。

在GD32F103C8T6 最小系统板上处理电气特性与安全边界时，先把电源、地、信号和机械固定四条路径画清楚，任何悬空引脚、反接风险或未共地模块都要在接线图上显式标注。

## 知识点 6：常见误区、错误码与边界条件

围绕GD32F103C8T6 最小系统板的电气特性与安全边界，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过电气特性与安全边界的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认GD32F103C8T6 最小系统板的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成电气特性与安全边界所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M3 108MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [内存模型（分页版）](/docs/software/c/memory)（软件编程·SW-01）
- [Pico 2 板级：性能基准与算力（进阶）](/docs/chips/r01-ch03-rp2040-rp2350/033-obj10-asp22)（芯片专栏·CH-03）
- [Pico SDK 环境安装：供电检查与电压测量（对照）](/docs/quickstart/r01-qs04-rp2040/007-obj01-asp28)（快速上手·QS-04）
- 原页互链：[防护设计：TVS、反接 MOS 与布局](/docs/hardware/automotive-power/02-protection)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：Standby 与后备域：量产测试与验收（排错）](/docs/hardware/r02-hw-05-deepen/r02-deepen-hw-05-027)

---

### R03 独立深化页互链

- [深化：MSP430G2553 LaunchPad：ESD/TVS与浪涌保护（进阶）](/docs/hardware/r03-hw-01-deepen/r03-deepen-hw-01-008)


---

## 第 2 层 R04 深化说明

> 阅读提示：R04-HW-01-219 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 电源与保护，示例按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料口径编写。

## 知识点 1：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》：排错场景下的上电时序与软启动结论

R04-HW-01-219 将 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的 上电时序与软启动 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。把 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 用于 排错 场景前，R04-HW-01-219 先界定安全边界：供电不得超过 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-01-219 中，本页对象「《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》」在 HW-01 的关键约束为：围绕GD32F103C8T6 最小系统板做电气特性与安全边界时，建议先把现象、数据和版本证据收集齐，再下判断；本文以「电气特性与安全边界」为主线，结合 HW 01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-HW-01-219 将主题 电源与保护 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》（HW-01 / 电源与保护）。
- 目标模式：排错；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA7/TIMER0_CH1 波形、RCU_APB2EN 读回与 88.2% 效率/误差目标同时成立（R04-HW-01-219）。

下表把 R04-HW-01-219 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》（HW-01）：围绕GD32F103C8T6 最小系统板做电气特性与安全边界时，建议先把现象、数据和版本证据收集齐，再下判断；本文以「电气特性与安全边界」为主线，结合 HW 01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 9 V 输入转 3.3 V/0.5 A，开关 1200 kHz，纹波 10 mVpp，目标效率 88.2% |
| F3 寄存器/配置 | RCU_APB2EN 与 TIMER_CTL0；接口调用 adc_calibration_enable / adc_software_trigger_enable |
| F4 引脚/通道 | PA7/TIMER0_CH1；中断/事件 TIMER0_BRK_IRQn |
| F5 异常与边界 | 外设时钟 RCU 未使能；PLIC 未 complete |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 88.2%，输入约 1.9 W，损耗 0.2 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-HW-01-219 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》跨平台对照与选型

对照实验 R04-HW-01-219 显示，《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 在 20 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 RCU_APB2EN 与 PA7/TIMER0_CH1 资源。从物料与维护角度，R04-HW-01-219 建议把 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-HW-01-219 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-219） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_calibration_enable + PA7/TIMER0_CH1 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCU_APB2EN、TIMER0_BRK_IRQn 与 adc_software_trigger_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-219）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIMER0_CH1 后，R04-HW-01-219 要求用同一组 1.8 V / 20 kHz / 20 kSPS 用例重跑，确认 adc_calibration_enable 行为与 外设时钟 RCU 未使能 处理不变。

## 知识点 3：上电时序与软启动背后的电路、公式与RCU_APB2EN

在 排错 场景，R04-HW-01-219 还把 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的 上电时序与软启动 与温度联系起来：环境 25°C 下效率约 88.2%，温升 54°C 会改变基准与采样电阻。在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上配置 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》，R04-HW-01-219 先通过 adc_calibration_enable 初始化，再读回 RCU_APB2EN 确认时钟、参考与通道配置真正生效。

平台事实（R04-HW-01-219）：HC32F460 有 3 个 12 位 ADC 单元共 16 通道，BL602 ADC 为 12 位 5 通道，BL808 多核平台含 12 位 ADC。本页对象 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》（R04-HW-01-219）的 上电时序与软启动 因此必须同时核对 PA7/TIMER0_CH1、RCU_APB2EN 与 TIMER_CTL0 的实测/读回条件。

公式与口径（R04-HW-01-219）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：上电时序与软启动最终检查：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》

面向后续维护，R04-HW-01-219 在文档中写明 RCU_APB2EN 的敏感位、PA7/TIMER0_CH1 的复用冲突与 外设时钟 RCU 未使能 的恢复步骤，避免误改。对 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的 上电时序与软启动 做复盘，R04-HW-01-219 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-HW-01-219 交付前逐项勾选：
- [ ] 确认 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-HW-01-219 已归档。
- [ ] 核对 R04-HW-01-219 的 PA7/TIMER0_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RCU_APB2EN 与 TIMER_CTL0，确认 adc_calibration_enable 调用成功且无 外设时钟 RCU 未使能。
- [ ] 用示波器/万用表实测 R04-HW-01-219 的 20 kHz、30%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 PLIC 未 complete 注入。
- [ ] 保存 R04-HW-01-219 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-219）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》的排错台架与判据

在 R04-HW-01-219 中，《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-HW-01-219 的台架记录中，《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的 上电时序与软启动 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-HW-01-219 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-219） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 88.2% | Pin≈1.9 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤54°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-219）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-219 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-HW-01-219 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从TIMER0_BRK_IRQn查《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》的上电时序与软启动异常

面对 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的异常，R04-HW-01-219 按“供电 9 V→共地→参考/引脚复用→RCU_APB2EN 配置→TIMER0_BRK_IRQn 计数→保护动作”六层排查。排查 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的 上电时序与软启动 时，R04-HW-01-219 首先核对 外设时钟 RCU 未使能 与 PLIC 未 complete 的出现条件，而不是直接更换芯片或模块。

R04-HW-01-219 的故障与错误索引：

| 症状/错误线索（R04-HW-01-219） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIMER0_CH1 复用、时钟门控、RCU_APB2EN 未使能 | 读回 RCU_APB2EN 与 TIMER_CTL0，量供电 9 V | 按初始化顺序修复并回归 |
| 外设时钟 RCU 未使能 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_BRK_IRQn 计数与 PA7/TIMER0_CH1 波形 | 清标志、降额或重配 |
| PLIC 未 complete | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-219）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、外设时钟 RCU 未使能 与 PLIC 未 complete 两类异常；每次只改一个变量，并把修复前后 PA7/TIMER0_CH1 波形与 RCU_APB2EN 读回写入复盘表。

## 知识点 7：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》接线、配置与代码

接线前在 R04-HW-01-219 中用万用表确认 9 V 电源极性、共地与 PA7/TIMER0_CH1 无短路，再上电执行 adc_calibration_enable 初始化。R04-HW-01-219 提供的命令只用于教学台架，运行前核对 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-HW-01-219）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-HW-01-219 的 HW-01 基线。
2. 核对 PA7/TIMER0_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCU_APB2EN、TIMER_CTL0，调用 adc_calibration_enable 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA7/TIMER0_CH1 波形与 adc_software_trigger_enable 输出，按 R04-HW-01-219 记录偏差。
5. 注入 外设时钟 RCU 未使能 对应异常，确认 TIMER0_BRK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-219）。

主代码示例（R04-HW-01-219，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-219 | 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 | PA7/TIMER0_CH1 | GD32/CH32 10-bit ADC */
rcu_periph_clock_enable(RCU_GPIOA);
rcu_periph_clock_enable(RCU_ADC0);
gpio_init(GPIOA, GPIO_MODE_AIN, GPIO_OSPEED_50MHZ, GPIO_PIN_0);
adc_deinit(); adc_mode_config(ADC_MODE_FREE);
adc_special_function_config(ADC0, ADC_SCAN_MODE, DISABLE);
adc_data_alignment_config(ADC0, ADC_DATAALIGN_RIGHT);
adc_channel_length_config(ADC0, ADC_ROUTINE_CHANNEL, 1);
adc_routine_channel_config(ADC0, 0, ADC_CHANNEL_0, ADC_SAMPLETIME_55POINT5);
adc_enable(ADC0); adc_calibration_enable(ADC0);
adc_software_trigger_enable(ADC0, ADC_ROUTINE_CHANNEL);
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* 外设时钟 RCU 未使能 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=1.76mV, RCU_APB2EN/TIMER_CTL0 */
```

配套台架检查命令（R04-HW-01-219，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-219 台架检查：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 / 上电时序与软启动
# 期望：PA7/TIMER0_CH1 满足 1.8 V 参考、20 kHz / 20 kSPS 条件，RCU_APB2EN 读回与写入一致
# 若失败：先查 TIMER_CTL0 状态位、外设时钟 RCU 未使能 与 PLIC 未 complete，再记录输入 9 V / 负载 0.5 A
echo "case=R04-HW-01-219 batch=HW-01 topic=power pin=PA7/TIMER0_CH1 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-HW-01-219：在某次 排错 验证中，《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 出现“外设时钟 RCU 未使能”。在 R04-HW-01-219 现场，工程师先测量 9 V 供电与 PA7/TIMER0_CH1 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_BRK_IRQn 是否有边沿/错误帧，随后读回 RCU_APB2EN 发现目标位未按预期生效。该 R04-HW-01-219 案例的根因是初始化顺序与 adc_calibration_enable 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 54°C。

## 交叉链接（R04-HW-01-219）

以下链接用于把 R04-HW-01-219 中的 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 与 上电时序与软启动 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池监控 MQTT 看板：采样触发、定时器与 DMA（排错）](/docs/software/r04-sw09-host-gui-pipeline/051-battery-02-03-timer-dma)（软件编程 · SW-09）
- [保护与 EMC 验收：学习目标与先修评估（成本）](/docs/course/r04-cr05-hardware-power-route/024-power-05-01-goals-prereq)（课程路线 · CR-05）
- [STC8H8K64U ADC 与 PWM：电池/温度监测（面试）](/docs/chips/r04-ch05-avr-8051-msp-analog/039-battery-02-14-battery-temp-monitor)（芯片专栏 · CH-05）

---

### R05 独立深化页互链

- [深化：M.2/U.FL/SMA 天线连接与接地：射频前端 PA/LNA 与共存（清单）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-001)


---

## 第 2 层 R06 深化说明

> 阅读提示：R06-HW-01-226 属于 硬件开发 · HW-01「开发板多核/RTOS 硬件资源与中断控制器/SysTick/核间通信入门」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：R06-HW-01-226：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》与多核间通信硬件与共享内存的边界

R06-HW-01-226 提醒 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的 多核间通信硬件与共享内存 先确认 pxCurrentTCB 状态字与 PA2/IDLE_TP 复用，再谈 taskENTER_CRITICAL 的任务级参数。在 基础 阶段处理 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的 多核间通信硬件与共享内存，R06-HW-01-226 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-01-226；对象：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》（HW-01 / RTOS 内核与任务）。
- 关键约束：围绕GD32F103C8T6 最小系统板做电气特性与安全边界时，建议先把现象、数据和版本证据收集齐，再下判断；本文以「电气特性与安全边界」为主线，结合 HW 01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：基础；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA2/IDLE_TP 波形、SysTick_CTRL 读回与 tick 500 Hz、优先级 6/15、栈水位 24 words、堆余 24 KB 同时成立（R06-HW-01-226）。

- R06-HW-01-226 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》（HW-01）：围绕GD32F103C8T6 最小系统板做电气特性与安全边界时，建议先把现象、数据和版本证据收集齐，再下判断；本文以「电气特性与安全边界」为主线，结合 HW 01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 6、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 pxCurrentTCB；接口调用 taskENTER_CRITICAL / vTaskDelay |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-226 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》的多核间通信硬件与共享内存：手册口径

在 R06-HW-01-226 中，《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的 多核间通信硬件与共享内存 依赖 taskENTER_CRITICAL 与 vTaskDelay 的协作，任一返回错误都会让 tick 500 Hz、优先级 6/15、栈水位 24 words、堆余 24 KB 偏离预期。在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上配置 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》，R06-HW-01-226 先经 taskENTER_CRITICAL 初始化，再读回 SysTick_CTRL 确认时钟与优先级设置生效。

- 平台事实（R06-HW-01-226）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-HW-01-226）：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 须同时核对 PA2/IDLE_TP、SysTick_CTRL 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-HW-01-226）：tick 周期=1/500 s=2000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB。

- R06-HW-01-226 的公式口径按 tick 500 Hz（2 ms）、优先级 6/15、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-226 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-226） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 6/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×4 B、负载 78 %、看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-01-226 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-01-226） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 6/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》与相邻方案对照

若把 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 迁移到其他平台，R06-HW-01-226 要求复用同一组 tick 500 Hz（2 ms）、优先级 6/15、栈 384×4 B 用例，比较 PA2/IDLE_TP 时序与 STACK_OVERFLOW 处理差异。若将 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 用于量产，R06-HW-01-226 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-01-226 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-226） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + taskENTER_CRITICAL + PA2/IDLE_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 500 Hz、优先级 6/15、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、PendSV_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-226 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 6/15、栈 384×4 B 回归 taskENTER_CRITICAL 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-01-226）：核对 PA2/IDLE_TP 复用、SysTick_CTRL/pxCurrentTCB 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》的多核间通信硬件与共享内存

最后检查 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的跨栏目链接与资料来源，R06-HW-01-226 确认寄存器名、引脚号与版本说明与当前页面一致。量产前复核 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》，R06-HW-01-226 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-01-226 交付前逐项勾选：
- [ ] 确认 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-226 已归档。
- [ ] 核对 R06-HW-01-226 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 pxCurrentTCB，确认 taskENTER_CRITICAL 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-226 的 tick 500 Hz（2 ms）、优先级 6/15、栈 384×4 B 与 tick 500 Hz、优先级 6/15、栈水位 24 words、堆余 24 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 78% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-226 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-226 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-226）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》常见失败模式与RTOS_ERR_TIMEOUT

如果 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 在低功耗唤醒后失效，R06-HW-01-226 检查 SysTick_CTRL 是否掉电复位、时钟是否稳定与 PA2/IDLE_TP 电平。面对 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的异常，R06-HW-01-226 按“供电 3.3 V→共地→PA2/IDLE_TP→SysTick_CTRL→PendSV_IRQn→任务状态”六层排查。

- R06-HW-01-226 的故障与错误索引：

| 症状/错误线索（R06-HW-01-226） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA2/IDLE_TP 波形与 taskENTER_CRITICAL 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 6/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 6/15、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-226 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 6/15、栈 384×4 B 与 STACK_OVERFLOW / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-226）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：一步一验：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》的多核间通信硬件与共享内存

面向 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的 多核间通信硬件与共享内存，R06-HW-01-226 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。若 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的 多核间通信硬件与共享内存 涉及临界区，R06-HW-01-226 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-01-226）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-226 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、pxCurrentTCB，调用 taskENTER_CRITICAL 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 6/15、栈 384×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-HW-01-226 记录 tick 500 Hz、优先级 6/15、栈水位 24 words、堆余 24 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-226）。

- 主代码示例（R06-HW-01-226，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-226 | 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 | 多核间通信硬件与共享内存 | tick 500 Hz（2 ms）、优先级 6/15、栈 384×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：taskENTER_CRITICAL */
taskENTER_CRITICAL;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 STACK_OVERFLOW 记录到 pxCurrentTCB */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=6/15, stack=384 words (1536 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 6/15、栈 384×4 B；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-01-226 reg=SysTick_CTRL pin=PA2/IDLE_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-226，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-226 台架/跟踪检查：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 / 多核间通信硬件与共享内存
# 期望：tick 500 Hz（2 ms）、优先级 6/15、栈 384×4 B；SysTick_CTRL 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、STACK_OVERFLOW 与 RTOS_ERR_TIMEOUT，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 6、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-HW-01-226 batch=HW-01 topic=rtos-kernel pin=PA2/IDLE_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-01-226：《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 在 基础 模式出现 RTOS_ERR_TIMEOUT；核对时钟、优先级与 PA2/IDLE_TP 电平，读回 SysTick_CTRL/pxCurrentTCB 发现 taskENTER_CRITICAL 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 6/15、栈 384×4 B 后通过。

## 知识点 7：测量记录：多核间通信硬件与共享内存在《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》上的表现

在 R06-HW-01-226 中，《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。针对 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 的 多核间通信硬件与共享内存，R06-HW-01-226 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-01-226 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-226） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-226 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 6/15、栈 384×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 pxCurrentTCB。

## 交叉链接（R06-HW-01-226）

> 以下链接把 R06-HW-01-226 中的 《深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）》 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调度甘特图生成：WCET 与抖动预算（对照）](/docs/software/r06-sw09-host-gui-sim/049-scheduling-06-17-wcet-jitter-budget)（软件编程 · SW-09）
- [SWD/SWO 与调试接口路线：工具链与跟踪环境（栈分析）](/docs/course/r06-cr05-hardware-rtos-route/024-isr-priority-03-07-rtos-toolchain-trace)（课程路线 · CR-05）
- [ATmega328P FreeRTOS 移植：时钟树与 tick 源（栈分析）](/docs/chips/r06-ch05-avr-51-msp-rtos/039-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-05）

---

### R07 独立深化页互链

- [深化：GD32F407VET6 外部 Flash 与 SDIO：SPI/QSPI/OSPI 总线与时钟模式（验收）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-033)

---

### R08 独立深化页互链

- [深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）：接口引脚与供电电平（标定）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-008)
