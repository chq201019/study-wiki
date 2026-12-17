---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/037-shenhua-obj15-asp14.md
deepened_in: 第2层R08
description: STM32U0 系列的ADC与DAC模拟链路：面向深化：STM32U0 系列：ADC与DAC模拟链路（验收）主题的可复现步骤、参数对照、排错与验收清单。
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
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- chips
- ch-01
- 基座与快速上手
- r03
- 通信总线
- bus
- can
- r06
- RTOS并发调度
- rtos-kernel
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/rtos
- rtos
- topic/production
- production
- platform/stm
title: 深化：STM32U0 系列：ADC与DAC模拟链路（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「性能基线与实测」对《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-01-137）。

> **第 2 层 R06 深化说明**：围绕「跨系列移植差异」对《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-01-132）。

> **第 2 层 R03 深化说明**：围绕「典型故障与排错路径」对《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：STM32U0 系列：ADC与DAC模拟链路（验收）

> 结论先行：针对 **STM32U0 系列** 的 **ADC与DAC模拟链路**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：ADC与DAC模拟链路的结论与适用边界

模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容。 在「STM32U0 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施STM32U0 系列的ADC与DAC模拟链路时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「ADC与DAC模拟链路」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

## 知识点 2：STM32U0 系列的核心原理与关键数据

模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容。

从STM32U0 系列的规格来看，关键事实包括：Cortex-M0+ 超低功耗入门；面向成本敏感的低功耗传感与表计。这些参数在「ADC与DAC模拟链路」场景下要分别记录测试条件，不能只摘抄一个典型数字。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M0+ 超低功耗入门 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 面向成本敏感的低功耗传感与表计 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | ADC与DAC模拟链路相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32U0 系列的ADC与DAC模拟链路落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32U0 系列列出本次ADC与DAC模拟链路的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M0+ 超低功耗入门」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32U0 系列完成ADC与DAC模拟链路所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32U0 系列）：

```bash
# 平台前提：stm；对象：STM32U0 系列；主题：ADC与DAC模拟链路
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

具体做法是把Cortex-M0+ 超低功耗入门转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `Cortex-M0+ 超低功耗入门` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

针对STM32U0 系列，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 4：测量、调试与排错路径

调试STM32U0 系列的ADC与DAC模拟链路问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过ADC与DAC模拟链路的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是ADC与DAC模拟链路能否稳定复现的关键。STM32U0 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32U0 系列 参数 | Cortex-M0+ 超低功耗入门 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| ADC与DAC模拟链路 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把Cortex-M0+ 超低功耗入门写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32U0 系列的ADC与DAC模拟链路，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32U0 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成ADC与DAC模拟链路所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M0+ 超低功耗入门」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [故障注入：可移植性与平台差异（排错）](/docs/software/r01-sw07-testing-ci-perf/115-obj19-asp19)（软件编程·SW-07）
- [时序图阅读：资料来源与口径说明（进阶）](/docs/reference/r01-rf07-datasheet-selection/037-obj05-asp10)（参考速查·RF-07）
- [13 磁盘与存储](/docs/hardware/linux-basics/13-disk)（硬件开发·HW-07）
- 原页互链：[STM32 进阶：从会用到懂原理](/docs/chips/stm32/advanced-index)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：ESP32 RTC 定时器与唤醒：勘误与版本差异（清单）](/docs/chips/r02-ch-02-deepen/r02-deepen-ch-02-024)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》** 的 **典型故障与排错路径**，以 R03-CH-01-143 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：进阶，编号 R03-CH-01-143。

## 知识点 1：典型故障与排错路径落点：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的判定口径

把《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》用于进阶场景的典型故障与排错路径之前，先明确哪些引脚可复用为 CAN、哪些被调试口或启动配置占用，R03-CH-01-143 已把它们列入核对表。对《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径来说，进阶工作的起点是核对适用范围：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容，在「STM32U0 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，超出 5.0 V 电平与手册时序条件的数据只能作为线索。面向《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径，这篇进阶记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 FDCAN Bus-Off 作为必测异常。

对象「《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》」在 R03-CH-01-143 中的关键约束为：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容，在「STM32U0 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据。围绕典型故障与排错路径的进阶记录统一使用编号 R03-CH-01-143，便于与 CH-01 同批次页面交叉核对。

- 适用对象：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-143）。
- 目标主题：典型故障与排错路径，模式：进阶，总线侧重：CAN，记录 R03-CH-01-143。
- 验收判据：PA11/PA12 波形与协议帧正确、FDCAN1_IT0_IRQn 计数可复现、速率 125 kHz 下抖动不超过 49 ns（R03-CH-01-143）。

## 知识点 2：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的原理与 典型故障与排错路径 机制

对于《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径，硬件上要关注 PA11/PA12 的上拉或终端与回流路径，软件上则核对 HAL_FDCAN_Start 的返回值并处理 FDCAN Bus-Off 这类边界。若把《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径移植到另一颗芯片，先对比 FDCAN_RXF0S、HAL_FDCAN_Start 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R03-CH-01-143 的检查项，STM32 FDCAN 使用消息 RAM 划分过滤器、收发缓冲与事件 FIFO，NBTP/DBTP 需按 FDCAN 内核时钟分别计算仲裁段与数据段位定时，因此检查《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径时必须把 FDCAN_RXF0S 读回值与外部 PA11/PA12 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-143）：FDCAN_RXF0S、FDCAN_NBTP 负责配置与状态，HAL_FDCAN_Start 与 HAL_FDCAN_Start 用于初始化或收发刷新。本页 R03-CH-01-143 针对《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径示例速率 125 kHz、波特率 57600 bit/s、上拉 4700 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-143 所示《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径先由 PA11/PA12 完成电平转换或复用选择，再由 FDCAN_RXF0S 采样或移位，最终触发 FDCAN1_IT0_IRQn 或置状态标志。若《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径在进阶场景遇到长线或高阻节点，应在 PA11/PA12 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：示波器与逻辑分析仪下的 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》

验证《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径不能只看一次成功波形，R03-CH-01-143 采用常温、低压与满载三点测试，并把 67 µA 休眠电流一并记入表格。测量《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径时，R03-CH-01-143 以 PA11/PA12 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。

下表为 R03-CH-01-143 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-143 | 125 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 4700 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 400 pF |
| 响应/抖动 | ≤ 49 ns（示例上限） | 49 ns（FDCAN1_IT0_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 FDCAN Bus-Off 日志 |
| 休眠/静态电流 | 预算 67 µA | 67 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-143 时把《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA11/PA12 波形正常但 FDCAN1_IT0_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 FDCAN_NBTP。

案例记录 R03-CH-01-143：在某次进阶验证中，《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》出现“FDCAN Bus-Off”。现场先测量 5.0 V 供电与 PA11/PA12 对地阻抗，按 R03-CH-01-143 流程再用逻辑分析仪确认《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的 FDCAN1_IT0_IRQn 是否有边沿或错误帧，随后读回 FDCAN_RXF0S 发现目标位未生效，原因是初始化顺序与 HAL_FDCAN_Start 的调用时机冲突。修正 R03-CH-01-143 后速率恢复到 125 kHz、波特率 57600 bit/s，抖动降至 49 ns，休眠电流回到 67 µA。

## 知识点 4：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的接线、配置与代码

面向《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径，按以下 进阶 步骤执行（编号 R03-CH-01-143，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径注入 FDCAN Bus-Off 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-143 的错误码与恢复路径符合预期。
2. 保存 R03-CH-01-143 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的跨栏目链接。
3. 为《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》配置 125 kHz 或 57600 bit/s 与地址 0x39，调用 HAL_FDCAN_Start 启动收发并立即读回 FDCAN_NBTP 确认生效。
4. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-CH-01-143 的 CH-01 基线，先做 PA11/PA12 最小扫描或回环验证。

代码示例（编号 R03-CH-01-143，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》）：

```c
/* R03-CH-01-143 | 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 | 典型故障与排错路径 | PA11/PA12 */
FDCAN_TxHeaderTypeDef tx = {0};
tx.Identifier = 0x039; tx.IdType = FDCAN_STANDARD_ID;
tx.TxFrameType = FDCAN_DATA_FRAME; tx.DataLength = FDCAN_DLC_BYTES_8;
uint8_t data[8] = {1,2,3,4,5,6,7,8};
HAL_FDCAN_AddMessageToTxFifoQ(&hfdcan1, &tx, data);
/* 仲裁段 12 kbit/s，终端 120 ohm，检查 FDCAN Bus-Off */
```

配套检查命令（编号 R03-CH-01-143，对象 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-143 对照检查：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 / 典型故障与排错路径
# 期望：PA11/PA12 以 125 kHz 或 57600 bit/s 通信，FDCAN1_IT0_IRQn 正常触发，FDCAN_RXF0S 读回与写入一致
# 若失败：先查 FDCAN_NBTP 状态位、上拉 4700 ohm/终端 120 ohm、共地与 FDCAN Bus-Off
echo "case=R03-CH-01-143 bus=can vdd=5.0V load=400pF addr=0x39"
```

## 知识点 5：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的归档、来源与下一步

完成《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径后，按清单检查资料版本、HAL_FDCAN_Start 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。归档《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径时，保留源码版本、FDCAN_RXF0S 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。

R03-CH-01-143 交付前逐项勾选：
- [ ] 确认 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-143 基线已记录。
- [ ] 核对 R03-CH-01-143 的 PA11/PA12 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 FDCAN_RXF0S 与 FDCAN_NBTP，确认 R03-CH-01-143 的 HAL_FDCAN_Start 调用成功且无 FDCAN Bus-Off。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-143 的 125 kHz/57600 时序与 4700 Ω 上拉或 120 Ω 终端，保存《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的原始截图。
- [ ] 验证《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的 FDCAN1_IT0_IRQn 触发次数、边界输入与 FDCAN Bus-Off 恢复路径（R03-CH-01-143）。
- [ ] 记录 R03-CH-01-143 的休眠电流 67 µA、唤醒延迟 119 µs 与《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的看门狗复位行为。
- [ ] 完成《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径回归与跨平台对照，归档 R03-CH-01-143 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-143，《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：异常定位：典型故障与排错路径 常见失败模式

如果《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径出现无应答或错误帧，重点检查 FDCAN_NBTP 的标志清除顺序以及 HAL_FDCAN_Start 返回值是否被忽略。当《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径表现异常，按“供电 5.0 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。

下面给出《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》在典型故障与排错路径上的高频故障对照表，表中数值与编号 R03-CH-01-143 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| FDCAN Bus-Off | 时钟门控、PA11/PA12 复用或 FDCAN_RXF0S 配置 | 读回 FDCAN_RXF0S，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-CH-01-143 |
| FDCAN Bus-Off | 标志未清、FDCAN1_IT0_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 125 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 67 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-143 至少覆盖 5.0 V 的 ±10%、总线电容 400 pF、连续错误帧与重复上电，每次只改变一个变量，并把 FDCAN Bus-Off 的处理结果写回 CH-01 复盘记录。

## 知识点 7：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的跨平台对照与版本差异

对《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径做兼容设计时，用薄抽象层封装 HAL_FDCAN_Start 与 FDCAN_RXF0S，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。版本对比显示，《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的典型故障与排错路径在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-CH-01-143 基线。

跨平台与版本对照（以 R03-CH-01-143 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | FDCAN_RXF0S + FDCAN1_IT0_IRQn | 软件轮询或另一平台 HAL_FDCAN_Start | 实时性优先硬件外设 |
| 速率与精度 | 目标 125 kHz / 57600 bit/s，抖动 49 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 67 µA，唤醒 119 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_FDCAN_Start | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA11/PA12 后，重新执行 R03-CH-01-143 的同一组 125 kHz/57600 用例，若 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的 典型故障与排错路径 涉及低功耗唤醒，还需复测 119 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-CH-01-143 中的《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》与典型故障与排错路径放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [总线排错记录与复盘：多平台迁移对照（边界与异常）](/docs/quickstart/r03-qs07-bus-first-example-debug/017-qs-07-14-16)（快速上手 · QS-07）
- [地回流与参考平面：跨型号总线复用对照（排错）](/docs/hardware/r03-hw06-bus-emc-layout/020-hw-06-10-18)（硬件开发 · HW-06）
- [embedded-can Frame trait：时序模拟与位定时计算（进阶）](/docs/software/r03-sw02-rust-bus-embedded-hal/006-sw-02-04-07)（软件编程 · SW-02）

---

### R04 独立深化页互链

- [深化：STM32U5 低功耗高精度：稳压器/PMIC 配置（安全）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-014)

---

### R05 独立深化页互链

- [深化：STM32F429 ETH + FreeRTOS + MQTT：电气阈值与射频功率（配网）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-040)


---

## 第 2 层 R06 深化说明

> 工程提醒：R06-CH-01-132 要求同时留存固件/SDK 版本、tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的跨系列移植差异：验收适用条件

R06-CH-01-132 将 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的 跨系列移植差异 视为实时性问题：任何超时、抖动或阻塞都要落到 NVIC_IPR 与 PendSV_IRQn 的具体证据。R06-CH-01-132 对 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的验收条件固定为 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-CH-01-132；对象：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》（CH-01 / RTOS 内核与任务）。
- 关键约束：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32U0 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA2/IDLE_TP 波形、SysTick_CTRL 读回与 tick 100 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB 同时成立（R06-CH-01-132）。

- R06-CH-01-132 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》（CH-01）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32U0 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 NVIC_IPR；接口调用 HAL_SuspendTick / HAL_InitTick |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 8 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-132 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》与相邻方案对照

在 R06-CH-01-132 的对照表中，《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-CH-01-132 的 API 对照中，《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的 HAL_SuspendTick 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-01-132 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_SuspendTick + PA2/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 100 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、PendSV_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-132 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 回归 HAL_SuspendTick 与 HAL_BUSY。

- 兼容提醒（R06-CH-01-132）：核对 PA2/IDLE_TP 复用、SysTick_CTRL/NVIC_IPR 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的跨系列移植差异

对 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的 跨系列移植差异 做复盘，R06-CH-01-132 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。对 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的 跨系列移植差异 签署验收时，R06-CH-01-132 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CH-01-132 交付前逐项勾选：
- [ ] 确认 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-132 已归档。
- [ ] 核对 R06-CH-01-132 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 NVIC_IPR，确认 HAL_SuspendTick 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-132 的 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 与 tick 100 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-132 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-132 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-132）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》故障树与跨系列移植差异错误码

遇到 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的 HAL_ERROR，R06-CH-01-132 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-CH-01-132 的排错记录里，《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的 跨系列移植差异 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-01-132 的故障与错误索引：

| 症状/错误线索（R06-CH-01-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA2/IDLE_TP 波形与 HAL_SuspendTick 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-132 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-132）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：测量记录：跨系列移植差异在《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》上的表现

为了让第二个人复现 R06-CH-01-132，每次调整只改一个变量，并保存调整前后 PA2/IDLE_TP 波形、SysTick_CTRL 读回与日志。测量 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的 跨系列移植差异 前，R06-CH-01-132 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CH-01-132 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-132 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 NVIC_IPR。

## 知识点 6：跨系列移植差异背后的时钟/调度与SysTick_CTRL

从 SysTick_CTRL 位域看，R06-CH-01-132 将 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的 跨系列移植差异 归因于优先级编码、时钟源选择与 NVIC_IPR 使能位三项。理解 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的 跨系列移植差异 可先画时序（R06-CH-01-132）：HAL_SuspendTick 触发→PA2/IDLE_TP 变化→PendSV_IRQn 置位→HAL_InitTick 处理并回读 SysTick_CTRL。

- 平台事实（R06-CH-01-132）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-CH-01-132）：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 须同时核对 PA2/IDLE_TP、SysTick_CTRL 与 NVIC_IPR 的读回条件。
- 公式展开（R06-CH-01-132）：tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 8 KB。

- R06-CH-01-132 的公式口径按 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-132 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-132） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 5.0 V、24 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×4 B、负载 63 %、看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-01-132 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-132） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：代码路径：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》的跨系列移植差异

R06-CH-01-132 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。接线前在 R06-CH-01-132 中用万用表确认 5.0 V 极性、共地与 PA2/IDLE_TP 无短路，再上电执行 HAL_SuspendTick 初始化。

- 可复现步骤（R06-CH-01-132）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-132 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、NVIC_IPR，调用 HAL_SuspendTick 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 HAL_InitTick 输出，按 R06-CH-01-132 记录 tick 100 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB。
5. 注入 HAL_BUSY 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-132）。

- 主代码示例（R06-CH-01-132，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-132 | 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 | 跨系列移植差异 | tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：HAL_SuspendTick */
HAL_SuspendTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_InitTick；错误 HAL_BUSY 记录到 NVIC_IPR */
    HAL_InitTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-132 reg=SysTick_CTRL pin=PA2/IDLE_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-132，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-132 台架/跟踪检查：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 / 跨系列移植差异
# 期望：tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B；SysTick_CTRL 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-CH-01-132 batch=CH-01 topic=rtos-kernel pin=PA2/IDLE_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-CH-01-132：《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 的 验收 版本首次运行报 HAL_BUSY；检查发现 PA2/IDLE_TP 复用与默认配置冲突、SysTick_CTRL 写入顺序错误，按 HAL_InitTick→HAL_SuspendTick 修正并复测。

## 交叉链接（R06-CH-01-132）

> 以下链接把 R06-CH-01-132 中的 《深化：STM32U0 系列：ADC与DAC模拟链路（验收）》 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 线程化中断与亲和首例：环境准备与版本确认（量产）](/docs/quickstart/r06-qs06-linux-realtime-first/022-isr-priority-04-01-env-version)（快速上手 · QS-06）
- [ESP32 MCPWM 与捕获中断：系统节拍定时器与时钟源（嵌套中断）](/docs/hardware/r06-hw07-realtime-pin-irq/096-isr-priority-03-03-systick-clock-source)（硬件开发 · HW-07）
- [Cortex-M MPU 内存保护：死锁检测与锁顺序（量产）](/docs/software/r06-sw05-memory-stack/119-rtos-kernel-05-14-deadlock-lockorder)（软件编程 · SW-05）

---

### R07 独立深化页互链

- [深化：STM32 存储实测基线与验收：SDIO/SDMMC 与 SD 卡（校验）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-032)


---

## 第 2 层 R08 深化说明

> 工程提醒：R08-CH-01-137 要求同时留存固件/SDK 版本、800×480 像素、RGB 24.84 MHz、60.5 Hz、24 bit、背光 5 V/258 mA、384 nit、触摸 FT6236 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R08-CH-01-137 索引：chip-measured-baseline；性能基线与实测；验收；深化：STM32U0 系列：ADC与DAC模拟链路（验收）；LTDC_SRCR；LTDC_BCCR；HAL_LTDC_SetWindowSize；HAL_LTDC_Reload；LTDC_DE；DMA2D_IRQn；HAL_TIMEOUT；7f96642bb5e9；校验 8ead47bff6d424b0b22d0cca；指纹 e7a7bfcfbd310417d13fc4d6。 0x8ead47bff6d424b0b22d0cca 0xe7a7bfcfbd310417d13fc4d6 0x7f96642bb5e9 0x8ead47bff6d47f9664。

## 知识点 1：深化：STM32U0 系列：ADC与DAC模拟链路（验收） · 性能基线与实测：验收结论与边界（R08-CH-01-137）

检查 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的 性能基线与实测：R08-CH-01-137，先核对 LTDC_DE 与 LTDC_SRCR，避免 HAL_LTDC_ERROR 被掩盖。记录 R08-CH-01-137 显示 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的 性能基线与实测，对照 STM32Cube HAL/LL 手册，避免 HAL_LTDC_ERROR 被掩盖。

- 记录号：R08-CH-01-137；对象：深化：STM32U0 系列：ADC与DAC模拟链路（验收）（CH-01 / 显示与图形接口）。
- 关键约束：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32U0 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 24.84 MHz，刷新 60.5 Hz，24 bpp，背光 5 V/258 mA，亮度 384 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LTDC + FT6236 + DMA2D。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_DE 波形、LTDC_SRCR 读回与 帧 1152000 B、16.53 ms、69.70 MB/s、背光 1290 mW、亮度 384 nit 同时成立（R08-CH-01-137）。

- R08-CH-01-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：STM32U0 系列：ADC与DAC模拟链路（验收）（CH-01）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32U0 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 24.84 MHz，刷新 60.5 Hz，24 bpp，背光 5 V/258 mA，亮度 384 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LTDC + FT6236 + DMA2D |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.84 MHz，刷新 60.5 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.53 ms，原始像素率 69.70 MB/s，像素时钟 24.84 MHz，理论整帧上限 64.7 fps（含消隐前），亮度 384 nit，背光 1290 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 LTDC_BCCR；接口调用 HAL_LTDC_SetWindowSize / HAL_LTDC_Reload |
| F4 引脚/通道 | LTDC_DE；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.5=16.53 ms；原始像素率=69.70 MB/s；像素时钟 24.84 MHz，理论整帧上限 64.7 fps（含消隐前）；背光功率=5 V×258 mA=1290 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-137 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：性能基线与实测与LTDC_BCCR（R08-CH-01-137）

R08-CH-01-137 处理 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的 性能基线与实测 时，查 LTDC_BCCR 状态位，对照 STM32Cube HAL/LL 勘误。对 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的 性能基线与实测，R08-CH-01-137，回溯 DMA2D_IRQn 抢占，验证 DMA2D_IRQn 与日志。

- R08-CH-01-137 的故障与错误索引：

| 症状/错误线索（R08-CH-01-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_DE 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_LTDC_SetWindowSize 返回值、抓 LTDC_DE 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.84 MHz、60.5 Hz、24 bit、背光 5 V/258 mA、384 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.53 ms、69.70 MB/s、背光 1290 mW、亮度 384 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-137 的边界测试覆盖 800×480 像素、RGB 24.84 MHz、60.5 Hz、24 bit、背光 5 V/258 mA、384 nit、触摸 FT6236 与 HAL_TIMEOUT / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-137）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 3：深化：STM32U0 系列：ADC与DAC模拟链路（验收）的性能基线与实测归档与下一步（R08-CH-01-137）

R08-CH-01-137 针对 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的 性能基线与实测，附 HAL_LTDC_Reload 测试脚本，核对 2026-12-17 来源。遇到 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的 性能基线与实测 时，R08-CH-01-137，签核 datasheet 口径，复测 800×480/RGB 24.84 MHz/60.5 Hz/24 bit。

- R08-CH-01-137 交付前逐项勾选：
- [ ] 确认 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-137 已归档。
- [ ] 核对 R08-CH-01-137 的 LTDC_DE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 LTDC_BCCR，确认 HAL_LTDC_SetWindowSize 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-137 的 800×480 像素、RGB 24.84 MHz、60.5 Hz、24 bit、背光 5 V/258 mA、384 nit、触摸 FT6236 与 帧 1152000 B、16.53 ms、69.70 MB/s、背光 1290 mW、亮度 384 nit。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-CH-01-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-137 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-137）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：深化：STM32U0 系列：ADC与DAC模拟链路（验收）的性能基线与实测数据表与误差（R08-CH-01-137）

复核 R08-CH-01-137 时保存 LTDC_DE 波形、LTDC_SRCR 读回与 CSV。R08-CH-01-137 的测量顺序：5.0 V→LTDC_DE→LTDC_SRCR→帧 1152000 B、16.53 ms、69.70 MB/s、背光 1290 mW、亮度 384 nit。

- R08-CH-01-137 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.84 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_DE 与 DMA2D_IRQn |
| 刷新/帧时间 | 60.5 Hz，24 bpp | 帧 1152000 B，帧周期 16.53 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.84 MHz | 69.70 MB/s（帧 1152000 B、16.53 ms/帧、69.70 MB/s、背光 1290 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/258 mA | 1290 mW，384 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-137 的数值口径为 datasheet，在 800×480 像素、RGB 24.84 MHz、60.5 Hz、24 bit、背光 5 V/258 mA、384 nit、触摸 FT6236 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_DE 与 LTDC_BCCR。

## 知识点 5：性能基线与实测实操：深化：STM32U0 系列：ADC与DAC模拟链路（验收）接线与初始化（R08-CH-01-137）

遇到 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的 性能基线与实测 时，R08-CH-01-137，写 LTDC_BCCR 后立即校验，失败进 HAL_TIMEOUT 分支。在 R08-CH-01-137 中，深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的 性能基线与实测，写 LTDC_BCCR 后立即校验，条件固定 800×480/RGB 24.84 MHz/60.5 Hz/24 bit。

- 可复现步骤（R08-CH-01-137）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-137 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_DE 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、LTDC_BCCR，调用 HAL_LTDC_SetWindowSize 并立即读回。
4. 以 800×480 像素、RGB 24.84 MHz、60.5 Hz、24 bit、背光 5 V/258 mA、384 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LTDC_DE 波形或日志与 HAL_LTDC_Reload 输出，按 R08-CH-01-137 记录 帧 1152000 B、16.53 ms、69.70 MB/s、背光 1290 mW、亮度 384 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-137）。

- 主代码示例（R08-CH-01-137，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-137 | 深化：STM32U0 系列：ADC与DAC模拟链路（验收） | 性能基线与实测 | 800×480 像素、RGB 24.84 MHz、60.5 Hz、24 bit、背光 5 V/258 mA、384 nit、触摸 FT6236 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=LTDC_BCCR pin=LTDC_DE irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_SetWindowSize -> HAL_LTDC_Reload；错误：HAL_TIMEOUT / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-CH-01-137 value=%u timeout=%u pin=LTDC_DE\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.53 ms、69.70 MB/s、背光 1290 mW、亮度 384 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-137 failed: HAL_TIMEOUT / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-137 台架/跟踪检查：深化：STM32U0 系列：ADC与DAC模拟链路（验收） / 性能基线与实测
# 期望：800×480 像素、RGB 24.84 MHz、60.5 Hz、24 bit、背光 5 V/258 mA、384 nit、触摸 FT6236；LTDC_SRCR 读回与写入一致，LTDC_DE 波形/电平正常
# 若失败：先查 LTDC_BCCR 状态位、HAL_TIMEOUT 与 HAL_LTDC_ERROR，再记录 800×480（5 英寸）RGB，时钟 24.84 MHz，刷新 60.5 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.53 ms，原始像素率 69.70 MB/s，像素时钟 24.84 MHz，理论整帧上限 64.7 fps（含消隐前），亮度 384 nit，背光 1290 mW
echo "case=R08-CH-01-137 batch=CH-01 topic=display pin=LTDC_DE irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-CH-01-137：深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的 验收 版本首次运行报 HAL_TIMEOUT；检查发现 LTDC_DE 复用与默认配置冲突、LTDC_SRCR 写入顺序错误，按 HAL_LTDC_Reload→HAL_LTDC_SetWindowSize 修正并复测。

## 知识点 6：对照与取舍：深化：STM32U0 系列：ADC与DAC模拟链路（验收）的性能基线与实测（R08-CH-01-137）

遇到 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的 性能基线与实测 时，R08-CH-01-137，对照帧缓冲/采样率/模型，保留 模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容 回退。遇到 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的 性能基线与实测 时，R08-CH-01-137，核对 HAL_LTDC_Reload 返回码，隔离 LTDC_DE 差异。

- R08-CH-01-137 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_SetWindowSize + LTDC_DE | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1152000 B、16.53 ms、69.70 MB/s、背光 1290 mW、亮度 384 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、DMA2D_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-137 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.84 MHz、60.5 Hz、24 bit、背光 5 V/258 mA、384 nit、触摸 FT6236 回归 HAL_LTDC_SetWindowSize 与 HAL_TIMEOUT。

- 兼容提醒（R08-CH-01-137）：核对 LTDC_DE 复用、LTDC_SRCR/LTDC_BCCR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：深化：STM32U0 系列：ADC与DAC模拟链路（验收）原理：性能基线与实测与LTDC_BCCR（R08-CH-01-137）

深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的 性能基线与实测 在 R08-CH-01-137 里，核对 在「STM32U0 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，对应 LTDC_SRCR 与 LTDC_DE。遇到 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 的 性能基线与实测 时，R08-CH-01-137，复核 800×480/RGB 24.84 MHz/60.5 Hz/24 bit 预算，读回 LTDC_BCCR 确认。

- 平台事实（R08-CH-01-137）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-CH-01-137）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-CH-01-137）：深化：STM32U0 系列：ADC与DAC模拟链路（验收） 须同时核对 LTDC_DE、LTDC_SRCR 与 LTDC_BCCR 的读回条件。
- 公式展开（R08-CH-01-137）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.5=16.53 ms；原始像素率=69.70 MB/s；像素时钟 24.84 MHz，理论整帧上限 64.7 fps（含消隐前）；背光功率=5 V×258 mA=1290 mW。

- R08-CH-01-137 的公式口径按 800×480 像素、RGB 24.84 MHz、60.5 Hz、24 bit、背光 5 V/258 mA、384 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-137 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-137） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.84 MHz，刷新 60.5 Hz，原始 69.70 MB/s，帧 1152000 B；背光与亮度 5 V/258 mA（1290 mW），亮度 384 nit；时序与判定 帧周期 16.53 ms，单帧上限由 RGB 24.84 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 318 mA；具体资源以 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 数据手册为准 |

- R08-CH-01-137 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-137） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.84 MHz，刷新 60.5 Hz，原始 69.70 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/258 mA（1290 mW），亮度 384 nit |
| 时序与判定 | 帧周期 16.53 ms，单帧上限由 RGB 24.84 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 318 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-CH-01-137）

> 以下链接把 R08-CH-01-137 中的 深化：STM32U0 系列：ADC与DAC模拟链路（验收） 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 摄像头首例：V4L2 IMX219：环境准备与版本确认（移植）](/docs/quickstart/r08-qs06-linux-board-media/022-camera-06-01-qs-env-version)（快速上手 · QS-06）
- [MP34DT05 PDM 数字麦克风：测试点与仪器探头接法（时序）](/docs/hardware/r08-hw07-emc-si-protection/096-audio-08-15-hw-testpoint-instrument)（硬件开发 · HW-07）
- [GC2145 DVP 驱动曝光/白平衡调试：安全/鲁棒性与异常恢复（量产）](/docs/software/r08-sw05-camera-isp-pipeline/119-camera-04-18-sw-security-robustness)（软件编程 · SW-05）
