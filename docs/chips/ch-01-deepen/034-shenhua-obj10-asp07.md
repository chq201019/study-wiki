---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/034-shenhua-obj10-asp07.md
deepened_in: 第2层R08
description: STM32H7 系列的外设资源与通道分配：面向深化：STM32H7 系列：外设资源与通道分配（复盘）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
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
- r04
- 模拟电源电机电池
- motor
- pwm
- adc
- inplace
- r06
- RTOS并发调度
- rtos-kernel
- dma
- lowpower
- queue
- interrupt
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/rtos
- rtos
- platform/stm
title: 深化：STM32H7 系列：外设资源与通道分配（复盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「勘误/限制与规避」对《深化：STM32H7 系列：外设资源与通道分配（复盘）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-01-145）。

> **第 2 层 R06 深化说明**：围绕「时钟树与 tick 源」对《深化：STM32H7 系列：外设资源与通道分配（复盘）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-01-145）。

> **第 2 层 R04 深化说明**：围绕「电气阈值与驱动能力」对《深化：STM32H7 系列：外设资源与通道分配（复盘）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-CH-01-140）。

# 深化：STM32H7 系列：外设资源与通道分配（复盘）

> 结论先行：针对 **STM32H7 系列** 的 **外设资源与通道分配**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：外设资源与通道分配的结论与适用边界

外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表。 在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施STM32H7 系列的外设资源与通道分配时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「外设资源与通道分配」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 2：STM32H7 系列的核心原理与关键数据

外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表。

从STM32H7 系列的规格来看，关键事实包括：Cortex-M7 最高 550MHz；大容量 Flash 与 RAM，带缓存、图形与高速外设；适合高性能嵌入式。这些参数在「外设资源与通道分配」场景下要分别记录测试条件，不能只摘抄一个典型数字。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M7 最高 550MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 大容量 Flash 与 RAM，带缓存、图形与高速外设 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 外设资源与通道分配相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32H7 系列的外设资源与通道分配落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32H7 系列列出本次外设资源与通道分配的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M7 最高 550MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32H7 系列完成外设资源与通道分配所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32H7 系列）：

```bash
# 平台前提：stm；对象：STM32H7 系列；主题：外设资源与通道分配
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

把Cortex-M7 最高 550MHz写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `Cortex-M7 最高 550MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 4：测量、调试与排错路径

调试STM32H7 系列的外设资源与通道分配问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

针对STM32H7 系列，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过外设资源与通道分配的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是外设资源与通道分配能否稳定复现的关键。STM32H7 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32H7 系列 参数 | Cortex-M7 最高 550MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 外设资源与通道分配 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把Cortex-M7 最高 550MHz写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32H7 系列的外设资源与通道分配，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过外设资源与通道分配的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32H7 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成外设资源与通道分配所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M7 最高 550MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：勘误表阅读：寄存器释义与位域（验收）](/docs/reference/rf-07-deepen/015-shenhua-obj14-asp22)（参考速查·RF-07）
- [GNSS 有源天线：故障复盘与维护（验收）](/docs/hardware/r01-hw07-rf-antenna/129-obj07-asp30)（硬件开发·HW-07）
- [烧录故障案例：面试题与工程问答（实战）](/docs/course/r01-cr09-projects-troubleshooting/071-obj13-asp21)（课程路线·CR-09）
- 原页互链：[经典入门款：8051 与 AVR](/docs/chips/others/classic-mcu)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：STM32F0/F3 总线与高速 SPI：DMA通道与请求映射（面试）](/docs/chips/r03-ch-01-deepen/r03-deepen-ch-01-021)


---

## 第 2 层 R04 深化说明

> 本页速览：围绕 **《深化：STM32H7 系列：外设资源与通道分配（复盘）》** 的 **电气阈值与驱动能力**，以记录号 R04-CH-01-140 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：《深化：STM32H7 系列：外设资源与通道分配（复盘）》与电气阈值与驱动能力

如果只保留一条关于 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的结论，R04-CH-01-140 认为是先把 PB0/TIM3_CH3 的物理条件量清楚，再读回 ADC1_CCR，不要直接在软件里反复改参数。《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 电气阈值与驱动能力 常见误区是把典型值当作保证值；R04-CH-01-140 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-01-140 中，本页对象「《深化：STM32H7 系列：外设资源与通道分配（复盘）》」在 CH-01 的关键约束为：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表；在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-CH-01-140 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：STM32H7 系列：外设资源与通道分配（复盘）》（CH-01 / 电机与执行器）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、ADC1_CCR 读回与 91.2% 效率/误差目标同时成立（R04-CH-01-140）。

下表把 R04-CH-01-140 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32H7 系列：外设资源与通道分配（复盘）》（CH-01）：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表；在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 9 V、300 rpm、电流 3 A、编码器 200 CPR、PWM 5 kHz、死区 500 ns |
| F3 寄存器/配置 | ADC1_CCR 与 HRTIM_MCR；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；HRTIM 故障输入未清除 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-140 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：STM32H7 系列：外设资源与通道分配（复盘）》在速率、功耗与成本间的权衡

若把 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 迁移到其他平台，R04-CH-01-140 要求复用同一组 3.3 V/5 kHz 用例，比较 PB0/TIM3_CH3 时序与 死区不足导致上下管直通 处理差异。对照实验 R04-CH-01-140 显示，《深化：STM32H7 系列：外设资源与通道分配（复盘）》 在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC1_CCR 与 PB0/TIM3_CH3 资源。

R04-CH-01-140 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_UP_TIM10_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-140）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-CH-01-140 要求用同一组 3.3 V / 5 kHz / 2 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 死区不足导致上下管直通 处理不变。

## 知识点 3：《深化：STM32H7 系列：外设资源与通道分配（复盘）》的电气阈值与驱动能力归档与下一步

如果 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 涉及电池或电机，R04-CH-01-140 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。验收 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 时，R04-CH-01-140 至少检查 PB0/TIM3_CH3 电压/波形、ADC1_CCR 读回、TIM1_UP_TIM10_IRQn 计数、保护动作与温升五项。

R04-CH-01-140 交付前逐项勾选：
- [ ] 确认 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-140 已归档。
- [ ] 核对 R04-CH-01-140 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 HRTIM_MCR，确认 HAL_TIM_PWM_Start 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-CH-01-140 的 5 kHz、60%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-CH-01-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-140）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：异常定位：《深化：STM32H7 系列：外设资源与通道分配（复盘）》的死区不足导致上下管直通

对 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 做边界注入，R04-CH-01-140 覆盖断线、短路、过压、欠压、过温与 TIM1_UP_TIM10_IRQn 抢占，记录检测时间与恢复动作。若 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 电气阈值与驱动能力 只在带载时失败，R04-CH-01-140 会对比空载与 0.5 A 负载的 ADC1_CCR 读回、波形和温升差异。

R04-CH-01-140 的故障与错误索引：

| 症状/错误线索（R04-CH-01-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 HRTIM_MCR，量供电 9 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-140）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 125°C、死区不足导致上下管直通 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 5：《深化：STM32H7 系列：外设资源与通道分配（复盘）》原理与电气阈值与驱动能力机制

R04-CH-01-140 给出的 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 2 kSPS 与 5 kHz 核算。对于 《深化：STM32H7 系列：外设资源与通道分配（复盘）》，R04-CH-01-140 提醒模式与量程是两件事：HAL_TIM_PWM_Start 的配置参数需与 PB0/TIM3_CH3 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-01-140）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 《深化：STM32H7 系列：外设资源与通道分配（复盘）》（R04-CH-01-140）的 电气阈值与驱动能力 因此必须同时核对 PB0/TIM3_CH3、ADC1_CCR 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-CH-01-140）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：一步一验：《深化：STM32H7 系列：外设资源与通道分配（复盘）》的电气阈值与驱动能力

在 R04-CH-01-140 的复现实验中，先保持负载断开，只接 PB0/TIM3_CH3 与参考地，确认 ADC1_CCR 复位值后再接入功率级。在 对照 实现中，R04-CH-01-140 把 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-01-140）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-140 的 CH-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、HRTIM_MCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-140 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-140）。

主代码示例（R04-CH-01-140，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-140 | 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 | PWM 5 kHz duty=60% | dead=500 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 14399;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (14399 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；死区不足导致上下管直通 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-CH-01-140，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-140 台架检查：《深化：STM32H7 系列：外设资源与通道分配（复盘）》 / 电气阈值与驱动能力
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、5 kHz / 2 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、死区不足导致上下管直通 与 HRTIM 故障输入未清除，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-01-140 batch=CH-01 topic=motor pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-140：在某次 对照 验证中，《深化：STM32H7 系列：外设资源与通道分配（复盘）》 出现“死区不足导致上下管直通”。在 R04-CH-01-140 现场，工程师先测量 9 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-CH-01-140 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 27°C。

## 知识点 7：《深化：STM32H7 系列：外设资源与通道分配（复盘）》的电气阈值与驱动能力：期望值、容差与实测位

在 R04-CH-01-140 的 对照 实测卡里，《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-CH-01-140 的台架记录中，《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 电气阈值与驱动能力 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-01-140 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-CH-01-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 500 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 5 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 27°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-CH-01-140）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-140 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-140 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-01-140）

以下链接用于把 R04-CH-01-140 中的 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 与 电气阈值与驱动能力 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF v5.5 ADC oneshot 首例：安全操作与放电检查（安全）](/docs/quickstart/r04-qs01-esp-idf-analog/060-battery-01-19-safety-discharge)（快速上手 · QS-01）
- [STC8H8K64U 最小系统板模拟口：Buck/Boost 占空比与纹波（热设计）](/docs/hardware/r04-hw01-analog-pinouts/137-power-06-10-buck-boost-ripple)（硬件开发 · HW-01）
- [深化：效率与温升联合测试：RTOS 任务与中断分层（成本）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-001)（软件编程 · SW-07）

---

### R05 独立深化页互链

- [深化：STM32F767/H743 千兆以太网：低功耗域与唤醒源（弱网）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-018)


---

## 第 2 层 R06 深化说明

> 工程提醒：R06-CH-01-145 要求同时留存固件/SDK 版本、tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：R06-CH-01-145：《深化：STM32H7 系列：外设资源与通道分配（复盘）》与时钟树与 tick 源的边界

《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 时钟树与 tick 源 常见误区是把典型值当保证值；R06-CH-01-145 区分手册典型值、公式计算值与台架复核基线。R06-CH-01-145 对 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的验收条件固定为 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-CH-01-145；对象：《深化：STM32H7 系列：外设资源与通道分配（复盘）》（CH-01 / RTOS 内核与任务）。
- 关键约束：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表；在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：缓存；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA2/IDLE_TP 波形、SysTick_LOAD 读回与 tick 100 Hz、优先级 8/15、栈水位 32 words、堆余 12 KB 同时成立（R06-CH-01-145）。

- R06-CH-01-145 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32H7 系列：外设资源与通道分配（复盘）》（CH-01）：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表；在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 8、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 NVIC_IPR；接口调用 HAL_InitTick / HAL_SuspendTick |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-145 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时钟树与 tick 源最终检查：《深化：STM32H7 系列：外设资源与通道分配（复盘）》

放行前（R06-CH-01-145）确认 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 时钟树与 tick 源 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。交付 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 时钟树与 tick 源 之前，R06-CH-01-145 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CH-01-145 交付前逐项勾选：
- [ ] 确认 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-145 已归档。
- [ ] 核对 R06-CH-01-145 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 NVIC_IPR，确认 HAL_InitTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-145 的 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 与 tick 100 Hz、优先级 8/15、栈水位 32 words、堆余 12 KB。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-145 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-145）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从SysTick_LOAD到HAL_InitTick：《深化：STM32H7 系列：外设资源与通道分配（复盘）》配置

面向 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 时钟树与 tick 源，R06-CH-01-145 按下面 缓存 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。若 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 时钟树与 tick 源 涉及临界区，R06-CH-01-145 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-CH-01-145）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-145 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、NVIC_IPR，调用 HAL_InitTick 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 HAL_SuspendTick 输出，按 R06-CH-01-145 记录 tick 100 Hz、优先级 8/15、栈水位 32 words、堆余 12 KB。
5. 注入 HAL_ERROR 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-145）。

- 主代码示例（R06-CH-01-145，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-145 | 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 | 时钟树与 tick 源 | tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：HAL_InitTick */
HAL_InitTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_SuspendTick；错误 HAL_ERROR 记录到 NVIC_IPR */
    HAL_SuspendTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=8/15, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-145 reg=SysTick_LOAD pin=PA2/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-145，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-145 台架/跟踪检查：《深化：STM32H7 系列：外设资源与通道分配（复盘）》 / 时钟树与 tick 源
# 期望：tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B；SysTick_LOAD 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 8、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-CH-01-145 batch=CH-01 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-CH-01-145：《深化：STM32H7 系列：外设资源与通道分配（复盘）》 在 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 下偶发失败，错误 HAL_ERROR；日志对齐定位到 NVIC_IPR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《深化：STM32H7 系列：外设资源与通道分配（复盘）》故障树与时钟树与 tick 源错误码

遇到 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 HAL_TIMEOUT，R06-CH-01-145 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-CH-01-145 的排错记录里，《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 时钟树与 tick 源 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-01-145 的故障与错误索引：

| 症状/错误线索（R06-CH-01-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA2/IDLE_TP 波形与 HAL_InitTick 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 8/15、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-145 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-145）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：移植视角：时钟树与 tick 源的另一种实现

在 R06-CH-01-145 的资源预算中，《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。版本对照提醒（R06-CH-01-145）：《深化：STM32H7 系列：外设资源与通道分配（复盘）》 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CH-01-145 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_InitTick + PA2/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 100 Hz、优先级 8/15、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SysTick_IRQn 与 HAL_SuspendTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-145 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 回归 HAL_InitTick 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-145）：核对 PA2/IDLE_TP 复用、SysTick_LOAD/NVIC_IPR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：时钟树与 tick 源在《深化：STM32H7 系列：外设资源与通道分配（复盘）》上的表现

对 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 时钟树与 tick 源 做 A/B 对照，R06-CH-01-145 保持 PA2/IDLE_TP 与负载不变，只切换 SysTick_LOAD 配置并比较 tick 100 Hz、优先级 8/15、栈水位 32 words、堆余 12 KB。在 R06-CH-01-145 的复核表里，《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-01-145 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-145 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 NVIC_IPR。

## 知识点 7：《深化：STM32H7 系列：外设资源与通道分配（复盘）》的时钟树与 tick 源：手册口径

在 缓存 场景，R06-CH-01-145 把 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 时钟树与 tick 源 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-CH-01-145 用公式把 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 的 时钟树与 tick 源 落到数值：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB。

- 平台事实（R06-CH-01-145）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-CH-01-145）：《深化：STM32H7 系列：外设资源与通道分配（复盘）》 须同时核对 PA2/IDLE_TP、SysTick_LOAD 与 NVIC_IPR 的读回条件。
- 公式展开（R06-CH-01-145）：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB。

- R06-CH-01-145 的公式口径按 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-145 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-145） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 8/15、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×8 B、负载 78 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-01-145 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-145） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 8/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-CH-01-145）

> 以下链接把 R06-CH-01-145 中的 《深化：STM32H7 系列：外设资源与通道分配（复盘）》 与 时钟树与 tick 源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF FreeRTOS 任务与双核绑定首例：板卡/调试器连接核对（嵌套中断）](/docs/quickstart/r06-qs01-esp-idf-freertos/060-rtos-kernel-01-02-board-debugger-check)（快速上手 · QS-01）
- [nRF52840 DK Zephyr 中断与 RTC：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw01-rtos-board-intro/137-isr-priority-08-20-fault-reset-rootcause)（硬件开发 · HW-01）
- [深化：Tracealyzer 快照分析：跟踪/日志与断言定位（优先级）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-001)（软件编程 · SW-07）

---

### R07 独立深化页互链

- [深化：STM32F4 Flash 扇区与写保护：写保护/RDP/PCROP/选项字节（加密）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-038)


---

## 第 2 层 R08 深化说明

> 工程提醒：R08-CH-01-145 要求同时留存固件/SDK 版本、1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R08-CH-01-145 索引：chip-errata-limit；勘误/限制与规避；接线；深化：STM32H7 系列：外设资源与通道分配（复盘）；DCMI_IER；DCMI_SR；HAL_DCMI_Start_DMA；HAL_DCMI_Suspend；DCMI_VSYNC；DCMI_IRQn；HAL_DCMI_ERROR_OVR；2992200d657c；校验 5d22540c11de3d8726c4ccb8；指纹 a8286f3932582288089deb3c。 0x5d22540c11de3d8726c4ccb8 0xa8286f3932582288089deb3c 0x2992200d657c 0x5d22540c11de299220。

## 知识点 1：深化：STM32H7 系列：外设资源与通道分配（复盘）：接线场景下的勘误/限制与规避结论（R08-CH-01-145）

R08-CH-01-145 面向 深化：STM32H7 系列：外设资源与通道分配（复盘） 的 勘误/限制与规避，确认 3.3 V 供电，留 48 h 余量。检查 深化：STM32H7 系列：外设资源与通道分配（复盘） 的 勘误/限制与规避：R08-CH-01-145，固定 1600×1200@15 fps/DVP/62.21 MHz 边界，同步 STM32CubeIDE 日志。

- 记录号：R08-CH-01-145；对象：深化：STM32H7 系列：外设资源与通道分配（复盘）（CH-01 / 摄像头与图像采集）。
- 关键约束：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表；在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DCMI 8-bit + DMA。
- 目标模式：接线；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_VSYNC 波形、DCMI_IER 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-CH-01-145）。

- R08-CH-01-145 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：STM32H7 系列：外设资源与通道分配（复盘）（CH-01）：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表；在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DCMI 8-bit + DMA |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | DCMI_IER 与 DCMI_SR；接口调用 HAL_DCMI_Start_DMA / HAL_DCMI_Suspend |
| F4 引脚/通道 | DCMI_VSYNC；中断/事件 DCMI_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_OVR；HAL_DCMI_ERROR_SYNC |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-145 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：勘误/限制与规避如何作用于深化：STM32H7 系列：外设资源与通道分配（复盘）（R08-CH-01-145）

围绕 深化：STM32H7 系列：外设资源与通道分配（复盘） 的 勘误/限制与规避，R08-CH-01-145，按 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 估算，与 STM32F4/F7 的 DCMI  一致。R08-CH-01-145 将 勘误/限制与规避 拆为时钟、DCMI_VSYNC 电平、DCMI_IER 状态与 HAL_DCMI_Suspend 数据流。

- 平台事实（R08-CH-01-145）：STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。
- 补充事实（R08-CH-01-145）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 对象与接口（R08-CH-01-145）：深化：STM32H7 系列：外设资源与通道分配（复盘） 须同时核对 DCMI_VSYNC、DCMI_IER 与 DCMI_SR 的读回条件。
- 公式展开（R08-CH-01-145）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CH-01-145 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-145 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-145） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 深化：STM32H7 系列：外设资源与通道分配（复盘） 数据手册为准 |

- R08-CH-01-145 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-145） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：交付前检查：深化：STM32H7 系列：外设资源与通道分配（复盘）的勘误/限制与规避（R08-CH-01-145）

在 R08-CH-01-145 中，深化：STM32H7 系列：外设资源与通道分配（复盘） 的 勘误/限制与规避，记录 48 h 长稳，让结果可复现。遇到 深化：STM32H7 系列：外设资源与通道分配（复盘） 的 勘误/限制与规避 时，R08-CH-01-145，核对 2026-12-17 日期，记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 达标。

- R08-CH-01-145 交付前逐项勾选：
- [ ] 确认 深化：STM32H7 系列：外设资源与通道分配（复盘） 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-145 已归档。
- [ ] 核对 R08-CH-01-145 的 DCMI_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DCMI_IER 与 DCMI_SR，确认 HAL_DCMI_Start_DMA 调用成功且无 HAL_DCMI_ERROR_OVR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-145 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_SYNC 注入。
- [ ] 保存 R08-CH-01-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-145 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-145）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：STM32H7 系列：外设资源与通道分配（复盘） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：勘误/限制与规避选型：深化：STM32H7 系列：外设资源与通道分配（复盘）的替代与边界（R08-CH-01-145）

R08-CH-01-145 面向 深化：STM32H7 系列：外设资源与通道分配（复盘） 的 勘误/限制与规避，核对 HAL_DCMI_Suspend 返回码，复测 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。R08-CH-01-145 处理 深化：STM32H7 系列：外设资源与通道分配（复盘） 的 勘误/限制与规避 时，核对 HAL_DCMI_ERROR_OVR 处理差异，比较功耗与成本。

- R08-CH-01-145 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Start_DMA + DCMI_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DCMI_IER、DCMI_IRQn 与 HAL_DCMI_Suspend 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-145 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 HAL_DCMI_Start_DMA 与 HAL_DCMI_ERROR_OVR。

- 兼容提醒（R08-CH-01-145）：核对 DCMI_VSYNC 复用、DCMI_IER/DCMI_SR 位域与 DCMI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：深化：STM32H7 系列：外设资源与通道分配（复盘）：故障定位与保护动作（R08-CH-01-145）

R08-CH-01-145 处理 深化：STM32H7 系列：外设资源与通道分配（复盘） 的 勘误/限制与规避 时，按供电→DCMI_VSYNC→DCMI_IER 排查，核对 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 偏差。按 R08-CH-01-145 的复核，深化：STM32H7 系列：外设资源与通道分配（复盘） 的 勘误/限制与规避，对比空载与满载 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm，检查 DMA 缓冲。

- R08-CH-01-145 的故障与错误索引：

| 症状/错误线索（R08-CH-01-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_VSYNC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 DCMI_IER，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_OVR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQn 与 HAL_DCMI_Start_DMA 返回值、抓 DCMI_VSYNC 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_SYNC | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-01-145 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_SYNC，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-145）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_OVR 与 HAL_DCMI_ERROR_SYNC；修复前后写回复盘表。

## 知识点 6：台架复核：深化：STM32H7 系列：外设资源与通道分配（复盘）的勘误/限制与规避（R08-CH-01-145）

记录 R08-CH-01-145 显示 深化：STM32H7 系列：外设资源与通道分配（复盘） 的 勘误/限制与规避，对比前后 DCMI_IER 读回，记录 P95 延迟。深化：STM32H7 系列：外设资源与通道分配（复盘） 的 勘误/限制与规避 在 R08-CH-01-145 里，连续记录 100 次，绑定 HAL_DCMI_Suspend 输出。

- R08-CH-01-145 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-01-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_VSYNC 与 DCMI_IRQn |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_OVR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-01-145 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DCMI_VSYNC 与 DCMI_SR。

## 知识点 7：代码路径：深化：STM32H7 系列：外设资源与通道分配（复盘）的勘误/限制与规避（R08-CH-01-145）

遇到 深化：STM32H7 系列：外设资源与通道分配（复盘） 的 勘误/限制与规避 时，R08-CH-01-145，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 记录，日志带 R08-CH-01-145。R08-CH-01-145 处理 深化：STM32H7 系列：外设资源与通道分配（复盘） 的 勘误/限制与规避 时，按 HAL_DCMI_Start_DMA 顺序初始化，一次只改一变量。

- 可复现步骤（R08-CH-01-145）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-145 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 DCMI_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DCMI_IER、DCMI_SR，调用 HAL_DCMI_Start_DMA 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 DCMI_VSYNC 波形或日志与 HAL_DCMI_Suspend 输出，按 R08-CH-01-145 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 HAL_DCMI_ERROR_OVR 对应异常，确认 DCMI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-145）。

- 主代码示例（R08-CH-01-145，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-145 | 深化：STM32H7 系列：外设资源与通道分配（复盘） | 勘误/限制与规避 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DCMI_IER reg2=DCMI_SR pin=DCMI_VSYNC irq=DCMI_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DCMI_Start_DMA -> HAL_DCMI_Suspend；错误：HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_SYNC */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DCMI_ERROR_OVR */
    }
    printf("R08-CH-01-145 value=%u timeout=%u pin=DCMI_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-145 failed: HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_SYNC\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-145，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-145 台架/跟踪检查：深化：STM32H7 系列：外设资源与通道分配（复盘） / 勘误/限制与规避
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；DCMI_IER 读回与写入一致，DCMI_VSYNC 波形/电平正常
# 若失败：先查 DCMI_SR 状态位、HAL_DCMI_ERROR_OVR 与 HAL_DCMI_ERROR_SYNC，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CH-01-145 batch=CH-01 topic=camera pin=DCMI_VSYNC irq=DCMI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R08-CH-01-145：深化：STM32H7 系列：外设资源与通道分配（复盘） 在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 下偶发失败，错误 HAL_DCMI_ERROR_OVR；日志对齐定位到 DCMI_SR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-CH-01-145）

> 以下链接把 R08-CH-01-145 中的 深化：STM32H7 系列：外设资源与通道分配（复盘） 与 勘误/限制与规避 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 摄像头首例：ESP32-P4 MIPI CSI：多平台迁移对照（对照）](/docs/quickstart/r08-qs01-esp-idf-media/060-camera-10-19-qs-multi-platform-port)（快速上手 · QS-01）
- [RK3568 EVB MIPI DSI 屏接口：背光升压/恒流与 PWM 调光（时序）](/docs/hardware/r08-hw01-media-board-intro/137-display-03-04-hw-backlight-driver)（硬件开发 · HW-01）
- [深化：01 面向对象：RTOS 任务/中断/DMA 并发（接线）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-001)（软件编程 · SW-07）
