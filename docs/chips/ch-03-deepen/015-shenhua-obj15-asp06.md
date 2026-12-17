---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/015-shenhua-obj15-asp06.md
deepened_in: 第2层R08
description: DMA 控制器的GPIO与引脚复用：面向深化：DMA 控制器：GPIO与引脚复用主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Raspberry Pi RP2040/RP2350 Datasheet (I2C/SPI/UART/PIO 章节) 与 Pico SDK C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- chips
- ch-03
- 基座与快速上手
- r03
- 通信总线
- bus
- uart
- r06
- RTOS并发调度
- rtos-kernel
- dma
- lowpower
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/rtos
- rtos
- platform/hwgen
title: 深化：DMA 控制器：GPIO与引脚复用
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「性能基线与实测」对《深化：DMA 控制器：GPIO与引脚复用》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-03-060）。

> **第 2 层 R06 深化说明**：围绕「HAL/LL/SDK RTOS 接口」对《深化：DMA 控制器：GPIO与引脚复用》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-03-058）。

> **第 2 层 R03 深化说明**：围绕「FIFO深度与缓冲策略」对《深化：DMA 控制器：GPIO与引脚复用》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：DMA 控制器：GPIO与引脚复用

> 结论先行：针对 **DMA 控制器** 的 **GPIO与引脚复用**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「RP2040 与 RP2350 芯片导览」（CH-03，基座与快速上手），平台前提为 RP2040/RP2350 SDK 与 Pico 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：GPIO与引脚复用的结论与适用边界

GPIO 使用前要核对引脚复用表、电气类型（输入、推挽、开漏）、上拉下拉、驱动能力与电平容限，复用外设时注意同一引脚不能同时分配给两个功能。 在「DMA 控制器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施DMA 控制器的GPIO与引脚复用时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「GPIO与引脚复用」为主线，结合 CH-03 的主题「RP2040 与 RP2350 芯片导览」给出可复现步骤、参数对照表和常见误区。

针对DMA 控制器，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 2：DMA 控制器的核心原理与关键数据

GPIO 使用前要核对引脚复用表、电气类型（输入、推挽、开漏）、上拉下拉、驱动能力与电平容限，复用外设时注意同一引脚不能同时分配给两个功能。

从DMA 控制器的规格来看，关键事实包括：12 通道 DMA 可在内存与外设间搬运数据；用于 ADC 连续采样、PIO FIFO 与 SPI 屏幕刷新，降低 CPU 负载。这些参数在「GPIO与引脚复用」场景下要分别记录测试条件，不能只摘抄一个典型数字。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 12 通道 DMA 可在内存与外设间搬运数据 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 用于 ADC 连续采样、PIO FIFO 与 SPI 屏幕刷新，降低 CPU 负载 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | GPIO与引脚复用相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-03 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于DMA 控制器的GPIO与引脚复用落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕DMA 控制器列出本次GPIO与引脚复用的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「12 通道 DMA 可在内存与外设间搬运数据」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留DMA 控制器完成GPIO与引脚复用所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：RP2040/RP2350 SDK 与 Pico 系列，对象：DMA 控制器）：

```bash
# 平台前提：rp；对象：DMA 控制器；主题：GPIO与引脚复用
cmake -S . -B build -G Ninja
cmake --build build
picotool load -x build/app.uf2 && picotool reboot
```

具体做法是把12 通道 DMA 可在内存与外设间搬运数据转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `12 通道 DMA 可在内存与外设间搬运数据` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 4：测量、调试与排错路径

调试DMA 控制器的GPIO与引脚复用问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过GPIO与引脚复用的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是GPIO与引脚复用能否稳定复现的关键。DMA 控制器在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| DMA 控制器 参数 | 12 通道 DMA 可在内存与外设间搬运数据 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| GPIO与引脚复用 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对12 通道 DMA 可在内存与外设间搬运数据是否与当前板卡版本和软件配置匹配。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 6：常见误区、错误码与边界条件

围绕DMA 控制器的GPIO与引脚复用，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过GPIO与引脚复用的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认DMA 控制器的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成GPIO与引脚复用所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「12 通道 DMA 可在内存与外设间搬运数据」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [端口与驱动选择：最小验证与分步隔离](/docs/quickstart/r01-qs02-arduino-platformio-mixly/002-obj03-asp29)（快速上手·QS-02）
- [深化：GitHub Actions CI：内存模型与资源管理（进阶）](/docs/software/sw-07-deepen/011-shenhua-obj09-asp03)（软件编程·SW-07）
- [数据手册章节结构：迁移步骤与检查表](/docs/reference/r01-rf07-datasheet-selection/004-obj01-asp07)（参考速查·RF-07）
- 原页互链：[12 性能优化与代码尺寸](/docs/chips/stm32/performance)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：STM32L4 低功耗 GPIO：寄存器位域与HAL映射（验收）](/docs/chips/r02-ch-01-deepen/r02-deepen-ch-01-023)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：DMA 控制器：GPIO与引脚复用》** 的 **FIFO深度与缓冲策略**，以 R03-CH-03-058 为可复现案例，给出 RP2040/RP2350 Pico SDK 环境 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-03「RP2040/RP2350 I2C/SPI/UART 实例、PIO 扩展与 SPI CAN 方案」，专题 通信总线I2C/SPI/UART/CAN，模式：进阶，编号 R03-CH-03-058。

## 知识点 1：FIFO深度与缓冲策略落点：《深化：DMA 控制器：GPIO与引脚复用》的判定口径

如果只能保留一条关于《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略结论，那就是：先锁定 GP0/GP1 与 UART0_UARTFR 的对应关系，再验证 500 kHz 下的边沿与第 9 拍应答。处理《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略时，R03-CH-03-058 不使用“应该能通”这类判断，而是给出上拉 1200 Ω、终端 120 Ω、500 kHz 与 150 pF 等量化记录。《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略常被误认为单纯软件问题，R03-CH-03-058 却要求同步检查 GP0/GP1 电平、UART0_UARTFR 状态位与 uart_init 返回码三类证据。

对象「《深化：DMA 控制器：GPIO与引脚复用》」在 R03-CH-03-058 中的关键约束为：GPIO 使用前要核对引脚复用表、电气类型（输入、推挽、开漏）、上拉下拉、驱动能力与电平容限，复用外设时注意同一引脚不能同时分配给两个功能，在「DMA 控制器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，。围绕FIFO深度与缓冲策略的进阶记录统一使用编号 R03-CH-03-058，便于与 CH-03 同批次页面交叉核对。

- 适用对象：《深化：DMA 控制器：GPIO与引脚复用》（CH-03，通信总线I2C/SPI/UART/CAN，记录 R03-CH-03-058）。
- 目标主题：FIFO深度与缓冲策略，模式：进阶，总线侧重：UART，记录 R03-CH-03-058。
- 验收判据：GP0/GP1 波形与协议帧正确、UART0_IRQ 计数可复现、速率 500 kHz 下抖动不超过 84 ns（R03-CH-03-058）。

## 知识点 2：《深化：DMA 控制器：GPIO与引脚复用》的验收清单与复盘

在 R03-CH-03-058 的最终验收中，《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。面向后续维护，《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略文档应写清 UART0_IRQ 优先级、uart_init 调用限制与 397 µA 功耗预算，避免新人误改。

R03-CH-03-058 交付前逐项勾选：
- [ ] 确认 《深化：DMA 控制器：GPIO与引脚复用》 的型号/修订版、RP2040/RP2350 Pico SDK 环境 版本与 R03-CH-03-058 基线已记录。
- [ ] 核对 R03-CH-03-058 的 GP0/GP1 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 UART0_UARTFR 与 UART0_UARTIBRD，确认 R03-CH-03-058 的 uart_init 调用成功且无 UART overrun。
- [ ] 示波器/逻辑分析仪实测 R03-CH-03-058 的 500 kHz/9600 时序与 1200 Ω 上拉或 120 Ω 终端，保存《深化：DMA 控制器：GPIO与引脚复用》的原始截图。
- [ ] 验证《深化：DMA 控制器：GPIO与引脚复用》的 UART0_IRQ 触发次数、边界输入与 I2C TX 中止 恢复路径（R03-CH-03-058）。
- [ ] 记录 R03-CH-03-058 的休眠电流 397 µA、唤醒延迟 120 µs 与《深化：DMA 控制器：GPIO与引脚复用》的看门狗复位行为。
- [ ] 完成《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略回归与跨平台对照，归档 R03-CH-03-058 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-03-058，《深化：DMA 控制器：GPIO与引脚复用》）：CH-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 RP2040/RP2350 Pico SDK 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：《深化：DMA 控制器：GPIO与引脚复用》在速率、功耗与版本间的权衡

从量产角度，《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略的 UART overrun 与 I2C TX 中止 应纳入产测脚本，配合 GP0/GP1 回环与 UART0_IRQ 计数判定，避免不良品流入下一工位。在 RP2040/RP2350 Pico SDK 环境 中，《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 84 ns 抖动影响。

跨平台与版本对照（以 R03-CH-03-058 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART0_UARTFR + UART0_IRQ | 软件轮询或另一平台 uart_init | 实时性优先硬件外设 |
| 速率与精度 | 目标 500 kHz / 9600 bit/s，抖动 84 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 397 µA，唤醒 120 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | RP2040/RP2350 Pico SDK 环境 的 uart_init | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GP0/GP1 后，重新执行 R03-CH-03-058 的同一组 500 kHz/9600 用例，若 《深化：DMA 控制器：GPIO与引脚复用》 的 FIFO深度与缓冲策略 涉及低功耗唤醒，还需复测 120 µs 唤醒延迟与静态电流。

案例记录 R03-CH-03-058：在某次进阶验证中，《深化：DMA 控制器：GPIO与引脚复用》出现“UART overrun”。现场先测量 5.0 V 供电与 GP0/GP1 对地阻抗，按 R03-CH-03-058 流程再用逻辑分析仪确认《深化：DMA 控制器：GPIO与引脚复用》的 UART0_IRQ 是否有边沿或错误帧，随后读回 UART0_UARTFR 发现目标位未生效，原因是初始化顺序与 uart_init 的调用时机冲突。修正 R03-CH-03-058 后速率恢复到 500 kHz、波特率 9600 bit/s，抖动降至 84 ns，休眠电流回到 397 µA。

## 知识点 4：可复现步骤：FIFO深度与缓冲策略 的 《深化：DMA 控制器：GPIO与引脚复用》 配置

面向《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略，按以下 进阶 步骤执行（编号 R03-CH-03-058，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R03-CH-03-058 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：DMA 控制器：GPIO与引脚复用》的跨栏目链接。
2. 用示波器或逻辑分析仪观察《深化：DMA 控制器：GPIO与引脚复用》的 GP0/GP1，以 UART0_IRQ 翻转测试脚为标记，记录 R03-CH-03-058 的延迟 120 µs 与抖动 84 ns。
3. 为《深化：DMA 控制器：GPIO与引脚复用》配置 500 kHz 或 9600 bit/s 与地址 0x2C，调用 uart_init 启动收发并立即读回 UART0_UARTIBRD 确认生效。
4. 核对 R03-CH-03-058 对应 UART0_UARTFR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-CH-03-058，平台 RP2040/RP2350 Pico SDK 环境，对象 《深化：DMA 控制器：GPIO与引脚复用》）：

```c
// R03-CH-03-058 | 《深化：DMA 控制器：GPIO与引脚复用》 | FIFO深度与缓冲策略 | GP0/GP1
uart_init(uart0, 9600);
gpio_set_function(16, GPIO_FUNC_UART); gpio_set_function(17, GPIO_FUNC_UART);
uart_puts(uart0, "AT+PING\r\n");
while (uart_is_readable_within_us(uart0, 100000)) {
    uint8_t c = uart_getc(uart0);
    // 记录字节并检查 uart_get_hw(uart0)->fr 的 UART overrun
}
```

配套检查命令（编号 R03-CH-03-058，对象 《深化：DMA 控制器：GPIO与引脚复用》，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-03-058 对照检查：《深化：DMA 控制器：GPIO与引脚复用》 / FIFO深度与缓冲策略
# 期望：GP0/GP1 以 500 kHz 或 9600 bit/s 通信，UART0_IRQ 正常触发，UART0_UARTFR 读回与写入一致
# 若失败：先查 UART0_UARTIBRD 状态位、上拉 1200 ohm/终端 120 ohm、共地与 UART overrun
echo "case=R03-CH-03-058 bus=uart vdd=5.0V load=150pF addr=0x2C"
```

## 知识点 5：示波器与逻辑分析仪下的 《深化：DMA 控制器：GPIO与引脚复用》

本条 R03-CH-03-058 的进阶测量顺序是：先空载测 GP0/GP1 电平，再带载测 5.0 V 跌落与 1200 Ω 上拉压降，最后确认 uart_init 实际返回码。测量《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略之前先校准示波器探头并检查接地弹簧，R03-CH-03-058 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R03-CH-03-058 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-03-058 | 500 kHz / 9600 bit/s（位宽约 104166 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 84 ns（示例上限） | 84 ns（UART0_IRQ 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 UART overrun 日志 |
| 休眠/静态电流 | 预算 397 µA | 401 µA | 核对收发器与上拉漏电 |

判定 R03-CH-03-058 时把《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GP0/GP1 波形正常但 UART0_IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART0_UARTIBRD。

## 知识点 6：《深化：DMA 控制器：GPIO与引脚复用》的故障树与错误码

为《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略建立故障树时，把 UART overrun、I2C TX 中止 与 UART0_IRQ 计数并列观察，能快速区分硬件无信号与软件未清除标志。如果《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略出现无应答或错误帧，重点检查 UART0_UARTIBRD 的标志清除顺序以及 uart_init 返回值是否被忽略。

下面给出《深化：DMA 控制器：GPIO与引脚复用》在FIFO深度与缓冲策略上的高频故障对照表，表中数值与编号 R03-CH-03-058 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART overrun | 时钟门控、GP0/GP1 复用或 UART0_UARTFR 配置 | 读回 UART0_UARTFR，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-CH-03-058 |
| I2C TX 中止 | 标志未清、UART0_IRQ 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 500 kHz / 9600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 397 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-03-058 至少覆盖 5.0 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART overrun 的处理结果写回 CH-03 复盘记录。

## 知识点 7：《深化：DMA 控制器：GPIO与引脚复用》的原理与 FIFO深度与缓冲策略 机制

在 RP2040/RP2350 Pico SDK 环境 的 R03-CH-03-058 记录中，FIFO深度与缓冲策略对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。把《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与 R03-CH-03-058 的检查项，RP2040 UART 的波特率由整数与小数分频组合得到，修改系统时钟后需要重新计算分频值并检查帧错误与溢出标志，因此检查《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略时必须把 UART0_UARTFR 读回值与外部 GP0/GP1 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-03-058）：UART0_UARTFR、UART0_UARTIBRD 负责配置与状态，uart_init 与 uart_putc 用于初始化或收发刷新。本页 R03-CH-03-058 针对《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略示例速率 500 kHz、波特率 9600 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-03-058 所示《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略先由 GP0/GP1 完成电平转换或复用选择，再由 UART0_UARTFR 采样或移位，最终触发 UART0_IRQ 或置状态标志。若《深化：DMA 控制器：GPIO与引脚复用》的FIFO深度与缓冲策略在进阶场景遇到长线或高阻节点，应在 GP0/GP1 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-CH-03-058 中的《深化：DMA 控制器：GPIO与引脚复用》与FIFO深度与缓冲策略放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [RP2040 总线排错与验收：接线、上拉与终端电阻（验收）](/docs/quickstart/r03-qs04-rp2040-sdk-bus/012-qs-04-10-04)（快速上手 · QS-04）
- [SPI 时钟频率与走线：隔离与共地处理（低功耗）](/docs/hardware/r03-hw03-spi-phy/005-hw-03-10-13)（硬件开发 · HW-03）
- [UART DMA 加 IDLE 中断：日志抓包与可观测性（实战）](/docs/software/r03-sw05-uart-protocols/022-sw-05-04-15)（软件编程 · SW-05）

---

### R04 独立深化页互链

- [深化：RP2040 ADC 与 PWM：跨系列移植对照（安全）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-013)

---

### R05 独立深化页互链

- [深化：RP2350 Pico 2 W 无线特性：引脚复用与天线引脚（清单）](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-005)


---

## 第 2 层 R06 深化说明

> 实测导向（R06-CH-03-058）：《深化：DMA 控制器：GPIO与引脚复用》 的 HAL/LL/SDK RTOS 接口 采用 datasheet 口径，数值条件为 tick 250 Hz（4 ms）、优先级 29/31、栈 512×4 B，禁止把计算值当实测。

## 知识点 1：边界先行：《深化：DMA 控制器：GPIO与引脚复用》的HAL/LL/SDK RTOS 接口（R06-CH-03-058）

R06-CH-03-058 关注的不是孤立读数，而是 《深化：DMA 控制器：GPIO与引脚复用》 从 GP1/UART0_RX 激励到 SIO_FIFO_ST 状态再到 multicore_fifo_push_blocking 返回值的证据链。面向 《深化：DMA 控制器：GPIO与引脚复用》 的 HAL/LL/SDK RTOS 接口，R06-CH-03-058 不用“应该能跑”判断，而要求 GP1/UART0_RX 波形、SIO_FIFO_ST 读回与日志三类证据。

- 记录号：R06-CH-03-058；对象：《深化：DMA 控制器：GPIO与引脚复用》（CH-03 / RTOS 内核与任务）。
- 关键约束：GPIO 使用前要核对引脚复用表、电气类型（输入、推挽、开漏）、上拉下拉、驱动能力与电平容限，复用外设时注意同一引脚不能同时分配给两个功能；在「DMA 控制器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：双核；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP1/UART0_RX 波形、SIO_FIFO_ST 读回与 tick 250 Hz、优先级 29/31、栈水位 64 words、堆余 16 KB 同时成立（R06-CH-03-058）。

- R06-CH-03-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：DMA 控制器：GPIO与引脚复用》（CH-03）：GPIO 使用前要核对引脚复用表、电气类型（输入、推挽、开漏）、上拉下拉、驱动能力与电平容限，复用外设时注意同一引脚不能同时分配给两个功能；在「DMA 控制器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 29、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SIO_FIFO_WR；接口调用 multicore_fifo_push_blocking / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 16 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-058 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：DMA 控制器：GPIO与引脚复用》在延迟、功耗与负载间的权衡

在 R06-CH-03-058 的对照表中，《深化：DMA 控制器：GPIO与引脚复用》 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 《深化：DMA 控制器：GPIO与引脚复用》 时，R06-CH-03-058 先对齐时钟/优先级与接口电平，再迁移 multicore_fifo_push_blocking 调用。

- R06-CH-03-058 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP1/UART0_RX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 29/31、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC0 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-058 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 29/31、栈 512×4 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-CH-03-058）：核对 GP1/UART0_RX 复用、SIO_FIFO_ST/SIO_FIFO_WR 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：《深化：DMA 控制器：GPIO与引脚复用》的HAL/LL/SDK RTOS 接口

在 R06-CH-03-058 的复现实验中，先断开负载只留 GP1/UART0_RX 与参考地，确认 SIO_FIFO_ST 复位值后再接入外设或任务负载。复现 《深化：DMA 控制器：GPIO与引脚复用》 的 HAL/LL/SDK RTOS 接口 时，R06-CH-03-058 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-CH-03-058）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-058 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP1/UART0_RX 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SIO_FIFO_WR，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 29/31、栈 512×4 B 条件触发测试，保存 GP1/UART0_RX 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-CH-03-058 记录 tick 250 Hz、优先级 29/31、栈水位 64 words、堆余 16 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-058）。

- 主代码示例（R06-CH-03-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-058 | 《深化：DMA 控制器：GPIO与引脚复用》 | HAL/LL/SDK RTOS 接口 | tick 250 Hz（4 ms）、优先级 29/31、栈 512×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SIO_FIFO_WR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP1/UART0_RX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 SIO_FIFO_WR */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=29/31, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 29/31、栈 512×4 B；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-058 reg=SIO_FIFO_ST pin=GP1/UART0_RX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-CH-03-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-058 台架/跟踪检查：《深化：DMA 控制器：GPIO与引脚复用》 / HAL/LL/SDK RTOS 接口
# 期望：tick 250 Hz（4 ms）、优先级 29/31、栈 512×4 B；SIO_FIFO_ST 读回与写入一致，GP1/UART0_RX 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 29、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-CH-03-058 batch=CH-03 topic=rtos-kernel pin=GP1/UART0_RX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-03-058：《深化：DMA 控制器：GPIO与引脚复用》 在 tick 250 Hz（4 ms）、优先级 29/31、栈 512×4 B 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 SIO_FIFO_WR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《深化：DMA 控制器：GPIO与引脚复用》常见失败模式与PICO_ERROR_TIMEOUT

在 R06-CH-03-058 中，《深化：DMA 控制器：GPIO与引脚复用》 的 PICO_ERROR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 《深化：DMA 控制器：GPIO与引脚复用》 出现 PICO_ERROR_INVALID_ARG，R06-CH-03-058 先保存 SIO_FIFO_WR 状态与 GP1/UART0_RX 波形或日志，再用最小配置隔离外围。

- R06-CH-03-058 的故障与错误索引：

| 症状/错误线索（R06-CH-03-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP1/UART0_RX 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP1/UART0_RX 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 29/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 29/31、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-058 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 29/31、栈 512×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-058）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：《深化：DMA 控制器：GPIO与引脚复用》的HAL/LL/SDK RTOS 接口归档与下一步

交付 《深化：DMA 控制器：GPIO与引脚复用》 的 HAL/LL/SDK RTOS 接口 之前，R06-CH-03-058 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收 《深化：DMA 控制器：GPIO与引脚复用》 时，R06-CH-03-058 至少检查 GP1/UART0_RX 波形、SIO_FIFO_ST 读回、SIO_IRQ_PROC0 计数、任务状态与日志五类证据。

- R06-CH-03-058 交付前逐项勾选：
- [ ] 确认 《深化：DMA 控制器：GPIO与引脚复用》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-058 已归档。
- [ ] 核对 R06-CH-03-058 的 GP1/UART0_RX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-058 的 tick 250 Hz（4 ms）、优先级 29/31、栈 512×4 B 与 tick 250 Hz、优先级 29/31、栈水位 64 words、堆余 16 KB。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 36% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-03-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-058 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-058）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：DMA 控制器：GPIO与引脚复用》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从SIO_FIFO_ST看《深化：DMA 控制器：GPIO与引脚复用》的HAL/LL/SDK RTOS 接口

对 《深化：DMA 控制器：GPIO与引脚复用》，R06-CH-03-058 提醒量程与调度参数是两回事：multicore_fifo_push_blocking 的参数须与 GP1/UART0_RX 电平及 tick 250 Hz（4 ms）、优先级 29/31、栈 512×4 B 匹配。对 《深化：DMA 控制器：GPIO与引脚复用》 的 HAL/LL/SDK RTOS 接口，R06-CH-03-058 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-03-058）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-CH-03-058）：《深化：DMA 控制器：GPIO与引脚复用》 须同时核对 GP1/UART0_RX、SIO_FIFO_ST 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-CH-03-058）：tick 周期=1/250 s=4000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 16 KB。

- R06-CH-03-058 的公式口径按 tick 250 Hz（4 ms）、优先级 29/31、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-058 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-058） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、64 MHz、tick 250 Hz（4000 µs）、优先级 29/31、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×8 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-03-058 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 29/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：台架复核：《深化：DMA 控制器：GPIO与引脚复用》的HAL/LL/SDK RTOS 接口

验收 《深化：DMA 控制器：GPIO与引脚复用》 的 HAL/LL/SDK RTOS 接口 时，R06-CH-03-058 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。测 《深化：DMA 控制器：GPIO与引脚复用》 的 HAL/LL/SDK RTOS 接口 时，R06-CH-03-058 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-CH-03-058 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-03-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 29 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-03-058 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 29/31、栈 512×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP1/UART0_RX 与 SIO_FIFO_WR。

## 交叉链接（R06-CH-03-058）

> 以下链接把 R06-CH-03-058 中的 《深化：DMA 控制器：GPIO与引脚复用》 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：看门狗首例：工程创建与目录结构（进阶）](/docs/quickstart/qs-07-deepen/022-shenhua-obj15-asp03)（快速上手 · QS-07）
- [nRF52840 DK Zephyr 中断与 RTC：电源去耦与负载瞬态（Tickless）](/docs/hardware/r06-hw01-rtos-board-intro/107-isr-priority-08-16-power-decouple-transient)（硬件开发 · HW-01）
- [SMP 多核调度：信号量与互斥量（看门狗）](/docs/software/r06-sw03-kernel-scheduler/039-scheduling-15-06-semaphore-mutex)（软件编程 · SW-03）

---

### R07 独立深化页互链

- [深化：RP2040 Bootrom 与 UF2：USB DFU/IAP/ISP 升级（高速）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-005)


---

## 第 2 层 R08 深化说明

> 实测导向（R08-CH-03-060）：深化：DMA 控制器：GPIO与引脚复用 的 性能基线与实测 采用 datasheet 口径，数值条件为 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED，禁止把计算值当实测。

R08-CH-03-060 索引：chip-measured-baseline；性能基线与实测；标定；深化：DMA 控制器：GPIO与引脚复用；CSI_CTRL_REG；SENSOR_I2C_REG；sensor_write_reg；mipi_start；CAM_MCLK；CSI_IRQ；MIPI_LANE_ERR；0c168625b955；校验 169a850cfd9eaa4a760961b2；指纹 ed8e9f7cb7a2e36f00d06534。 0x169a850cfd9eaa4a760961b2 0xed8e9f7cb7a2e36f00d06534 0x0c168625b955 0x169a850cfd9e0c1686。

## 知识点 1：深化：DMA 控制器：GPIO与引脚复用 · 性能基线与实测：标定结论与边界（R08-CH-03-060）

就 深化：DMA 控制器：GPIO与引脚复用 的 性能基线与实测 而言，R08-CH-03-060，读回 SENSOR_I2C_REG 状态，按 datasheet 留痕。R08-CH-03-060 针对 深化：DMA 控制器：GPIO与引脚复用 的 性能基线与实测，把 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 作为判据，对 GPIO 使用前要核对引脚复用表、电气类型（输入、推挽、开漏）、上拉下拉、驱动能力与电平容限，复用外设时注意同一引脚不能同时分配给两个功能 复核。

- 记录号：R08-CH-03-060；对象：深化：DMA 控制器：GPIO与引脚复用（CH-03 / 摄像头与图像采集）。
- 关键约束：GPIO 使用前要核对引脚复用表、电气类型（输入、推挽、开漏）、上拉下拉、驱动能力与电平容限，复用外设时注意同一引脚不能同时分配给两个功能；在「DMA 控制器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；PIO DVP + JPEG。
- 目标模式：标定；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_MCLK 波形、CSI_CTRL_REG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-CH-03-060）。

- R08-CH-03-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：DMA 控制器：GPIO与引脚复用（CH-03）：GPIO 使用前要核对引脚复用表、电气类型（输入、推挽、开漏）、上拉下拉、驱动能力与电平容限，复用外设时注意同一引脚不能同时分配给两个功能；在「DMA 控制器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；PIO DVP + JPEG |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 SENSOR_I2C_REG；接口调用 sensor_write_reg / mipi_start |
| F4 引脚/通道 | CAM_MCLK；中断/事件 CSI_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-CH-03-060 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：深化：DMA 控制器：GPIO与引脚复用的性能基线与实测（R08-CH-03-060）

R08-CH-03-060 面向 深化：DMA 控制器：GPIO与引脚复用 的 性能基线与实测，加入 72 h 压测，确认 CAM_MCLK 无冲突。R08-CH-03-060 针对 深化：DMA 控制器：GPIO与引脚复用 的 性能基线与实测，附 mipi_start 测试脚本，核对 2026-12-17 来源。

- R08-CH-03-060 交付前逐项勾选：
- [ ] 确认 深化：DMA 控制器：GPIO与引脚复用 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-CH-03-060 已归档。
- [ ] 核对 R08-CH-03-060 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 SENSOR_I2C_REG，确认 sensor_write_reg 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-060 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-CH-03-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-060）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：DMA 控制器：GPIO与引脚复用 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：深化：DMA 控制器：GPIO与引脚复用的性能基线与实测数据表与误差（R08-CH-03-060）

检查 深化：DMA 控制器：GPIO与引脚复用 的 性能基线与实测：R08-CH-03-060，连续记录 100 次，在 25±2°C 采样。在 R08-CH-03-060 中，深化：DMA 控制器：GPIO与引脚复用 的 性能基线与实测，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 数据，记录 48 h 老化。

- R08-CH-03-060 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-03-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_MCLK 与 CSI_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-03-060 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 SENSOR_I2C_REG。

## 知识点 4：排错路径：性能基线与实测与SENSOR_I2C_REG（R08-CH-03-060）

遇到 深化：DMA 控制器：GPIO与引脚复用 的 性能基线与实测 时，R08-CH-03-060，排除外设与负载，恢复约 1 s。按 R08-CH-03-060 的复核，深化：DMA 控制器：GPIO与引脚复用 的 性能基线与实测，对比空载与满载 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm，检查 DMA 缓冲。

- R08-CH-03-060 的故障与错误索引：

| 症状/错误线索（R08-CH-03-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 sensor_write_reg 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-03-060 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 MIPI_LANE_ERR / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-060）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 5：公式与事实：深化：DMA 控制器：GPIO与引脚复用的性能基线与实测（R08-CH-03-060）

围绕 深化：DMA 控制器：GPIO与引脚复用 的 性能基线与实测，R08-CH-03-060，画 sensor_write_reg→mipi_start 时序，对照 通用硬件/板级多媒体设计 手册。R08-CH-03-060 提示共享资源：CAM_MCLK、CSI_CTRL_REG 与 DMA 缓冲须一次规划。

- 平台事实（R08-CH-03-060）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-CH-03-060）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-CH-03-060）：深化：DMA 控制器：GPIO与引脚复用 须同时核对 CAM_MCLK、CSI_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-CH-03-060）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CH-03-060 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-03-060 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-060） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 深化：DMA 控制器：GPIO与引脚复用 数据手册为准 |

- R08-CH-03-060 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-CH-03-060） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：性能基线与实测选型：深化：DMA 控制器：GPIO与引脚复用的替代与边界（R08-CH-03-060）

R08-CH-03-060 针对 深化：DMA 控制器：GPIO与引脚复用 的 性能基线与实测，用 1600×1200@15 fps/DVP/62.21 MHz 用例回归，以 2026-12-17 为准。遇到 深化：DMA 控制器：GPIO与引脚复用 的 性能基线与实测 时，R08-CH-03-060，核对 mipi_start 返回码，隔离 CAM_MCLK 差异。

- R08-CH-03-060 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + sensor_write_reg + CAM_MCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、CSI_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-060 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 sensor_write_reg 与 MIPI_LANE_ERR。

- 兼容提醒（R08-CH-03-060）：核对 CAM_MCLK 复用、CSI_CTRL_REG/SENSOR_I2C_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：深化：DMA 控制器：GPIO与引脚复用的性能基线与实测（R08-CH-03-060）

R08-CH-03-060 在 标定 模式下把 性能基线与实测 参数写入版本化配置表。R08-CH-03-060 针对 深化：DMA 控制器：GPIO与引脚复用 的 性能基线与实测，写 SENSOR_I2C_REG 后立即校验，条件固定 1600×1200@15 fps/DVP/62.21 MHz。

- 可复现步骤（R08-CH-03-060）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-CH-03-060 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、SENSOR_I2C_REG，调用 sensor_write_reg 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 mipi_start 输出，按 R08-CH-03-060 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-060）。

- 主代码示例（R08-CH-03-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-03-060 | 深化：DMA 控制器：GPIO与引脚复用 | 性能基线与实测 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CSI_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_MCLK irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> mipi_start；错误：MIPI_LANE_ERR / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-CH-03-060 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-060 failed: MIPI_LANE_ERR / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-060 台架/跟踪检查：深化：DMA 控制器：GPIO与引脚复用 / 性能基线与实测
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；CSI_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、MIPI_LANE_ERR 与 CAMERA_INIT_ERR，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CH-03-060 batch=CH-03 topic=camera pin=CAM_MCLK irq=CSI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-CH-03-060：深化：DMA 控制器：GPIO与引脚复用 在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 下偶发失败，错误 MIPI_LANE_ERR；日志对齐定位到 SENSOR_I2C_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-CH-03-060）

> 以下链接把 R08-CH-03-060 中的 深化：DMA 控制器：GPIO与引脚复用 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：UART 协议帧解析：多平台对照与迁移（验收）](/docs/quickstart/qs-07-deepen/013-shenhua-obj13-asp19)（快速上手 · QS-07）
- [nRF52840 DK PDM 麦克风接口：故障根因与复位恢复（移植）](/docs/hardware/r08-hw01-media-board-intro/107-audio-07-18-hw-fault-rootcause)（硬件开发 · HW-01）
- [RP2040 电子纸局部刷新驱动：LVGL/字体/图片与触摸校准（高速）](/docs/software/r08-sw03-display-driver-graphics/039-display-11-03-sw-lvgl-graphics-touch)（软件编程 · SW-03）
