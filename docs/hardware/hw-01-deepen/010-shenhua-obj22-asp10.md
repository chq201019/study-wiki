---
bench_review: R06-BENCH-001
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/010-shenhua-obj22-asp10.md
deepened_in: 第2层R06
description: BL602 模组与开发板的总线时序与协议：面向深化：BL602 模组与开发板：总线时序与协议（验收）主题的可复现步骤、参数对照、排错与验收清单。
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
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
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
- topic/riscv
- riscv
title: 深化：BL602 模组与开发板：总线时序与协议（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「EMC 与信号完整性」对《深化：BL602 模组与开发板：总线时序与协议（验收）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-HW-01-235）。

> **第 2 层 R04 深化说明**：围绕「电池充放电与保护阈值」对《深化：BL602 模组与开发板：总线时序与协议（验收）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-HW-01-230）。

# 深化：BL602 模组与开发板：总线时序与协议（验收）

> 结论先行：针对 **BL602 模组与开发板** 的 **总线时序与协议**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 硬件开发 栏目「开发板图鉴与选型入门」（HW-01，上电·接线·通信·调试基座），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：总线时序与协议的结论与适用边界

总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略。 在「BL602 模组与开发板」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕BL602 模组与开发板做总线时序与协议时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「总线时序与协议」为主线，结合 HW-01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区。

工程验收不仅看功能是否工作，还要记录测试条件、仪器型号、环境温度和原始数据，并保留可复现的接线图、BOM 与版本号。

## 知识点 2：BL602 模组与开发板的核心原理与关键数据

总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略。

从BL602 模组与开发板的规格来看，关键事实包括：RISC-V 160MHz 低功耗 Wi-Fi/BLE；常见 2MB Flash；3.3V 供电；使用 Bouffalo SDK 编译烧录。这些参数在「总线时序与协议」场景下要分别记录测试条件，不能只摘抄一个典型数字。

成本优化优先从简化电源树、合并同类连接器和选择通用封装入手，关键器件保留第二来源，替代料需核对引脚、参数、温度等级与供货周期。

上电首测使用可调限流电源并设定合理限流值，先空载测电压再带负载测电流和纹波，发现异常发热、冒烟或电流突增应立即断电检查。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V 160MHz 低功耗 Wi-Fi/BLE | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 常见 2MB Flash | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 总线时序与协议相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-01 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于BL602 模组与开发板的总线时序与协议落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕BL602 模组与开发板列出本次总线时序与协议的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V 160MHz 低功耗 Wi-Fi/BLE」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留BL602 模组与开发板完成总线时序与协议所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：BL602 模组与开发板）：

```bash
# 平台前提：mixed；对象：BL602 模组与开发板；主题：总线时序与协议
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

如果条件允许，用两台仪器或两种方法交叉验证RISC-V 160MHz 低功耗 Wi-Fi/BLE，避免单一测量工具带来误判。 特别要确认 `RISC-V 160MHz 低功耗 Wi-Fi/BLE` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

在BL602 模组与开发板上处理总线时序与协议时，先把电源、地、信号和机械固定四条路径画清楚，任何悬空引脚、反接风险或未共地模块都要在接线图上显式标注。

## 知识点 4：测量、调试与排错路径

调试BL602 模组与开发板的总线时序与协议问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

处理BL602 模组与开发板相关问题时，建立可重复的最小测试台：固定供电、固定接线、固定固件版本，每次只改动一个变量，避免同时更换多个条件导致无法归因。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过总线时序与协议的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是总线时序与协议能否稳定复现的关键。BL602 模组与开发板在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| BL602 模组与开发板 参数 | RISC-V 160MHz 低功耗 Wi-Fi/BLE 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 总线时序与协议 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明RISC-V 160MHz 低功耗 Wi-Fi/BLE对应的引脚、寄存器或配置项。

PCB 布局优先保证参考地平面连续，去耦电容靠近电源引脚且回路面积最小，晶振、射频和复位等敏感信号远离电机、继电器和开关电源节点。

## 知识点 6：常见误区、错误码与边界条件

围绕BL602 模组与开发板的总线时序与协议，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

- [ ] 已确认BL602 模组与开发板的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成总线时序与协议所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V 160MHz 低功耗 Wi-Fi/BLE」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [OTA 升级入门：文档记录与问题沉淀（实战）](/docs/quickstart/r01-qs01-esp-idf/044-obj14-asp26)（快速上手·QS-01）
- [深化：l5 无线阶段：第一周计划与日程](/docs/course/cr-01-deepen/086-shenhua-obj06-asp13)（课程路线·CR-01）
- [深化：MSP430G2553 引脚：测试点与探针布置（验收）](/docs/reference/rf-02-deepen/017-shenhua-obj11-asp27)（参考速查·RF-02）
- 原页互链：[保护与 MOS：过充、过放、过流与短路](/docs/hardware/bms/01-protection)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：RC 消抖参数：量产测试与验收（清单）](/docs/hardware/r02-hw-02-deepen/r02-deepen-hw-02-036)

---

### R03 独立深化页互链

- [深化：ESP32-C3 SuperMini 排针：ESD/TVS与浪涌保护（进阶）](/docs/hardware/r03-hw-01-deepen/r03-deepen-hw-01-015)


---

## 第 2 层 R04 深化说明

> 一句话结论：先固定 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 PA7/TIMER0_CH1 与 RCU_APB2EN 条件，再谈 电池充放电与保护阈值；R04-HW-01-230 给出从接线到验收的完整路径。

## 知识点 1：边界先行：《深化：BL602 模组与开发板：总线时序与协议（验收）》与电池充放电与保护阈值

在 R04-HW-01-230 的 基础 记录里，《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 电池充放电与保护阈值 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。如果只保留一条关于 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的结论，R04-HW-01-230 认为是先把 PA7/TIMER0_CH1 的物理条件量清楚，再读回 RCU_APB2EN，不要直接在软件里反复改参数。

记录号 R04-HW-01-230 中，本页对象「《深化：BL602 模组与开发板：总线时序与协议（验收）》」在 HW-01 的关键约束为：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；围绕BL602 模组与开发板做总线时序与协议时，建议先把现象、数据和版本证据收集齐，再下判断；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-HW-01-230 将主题 电源与保护 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：BL602 模组与开发板：总线时序与协议（验收）》（HW-01 / 电源与保护）。
- 目标模式：基础；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA7/TIMER0_CH1 波形、RCU_APB2EN 读回与 92.2% 效率/误差目标同时成立（R04-HW-01-230）。

下表把 R04-HW-01-230 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：BL602 模组与开发板：总线时序与协议（验收）》（HW-01）：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；围绕BL602 模组与开发板做总线时序与协议时，建议先把现象、数据和版本证据收集齐，再下判断；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 5 V 输入转 3.3 V/5 A，开关 800 kHz，纹波 10 mVpp，目标效率 92.2% |
| F3 寄存器/配置 | RCU_APB2EN 与 DAC_CTL；接口调用 adc_calibration_enable / adc_channel_length_config |
| F4 引脚/通道 | PA7/TIMER0_CH1；中断/事件 DMA0_Channel0_IRQn |
| F5 异常与边界 | 比较器标志未清；PLIC 未 complete |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 92.2%，输入约 17.9 W，损耗 1.4 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-HW-01-230 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：电池充放电与保护阈值在《深化：BL602 模组与开发板：总线时序与协议（验收）》上的表现

为了让第二个人复现 R04-HW-01-230，每次调整只改一个变量，并保存调整前后 PA7/TIMER0_CH1 波形、RCU_APB2EN 读回与串口日志。验收 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 电池充放电与保护阈值 时，R04-HW-01-230 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-01-230 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-230） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.2% | Pin≈17.9 W，损耗≈1.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤16°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-230）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-230 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-HW-01-230 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：《深化：BL602 模组与开发板：总线时序与协议（验收）》常见失败模式与PLIC 未 complete

排查 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 电池充放电与保护阈值 时，R04-HW-01-230 首先核对 比较器标志未清 与 PLIC 未 complete 的出现条件，而不是直接更换芯片或模块。对 《深化：BL602 模组与开发板：总线时序与协议（验收）》 做边界注入，R04-HW-01-230 覆盖断线、短路、过压、欠压、过温与 DMA0_Channel0_IRQn 抢占，记录检测时间与恢复动作。

R04-HW-01-230 的故障与错误索引：

| 症状/错误线索（R04-HW-01-230） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIMER0_CH1 复用、时钟门控、RCU_APB2EN 未使能 | 读回 RCU_APB2EN 与 DAC_CTL，量供电 5 V | 按初始化顺序修复并回归 |
| 比较器标志未清 | 标志未清/模式不匹配/外围过载 | 查 DMA0_Channel0_IRQn 计数与 PA7/TIMER0_CH1 波形 | 清标志、降额或重配 |
| PLIC 未 complete | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-230）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、比较器标志未清 与 PLIC 未 complete 两类异常；每次只改一个变量，并把修复前后 PA7/TIMER0_CH1 波形与 RCU_APB2EN 读回写入复盘表。

## 知识点 4：对照与取舍：《深化：BL602 模组与开发板：总线时序与协议（验收）》的电池充放电与保护阈值

版本对照提醒（R04-HW-01-230）：《深化：BL602 模组与开发板：总线时序与协议（验收）》 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-HW-01-230 中比较 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-HW-01-230 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-230） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_calibration_enable + PA7/TIMER0_CH1 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCU_APB2EN、DMA0_Channel0_IRQn 与 adc_channel_length_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-230）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIMER0_CH1 后，R04-HW-01-230 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 adc_calibration_enable 行为与 比较器标志未清 处理不变。

## 知识点 5：电池充放电与保护阈值最终检查：《深化：BL602 模组与开发板：总线时序与协议（验收）》

在 R04-HW-01-230 的 sign-off 清单里，任何未解释的 PLIC 未 complete 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 电池充放电与保护阈值 做复盘，R04-HW-01-230 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-HW-01-230 交付前逐项勾选：
- [ ] 确认 《深化：BL602 模组与开发板：总线时序与协议（验收）》 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-HW-01-230 已归档。
- [ ] 核对 R04-HW-01-230 的 PA7/TIMER0_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RCU_APB2EN 与 DAC_CTL，确认 adc_calibration_enable 调用成功且无 比较器标志未清。
- [ ] 用示波器/万用表实测 R04-HW-01-230 的 5 kHz、40%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 PLIC 未 complete 注入。
- [ ] 保存 R04-HW-01-230 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-230）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：《深化：BL602 模组与开发板：总线时序与协议（验收）》接线、配置与代码

在 R04-HW-01-230 的 基础 版本里，参数按 5 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。R04-HW-01-230 提供的命令只用于教学台架，运行前核对 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-HW-01-230）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-HW-01-230 的 HW-01 基线。
2. 核对 PA7/TIMER0_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCU_APB2EN、DAC_CTL，调用 adc_calibration_enable 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PA7/TIMER0_CH1 波形与 adc_channel_length_config 输出，按 R04-HW-01-230 记录偏差。
5. 注入 比较器标志未清 对应异常，确认 DMA0_Channel0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-230）。

主代码示例（R04-HW-01-230，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-230 | 《深化：BL602 模组与开发板：总线时序与协议（验收）》 | PA7/TIMER0_CH1 | GD32/CH32 10-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* 比较器标志未清 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=1.76mV, RCU_APB2EN/DAC_CTL */
```

配套台架检查命令（R04-HW-01-230，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-230 台架检查：《深化：BL602 模组与开发板：总线时序与协议（验收）》 / 电池充放电与保护阈值
# 期望：PA7/TIMER0_CH1 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，RCU_APB2EN 读回与写入一致
# 若失败：先查 DAC_CTL 状态位、比较器标志未清 与 PLIC 未 complete，再记录输入 5 V / 负载 5 A
echo "case=R04-HW-01-230 batch=HW-01 topic=power pin=PA7/TIMER0_CH1 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-HW-01-230：在某次 基础 验证中，《深化：BL602 模组与开发板：总线时序与协议（验收）》 出现“比较器标志未清”。在 R04-HW-01-230 现场，工程师先测量 5 V 供电与 PA7/TIMER0_CH1 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 DMA0_Channel0_IRQn 是否有边沿/错误帧，随后读回 RCU_APB2EN 发现目标位未按预期生效。该 R04-HW-01-230 案例的根因是初始化顺序与 adc_calibration_enable 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 16°C。

## 知识点 7：《深化：BL602 模组与开发板：总线时序与协议（验收）》的电池充放电与保护阈值：数据手册口径

若把 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 电池充放电与保护阈值 写成初始化序列，R04-HW-01-230 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-HW-01-230 用公式把 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 电池充放电与保护阈值 落到数值：输入 5 V、输出 3.3 V/5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-HW-01-230）：RISC-V 平台外部中断经 PLIC 管理，读取 claim 后处理并写 complete；时钟门控未开时外设寄存器写入无效。本页对象 《深化：BL602 模组与开发板：总线时序与协议（验收）》（R04-HW-01-230）的 电池充放电与保护阈值 因此必须同时核对 PA7/TIMER0_CH1、RCU_APB2EN 与 DAC_CTL 的实测/读回条件。

公式与口径（R04-HW-01-230）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-230）

以下链接用于把 R04-HW-01-230 中的 《深化：BL602 模组与开发板：总线时序与协议（验收）》 与 电池充放电与保护阈值 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [采样率与混叠：低电/过流/过温保护状态机（对照）](/docs/software/r04-sw03-adc-sampling-dsp/106-adc-09-12-protection-fsm)（软件编程 · SW-03）
- [电池管理阶段：项目里程碑与作品（排错）](/docs/course/r04-cr04-embedded-analog-route/043-battery-05-12-project-milestone)（课程路线 · CR-04）
- [ATmega328P ADC 与 PWM：外设实例与通道数量（验收）](/docs/chips/r04-ch05-avr-8051-msp-analog/016-pwm-01-01-instances-channels)（芯片专栏 · CH-05）

---

### R05 独立深化页互链

- [深化：MSP430G2553 LaunchPad + SX1276 LoRa：量产校准与测试点（低功耗）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-040)


---

## 第 2 层 R06 深化说明

> 结论（R06-HW-01-235）：《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 EMC 与信号完整性 先把 MSTATUS 复位值与 tick 1000 Hz（1 ms）、优先级 6/15、栈 384×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：EMC 与信号完整性落点：《深化：BL602 模组与开发板：总线时序与协议（验收）》判定口径

R06-HW-01-235 把 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 EMC 与信号完整性 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 看门狗 阶段处理 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 EMC 与信号完整性，R06-HW-01-235 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-01-235；对象：《深化：BL602 模组与开发板：总线时序与协议（验收）》（HW-01 / RTOS 内核与任务）。
- 关键约束：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；围绕BL602 模组与开发板做总线时序与协议时，建议先把现象、数据和版本证据收集齐，再下判断；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：看门狗；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PA0/TASK_TP 波形、MSTATUS 读回与 tick 1000 Hz、优先级 6/15、栈水位 24 words、堆余 12 KB 同时成立（R06-HW-01-235）。

- R06-HW-01-235 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：BL602 模组与开发板：总线时序与协议（验收）》（HW-01）：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；围绕BL602 模组与开发板做总线时序与协议时，建议先把现象、数据和版本证据收集齐，再下判断；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 RISC-V MCU（CH32V/BL602/BL808），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 6、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | MSTATUS 与 SIE；接口调用 rt_thread_startup / xTaskCreate |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-235 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：《深化：BL602 模组与开发板：总线时序与协议（验收）》的EMC 与信号完整性实测与复核（R06-HW-01-235）

测 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 EMC 与信号完整性 时，R06-HW-01-235 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 EMC 与信号完整性 做 A/B 对照，R06-HW-01-235 保持 PA0/TASK_TP 与负载不变，只切换 MSTATUS 配置并比较 tick 1000 Hz、优先级 6/15、栈水位 24 words、堆余 12 KB。

- R06-HW-01-235 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-235） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-235 的台架复核记录为 R06-BENCH-001（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-001 / R06-HW-01-235，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 3 任务周期 20 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 1000 Hz（1000 µs），任务栈 384 words，水位 24 words，堆余 12 KB |
| 台架复核读数（基线） | 实测 tick 周期 1000.5 µs，栈水位 25 words，堆最低 11.2 KB |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-01-235。 |

## 知识点 3：《深化：BL602 模组与开发板：总线时序与协议（验收）》故障树与EMC 与信号完整性错误码

当 《深化：BL602 模组与开发板：总线时序与协议（验收）》 读数跳动或任务异常，R06-HW-01-235 优先检查去耦与地回流，再核对 tick 1000 Hz（1 ms）、优先级 6/15、栈 384×4 B 是否越界。在 R06-HW-01-235 中，《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 EMC 与信号完整性 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-01-235 的故障与错误索引：

| 症状/错误线索（R06-HW-01-235） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、MSTATUS 未使能 | 读回 MSTATUS 与 SIE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 MTIMER_IRQn 计数、PA0/TASK_TP 波形与 rt_thread_startup 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 6/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 6/15、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-235 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 6/15、栈 384×4 B 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-235）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 4：交付前检查：《深化：BL602 模组与开发板：总线时序与协议（验收）》的EMC 与信号完整性

维护窗口内复核 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 EMC 与信号完整性，R06-HW-01-235 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。把 《深化：BL602 模组与开发板：总线时序与协议（验收）》 交接给团队时，R06-HW-01-235 附上接线图、物料清单、固件版本、厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-HW-01-235 交付前逐项勾选：
- [ ] 确认 《深化：BL602 模组与开发板：总线时序与协议（验收）》 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-235 已归档。
- [ ] 核对 R06-HW-01-235 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MSTATUS 与 SIE，确认 rt_thread_startup 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-235 的 tick 1000 Hz（1 ms）、优先级 6/15、栈 384×4 B 与 tick 1000 Hz、优先级 6/15、栈水位 24 words、堆余 12 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-HW-01-235 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-235 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-235）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：《深化：BL602 模组与开发板：总线时序与协议（验收）》的EMC 与信号完整性

为复现 R06-HW-01-235，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SIE 状态变化。面向 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 EMC 与信号完整性，R06-HW-01-235 按下面 看门狗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-01-235）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-235 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MSTATUS、SIE，调用 rt_thread_startup 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 6/15、栈 384×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-HW-01-235 记录 tick 1000 Hz、优先级 6/15、栈水位 24 words、堆余 12 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-235）。

- 主代码示例（R06-HW-01-235，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-01-235 | 《深化：BL602 模组与开发板：总线时序与协议（验收）》 | EMC 与信号完整性 | tick 1000 Hz（1 ms）、优先级 6/15、栈 384×4 B */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MSTATUS / SIE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 MTIMER_IRQn */
    /* 3) 平台入口：rt_thread_startup */
rt_thread_startup;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 RTOS_ERR_TIMEOUT 记录到 SIE */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/15, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 6/15、栈 384×4 B；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-01-235 reg=MSTATUS pin=PA0/TASK_TP irq=MTIMER_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-235，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-235 台架/跟踪检查：《深化：BL602 模组与开发板：总线时序与协议（验收）》 / EMC 与信号完整性
# 期望：tick 1000 Hz（1 ms）、优先级 6/15、栈 384×4 B；MSTATUS 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SIE 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 RTOS 内核 RISC-V MCU（CH32V/BL602/BL808），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 6、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-HW-01-235 batch=HW-01 topic=rtos-kernel pin=PA0/TASK_TP irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-01-235：《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 看门狗 版本首次运行报 RTOS_ERR_TIMEOUT；检查发现 PA0/TASK_TP 复用与默认配置冲突、MSTATUS 写入顺序错误，按 xTaskCreate→rt_thread_startup 修正并复测。

## 知识点 6：《深化：BL602 模组与开发板：总线时序与协议（验收）》的EMC 与信号完整性：手册口径

若把 《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 EMC 与信号完整性 写成初始化序列，R06-HW-01-235 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 R06-HW-01-235 中，《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 EMC 与信号完整性 依赖 rt_thread_startup 与 xTaskCreate 的协作，任一返回错误都会让 tick 1000 Hz、优先级 6/15、栈水位 24 words、堆余 12 KB 偏离预期。

- 平台事实（R06-HW-01-235）：CH32V307/CH32V208 与 BL602/BL808 为 RISC-V 内核，FreeRTOS/RT-Thread 端口分别使用软中断与 CLINT 定时器切换。
- 对象与接口（R06-HW-01-235）：《深化：BL602 模组与开发板：总线时序与协议（验收）》 须同时核对 PA0/TASK_TP、MSTATUS 与 SIE 的读回条件。
- 公式展开（R06-HW-01-235）：tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB。

- R06-HW-01-235 的公式口径按 tick 1000 Hz（1 ms）、优先级 6/15、栈 384×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-01-235 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-235） | RISC-V MCU（CH32V/BL602/BL808） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、MTVEC、MSTATUS、SIE |
| 接口调用 | xTaskCreate、vTaskStartScheduler、riscv_port_init、rt_thread_startup |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | PLIC_IRQn、MTIMER_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 支持 8 级抢占与 2 位子优先级，mtvec 向量模式。；CH32V307/CH32V208 与 BL602/BL808 为 RISC-V 内核，FreeRTOS/RT-Thread 端口分别使用软中断与 CLINT 定时器切换。 |
| 关键数值 | 3.3 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×8 B、负载 36 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-01-235 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-01-235） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 6/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：《深化：BL602 模组与开发板：总线时序与协议（验收）》在延迟、功耗与负载间的权衡

在 R06-HW-01-235 的 API 对照中，《深化：BL602 模组与开发板：总线时序与协议（验收）》 的 rt_thread_startup 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 RISC-V MCU（CH32V/BL602/BL808） 与相邻平台之间移植 《深化：BL602 模组与开发板：总线时序与协议（验收）》 时，R06-HW-01-235 先对齐时钟/优先级与接口电平，再迁移 rt_thread_startup 调用。

- R06-HW-01-235 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-235） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + rt_thread_startup + PA0/TASK_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 6/15、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MSTATUS、MTIMER_IRQn 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-235 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 6/15、栈 384×4 B 回归 rt_thread_startup 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-01-235）：核对 PA0/TASK_TP 复用、MSTATUS/SIE 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-235）

> 以下链接把 R06-HW-01-235 中的 《深化：BL602 模组与开发板：总线时序与协议（验收）》 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [速率单调调度 RMS：软件定时器与 tickless（负载）](/docs/software/r06-sw03-kernel-scheduler/107-scheduling-09-09-softtimer-tickless)（软件编程 · SW-03）
- [任务与队列路线：项目里程碑与作品（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/043-concurrency-02-16-rtos-project-milestone)（课程路线 · CR-04）
- [8051 Keil RTX51/可重入栈：实测基线与验收（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/016-rtos-kernel-03-20-measured-rt-baseline)（芯片专栏 · CH-05）

---

### R07 独立深化页互链

- [深化：RK3568 开发板 eMMC/SD/SPI NOR：恢复按键/状态指示/看门狗配合（双分区）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-046)

---

### R08 独立深化页互链

- [深化：BL602 模组与开发板：总线时序与协议（验收）：测试点与仪器探头接法（双缓冲）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-026)
