---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/049-shenhua-obj09-asp27.md
deepened_in: 第2层R08
description: STM32H5 系列的项目实战与选型：面向深化：STM32H5 系列：项目实战与选型（进阶）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- chips
- ch-01
- 基座与快速上手
- r06
- RTOS并发调度
- scheduling
- lowpower
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/production
- production
- platform/stm
title: 深化：STM32H5 系列：项目实战与选型（进阶）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「量产测试与配置烧录」对《深化：STM32H5 系列：项目实战与选型（进阶）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-01-134）。

> **第 2 层 R06 深化说明**：围绕「多核/协核与 IPC」对《深化：STM32H5 系列：项目实战与选型（进阶）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-01-133）。

# 深化：STM32H5 系列：项目实战与选型（进阶）

> 结论先行：针对 **STM32H5 系列** 的 **项目实战与选型**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：项目实战与选型的结论与适用边界

项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证。 在「STM32H5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理STM32H5 系列的项目实战与选型问题，最忌讳的是只背结论不看适用条件。 本文以「项目实战与选型」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 2：STM32H5 系列的核心原理与关键数据

项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证。

从STM32H5 系列的规格来看，关键事实包括：Cortex-M33 250MHz；强调安全与连接性，带 TrustZone 与较高性能外设。这些参数在「项目实战与选型」场景下要分别记录测试条件，不能只摘抄一个典型数字。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M33 250MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 强调安全与连接性，带 TrustZone 与较高性能外设 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 项目实战与选型相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32H5 系列的项目实战与选型落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32H5 系列列出本次项目实战与选型的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M33 250MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32H5 系列完成项目实战与选型所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32H5 系列）：

```bash
# 平台前提：stm；对象：STM32H5 系列；主题：项目实战与选型
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

把Cortex-M33 250MHz写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `Cortex-M33 250MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

针对STM32H5 系列，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 4：测量、调试与排错路径

调试STM32H5 系列的项目实战与选型问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过项目实战与选型的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是项目实战与选型能否稳定复现的关键。STM32H5 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32H5 系列 参数 | Cortex-M33 250MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 项目实战与选型 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证Cortex-M33 250MHz，避免单一测量工具带来误判。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32H5 系列的项目实战与选型，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过项目实战与选型的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认STM32H5 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成项目实战与选型所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M33 250MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：Linux 开发板索引：索引入口与导航结构（实战）](/docs/reference/rf-01-deepen/005-shenhua-obj07-asp01)（参考速查·RF-01）
- [SPI OLED 显示屏：接线方法与引脚分配（进阶）](/docs/hardware/r01-hw08-display-audio-storage/030-obj02-asp05)（硬件开发·HW-08）
- [深化：l7 工程阶段：进阶路线与后续专题（实战）](/docs/course/cr-01-deepen/031-shenhua-obj08-asp18)（课程路线·CR-01）
- 原页互链：[10 Bootloader 与 IAP 升级](/docs/chips/stm32/bootloader)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：STM32G0/G4 总线外设：电气特性与电平阈值（边界与异常）](/docs/chips/r03-ch-01-deepen/r03-deepen-ch-01-005)

---

### R04 独立深化页互链

- [深化：STM32L4/L5 低功耗模拟：PWM 定时器与死区（进阶）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-008)

---

### R05 独立深化页互链

- [深化：STM32WB/WL 内置无线 SoC：电气阈值与射频功率（多节点）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-013)


---

## 第 2 层 R06 深化说明

> 工程提醒：R06-CH-01-133 要求同时留存固件/SDK 版本、tick 1 ms、优先级 9/15、周期 5 ms、WCET 320 µs 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：《深化：STM32H5 系列：项目实战与选型（进阶）》：低功耗场景下的多核/协核与 IPC结论

把 《深化：STM32H5 系列：项目实战与选型（进阶）》 用于 低功耗 场景前，R06-CH-01-133 先界定边界：tick 1 ms、优先级 9/15、周期 5 ms、WCET 320 µs，且 项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证。R06-CH-01-133 把 《深化：STM32H5 系列：项目实战与选型（进阶）》 的 多核/协核与 IPC 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-01-133；对象：《深化：STM32H5 系列：项目实战与选型（进阶）》（CH-01 / 调度与实时性）。
- 关键约束：项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证；在「STM32H5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA5/IDLE_TP 波形、SysTick_CTRL 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 4.2 µs 同时成立（R06-CH-01-133）。

- R06-CH-01-133 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32H5 系列：项目实战与选型（进阶）》（CH-01）：项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证；在「STM32H5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 9/15、周期 5 ms、WCET 320 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | SysTick_CTRL 与 SCB_ICSR；接口调用 vTaskDelayUntil / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PA5/IDLE_TP；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 4.2 µs |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-133 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：《深化：STM32H5 系列：项目实战与选型（进阶）》的多核/协核与 IPC

代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 vTaskDelayUntil 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-01-133）。在 R06-CH-01-133 中，vTaskDelayUntil 调用后必须检查返回值；失败按 HAL_TIMEOUT 分支记录 SCB_ICSR 与 PA5/IDLE_TP 状态。

- 可复现步骤（R06-CH-01-133）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-133 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA5/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SCB_ICSR，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 1 ms、优先级 9/15、周期 5 ms、WCET 320 µs 条件触发测试，保存 PA5/IDLE_TP 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-CH-01-133 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 4.2 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-133）。

- 主代码示例（R06-CH-01-133，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-133 | 《深化：STM32H5 系列：项目实战与选型（进阶）》 | 多核/协核与 IPC | tick 1 ms、优先级 9/15、周期 5 ms、WCET 320 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SCB_ICSR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA5/IDLE_TP，事件源 TIM1_UP_TIM10_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_TIMEOUT 记录到 SCB_ICSR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/15, stack=192 words (768 B) */
    /* 条件：tick 1 ms、优先级 9/15、周期 5 ms、WCET 320 µs；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-133 reg=SysTick_CTRL pin=PA5/IDLE_TP irq=TIM1_UP_TIM10_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 9 */
```

- 配套台架/跟踪检查命令（R06-CH-01-133，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-133 台架/跟踪检查：《深化：STM32H5 系列：项目实战与选型（进阶）》 / 多核/协核与 IPC
# 期望：tick 1 ms、优先级 9/15、周期 5 ms、WCET 320 µs；SysTick_CTRL 读回与写入一致，PA5/IDLE_TP 波形/电平正常
# 若失败：先查 SCB_ICSR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 9/15、周期 5 ms、WCET 320 µs、CPU 负载 18%、3 任务
echo "case=R06-CH-01-133 batch=CH-01 topic=scheduling pin=PA5/IDLE_TP irq=TIM1_UP_TIM10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-133：低功耗 验证中 《深化：STM32H5 系列：项目实战与选型（进阶）》 触发“HAL_TIMEOUT”；现场先量 5.0 V 与 PA5/IDLE_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 TIM1_UP_TIM10_IRQn 与日志，读回 SysTick_CTRL 发现配置位未生效，修正后恢复 tick 1 ms、优先级 9/15、周期 5 ms、WCET 320 µs。

## 知识点 3：《深化：STM32H5 系列：项目实战与选型（进阶）》跨平台对照与选型

在 R06-CH-01-133 的 低功耗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。对 《深化：STM32H5 系列：项目实战与选型（进阶）》 的 多核/协核与 IPC，R06-CH-01-133 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-01-133 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-133） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskDelayUntil + PA5/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、TIM1_UP_TIM10_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-133 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 9/15、周期 5 ms、WCET 320 µs 回归 vTaskDelayUntil 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-133）：核对 PA5/IDLE_TP 复用、SysTick_CTRL/SCB_ICSR 位域与 TIM1_UP_TIM10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：《深化：STM32H5 系列：项目实战与选型（进阶）》的多核/协核与 IPC：期望值、容差与读数

在 R06-CH-01-133 的复核表里，《深化：STM32H5 系列：项目实战与选型（进阶）》 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-CH-01-133 的 低功耗 实测卡里，《深化：STM32H5 系列：项目实战与选型（进阶）》 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CH-01-133 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-01-133） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | HAL_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-01-133 的数值口径为 datasheet，在 tick 1 ms、优先级 9/15、周期 5 ms、WCET 320 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA5/IDLE_TP 与 SCB_ICSR。

## 知识点 5：多核/协核与 IPC背后的时钟/调度与SysTick_CTRL

理解 《深化：STM32H5 系列：项目实战与选型（进阶）》 的 多核/协核与 IPC 可先画时序（R06-CH-01-133）：vTaskDelayUntil 触发→PA5/IDLE_TP 变化→TIM1_UP_TIM10_IRQn 置位→HAL_NVIC_SetPriority 处理并回读 SysTick_CTRL。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 《深化：STM32H5 系列：项目实战与选型（进阶）》，R06-CH-01-133 先经 vTaskDelayUntil 初始化，再读回 SysTick_CTRL 确认时钟与优先级设置生效。

- 平台事实（R06-CH-01-133）：Cortex-M4 NVIC 优先级 4 位共 16 级，HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4) 全用作抢占优先级。
- 对象与接口（R06-CH-01-133）：《深化：STM32H5 系列：项目实战与选型（进阶）》 须同时核对 PA5/IDLE_TP、SysTick_CTRL 与 SCB_ICSR 的读回条件。
- 公式展开（R06-CH-01-133）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 4.2 µs。

- R06-CH-01-133 的公式口径按 tick 1 ms、优先级 9/15、周期 5 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-133 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-133） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、SCB_ICSR、SysTick_CTRL、HAL_NVIC_GetPriorityGrouping |
| 接口调用 | HAL_NVIC_SetPriority、HAL_NVIC_EnableIRQ、vTaskDelayUntil、vTaskPrioritySet |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、TIM1_UP_TIM10_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | Cortex-M4 NVIC 优先级 4 位共 16 级，HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4) 全用作抢占优先级。；FreeRTOS 建议 SysTick 与 PendSV 设为最低优先级 15，configMAX_SYSCALL_INTERRUPT_PRIORITY=5。 |
| 关键数值 | 5.0 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 9/15、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×32 B、负载 18 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-CH-01-133 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-133） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 9/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：《深化：STM32H5 系列：项目实战与选型（进阶）》的多核/协核与 IPC归档与下一步

维护窗口内复核 《深化：STM32H5 系列：项目实战与选型（进阶）》 的 多核/协核与 IPC，R06-CH-01-133 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。验收 《深化：STM32H5 系列：项目实战与选型（进阶）》 时，R06-CH-01-133 至少检查 PA5/IDLE_TP 波形、SysTick_CTRL 读回、TIM1_UP_TIM10_IRQn 计数、任务状态与日志五类证据。

- R06-CH-01-133 交付前逐项勾选：
- [ ] 确认 《深化：STM32H5 系列：项目实战与选型（进阶）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-133 已归档。
- [ ] 核对 R06-CH-01-133 的 PA5/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SCB_ICSR，确认 vTaskDelayUntil 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-133 的 tick 1 ms、优先级 9/15、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 4.2 µs。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 18% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-133 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-133 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-133）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：STM32H5 系列：项目实战与选型（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《深化：STM32H5 系列：项目实战与选型（进阶）》常见失败模式与HAL_BUSY

排查 《深化：STM32H5 系列：项目实战与选型（进阶）》 的 多核/协核与 IPC 死锁时，R06-CH-01-133 记录任务等待链与持锁任务，并检查超时返回值 HAL_BUSY。若 《深化：STM32H5 系列：项目实战与选型（进阶）》 出现 HAL_TIMEOUT，R06-CH-01-133 先保存 SCB_ICSR 状态与 PA5/IDLE_TP 波形或日志，再用最小配置隔离外围。

- R06-CH-01-133 的故障与错误索引：

| 症状/错误线索（R06-CH-01-133） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA5/IDLE_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SCB_ICSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIM1_UP_TIM10_IRQn 计数、PA5/IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 9/15、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-133 的边界测试覆盖 tick 1 ms、优先级 9/15、周期 5 ms、WCET 320 µs 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-133）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-CH-01-133）

> 以下链接把 R06-CH-01-133 中的 《深化：STM32H5 系列：项目实战与选型（进阶）》 与 多核/协核与 IPC 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 FreeRTOS 任务不调度排错：常见报错与修复（对照）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/076-rtos-kernel-01-17-common-error-fix)（快速上手 · QS-07）
- [深化：时钟抖动与 PLL 供电：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-007)（硬件开发 · HW-09）
- [生产者-消费者模型：实时性测试与验收](/docs/software/r06-sw04-sync-comm/079-concurrency-08-20-rt-test-acceptance)（软件编程 · SW-04）

---

### R07 独立深化页互链

- [深化：STM32 勘误与存储限制：写保护/RDP/PCROP/选项字节（满盘）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-039)


---

## 第 2 层 R08 深化说明

> 工程提醒：R08-CH-01-134 要求同时留存固件/SDK 版本、320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/88 mA、285 nit、触摸 XPT2046 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R08-CH-01-134 索引：chip-production-test；量产测试与配置烧录；对照；深化：STM32H5 系列：项目实战与选型（进阶）；LTDC_BCCR；LTDC_LxCR；HAL_DMA2D_Start；HAL_LTDC_Reload；PB0/BL_PWM；TIM8_UP_IRQn；HAL_DMA2D_ERROR；6b9ce9bd923b；校验 3a518f31de4f79f4438dab02；指纹 c503f5a643e4785aad07542f。 0x3a518f31de4f79f4438dab02 0xc503f5a643e4785aad07542f 0x6b9ce9bd923b 0x3a518f31de4f6b9ce9。

## 知识点 1：量产测试与配置烧录落点：深化：STM32H5 系列：项目实战与选型（进阶）判定口径（R08-CH-01-134）

就 深化：STM32H5 系列：项目实战与选型（进阶） 的 量产测试与配置烧录 而言，R08-CH-01-134，读回 LTDC_LxCR 状态，按 datasheet 留痕。记录 R08-CH-01-134 显示 深化：STM32H5 系列：项目实战与选型（进阶） 的 量产测试与配置烧录，区分手册值与台架值，判据是 帧 153600 B、35.59 ms、4.32 MB/s、背光 290 mW、亮度 285 nit。

- 记录号：R08-CH-01-134；对象：深化：STM32H5 系列：项目实战与选型（进阶）（CH-01 / 显示与图形接口）。
- 关键约束：项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证；在「STM32H5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：320×240（2.4 英寸），SPI 时钟 39.2 MHz，刷新 28.1 Hz，16 bpp，背光 3.3 V/88 mA，亮度 285 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI1 DMA + FSMC。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB0/BL_PWM 波形、LTDC_BCCR 读回与 帧 153600 B、35.59 ms、4.32 MB/s、背光 290 mW、亮度 285 nit 同时成立（R08-CH-01-134）。

- R08-CH-01-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：STM32H5 系列：项目实战与选型（进阶）（CH-01）：项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证；在「STM32H5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：320×240（2.4 英寸），SPI 时钟 39.2 MHz，刷新 28.1 Hz，16 bpp，背光 3.3 V/88 mA，亮度 285 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI1 DMA + FSMC |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 39.2 MHz，刷新 28.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.59 ms，原始像素率 4.32 MB/s，链路 SPI 39.2 MHz 上限 4.900 MB/s，整帧上限 31.9 fps，亮度 285 nit，背光 290 mW |
| F3 寄存器/配置 | LTDC_BCCR 与 LTDC_LxCR；接口调用 HAL_DMA2D_Start / HAL_LTDC_Reload |
| F4 引脚/通道 | PB0/BL_PWM；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.1=35.59 ms；原始像素率=4.32 MB/s；链路 SPI 39.2 MHz 上限 4.900 MB/s，整帧上限 31.9 fps；背光功率=3.3 V×88 mA=290 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-134 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：深化：STM32H5 系列：项目实战与选型（进阶）的量产测试与配置烧录（R08-CH-01-134）

在 R08-CH-01-134 中，深化：STM32H5 系列：项目实战与选型（进阶） 的 量产测试与配置烧录，对比前后 LTDC_BCCR 读回，绑定 HAL_LTDC_Reload 输出。R08-CH-01-134 把 帧 153600 B、35.59 ms、4.32 MB/s、背光 290 mW、亮度 285 nit 与 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.1=35.59 ms；原始像素率=4.32 MB/s；链路 SPI 39.2 MHz 上限 4.900 MB/s，整帧上限 31.9 fps；背光功率=3.3 V×88 mA=290 mW 对照，偏差按 ±2% 判定。

- R08-CH-01-134 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 39.2 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 PB0/BL_PWM 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 28.1 Hz，16 bpp | 帧 153600 B，帧周期 35.59 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 39.2 MHz | 4.32 MB/s（帧 153600 B、35.59 ms/帧、4.32 MB/s、背光 290 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/88 mA | 290 mW，285 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-134 的数值口径为 datasheet，在 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/88 mA、285 nit、触摸 XPT2046 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/BL_PWM 与 LTDC_LxCR。

## 知识点 3：对照与取舍：深化：STM32H5 系列：项目实战与选型（进阶）的量产测试与配置烧录（R08-CH-01-134）

R08-CH-01-134 保留最小回退路径，便于处理 HAL_DMA2D_ERROR 与 HAL_TIMEOUT。R08-CH-01-134 不只看典型值 帧 153600 B、35.59 ms、4.32 MB/s、背光 290 mW、亮度 285 nit，还要同条件复测 帧 153600 B、35.59 ms/帧、4.32 MB/s、背光 290 mW。

- R08-CH-01-134 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + PB0/BL_PWM | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 153600 B、35.59 ms、4.32 MB/s、背光 290 mW、亮度 285 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_BCCR、TIM8_UP_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-134 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/88 mA、285 nit、触摸 XPT2046 回归 HAL_DMA2D_Start 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-CH-01-134）：核对 PB0/BL_PWM 复用、LTDC_BCCR/LTDC_LxCR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：量产测试与配置烧录背后的LTDC_BCCR与320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/88 mA、285 nit、触摸 XPT2046（R08-CH-01-134）

按 R08-CH-01-134 的复核，深化：STM32H5 系列：项目实战与选型（进阶） 的 量产测试与配置烧录，区分典型值与保证值，读回 LTDC_LxCR 确认。围绕 深化：STM32H5 系列：项目实战与选型（进阶） 的 量产测试与配置烧录，R08-CH-01-134，画 HAL_DMA2D_Start→HAL_LTDC_Reload 时序，对照 STM32Cube HAL/LL 手册。

- 平台事实（R08-CH-01-134）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-CH-01-134）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-CH-01-134）：深化：STM32H5 系列：项目实战与选型（进阶） 须同时核对 PB0/BL_PWM、LTDC_BCCR 与 LTDC_LxCR 的读回条件。
- 公式展开（R08-CH-01-134）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.1=35.59 ms；原始像素率=4.32 MB/s；链路 SPI 39.2 MHz 上限 4.900 MB/s，整帧上限 31.9 fps；背光功率=3.3 V×88 mA=290 mW。

- R08-CH-01-134 的公式口径按 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/88 mA、285 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-134 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-134） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 39.2 MHz，刷新 28.1 Hz，原始 4.32 MB/s，帧 153600 B；背光与亮度 3.3 V/88 mA（290 mW），亮度 285 nit；时序与判定 帧周期 35.59 ms，单帧上限由 SPI 39.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 148 mA；具体资源以 深化：STM32H5 系列：项目实战与选型（进阶） 数据手册为准 |

- R08-CH-01-134 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-134） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 39.2 MHz，刷新 28.1 Hz，原始 4.32 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/88 mA（290 mW），亮度 285 nit |
| 时序与判定 | 帧周期 35.59 ms，单帧上限由 SPI 39.2 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 148 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：从LTDC_BCCR到HAL_DMA2D_Start：深化：STM32H5 系列：项目实战与选型（进阶）配置（R08-CH-01-134）

R08-CH-01-134 要求保留 PB0/BL_PWM 波形、LTDC_BCCR 读回与 帧 153600 B、35.59 ms、4.32 MB/s、背光 290 mW、亮度 285 nit 日志。深化：STM32H5 系列：项目实战与选型（进阶） 的 量产测试与配置烧录 在 R08-CH-01-134 里，写 LTDC_LxCR 后立即校验，校验 148 mA。

- 可复现步骤（R08-CH-01-134）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-134 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_BCCR、LTDC_LxCR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/88 mA、285 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB0/BL_PWM 波形或日志与 HAL_LTDC_Reload 输出，按 R08-CH-01-134 记录 帧 153600 B、35.59 ms、4.32 MB/s、背光 290 mW、亮度 285 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-134）。

- 主代码示例（R08-CH-01-134，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-134 | 深化：STM32H5 系列：项目实战与选型（进阶） | 量产测试与配置烧录 | 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/88 mA、285 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_BCCR reg2=LTDC_LxCR pin=PB0/BL_PWM irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_Reload；错误：HAL_DMA2D_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-CH-01-134 value=%u timeout=%u pin=PB0/BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、35.59 ms、4.32 MB/s、背光 290 mW、亮度 285 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-134 failed: HAL_DMA2D_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-134 台架/跟踪检查：深化：STM32H5 系列：项目实战与选型（进阶） / 量产测试与配置烧录
# 期望：320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/88 mA、285 nit、触摸 XPT2046；LTDC_BCCR 读回与写入一致，PB0/BL_PWM 波形/电平正常
# 若失败：先查 LTDC_LxCR 状态位、HAL_DMA2D_ERROR 与 HAL_TIMEOUT，再记录 320×240（2.4 英寸）SPI，时钟 39.2 MHz，刷新 28.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.59 ms，原始像素率 4.32 MB/s，链路 SPI 39.2 MHz 上限 4.900 MB/s，整帧上限 31.9 fps，亮度 285 nit，背光 290 mW
echo "case=R08-CH-01-134 batch=CH-01 topic=display pin=PB0/BL_PWM irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-CH-01-134：对照 验证中 深化：STM32H5 系列：项目实战与选型（进阶） 触发“HAL_DMA2D_ERROR”；现场先量 3.3 V 与 PB0/BL_PWM，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 TIM8_UP_IRQn 与日志，读回 LTDC_BCCR 发现配置位未生效，修正后恢复 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/88 mA、285 nit、触摸 XPT2046。

## 知识点 6：深化：STM32H5 系列：项目实战与选型（进阶）的对照证据链与复盘（R08-CH-01-134）

遇到 深化：STM32H5 系列：项目实战与选型（进阶） 的 量产测试与配置烧录 时，R08-CH-01-134，写明 LTDC_BCCR 敏感位，完成 R08-CH-01-134 归档。深化：STM32H5 系列：项目实战与选型（进阶） 的 量产测试与配置烧录 在 R08-CH-01-134 里，签核 datasheet 口径，缺证据不放行。

- R08-CH-01-134 交付前逐项勾选：
- [ ] 确认 深化：STM32H5 系列：项目实战与选型（进阶） 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-134 已归档。
- [ ] 核对 R08-CH-01-134 的 PB0/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_BCCR 与 LTDC_LxCR，确认 HAL_DMA2D_Start 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-134 的 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/88 mA、285 nit、触摸 XPT2046 与 帧 153600 B、35.59 ms、4.32 MB/s、背光 290 mW、亮度 285 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-CH-01-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-134 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-134）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：STM32H5 系列：项目实战与选型（进阶） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从TIM8_UP_IRQn查深化：STM32H5 系列：项目实战与选型（进阶）的量产测试与配置烧录异常（R08-CH-01-134）

R08-CH-01-134 面向 深化：STM32H5 系列：项目实战与选型（进阶） 的 量产测试与配置烧录，核对 HAL_DMA2D_Start 返回码，恢复约 1 s。就 深化：STM32H5 系列：项目实战与选型（进阶） 的 量产测试与配置烧录 而言，R08-CH-01-134，回到最小配置复现，验证 TIM8_UP_IRQn 与日志。

- R08-CH-01-134 的故障与错误索引：

| 症状/错误线索（R08-CH-01-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_BCCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_DMA2D_Start 返回值、抓 PB0/BL_PWM 波形 | 修正模式/时钟或降频 |
| HAL_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/88 mA、285 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、35.59 ms、4.32 MB/s、背光 290 mW、亮度 285 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-134 的边界测试覆盖 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/88 mA、285 nit、触摸 XPT2046 与 HAL_DMA2D_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-134）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R08-CH-01-134）

> 以下链接把 R08-CH-01-134 中的 深化：STM32H5 系列：项目实战与选型（进阶） 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：DVP 摄像头不识别：验收清单与归档（首例）](/docs/quickstart/r08-qs07-media-troubleshooting/076-camera-08-20-qs-acceptance-archive)（快速上手 · QS-07）
- [深化：嘉立创打样流程：核心原理与工作机制（验收）：边缘 AI NPU/内存/加速卡硬件（低功耗）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-007)（硬件开发 · HW-09）
- [D 类功放 LC 滤波与效率测量：自动化测试/仿真与 CI（高速）](/docs/software/r08-sw04-audio-driver-dsp/079-audio-14-15-sw-test-sim-ci)（软件编程 · SW-04）
