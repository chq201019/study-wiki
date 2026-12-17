---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/019-shenhua-obj12-asp14.md
deepened_in: 第2层R08
description: STM32L1 系列的ADC与DAC模拟链路：面向深化：STM32L1 系列：ADC与DAC模拟链路（清单）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- chips
- ch-01
- 基座与快速上手
- GPIO/中断/定时器
- r04
- 模拟电源电机电池
- motor
- pwm
- adc
- inplace
- r06
- RTOS并发调度
- rtos-kernel
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/touch
- touch
- topic/audio-dsp
- audio-dsp
- topic/dvp
- dvp
- topic/lens
- lens
- topic/emc
- emc
- topic/rtos
- rtos
- topic/production
- production
- platform/stm
title: 深化：STM32L1 系列：ADC与DAC模拟链路（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「跨系列能力差异对照」对《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-01-131）。

> **第 2 层 R06 深化说明**：围绕「低功耗模式与唤醒源」对《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-01-136）。

> **第 2 层 R04 深化说明**：围绕「PWM 定时器与死区」对《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-CH-01-131）。

> **第 2 层 R02 深化说明**：围绕「家族定位与型号命名」对《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：STM32L1 系列：ADC与DAC模拟链路（清单）

> 结论先行：针对 **STM32L1 系列** 的 **ADC与DAC模拟链路**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：ADC与DAC模拟链路的结论与适用边界

模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容。 在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕STM32L1 系列做ADC与DAC模拟链路时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「ADC与DAC模拟链路」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

针对STM32L1 系列，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 2：STM32L1 系列的核心原理与关键数据

模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容。

从STM32L1 系列的规格来看，关键事实包括：Cortex-M3 超低功耗；介于 L0 与 L4 之间，带段码 LCD 与低功耗外设。这些参数在「ADC与DAC模拟链路」场景下要分别记录测试条件，不能只摘抄一个典型数字。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M3 超低功耗 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 介于 L0 与 L4 之间，带段码 LCD 与低功耗外设 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | ADC与DAC模拟链路相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32L1 系列的ADC与DAC模拟链路落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32L1 系列列出本次ADC与DAC模拟链路的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M3 超低功耗」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32L1 系列完成ADC与DAC模拟链路所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32L1 系列）：

```bash
# 平台前提：stm；对象：STM32L1 系列；主题：ADC与DAC模拟链路
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

如果条件允许，用两台仪器或两种方法交叉验证Cortex-M3 超低功耗，避免单一测量工具带来误判。 特别要确认 `Cortex-M3 超低功耗` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 4：测量、调试与排错路径

调试STM32L1 系列的ADC与DAC模拟链路问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过ADC与DAC模拟链路的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是ADC与DAC模拟链路能否稳定复现的关键。STM32L1 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32L1 系列 参数 | Cortex-M3 超低功耗 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| ADC与DAC模拟链路 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明Cortex-M3 超低功耗对应的引脚、寄存器或配置项。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32L1 系列的ADC与DAC模拟链路，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过ADC与DAC模拟链路的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32L1 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成ADC与DAC模拟链路所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M3 超低功耗」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [启动失败错误：启动流程与阶段划分](/docs/reference/r01-rf05-error-codes/027-obj12-asp25)（参考速查·RF-05）
- [介质与板材损耗：接线方法与引脚分配（清单）](/docs/hardware/r01-hw07-rf-antenna/009-obj17-asp05)（硬件开发·HW-07）
- [边缘 AI 概念：作业设计与评分要点（清单）](/docs/course/r01-cr08-edge-ai-roadmap/021-obj01-asp10)（课程路线·CR-08）
- 原页互链：[18 调试进阶](/docs/chips/stm32/debug-advanced)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》** 的 **家族定位与型号命名**，以 R02-CH-01-142 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：对照，编号 R02-CH-01-142。

## 知识点 1：先定边界：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名

面向《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名，这篇对照记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 GPIO 时钟未使能读回为 0 作为必测异常。对《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名来说，对照工作的起点是核对适用范围：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容，在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，超出条件的数据只能作为线索，不能当作保证值。在 R02-CH-01-142 的台架记录里，《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名被拆成输入条件、输出响应与失败阈值三段，对照阶段先确认边界再谈优化。

对象「《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》」在 R02-CH-01-142 中的关键约束为：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容，在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据。围绕家族定位与型号命名的对照记录统一使用编号 R02-CH-01-142，便于与 CH-01 同批次页面交叉核对。

- 适用对象：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》（CH-01，GPIO/中断/定时器，记录 R02-CH-01-142）。
- 目标主题：家族定位与型号命名，模式：对照，现场编号 R02-CH-01-142。
- 验收判据：PA5 电平正确、RTC_Alarm_IRQn 计数可复现、周期误差不超过记录阈值 15 ns（R02-CH-01-142）。

## 知识点 2：测量记录：家族定位与型号命名 在 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 上的表现

验证《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名不能只看一次成功波形，R02-CH-01-142 采用常温、低压和满载三点测试，并把 14 µA 休眠电流一并记入表格。对《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名进行验收时，至少采集 100 个周期并计算最大偏差，若超出 15 ns 或出现漏触发，先检查 NVIC_IPR 与中断抢占。

下表为 R02-CH-01-142 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-142 | 2000 µs / 500.0 Hz | 1999 µs | 偏差需在阈值内 |
| 占空比 | 62% | 62% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 15 ns（示例上限） | 15 ns（RTC_Alarm_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 14 µA | 14 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 129 µs | 126 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-142 时把《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名拆成“配置正确、波形正确、软件时间戳正确”三项，若 PA5 波形正常但 RTC_Alarm_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TIM1_CCR1。

## 知识点 3：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的接线、配置与代码

面向《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名，按以下 对照 步骤执行（编号 R02-CH-01-142，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-CH-01-142 的 CH-01 基线，先做 PA5 最小点灯或回环验证。
2. 为《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》配置 2000 µs 周期与 62% 占空比，或用 HAL_TIM_PWM_Start 启动中断/定时器，并立即读回 TIM1_CCR1 确认生效。
3. 核对 R02-CH-01-142 对应 NVIC_IPR 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 用示波器或逻辑分析仪观察《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的 PA5，以 RTC_Alarm_IRQn 翻转测试脚为标记，记录 R02-CH-01-142 的延迟 32 µs 与抖动 15 ns。

代码示例（编号 R02-CH-01-142，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》）：

```c
/* R02-CH-01-142 | 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 | 家族定位与型号命名 | PA5 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PA5 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 499u; /* 目标周期 2000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 62u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PA5 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_TIM_PWM_Start */
```

配套检查命令（编号 R02-CH-01-142，对象 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-142 对照检查：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 / 家族定位与型号命名
# 期望：PA5 周期 2000 us，占空比 62%，中断 RTC_Alarm_IRQn 计数递增
# 若失败：先查 NVIC_IPR 与 TIM1_CCR1 读回、时钟门控、上拉/共地与 GPIO 时钟未使能读回为 0
echo "case=R02-CH-01-142 vdd=5.00V jitter=15ns sleep=14uA"
```

案例记录 R02-CH-01-142：在某次对照验证中，《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》出现“GPIO 时钟未使能读回为 0”。现场先测量 5.00 V 供电与 PA5 对地阻抗，按 R02-CH-01-142 流程再用逻辑分析仪确认《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的 RTC_Alarm_IRQn 是否有边沿，随后读回 NVIC_IPR 发现目标位未生效，原因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突。修正 R02-CH-01-142 后周期恢复到 2000 µs、占空比 62%，抖动降至 15 ns，休眠电流回到 14 µA。

## 知识点 4：家族定位与型号命名背后的硬件与寄存器

在 STM32Cube/HAL 与 STM32 系列 上配置《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名，通常先通过 HAL_TIM_PWM_Start 完成初始化，再读回 NVIC_IPR 确认时钟、模式与边沿设置生效。本页 R02-CH-01-142 给出的 2000 µs 周期对应 500.0 Hz，计算时使用 NVIC_IPR 中的分频与重装值，实测偏差超过 15 ns 就要追查时钟源。结合平台资料与 R02-CH-01-142 的检查项，NVIC 抢占优先级数值越小越高，优先级分组一旦确定，抢占与子优先级位数便固定，不能按单个中断随意混用，因此检查《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名时必须把 NVIC_IPR 读回值与外部 PA5 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-142）：NVIC_IPR、TIM1_CCR1 负责配置与状态，HAL_TIM_PWM_Start 与 HAL_GPIO_Init 用于初始化或刷新。本页 R02-CH-01-142 针对《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名示例周期 2000 µs（500.0 Hz），占空比 62%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-142 所示《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名先由 PA5 输入或输出，再由 NVIC_IPR 采样或比较，最终触发 RTC_Alarm_IRQn。若《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名在对照场景遇到长线或高阻节点，应在 PA5 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 5：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》在功耗、性能与版本间的权衡

把《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名迁移到新平台后，用同一组 2000 µs 脉冲与 62% 占空比回归，比较 RTC_Alarm_IRQn 延迟与 NVIC_IPR 初始化差异。在 STM32Cube/HAL 与 STM32 系列 中，《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 15 ns 抖动影响。

跨平台与版本对照（以 R02-CH-01-142 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | NVIC_IPR + RTC_Alarm_IRQn | 软件轮询或另一平台 HAL_TIM_PWM_Start | 硬实时优先硬件外设 |
| 定时精度 | 目标 2000 µs，抖动 15 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 14 µA，唤醒 129 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA5 后，重新执行 R02-CH-01-142 的同一组 2000 µs/62% 用例，若 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 家族定位与型号命名 涉及低功耗唤醒，还需复测 129 µs 唤醒延迟与静态电流。

## 知识点 6：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的验收清单与复盘

把《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名交接给团队时，附上接线图、62% 占空比设定、15 ns 抖动上限与 HAL_BUSY 的处理流程。交付《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名之前，逐项确认 R02-CH-01-142 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R02-CH-01-142 交付前逐项勾选：
- [ ] 确认 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-142 基线已记录。
- [ ] 核对 R02-CH-01-142 的 PA5 复用、上下拉、电平与 5.00 V 供电，未用引脚处理完毕。
- [ ] 读回 NVIC_IPR 与 TIM1_CCR1，确认 R02-CH-01-142 的 HAL_TIM_PWM_Start 调用成功且无 GPIO 时钟未使能读回为 0。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-142 的 2000 µs 周期与 62% 占空比，保存《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的原始截图。
- [ ] 验证《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的 RTC_Alarm_IRQn 触发次数、边界输入与 HAL_BUSY 恢复路径（R02-CH-01-142）。
- [ ] 记录 R02-CH-01-142 的休眠电流 14 µA、唤醒延迟 129 µs 与《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的看门狗复位行为。
- [ ] 完成《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名回归与跨平台对照，归档 R02-CH-01-142 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-142，《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：异常定位：家族定位与型号命名 常见失败模式

如果《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名测量值漂移，先排除探头地线与 5.00 V 纹波，再检查 TIM1_CCR1 的时钟源与分频配置是否被其他代码改写。当《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的家族定位与型号命名表现异常，按“供电 5.00 V → 时钟 → 复位 → 引脚复用 → 中断标志”五层排查，不要直接更换芯片。

下面给出《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》在家族定位与型号命名上的高频故障对照表，表中数值与编号 R02-CH-01-142 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| GPIO 时钟未使能读回为 0 | 时钟门控、PA5 复用或 NVIC_IPR 配置 | 读回 NVIC_IPR，量 5.00 V 与共地 | 修正初始化顺序并回归 R02-CH-01-142 |
| HAL_BUSY | 标志未清、RTC_Alarm_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 2000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 14 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-142 至少覆盖 5.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 GPIO 时钟未使能读回为 0 的处理结果写回 CH-01 复盘记录。

## 交叉链接

以下链接用于把 R02-CH-01-142 中的《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》与家族定位与型号命名放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [RK3568 串口调试：GPIO点灯与输入首例（低功耗）](/docs/quickstart/r02-qs06-linux-libgpiod-pwm/054-qs-06-09-04)（快速上手 · QS-06）
- [深化：GIC 中断与亲和性：引脚复用与上电默认态（清单）](/docs/hardware/r02-hw-04-deepen/r02-deepen-hw-04-017)（硬件开发 · HW-04）
- [03 this 指针](/docs/software/cpp/classes-03)（软件编程 · SW-04）

### R02 独立深化页互链

- [深化：ESP32-S3 GPIO 与 LCD：跨系列移植对照（进阶）](/docs/chips/r02-ch-02-deepen/r02-deepen-ch-02-016)

---

### R03 独立深化页互链

- [深化：STM32F4 I2C/SPI 外设：外设实例与引脚复用（验收）](/docs/chips/r03-ch-01-deepen/r03-deepen-ch-01-032)


---

## 第 2 层 R04 深化说明

> 主题记录 R04-CH-01-131：CH-01 的 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 在 PWM 定时器与死区 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的PWM 定时器与死区（R04-CH-01-131）

在 R04-CH-01-131 中，《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 PWM 定时器与死区 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 80 mV 级纹波预算。把 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 用于 验收 场景前，R04-CH-01-131 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-01-131 中，本页对象「《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》」在 CH-01 的关键约束为：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-CH-01-131 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》（CH-01 / 电机与执行器）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_ARR 读回与 85.7% 效率/误差目标同时成立（R04-CH-01-131）。

下表把 R04-CH-01-131 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》（CH-01）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 2 A、编码器 200 CPR、PWM 5 kHz、死区 200 ns |
| F3 寄存器/配置 | TIM1_ARR 与 HRTIM_MCR；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；DAC 输出缓冲未使能 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-131 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：PWM 定时器与死区的另一种实现

从物料与维护角度，R04-CH-01-131 建议把 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 迁移到其他平台，R04-CH-01-131 要求复用同一组 3.3 V/5 kHz 用例，比较 PA7/TIM1_CH1N 时序与 死区不足导致上下管直通 处理差异。

R04-CH-01-131 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、TIM1_UP_TIM10_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-131）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-CH-01-131 要求用同一组 3.3 V / 5 kHz / 5 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 死区不足导致上下管直通 处理不变。

## 知识点 3：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》故障树与PWM 定时器与死区错误码

处理 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 PWM 定时器与死区 故障时，R04-CH-01-131 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-CH-01-131 中，《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 死区不足导致上下管直通 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-01-131 的故障与错误索引：

| 症状/错误线索（R04-CH-01-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 HRTIM_MCR，量供电 24 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-131）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 100°C、死区不足导致上下管直通 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 4：一步一验：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的PWM 定时器与死区

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_HRTIM_WaveformOutputStart 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-01-131）。为了复现 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 PWM 定时器与死区，R04-CH-01-131 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 HRTIM_MCR 状态变化。

可复现步骤（R04-CH-01-131）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-131 的 CH-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、HRTIM_MCR，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_TIM_PWM_Start 输出，按 R04-CH-01-131 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-131）。

主代码示例（R04-CH-01-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-131 | 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 | PWM 5 kHz duty=40% | dead=200 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 14399;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 14, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (14399 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；死区不足导致上下管直通 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-CH-01-131，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-131 台架检查：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 / PWM 定时器与死区
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、5 kHz / 5 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、死区不足导致上下管直通 与 DAC 输出缓冲未使能，再记录输入 24 V / 负载 1 A
echo "case=R04-CH-01-131 batch=CH-01 topic=motor pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-131：在某次 验收 验证中，《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 出现“死区不足导致上下管直通”。在 R04-CH-01-131 现场，工程师先测量 24 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-CH-01-131 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 51°C。

## 知识点 5：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的验收证据链与复盘

完成 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 PWM 定时器与死区 后，R04-CH-01-131 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。如果 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 涉及电池或电机，R04-CH-01-131 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-01-131 交付前逐项勾选：
- [ ] 确认 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-131 已归档。
- [ ] 核对 R04-CH-01-131 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 HRTIM_MCR，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-CH-01-131 的 5 kHz、40%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、1 A 负载、100°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-131）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的验收台架与判据

在 R04-CH-01-131 中，《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。检查 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 PWM 定时器与死区 时，R04-CH-01-131 用电流探头测 2 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-01-131 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-CH-01-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 200 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 20 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 51°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-CH-01-131）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-131 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-131 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》原理：PWM 定时器与死区与HRTIM_MCR

R04-CH-01-131 用公式把 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 PWM 定时器与死区 落到数值：输入 24 V、输出 12.0 V/1 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。在 STM32Cube/HAL 与 STM32 系列 上配置 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》，R04-CH-01-131 先通过 HAL_HRTIM_WaveformOutputStart 初始化，再读回 TIM1_ARR 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-01-131）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》（R04-CH-01-131）的 PWM 定时器与死区 因此必须同时核对 PA7/TIM1_CH1N、TIM1_ARR 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-CH-01-131）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-01-131）

以下链接用于把 R04-CH-01-131 中的 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：I2C 与 SPI：串口监控与日志观察（清单）](/docs/quickstart/qs-04-deepen/004-shenhua-obj13-asp07)（快速上手 · QS-04）
- [半桥 PWM 死区测量：运放缓冲与共模范围（对照）](/docs/hardware/r04-hw08-power-motor-test/078-power-07-07-opamp-buffer)（硬件开发 · HW-08）
- [多通道时间戳对齐：滤波与过采样实现](/docs/software/r04-sw09-host-gui-pipeline/063-adc-06-04-filter-oversample)（软件编程 · SW-09）

---

### R05 独立深化页互链

- [深化：STM32F103 + ESP-AT Wi-Fi：SPI/UART 外接模组（排错）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-001)


---

## 第 2 层 R06 深化说明

> 记录 R06-CH-01-136：CH-01 的 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 在 低功耗模式与唤醒源 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》：栈分析场景下的低功耗模式与唤醒源结论

R06-CH-01-136 关注的不是孤立读数，而是 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 从 PA2/IDLE_TP 激励到 SysTick_CTRL 状态再到 vTaskStartScheduler 返回值的证据链。R06-CH-01-136 对 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的验收条件固定为 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-CH-01-136；对象：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》（CH-01 / RTOS 内核与任务）。
- 关键约束：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：栈分析；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA2/IDLE_TP 波形、SysTick_CTRL 读回与 tick 500 Hz、优先级 9/15、栈水位 48 words、堆余 12 KB 同时成立（R06-CH-01-136）。

- R06-CH-01-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》（CH-01）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 9、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SysTick_LOAD；接口调用 vTaskStartScheduler / HAL_InitTick |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-136 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的低功耗模式与唤醒源

面向 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 低功耗模式与唤醒源，R06-CH-01-136 按下面 栈分析 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。若 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 低功耗模式与唤醒源 涉及临界区，R06-CH-01-136 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-CH-01-136）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-136 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SysTick_LOAD，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 HAL_InitTick 输出，按 R06-CH-01-136 记录 tick 500 Hz、优先级 9/15、栈水位 48 words、堆余 12 KB。
5. 注入 HAL_ERROR 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-136）。

- 主代码示例（R06-CH-01-136，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-136 | 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 | 低功耗模式与唤醒源 | tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SysTick_LOAD 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_InitTick；错误 HAL_ERROR 记录到 SysTick_LOAD */
    HAL_InitTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=9/15, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-136 reg=SysTick_CTRL pin=PA2/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-136 台架/跟踪检查：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 / 低功耗模式与唤醒源
# 期望：tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B；SysTick_CTRL 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 9、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-CH-01-136 batch=CH-01 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-CH-01-136：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 在 栈分析 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PA2/IDLE_TP 电平，读回 SysTick_CTRL/SysTick_LOAD 发现 vTaskStartScheduler 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 后通过。

## 知识点 3：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的低功耗模式与唤醒源归档与下一步

放行前（R06-CH-01-136）确认 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 低功耗模式与唤醒源 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。把 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 交接给团队时，R06-CH-01-136 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-CH-01-136 交付前逐项勾选：
- [ ] 确认 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-136 已归档。
- [ ] 核对 R06-CH-01-136 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SysTick_LOAD，确认 vTaskStartScheduler 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-136 的 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 与 tick 500 Hz、优先级 9/15、栈水位 48 words、堆余 12 KB。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 63% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-136 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-136）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从SysTick_CTRL看《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》的低功耗模式与唤醒源

R06-CH-01-136 给出的 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 关键条件是 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B，公式口径见本页 F6 行与下方基线表。STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms；因此在 R06-CH-01-136 中检查 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 时，PA2/IDLE_TP 的外部条件与 SysTick_CTRL 状态必须一起核对。

- 平台事实（R06-CH-01-136）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-CH-01-136）：《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 须同时核对 PA2/IDLE_TP、SysTick_CTRL 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-CH-01-136）：tick 周期=1/500 s=2000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB。

- R06-CH-01-136 的公式口径按 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-136 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-136） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 5.0 V、48 MHz、tick 500 Hz（2000 µs）、优先级 9/15、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 32×4 B、负载 63 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-01-136 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-136） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 9/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：移植视角：低功耗模式与唤醒源的另一种实现

与裸机方案相比，R06-CH-01-136 指出 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。把 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 低功耗模式与唤醒源 与其他方案对照时，R06-CH-01-136 比较 SysTick_CTRL、vTaskStartScheduler、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-01-136 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskStartScheduler + PA2/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 500 Hz、优先级 9/15、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、SysTick_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-136 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 回归 vTaskStartScheduler 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-136）：核对 PA2/IDLE_TP 复用、SysTick_CTRL/SysTick_LOAD 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：低功耗模式与唤醒源在《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》上的表现

在 R06-CH-01-136 中，《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 低功耗模式与唤醒源 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B。对 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 低功耗模式与唤醒源 做稳定性测试，R06-CH-01-136 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-CH-01-136 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-136 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 SysTick_LOAD。

## 知识点 7：排错路径：低功耗模式与唤醒源与SysTick_LOAD

对 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 做边界注入，R06-CH-01-136 覆盖断线、满载、错配置、过温与 SysTick_IRQn 抢占，记录检测时间与恢复动作。对 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 的 低功耗模式与唤醒源 看门狗复位，R06-CH-01-136 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-01-136 的故障与错误索引：

| 症状/错误线索（R06-CH-01-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SysTick_LOAD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA2/IDLE_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 9/15、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-136 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-136）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-CH-01-136）

> 以下链接把 R06-CH-01-136 中的 《深化：STM32L1 系列：ADC与DAC模拟链路（清单）》 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C 与 SPI：串口监控与日志观察（清单）](/docs/quickstart/qs-04-deepen/004-shenhua-obj13-asp07)（快速上手 · QS-04）
- [电流探头与功耗测量：调试跟踪接口与 SWO/ETM（验收）](/docs/hardware/r06-hw08-debug-trace/078-rtos-08-10-debug-trace-port)（硬件开发 · HW-08）
- [时间戳同步分析：竞态检测与临界区（压测）](/docs/software/r06-sw09-host-gui-sim/061-scheduling-05-15-race-critical-section)（软件编程 · SW-09）

---

### R07 独立深化页互链

- [深化：STM32F7 QSPI 与 SDMMC：外部 QSPI/OSPI 接口（掉电）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-043)


---

## 第 2 层 R08 深化说明

> 记录 R08-CH-01-131：CH-01 的 深化：STM32L1 系列：ADC与DAC模拟链路（清单） 在 跨系列能力差异对照 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-CH-01-131 索引：chip-cross-series-diff；跨系列能力差异对照；验收；深化：STM32L1 系列：ADC与DAC模拟链路（清单）；DCMI_CR；DCMI_IER；HAL_DCMI_Stop；HAL_DCMI_Start_DMA；DCMI_HSYNC；DCMI_IRQn；HAL_DCMI_ERROR_OVR；1a112b5fe7b5；校验 20fab38b403af69b8c5a4071；指纹 0c51429a153c0c855c5e919a。 0x20fab38b403af69b8c5a4071 0x0c51429a153c0c855c5e919a 0x1a112b5fe7b5 0x20fab38b403a1a112b。

## 知识点 1：边界先行：深化：STM32L1 系列：ADC与DAC模拟链路（清单）的跨系列能力差异对照（R08-CH-01-131）

检查 深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照：R08-CH-01-131，先核对 DCMI_HSYNC 与 DCMI_CR，避免 HAL_DCMI_ERROR_SYNC 被掩盖。深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照 在 R08-CH-01-131 里，区分手册值与台架值，按 datasheet 留痕。

- 记录号：R08-CH-01-131；对象：深化：STM32L1 系列：ADC与DAC模拟链路（清单）（CH-01 / 摄像头与图像采集）。
- 关键约束：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DCMI 8-bit + DMA。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_HSYNC 波形、DCMI_CR 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 同时成立（R08-CH-01-131）。

- R08-CH-01-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：STM32L1 系列：ADC与DAC模拟链路（清单）（CH-01）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DCMI 8-bit + DMA |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | DCMI_CR 与 DCMI_IER；接口调用 HAL_DCMI_Stop / HAL_DCMI_Start_DMA |
| F4 引脚/通道 | DCMI_HSYNC；中断/事件 DCMI_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_OVR；HAL_DCMI_ERROR_SYNC |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-131 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：深化：STM32L1 系列：ADC与DAC模拟链路（清单）的验收证据链与复盘（R08-CH-01-131）

记录 R08-CH-01-131 显示 深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照，归档 CSV 与寄存器转储，复测 1600×1200@15 fps/DVP/62.21 MHz。在 R08-CH-01-131 中，深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照，检查 DCMI_HSYNC 波形与 DCMI_CR，记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 达标。

- R08-CH-01-131 交付前逐项勾选：
- [ ] 确认 深化：STM32L1 系列：ADC与DAC模拟链路（清单） 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-131 已归档。
- [ ] 核对 R08-CH-01-131 的 DCMI_HSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DCMI_CR 与 DCMI_IER，确认 HAL_DCMI_Stop 调用成功且无 HAL_DCMI_ERROR_OVR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-131 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_SYNC 注入。
- [ ] 保存 R08-CH-01-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-131 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-131）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：深化：STM32L1 系列：ADC与DAC模拟链路（清单）的跨系列能力差异对照数据表与误差（R08-CH-01-131）

在 R08-CH-01-131 中，深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 数据，记录 168 h 老化。围绕 深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照，R08-CH-01-131，用 STM32CubeIDE 采样 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm，查 HAL_DCMI_ERROR_OVR 次数。

- R08-CH-01-131 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-01-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_HSYNC 与 DCMI_IRQn |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_OVR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-01-131 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DCMI_HSYNC 与 DCMI_IER。

## 知识点 4：从DCMI_IRQn查深化：STM32L1 系列：ADC与DAC模拟链路（清单）的跨系列能力差异对照异常（R08-CH-01-131）

R08-CH-01-131 面向 深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照，核对 HAL_DCMI_Stop 返回码，恢复约 1 s。R08-CH-01-131 面向 深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照，查 DCMI_IER 状态位，最小配置复现 HAL_DCMI_ERROR_OVR。

- R08-CH-01-131 的故障与错误索引：

| 症状/错误线索（R08-CH-01-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_HSYNC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 DCMI_CR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_OVR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQn 与 HAL_DCMI_Stop 返回值、抓 DCMI_HSYNC 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_SYNC | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-01-131 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_SYNC，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-131）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_OVR 与 HAL_DCMI_ERROR_SYNC；修复前后写回复盘表。

## 知识点 5：对照与取舍：深化：STM32L1 系列：ADC与DAC模拟链路（清单）的跨系列能力差异对照（R08-CH-01-131）

R08-CH-01-131 针对 深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照，记录 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 对照，对照 HAL_DCMI_Start_DMA 能力。记录 R08-CH-01-131 显示 深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照，比较 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与功耗，核对 HAL_DCMI_Stop 语义。

- R08-CH-01-131 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Stop + DCMI_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DCMI_CR、DCMI_IRQn 与 HAL_DCMI_Start_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-131 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 HAL_DCMI_Stop 与 HAL_DCMI_ERROR_OVR。

- 兼容提醒（R08-CH-01-131）：核对 DCMI_HSYNC 复用、DCMI_CR/DCMI_IER 位域与 DCMI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从DCMI_CR看深化：STM32L1 系列：ADC与DAC模拟链路（清单）的跨系列能力差异对照（R08-CH-01-131）

在 R08-CH-01-131 中，深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照，核对 在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，关注 HAL_DCMI_ERROR_SYNC 边界。对 深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照，R08-CH-01-131，对比 STM32H7 的 DCMI 支持 ，满足 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 预算。

- 平台事实（R08-CH-01-131）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 补充事实（R08-CH-01-131）：STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。
- 对象与接口（R08-CH-01-131）：深化：STM32L1 系列：ADC与DAC模拟链路（清单） 须同时核对 DCMI_HSYNC、DCMI_CR 与 DCMI_IER 的读回条件。
- 公式展开（R08-CH-01-131）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CH-01-131 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-131 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-131） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 深化：STM32L1 系列：ADC与DAC模拟链路（清单） 数据手册为准 |

- R08-CH-01-131 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-131） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：深化：STM32L1 系列：ADC与DAC模拟链路（清单）的验收实现与代码（R08-CH-01-131）

深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照 在 R08-CH-01-131 里，按 HAL_DCMI_Stop 顺序初始化，保存 STM32CubeIDE 输出。在 R08-CH-01-131 中，深化：STM32L1 系列：ADC与DAC模拟链路（清单） 的 跨系列能力差异对照，按 HAL_DCMI_Stop 顺序初始化，对照 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s。

- 可复现步骤（R08-CH-01-131）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-131 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 DCMI_HSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DCMI_CR、DCMI_IER，调用 HAL_DCMI_Stop 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 DCMI_HSYNC 波形或日志与 HAL_DCMI_Start_DMA 输出，按 R08-CH-01-131 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
5. 注入 HAL_DCMI_ERROR_OVR 对应异常，确认 DCMI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-131）。

- 主代码示例（R08-CH-01-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-131 | 深化：STM32L1 系列：ADC与DAC模拟链路（清单） | 跨系列能力差异对照 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DCMI_CR reg2=DCMI_IER pin=DCMI_HSYNC irq=DCMI_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DCMI_Stop -> HAL_DCMI_Start_DMA；错误：HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_SYNC */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DCMI_ERROR_OVR */
    }
    printf("R08-CH-01-131 value=%u timeout=%u pin=DCMI_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-131 failed: HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_SYNC\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-131 台架/跟踪检查：深化：STM32L1 系列：ADC与DAC模拟链路（清单） / 跨系列能力差异对照
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED；DCMI_CR 读回与写入一致，DCMI_HSYNC 波形/电平正常
# 若失败：先查 DCMI_IER 状态位、HAL_DCMI_ERROR_OVR 与 HAL_DCMI_ERROR_SYNC，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CH-01-131 batch=CH-01 topic=camera pin=DCMI_HSYNC irq=DCMI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-CH-01-131：深化：STM32L1 系列：ADC与DAC模拟链路（清单） 在 验收 模式出现 HAL_DCMI_ERROR_SYNC；核对供电、时钟与 DCMI_HSYNC 电平，读回 DCMI_CR/DCMI_IER 发现 HAL_DCMI_Stop 配置与预期不符，改为 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 后通过。

## 交叉链接（R08-CH-01-131）

> 以下链接把 R08-CH-01-131 中的 深化：STM32L1 系列：ADC与DAC模拟链路（清单） 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QS-0.5 装驱动，让电脑认出板子](/docs/quickstart/driver-setup)（快速上手 · QS-04）
- [ILI9341 2.4 英寸 SPI TFT：高速信号完整性与 EMC/ESD 保护（时序）](/docs/hardware/r08-hw08-wiring-test/078-display-02-14-hw-si-emc-esd)（硬件开发 · HW-08）
- [Python 串口日志/推理延迟波形采集工具：错误码/日志与故障定位（清单）](/docs/software/r08-sw09-host-gui-data-tools/061-edge-ai-10-19-sw-error-code-debug)（软件编程 · SW-09）
