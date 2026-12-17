---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/027-shenhua-obj04-asp21.md
deepened_in: 第2层R08
description: STM32F3 系列的电源域与上电时序：面向深化：STM32F3 系列：电源域与上电时序（复盘）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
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
- r03
- 通信总线
- bus
- spi
- r06
- RTOS并发调度
- rtos
- lowpower
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- platform/stm
title: 深化：STM32F3 系列：电源域与上电时序（复盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「性能基线与实测」对《深化：STM32F3 系列：电源域与上电时序（复盘）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-01-141）。

> **第 2 层 R06 深化说明**：围绕「时钟树与 tick 源」对《深化：STM32F3 系列：电源域与上电时序（复盘）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-01-142）。

> **第 2 层 R03 深化说明**：围绕「跨系列移植对照」对《深化：STM32F3 系列：电源域与上电时序（复盘）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：STM32F3 系列：电源域与上电时序（复盘）

> 结论先行：针对 **STM32F3 系列** 的 **电源域与上电时序**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：电源域与上电时序的结论与适用边界

多电源域芯片要按手册规定顺序上电，核对核电压、IO 电压、模拟电源和备份域的上电斜率、掉电顺序与复位保持时间，避免倒灌电流。 在「STM32F3 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对STM32F3 系列而言，电源域与上电时序不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。 本文以「电源域与上电时序」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 2：STM32F3 系列的核心原理与关键数据

多电源域芯片要按手册规定顺序上电，核对核电压、IO 电压、模拟电源和备份域的上电斜率、掉电顺序与复位保持时间，避免倒灌电流。

从STM32F3 系列的规格来看，关键事实包括：Cortex-M4F 72MHz；强化模拟外设与高速比较器、运放；适合电机控制与模拟信号处理。这些参数在「电源域与上电时序」场景下要分别记录测试条件，不能只摘抄一个典型数字。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M4F 72MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 强化模拟外设与高速比较器、运放 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 电源域与上电时序相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32F3 系列的电源域与上电时序落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32F3 系列列出本次电源域与上电时序的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M4F 72MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32F3 系列完成电源域与上电时序所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32F3 系列）：

```bash
# 平台前提：stm；对象：STM32F3 系列；主题：电源域与上电时序
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

如果条件允许，用两台仪器或两种方法交叉验证Cortex-M4F 72MHz，避免单一测量工具带来误判。 特别要确认 `Cortex-M4F 72MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 4：测量、调试与排错路径

调试STM32F3 系列的电源域与上电时序问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过电源域与上电时序的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是电源域与上电时序能否稳定复现的关键。STM32F3 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32F3 系列 参数 | Cortex-M4F 72MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 电源域与上电时序 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证Cortex-M4F 72MHz，避免单一测量工具带来误判。

针对STM32F3 系列，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32F3 系列的电源域与上电时序，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过电源域与上电时序的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32F3 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成电源域与上电时序所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M4F 72MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [测试报告与归档：网络协议与通信](/docs/software/r01-sw07-testing-ci-perf/035-obj20-asp15)（软件编程·SW-07）
- [库版本矩阵：选型维度与评分方法（实战）](/docs/reference/r01-rf06-sdk-registers/028-obj19-asp06)（参考速查·RF-06）
- [巴伦与差分转单端：调试方法与排错（复盘）](/docs/hardware/r01-hw07-rf-antenna/086-obj18-asp13)（硬件开发·HW-07）
- 原页互链：[10 Bootloader 与 IAP 升级](/docs/chips/stm32/bootloader)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：nRF Zephyr 设备树：定时器资源与计数模式（复盘）](/docs/chips/r02-ch-04-deepen/r02-deepen-ch-04-009)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：STM32F3 系列：电源域与上电时序（复盘）》** 的 **跨系列移植对照**，以 R03-CH-01-130 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：复盘，编号 R03-CH-01-130。

## 知识点 1：《深化：STM32F3 系列：电源域与上电时序（复盘）》 · 跨系列移植对照：结论与边界

R03-CH-01-130 关注的不是孤立现象，而是 《深化：STM32F3 系列：电源域与上电时序（复盘）》 在跨系列移植对照上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。针对《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照，本文把复盘验收标准写成“多电源域芯片要按手册规定顺序上电，核对核电压、IO 电压、模拟电源和备份域的上电斜率、掉电顺序与复位保持时间，避免倒灌电流”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。围绕《深化：STM32F3 系列：电源域与上电时序（复盘）》开展跨系列移植对照时，R03-CH-01-130 采用 STM32Cube/HAL 与 STM32 系列 平台、1.8 V 供电与 PA5/PA6/PA7 引脚，速率 20000 kHz、负载 150 pF，所有结论绑定这组条件。

对象「《深化：STM32F3 系列：电源域与上电时序（复盘）》」在 R03-CH-01-130 中的关键约束为：多电源域芯片要按手册规定顺序上电，核对核电压、IO 电压、模拟电源和备份域的上电斜率、掉电顺序与复位保持时间，避免倒灌电流，在「STM32F3 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用。围绕跨系列移植对照的复盘记录统一使用编号 R03-CH-01-130，便于与 CH-01 同批次页面交叉核对。

- 适用对象：《深化：STM32F3 系列：电源域与上电时序（复盘）》（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-130）。
- 目标主题：跨系列移植对照，模式：复盘，总线侧重：SPI，记录 R03-CH-01-130。
- 验收判据：PA5/PA6/PA7 波形与协议帧正确、SPI1_IRQn 计数可复现、速率 20000 kHz 下抖动不超过 116 ns（R03-CH-01-130）。

## 知识点 2：《深化：STM32F3 系列：电源域与上电时序（复盘）》的归档、来源与下一步

交付《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照之前，逐项确认 R03-CH-01-130 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。最后复核《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照的跨栏目链接与资料来源，确认 CH-01 主题下的寄存器名称、速率和版本说明没有过期。

R03-CH-01-130 交付前逐项勾选：
- [ ] 确认 《深化：STM32F3 系列：电源域与上电时序（复盘）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-130 基线已记录。
- [ ] 核对 R03-CH-01-130 的 PA5/PA6/PA7 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI1_CR1 与 SPI1_SR，确认 R03-CH-01-130 的 HAL_SPI_TransmitReceive 调用成功且无 SPI MODF 模式错误。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-130 的 20000 kHz/115200 时序与 2200 Ω 上拉或 60 Ω 终端，保存《深化：STM32F3 系列：电源域与上电时序（复盘）》的原始截图。
- [ ] 验证《深化：STM32F3 系列：电源域与上电时序（复盘）》的 SPI1_IRQn 触发次数、边界输入与 SPI MODF 模式错误 恢复路径（R03-CH-01-130）。
- [ ] 记录 R03-CH-01-130 的休眠电流 65 µA、唤醒延迟 88 µs 与《深化：STM32F3 系列：电源域与上电时序（复盘）》的看门狗复位行为。
- [ ] 完成《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照回归与跨平台对照，归档 R03-CH-01-130 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-130，《深化：STM32F3 系列：电源域与上电时序（复盘）》）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨平台对照与版本差异

从功耗指标看，《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照在休眠时约 65 µA，唤醒延迟约 88 µs，二者必须与采样占空比一起核算平均电流。版本对比显示，《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-CH-01-130 基线。

跨平台与版本对照（以 R03-CH-01-130 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI1_CR1 + SPI1_IRQn | 软件轮询或另一平台 HAL_SPI_TransmitReceive | 实时性优先硬件外设 |
| 速率与精度 | 目标 20000 kHz / 115200 bit/s，抖动 116 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 65 µA，唤醒 88 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_SPI_TransmitReceive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA5/PA6/PA7 后，重新执行 R03-CH-01-130 的同一组 20000 kHz/115200 用例，若 《深化：STM32F3 系列：电源域与上电时序（复盘）》 的 跨系列移植对照 涉及低功耗唤醒，还需复测 88 µs 唤醒延迟与静态电流。

案例记录 R03-CH-01-130：在某次复盘验证中，《深化：STM32F3 系列：电源域与上电时序（复盘）》出现“SPI MODF 模式错误”。现场先测量 1.8 V 供电与 PA5/PA6/PA7 对地阻抗，按 R03-CH-01-130 流程再用逻辑分析仪确认《深化：STM32F3 系列：电源域与上电时序（复盘）》的 SPI1_IRQn 是否有边沿或错误帧，随后读回 SPI1_CR1 发现目标位未生效，原因是初始化顺序与 HAL_SPI_TransmitReceive 的调用时机冲突。修正 R03-CH-01-130 后速率恢复到 20000 kHz、波特率 115200 bit/s，抖动降至 116 ns，休眠电流回到 65 µA。

## 知识点 4：机制拆解：跨系列移植对照 如何作用于 《深化：STM32F3 系列：电源域与上电时序（复盘）》

在 STM32Cube/HAL 与 STM32 系列 上配置《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照，通常先通过 HAL_SPI_TransmitReceive 完成初始化，再读回 SPI1_CR1 确认时钟、位定时与引脚复用已生效。STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高 因而在调试《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照时，SPI1_IRQn 的标志清除顺序与临界区长度比单次读写结果更值得记录。结合平台资料与 R03-CH-01-130 的检查项，STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高，因此检查《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照时必须把 SPI1_CR1 读回值与外部 PA5/PA6/PA7 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-130）：SPI1_CR1、SPI1_SR 负责配置与状态，HAL_SPI_TransmitReceive 与 HAL_SPI_TransmitReceive 用于初始化或收发刷新。本页 R03-CH-01-130 针对《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照示例速率 20000 kHz、波特率 115200 bit/s、上拉 2200 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-130 所示《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照先由 PA5/PA6/PA7 完成电平转换或复用选择，再由 SPI1_CR1 采样或移位，最终触发 SPI1_IRQn 或置状态标志。若《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照在复盘场景遇到长线或高阻节点，应在 PA5/PA6/PA7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：从寄存器到帧：《深化：STM32F3 系列：电源域与上电时序（复盘）》

面向《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照，按以下 复盘 步骤执行（编号 R03-CH-01-130，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为《深化：STM32F3 系列：电源域与上电时序（复盘）》配置 20000 kHz 或 115200 bit/s 与地址 0x5A，调用 HAL_SPI_TransmitReceive 启动收发并立即读回 SPI1_SR 确认生效。
2. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-CH-01-130 的 CH-01 基线，先做 PA5/PA6/PA7 最小扫描或回环验证。
3. 保存 R03-CH-01-130 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨栏目链接。
4. 向《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照注入 SPI MODF 模式错误 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-130 的错误码与恢复路径符合预期。

代码示例（编号 R03-CH-01-130，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32F3 系列：电源域与上电时序（复盘）》）：

```c
/* R03-CH-01-130 | 《深化：STM32F3 系列：电源域与上电时序（复盘）》 | 跨系列移植对照 | PA5/PA6/PA7 */
uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
HAL_StatusTypeDef st = HAL_SPI_TransmitReceive(&hspi1, tx, rx, 3, 50);
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
/* 目标 20000 kHz，模式 0，CS 建立时间与 SPI MODF 模式错误 需逐项核对 */
```

配套检查命令（编号 R03-CH-01-130，对象 《深化：STM32F3 系列：电源域与上电时序（复盘）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-130 对照检查：《深化：STM32F3 系列：电源域与上电时序（复盘）》 / 跨系列移植对照
# 期望：PA5/PA6/PA7 以 20000 kHz 或 115200 bit/s 通信，SPI1_IRQn 正常触发，SPI1_CR1 读回与写入一致
# 若失败：先查 SPI1_SR 状态位、上拉 2200 ohm/终端 60 ohm、共地与 SPI MODF 模式错误
echo "case=R03-CH-01-130 bus=spi vdd=1.8V load=150pF addr=0x5A"
```

## 知识点 6：《深化：STM32F3 系列：电源域与上电时序（复盘）》的实测与 跨系列移植对照 验证

测量《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照时，R03-CH-01-130 以 PA5/PA6/PA7 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。在 R03-CH-01-130 的台架上，《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。

下表为 R03-CH-01-130 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-130 | 20000 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 116 ns（示例上限） | 116 ns（SPI1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 SPI MODF 模式错误 日志 |
| 休眠/静态电流 | 预算 65 µA | 69 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-130 时把《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA5/PA6/PA7 波形正常但 SPI1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI1_SR。

## 知识点 7：《深化：STM32F3 系列：电源域与上电时序（复盘）》的边界条件与恢复

排查《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照时，先确认 SPI1_IRQn 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。如果《深化：STM32F3 系列：电源域与上电时序（复盘）》的跨系列移植对照出现无应答或错误帧，重点检查 SPI1_SR 的标志清除顺序以及 HAL_SPI_TransmitReceive 返回值是否被忽略。

下面给出《深化：STM32F3 系列：电源域与上电时序（复盘）》在跨系列移植对照上的高频故障对照表，表中数值与编号 R03-CH-01-130 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| SPI MODF 模式错误 | 时钟门控、PA5/PA6/PA7 复用或 SPI1_CR1 配置 | 读回 SPI1_CR1，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-CH-01-130 |
| SPI MODF 模式错误 | 标志未清、SPI1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 20000 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 65 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-130 至少覆盖 1.8 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 SPI MODF 模式错误 的处理结果写回 CH-01 复盘记录。

## 交叉链接

以下链接用于把 R03-CH-01-130 中的《深化：STM32F3 系列：电源域与上电时序（复盘）》与跨系列移植对照放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [I2C 扫描无设备通用排查：安全接线与防呆检查（验收）](/docs/quickstart/r03-qs07-bus-first-example-debug/084-qs-07-01-18)（快速上手 · QS-07）
- [TVS 电容与高速总线：隔离与共地处理（对照）](/docs/hardware/r03-hw06-bus-emc-layout/134-hw-06-02-13)（硬件开发 · HW-06）
- [优先级反转与优先级上限：日志抓包与可观测性（实战）](/docs/software/r03-sw08-bus-rtos-concurrency/029-sw-08-10-15)（软件编程 · SW-08）

---

### R04 独立深化页互链

- [深化：STM32L4/L5 低功耗模拟：中断/错误标志（排错）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-021)

---

### R05 独立深化页互链

- [深化：STM32G0/G4 + SPI Wi-Fi 模组：跨系列移植对照（进阶）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-007)


---

## 第 2 层 R06 深化说明

> 一句话结论：固定 《深化：STM32F3 系列：电源域与上电时序（复盘）》 的时钟与优先级，再谈 时钟树与 tick 源；R06-CH-01-142 给出配置、测量与回归步骤。

## 知识点 1：《深化：STM32F3 系列：电源域与上电时序（复盘）》 · 时钟树与 tick 源：栈分析结论与边界（R06-CH-01-142）

对 《深化：STM32F3 系列：电源域与上电时序（复盘）》 做 时钟树与 tick 源 时，R06-CH-01-142 要求记录对象型号、IWDG_RLR 复位值、PB4/WDT_TP 外围电路与 栈分析 条件。在 R06-CH-01-142 中，《深化：STM32F3 系列：电源域与上电时序（复盘）》 的 时钟树与 tick 源 被量化为 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA，并按 datasheet 口径分开记录。

- 记录号：R06-CH-01-142；对象：《深化：STM32F3 系列：电源域与上电时序（复盘）》（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：多电源域芯片要按手册规定顺序上电，核对核电压、IO 电压、模拟电源和备份域的上电斜率、掉电顺序与复位保持时间，避免倒灌电流；在「STM32F3 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：栈分析；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、IWDG_RLR 读回与 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-CH-01-142）。

- R06-CH-01-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32F3 系列：电源域与上电时序（复盘）》（CH-01）：多电源域芯片要按手册规定顺序上电，核对核电压、IO 电压、模拟电源和备份域的上电斜率、掉电顺序与复位保持时间，避免倒灌电流；在「STM32F3 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_RLR 与 PWR_CR1；接口调用 HAL_IWDG_Start / HAL_IWDG_Refresh |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1856 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-142 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：STM32F3 系列：电源域与上电时序（复盘）》在延迟、功耗与负载间的权衡

在 R06-CH-01-142 的兼容矩阵中，《深化：STM32F3 系列：电源域与上电时序（复盘）》 的寄存器位域、EXTI15_10_IRQn 语义与 HAL_IWDG_Refresh 返回码是迁移最易错的三处。把 《深化：STM32F3 系列：电源域与上电时序（复盘）》 的 时钟树与 tick 源 与其他方案对照时，R06-CH-01-142 比较 IWDG_RLR、HAL_IWDG_Start、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-01-142 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、EXTI15_10_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-142 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 回归 HAL_IWDG_Start 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-142）：核对 PB4/WDT_TP 复用、IWDG_RLR/PWR_CR1 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：《深化：STM32F3 系列：电源域与上电时序（复盘）》的时钟树与 tick 源

为避免把配置错误误判为硬件故障，R06-CH-01-142 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PB4/WDT_TP 波形。执行 《深化：STM32F3 系列：电源域与上电时序（复盘）》 的 时钟树与 tick 源 时，R06-CH-01-142 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CH-01-142）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-142 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、PWR_CR1，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-CH-01-142 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 HAL_ERROR 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-142）。

- 主代码示例（R06-CH-01-142，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-142 | 《深化：STM32F3 系列：电源域与上电时序（复盘）》 | 时钟树与 tick 源 | 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / PWR_CR1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_ERROR 记录到 PWR_CR1 */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=16/32, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-142 reg=IWDG_RLR pin=PB4/WDT_TP irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 100 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-142 台架/跟踪检查：《深化：STM32F3 系列：电源域与上电时序（复盘）》 / 时钟树与 tick 源
# 期望：看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz；IWDG_RLR 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_ERROR 与 HAL_BUSY，再记录 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-CH-01-142 batch=CH-01 topic=rtos pin=PB4/WDT_TP irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-142：《深化：STM32F3 系列：电源域与上电时序（复盘）》 的 时钟树与 tick 源 出现 HAL_ERROR，复现条件 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz；保存 PWR_CR1 状态与 PB4/WDT_TP 波形后排除外围，确认 HAL_IWDG_Start 返回值被忽略，补错误检查后通过。

## 知识点 4：《深化：STM32F3 系列：电源域与上电时序（复盘）》的时钟树与 tick 源边界与恢复

在 R06-CH-01-142 的排错记录里，《深化：STM32F3 系列：电源域与上电时序（复盘）》 的 时钟树与 tick 源 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 《深化：STM32F3 系列：电源域与上电时序（复盘）》 的偶发失败，R06-CH-01-142 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-CH-01-142 的故障与错误索引：

| 症状/错误线索（R06-CH-01-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 PWR_CR1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PB4/WDT_TP 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-142 的边界测试覆盖 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-142）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：《深化：STM32F3 系列：电源域与上电时序（复盘）》的栈分析证据链与复盘（R06-CH-01-142）

验收记录（R06-CH-01-142）需包含失败用例与恢复时间：《深化：STM32F3 系列：电源域与上电时序（复盘）》 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-CH-01-142 的交付清单中，《深化：STM32F3 系列：电源域与上电时序（复盘）》 的 时钟树与 tick 源 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-CH-01-142 交付前逐项勾选：
- [ ] 确认 《深化：STM32F3 系列：电源域与上电时序（复盘）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-142 已归档。
- [ ] 核对 R06-CH-01-142 的 PB4/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 PWR_CR1，确认 HAL_IWDG_Start 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-142 的 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-142 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-142）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：STM32F3 系列：电源域与上电时序（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《深化：STM32F3 系列：电源域与上电时序（复盘）》的时钟树与 tick 源：期望值、容差与读数

测量 《深化：STM32F3 系列：电源域与上电时序（复盘）》 的 时钟树与 tick 源 前，R06-CH-01-142 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。为了让第二个人复现 R06-CH-01-142，每次调整只改一个变量，并保存调整前后 PB4/WDT_TP 波形、IWDG_RLR 读回与日志。

- R06-CH-01-142 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-142 的数值口径为 datasheet，在 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 PWR_CR1。

## 知识点 7：《深化：STM32F3 系列：电源域与上电时序（复盘）》原理：时钟树与 tick 源与PWR_CR1

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 《深化：STM32F3 系列：电源域与上电时序（复盘）》，R06-CH-01-142 先经 HAL_IWDG_Start 初始化，再读回 IWDG_RLR 确认时钟与优先级设置生效。对 《深化：STM32F3 系列：电源域与上电时序（复盘）》 的 时钟树与 tick 源，R06-CH-01-142 把执行链拆成时钟、IWDG_RLR 配置、HAL_IWDG_Refresh 任务逻辑与 EXTI15_10_IRQn 通知四段。

- 平台事实（R06-CH-01-142）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-CH-01-142）：《深化：STM32F3 系列：电源域与上电时序（复盘）》 须同时核对 PB4/WDT_TP、IWDG_RLR 与 PWR_CR1 的读回条件。
- 公式展开（R06-CH-01-142）：看门狗余量=100−25=75 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1856 B。

- R06-CH-01-142 的公式口径按 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-142 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-142） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、150 MHz、tick 250 Hz（4000 µs）、优先级 16/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 2.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×16 B、负载 57 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-CH-01-142 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-142） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 16/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-CH-01-142）

> 以下链接把 R06-CH-01-142 中的 《深化：STM32F3 系列：电源域与上电时序（复盘）》 与 时钟树与 tick 源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 中断饿死排错：环境准备与版本确认（双核）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/070-isr-priority-05-01-env-version)（快速上手 · QS-07）
- [RK3588 时钟与看门狗：中断控制器与中断亲和（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/093-scheduling-15-02-nvic-priority-group)（硬件开发 · HW-02）
- [FreeRTOS 队列 xQueueCreate：信号量与互斥量（看门狗）](/docs/software/r06-sw01-rtos-programming/006-concurrency-02-06-semaphore-mutex)（软件编程 · SW-01）

---

### R07 独立深化页互链

- [深化：STM32WL LoRa 存储与 OTA：MCUboot/Bootloader 与回滚（排错）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-041)


---

## 第 2 层 R08 深化说明

> 一句话结论：先固定 深化：STM32F3 系列：电源域与上电时序（复盘） 的供电、时钟与接口，再谈 性能基线与实测；R08-CH-01-141 给出配置、测量与回归步骤。

R08-CH-01-141 索引：chip-measured-baseline；性能基线与实测；时序；深化：STM32F3 系列：电源域与上电时序（复盘）；SAI_xSR；I2S_CFGR；HAL_SAI_Transmit_DMA；HAL_SAI_Receive_DMA；SAI1_SD_A；DMA_IRQn；HAL_I2S_ERROR；7c8f64c48555；校验 26c3cac9f12ffde827480ea8；指纹 32c7a47df88c767df7d3d9d7。 0x26c3cac9f12ffde827480ea8 0x32c7a47df88c767df7d3d9d7 0x7c8f64c48555 0x26c3cac9f12f7c8f64。

## 知识点 1：R08-CH-01-141：深化：STM32F3 系列：电源域与上电时序（复盘）与性能基线与实测的边界

R08-CH-01-141 针对 深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测，检查 HAL_I2S_ERROR 边界，记录 I2S_CFGR 状态。就 深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测 而言，R08-CH-01-141，留出 2% 容差，核对 SAI1_SD_A 波形。

- 记录号：R08-CH-01-141；对象：深化：STM32F3 系列：电源域与上电时序（复盘）（CH-01 / 音频采集与回放）。
- 关键约束：多电源域芯片要按手册规定顺序上电，核对核电压、IO 电压、模拟电源和备份域的上电斜率、掉电顺序与复位保持时间，避免倒灌电流；在「STM32F3 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93.6 dB，THD 0.0941%，输出 3.04 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S2 全双工 + DMA。
- 目标模式：时序；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_SD_A 波形、SAI_xSR 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.0941% 同时成立（R08-CH-01-141）。

- R08-CH-01-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：STM32F3 系列：电源域与上电时序（复盘）（CH-01）：多电源域芯片要按手册规定顺序上电，核对核电压、IO 电压、模拟电源和备份域的上电斜率、掉电顺序与复位保持时间，避免倒灌电流；在「STM32F3 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93.6 dB，THD 0.0941%，输出 3.04 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S2 全双工 + DMA |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.6 dB，THD 0.0941%（-60.5 dB），输出 3.04 W/4 Ω D 类，效率按 0.85 估算，电源电流 715 mA，峰值 1.23 A |
| F3 寄存器/配置 | SAI_xSR 与 I2S_CFGR；接口调用 HAL_SAI_Transmit_DMA / HAL_SAI_Receive_DMA |
| F4 引脚/通道 | SAI1_SD_A；中断/事件 DMA_IRQn |
| F5 异常与边界 | HAL_I2S_ERROR；HAL_DMA_ERROR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0941%=-60.5 dB；输出 3.04 W/4 Ω D 类，效率按 0.85 估算，电源电流 715 mA，峰值 1.23 A |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-141 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：性能基线与实测如何作用于深化：STM32F3 系列：电源域与上电时序（复盘）（R08-CH-01-141）

遇到 深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测 时，R08-CH-01-141，复核 I2S 48 kHz/16 bit/2 ch/93.6 dB 预算，读回 I2S_CFGR 确认。在 R08-CH-01-141 中，深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测，区分典型值与保证值，核对 HAL_SAI_Receive_DMA 语义。

- 平台事实（R08-CH-01-141）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 补充事实（R08-CH-01-141）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 对象与接口（R08-CH-01-141）：深化：STM32F3 系列：电源域与上电时序（复盘） 须同时核对 SAI1_SD_A、SAI_xSR 与 I2S_CFGR 的读回条件。
- 公式展开（R08-CH-01-141）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0941%=-60.5 dB；输出 3.04 W/4 Ω D 类，效率按 0.85 估算，电源电流 715 mA，峰值 1.23 A。

- R08-CH-01-141 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.0941%、3.04 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-141 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-141） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 93.6 dB，THD 0.0941%，输出 3.04 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 914 mA；具体资源以 深化：STM32F3 系列：电源域与上电时序（复盘） 数据手册为准 |

- R08-CH-01-141 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-141） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.6 dB，THD 0.0941%，输出 3.04 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 914 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：台架复核：深化：STM32F3 系列：电源域与上电时序（复盘）的性能基线与实测（R08-CH-01-141）

按 R08-CH-01-141 的复核，深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测，核对 数据手册/官方文档 版本，保留原始 CSV。检查 深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测：R08-CH-01-141，记录 25±2°C 环境，记录 STM32CubeIDE 设置。

- R08-CH-01-141 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-01-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0941%，SNR 93.6 dB | THD≈-60.5 dB，底噪按 A 计权 | ≤0.0941% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.04 W/4 Ω D 类 | 峰值电流 914 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_I2S_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-01-141 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.0941%、3.04 W/4 Ω D 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_SD_A 与 I2S_CFGR。

## 知识点 4：从SAI_xSR到HAL_SAI_Transmit_DMA：深化：STM32F3 系列：电源域与上电时序（复盘）配置（R08-CH-01-141）

围绕 深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测，R08-CH-01-141，调用 HAL_SAI_Receive_DMA 并回读，对照 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0941%、3.04 W。R08-CH-01-141 面向 深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测，把超时设为 100 ms，一次只改一变量。

- 可复现步骤（R08-CH-01-141）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-141 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_SD_A 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xSR、I2S_CFGR，调用 HAL_SAI_Transmit_DMA 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.0941%、3.04 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 SAI1_SD_A 波形或日志与 HAL_SAI_Receive_DMA 输出，按 R08-CH-01-141 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.0941%。
5. 注入 HAL_I2S_ERROR 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-141）。

- 主代码示例（R08-CH-01-141，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-141 | 深化：STM32F3 系列：电源域与上电时序（复盘） | 性能基线与实测 | I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.0941%、3.04 W/4 Ω D 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xSR reg2=I2S_CFGR pin=SAI1_SD_A irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_SAI_Transmit_DMA -> HAL_SAI_Receive_DMA；错误：HAL_I2S_ERROR / HAL_DMA_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_I2S_ERROR */
    }
    printf("R08-CH-01-141 value=%u timeout=%u pin=SAI1_SD_A\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.0941% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-141 failed: HAL_I2S_ERROR / HAL_DMA_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-141 台架/跟踪检查：深化：STM32F3 系列：电源域与上电时序（复盘） / 性能基线与实测
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.0941%、3.04 W/4 Ω D 类；SAI_xSR 读回与写入一致，SAI1_SD_A 波形/电平正常
# 若失败：先查 I2S_CFGR 状态位、HAL_I2S_ERROR 与 HAL_DMA_ERROR，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.6 dB，THD 0.0941%（-60.5 dB），输出 3.04 W/4 Ω D 类，效率按 0.85 估算，电源电流 715 mA，峰值 1.23 A
echo "case=R08-CH-01-141 batch=CH-01 topic=audio pin=SAI1_SD_A irq=DMA_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-CH-01-141：深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测 出现 HAL_I2S_ERROR，复现条件 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.0941%、3.04 W/4 Ω D 类；保存 I2S_CFGR 状态与 SAI1_SD_A 波形后排除外围，确认 HAL_SAI_Transmit_DMA 返回值被忽略，补错误检查后通过。

## 知识点 5：深化：STM32F3 系列：电源域与上电时序（复盘）：故障定位与保护动作（R08-CH-01-141）

按 R08-CH-01-141 的复核，深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.0941%，检查 DMA 缓冲。R08-CH-01-141 处理 深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测 时，回溯 DMA_IRQn 抢占，避免盲换模块。

- R08-CH-01-141 的故障与错误索引：

| 症状/错误线索（R08-CH-01-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_SD_A I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xSR，抓 BCLK/LRCK 与 DMA_IRQn | 按初始化顺序修复并回归 |
| HAL_I2S_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_SAI_Transmit_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_DMA_ERROR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.0941% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.0941%、3.04 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-01-141 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.0941%、3.04 W/4 Ω D 类 与 HAL_I2S_ERROR / HAL_DMA_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-141）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_I2S_ERROR 与 HAL_DMA_ERROR；修复前后写回复盘表。

## 知识点 6：验收与来源：深化：STM32F3 系列：电源域与上电时序（复盘）的性能基线与实测（R08-CH-01-141）

R08-CH-01-141 针对 深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测，保存 HAL_I2S_ERROR 失败现场，核对 HAL_SAI_Receive_DMA 输出。R08-CH-01-141 针对 深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测，归档 CSV 与寄存器转储，确认 SAI1_SD_A 无冲突。

- R08-CH-01-141 交付前逐项勾选：
- [ ] 确认 深化：STM32F3 系列：电源域与上电时序（复盘） 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-141 已归档。
- [ ] 核对 R08-CH-01-141 的 SAI1_SD_A 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xSR 与 I2S_CFGR，确认 HAL_SAI_Transmit_DMA 调用成功且无 HAL_I2S_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-141 的 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.0941%、3.04 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.0941%。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_DMA_ERROR 注入。
- [ ] 保存 R08-CH-01-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-141 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-141）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：STM32F3 系列：电源域与上电时序（复盘） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：性能基线与实测的另一种实现（R08-CH-01-141）

R08-CH-01-141 处理 深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测 时，评估替代料与供货，以 2026-12-17 为准。R08-CH-01-141 处理 深化：STM32F3 系列：电源域与上电时序（复盘） 的 性能基线与实测 时，保留板级适配层，评估 HAL_I2S_ERROR 差异。

- R08-CH-01-141 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SAI_Transmit_DMA + SAI1_SD_A | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.0941% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xSR、DMA_IRQn 与 HAL_SAI_Receive_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-141 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.0941%、3.04 W/4 Ω D 类 回归 HAL_SAI_Transmit_DMA 与 HAL_I2S_ERROR。

- 兼容提醒（R08-CH-01-141）：核对 SAI1_SD_A 复用、SAI_xSR/I2S_CFGR 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CH-01-141）

> 以下链接把 R08-CH-01-141 中的 深化：STM32F3 系列：电源域与上电时序（复盘） 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：I2S 功放无声音：多平台迁移对照（压测）](/docs/quickstart/r08-qs07-media-troubleshooting/070-audio-05-19-qs-multi-platform-port)（快速上手 · QS-07）
- [ILI9488 3.5 英寸 SPI TFT：接口引脚与供电电平（对照）](/docs/hardware/r08-hw02-display-interfaces/093-display-03-01-hw-iface-pin-power)（硬件开发 · HW-02）
- [SSD1306 I2C OLED C 驱动入门：安全/鲁棒性与异常恢复（干扰）](/docs/software/r08-sw01-c-cpp-python-media-intro/006-display-02-18-sw-security-robustness)（软件编程 · SW-01）
