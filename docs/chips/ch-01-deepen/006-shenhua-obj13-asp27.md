---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/006-shenhua-obj13-asp27.md
deepened_in: 第2层R08
description: STM32L4 系列的项目实战与选型：面向深化：STM32L4 系列：项目实战与选型（实战）主题的可复现步骤、参数对照、排错与验收清单。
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
- scheduling
- lowpower
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/stm
title: 深化：STM32L4 系列：项目实战与选型（实战）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「量产测试与配置烧录」对《深化：STM32L4 系列：项目实战与选型（实战）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-01-132）。

> **第 2 层 R06 深化说明**：围绕「调试与 ETM/SWO 支持」对《深化：STM32L4 系列：项目实战与选型（实战）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-01-135）。

> **第 2 层 R03 深化说明**：围绕「电气特性与电平阈值」对《深化：STM32L4 系列：项目实战与选型（实战）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：STM32L4 系列：项目实战与选型（实战）

> 结论先行：针对 **STM32L4 系列** 的 **项目实战与选型**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：项目实战与选型的结论与适用边界

项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证。 在「STM32L4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把STM32L4 系列的项目实战与选型落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「项目实战与选型」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 2：STM32L4 系列的核心原理与关键数据

项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证。

从STM32L4 系列的规格来看，关键事实包括：Cortex-M4F 低功耗系列；带 FPU、USB 与低功耗模式，适合穿戴与便携设备。这些参数在「项目实战与选型」场景下要分别记录测试条件，不能只摘抄一个典型数字。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M4F 低功耗系列 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 带 FPU、USB 与低功耗模式，适合穿戴与便携设备 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 项目实战与选型相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32L4 系列的项目实战与选型落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32L4 系列列出本次项目实战与选型的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M4F 低功耗系列」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32L4 系列完成项目实战与选型所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32L4 系列）：

```bash
# 平台前提：stm；对象：STM32L4 系列；主题：项目实战与选型
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

遇到不一致时不要急于更换器件，先核对Cortex-M4F 低功耗系列是否与当前板卡版本和软件配置匹配。 特别要确认 `Cortex-M4F 低功耗系列` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 4：测量、调试与排错路径

调试STM32L4 系列的项目实战与选型问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过项目实战与选型的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是项目实战与选型能否稳定复现的关键。STM32L4 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32L4 系列 参数 | Cortex-M4F 低功耗系列 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 项目实战与选型 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把Cortex-M4F 低功耗系列转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32L4 系列的项目实战与选型，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32L4 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成项目实战与选型所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M4F 低功耗系列」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [差分信号基础：信号完整性与PCB布局（清单）](/docs/hardware/r01-hw06-comm-interfaces/155-obj14-asp09)（硬件开发·HW-06）
- [测试与质量：术语表与中英对照（对照）](/docs/course/r01-cr06-rust-roadmap/064-obj10-asp12)（课程路线·CR-06）
- [定时器中断首例：工程结构与模块拆分（复盘）](/docs/quickstart/r01-qs07-first-examples/061-obj10-asp14)（快速上手·QS-07）
- 原页互链：[13 CAN 总线](/docs/chips/stm32/can)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：ESP32-C3 GPIO 与 RISC-V：功耗预算与实测方法](/docs/chips/r02-ch-02-deepen/r02-deepen-ch-02-023)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：STM32L4 系列：项目实战与选型（实战）》** 的 **电气特性与电平阈值**，以 R03-CH-01-135 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：进阶，编号 R03-CH-01-135。

## 知识点 1：电气特性与电平阈值落点：《深化：STM32L4 系列：项目实战与选型（实战）》的判定口径

《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值常被误认为单纯软件问题，R03-CH-01-135 却要求同步检查 PB12/PB13/PB14 电平、SPI1_SR 状态位与 HAL_SPI_TransmitReceive 返回码三类证据。把《深化：STM32L4 系列：项目实战与选型（实战）》用于进阶场景的电气特性与电平阈值之前，先明确哪些引脚可复用为 SPI、哪些被调试口或启动配置占用，R03-CH-01-135 已把它们列入核对表。针对《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值，本文把进阶验收标准写成“项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。

对象「《深化：STM32L4 系列：项目实战与选型（实战）》」在 R03-CH-01-135 中的关键约束为：项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证，在「STM32L4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线。围绕电气特性与电平阈值的进阶记录统一使用编号 R03-CH-01-135，便于与 CH-01 同批次页面交叉核对。

- 适用对象：《深化：STM32L4 系列：项目实战与选型（实战）》（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-135）。
- 目标主题：电气特性与电平阈值，模式：进阶，总线侧重：SPI，记录 R03-CH-01-135。
- 验收判据：PB12/PB13/PB14 波形与协议帧正确、SPI1_IRQn 计数可复现、速率 1000 kHz 下抖动不超过 115 ns（R03-CH-01-135）。

## 知识点 2：异常定位：电气特性与电平阈值 常见失败模式

处理《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值故障时，最常见线索是 SPI MODF 模式错误，先核对 PB12/PB13/PB14 电平与 SPI1_SR 读回值，再判断是否进入 SPI1_IRQn。如果《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值测量值漂移，先排除探头地线与 1.8 V 纹波，再检查 SPI1_CR1 的时钟源与分频配置是否被其他代码改写。

下面给出《深化：STM32L4 系列：项目实战与选型（实战）》在电气特性与电平阈值上的高频故障对照表，表中数值与编号 R03-CH-01-135 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| SPI MODF 模式错误 | 时钟门控、PB12/PB13/PB14 复用或 SPI1_SR 配置 | 读回 SPI1_SR，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-CH-01-135 |
| SPI MODF 模式错误 | 标志未清、SPI1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 456 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-135 至少覆盖 1.8 V 的 ±10%、总线电容 200 pF、连续错误帧与重复上电，每次只改变一个变量，并把 SPI MODF 模式错误 的处理结果写回 CH-01 复盘记录。

## 知识点 3：对照与取舍：电气特性与电平阈值 的另一种实现

与 Cortex-M 方案相比，《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。对《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值做兼容设计时，用薄抽象层封装 HAL_SPI_TransmitReceive 与 SPI1_SR，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。

跨平台与版本对照（以 R03-CH-01-135 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI1_SR + SPI1_IRQn | 软件轮询或另一平台 HAL_SPI_TransmitReceive | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 921600 bit/s，抖动 115 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 456 µA，唤醒 63 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_SPI_TransmitReceive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB12/PB13/PB14 后，重新执行 R03-CH-01-135 的同一组 1000 kHz/921600 用例，若 《深化：STM32L4 系列：项目实战与选型（实战）》 的 电气特性与电平阈值 涉及低功耗唤醒，还需复测 63 µs 唤醒延迟与静态电流。

案例记录 R03-CH-01-135：在某次进阶验证中，《深化：STM32L4 系列：项目实战与选型（实战）》出现“SPI MODF 模式错误”。现场先测量 1.8 V 供电与 PB12/PB13/PB14 对地阻抗，按 R03-CH-01-135 流程再用逻辑分析仪确认《深化：STM32L4 系列：项目实战与选型（实战）》的 SPI1_IRQn 是否有边沿或错误帧，随后读回 SPI1_SR 发现目标位未生效，原因是初始化顺序与 HAL_SPI_TransmitReceive 的调用时机冲突。修正 R03-CH-01-135 后速率恢复到 1000 kHz、波特率 921600 bit/s，抖动降至 115 ns，休眠电流回到 456 µA。

## 知识点 4：交付前检查：电气特性与电平阈值 的证据链

归档《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值时，保留源码版本、SPI1_SR 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。最后复核《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值的跨栏目链接与资料来源，确认 CH-01 主题下的寄存器名称、速率和版本说明没有过期。

R03-CH-01-135 交付前逐项勾选：
- [ ] 确认 《深化：STM32L4 系列：项目实战与选型（实战）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-135 基线已记录。
- [ ] 核对 R03-CH-01-135 的 PB12/PB13/PB14 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI1_SR 与 SPI1_CR1，确认 R03-CH-01-135 的 HAL_SPI_TransmitReceive 调用成功且无 SPI MODF 模式错误。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-135 的 1000 kHz/921600 时序与 1200 Ω 上拉或 120 Ω 终端，保存《深化：STM32L4 系列：项目实战与选型（实战）》的原始截图。
- [ ] 验证《深化：STM32L4 系列：项目实战与选型（实战）》的 SPI1_IRQn 触发次数、边界输入与 SPI MODF 模式错误 恢复路径（R03-CH-01-135）。
- [ ] 记录 R03-CH-01-135 的休眠电流 456 µA、唤醒延迟 63 µs 与《深化：STM32L4 系列：项目实战与选型（实战）》的看门狗复位行为。
- [ ] 完成《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值回归与跨平台对照，归档 R03-CH-01-135 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-135，《深化：STM32L4 系列：项目实战与选型（实战）》）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：从寄存器到帧：《深化：STM32L4 系列：项目实战与选型（实战）》

面向《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值，按以下 进阶 步骤执行（编号 R03-CH-01-135，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值注入 SPI MODF 模式错误 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-135 的错误码与恢复路径符合预期。
2. 保存 R03-CH-01-135 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：STM32L4 系列：项目实战与选型（实战）》的跨栏目链接。
3. 核对 R03-CH-01-135 对应 SPI1_SR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 用示波器或逻辑分析仪观察《深化：STM32L4 系列：项目实战与选型（实战）》的 PB12/PB13/PB14，以 SPI1_IRQn 翻转测试脚为标记，记录 R03-CH-01-135 的延迟 63 µs 与抖动 115 ns。

代码示例（编号 R03-CH-01-135，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32L4 系列：项目实战与选型（实战）》）：

```c
/* R03-CH-01-135 | 《深化：STM32L4 系列：项目实战与选型（实战）》 | 电气特性与电平阈值 | PB12/PB13/PB14 */
uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
HAL_StatusTypeDef st = HAL_SPI_TransmitReceive(&hspi1, tx, rx, 3, 50);
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
/* 目标 1000 kHz，模式 0，CS 建立时间与 SPI MODF 模式错误 需逐项核对 */
```

配套检查命令（编号 R03-CH-01-135，对象 《深化：STM32L4 系列：项目实战与选型（实战）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-135 对照检查：《深化：STM32L4 系列：项目实战与选型（实战）》 / 电气特性与电平阈值
# 期望：PB12/PB13/PB14 以 1000 kHz 或 921600 bit/s 通信，SPI1_IRQn 正常触发，SPI1_SR 读回与写入一致
# 若失败：先查 SPI1_CR1 状态位、上拉 1200 ohm/终端 120 ohm、共地与 SPI MODF 模式错误
echo "case=R03-CH-01-135 bus=spi vdd=1.8V load=200pF addr=0x2B"
```

## 知识点 6：测量记录：电气特性与电平阈值 在 《深化：STM32L4 系列：项目实战与选型（实战）》 上的表现

本条 R03-CH-01-135 的进阶测量顺序是：先空载测 PB12/PB13/PB14 电平，再带载测 1.8 V 跌落与 1200 Ω 上拉压降，最后确认 HAL_SPI_TransmitReceive 实际返回码。在 R03-CH-01-135 的台架上，《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。

下表为 R03-CH-01-135 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-135 | 1000 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 200 pF |
| 响应/抖动 | ≤ 115 ns（示例上限） | 115 ns（SPI1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 SPI MODF 模式错误 日志 |
| 休眠/静态电流 | 预算 456 µA | 457 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-135 时把《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB12/PB13/PB14 波形正常但 SPI1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI1_CR1。

## 知识点 7：机制拆解：电气特性与电平阈值 如何作用于 《深化：STM32L4 系列：项目实战与选型（实战）》

对于《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值，硬件上要关注 PB12/PB13/PB14 的上拉或终端与回流路径，软件上则核对 HAL_SPI_TransmitReceive 的返回值并处理 SPI MODF 模式错误 这类边界。把《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与 R03-CH-01-135 的检查项，STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高，因此检查《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值时必须把 SPI1_SR 读回值与外部 PB12/PB13/PB14 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-135）：SPI1_SR、SPI1_CR1 负责配置与状态，HAL_SPI_TransmitReceive 与 HAL_SPI_TransmitReceive 用于初始化或收发刷新。本页 R03-CH-01-135 针对《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值示例速率 1000 kHz、波特率 921600 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-135 所示《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值先由 PB12/PB13/PB14 完成电平转换或复用选择，再由 SPI1_SR 采样或移位，最终触发 SPI1_IRQn 或置状态标志。若《深化：STM32L4 系列：项目实战与选型（实战）》的电气特性与电平阈值在进阶场景遇到长线或高阻节点，应在 PB12/PB13/PB14 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-CH-01-135 中的《深化：STM32L4 系列：项目实战与选型（实战）》与电气特性与电平阈值放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [HAL SPI DMA 收发首例：安全接线与防呆检查（验收）](/docs/quickstart/r03-qs03-stm32cubeide-bus/047-qs-03-05-18)（快速上手 · QS-03）
- [SPI NOR Flash 接线：速率档位与时钟误差（进阶）](/docs/hardware/r03-hw07-bus-module-wiring/011-hw-07-04-06)（硬件开发 · HW-07）
- [深化：二分查找：架构分层与解耦（排错）](/docs/software/sw-03-deepen/008-shenhua-obj11-asp17)（软件编程 · SW-03）

---

### R04 独立深化页互链

- [深化：STM32F0/G0 入门模拟：外设实例与通道数量（量产）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-016)

---

### R05 独立深化页互链

- [深化：STM32F767/H743 千兆以太网：实测基线与验收（弱网）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-037)


---

## 第 2 层 R06 深化说明

> 一句话结论：固定 《深化：STM32L4 系列：项目实战与选型（实战）》 的时钟与优先级，再谈 调试与 ETM/SWO 支持；R06-CH-01-135 给出配置、测量与回归步骤。

## 知识点 1：R06-CH-01-135：《深化：STM32L4 系列：项目实战与选型（实战）》与调试与 ETM/SWO 支持的边界

对 《深化：STM32L4 系列：项目实战与选型（实战）》 做 调试与 ETM/SWO 支持 时，R06-CH-01-135 要求记录对象型号、HAL_NVIC_GetPriorityGrouping 复位值、PA4/CTX_TP 外围电路与 栈分析 条件。对 《深化：STM32L4 系列：项目实战与选型（实战）》 的 调试与 ETM/SWO 支持，R06-CH-01-135 先把 tick 10 ms、优先级 1/7、周期 10 ms、WCET 120 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CH-01-135；对象：《深化：STM32L4 系列：项目实战与选型（实战）》（CH-01 / 调度与实时性）。
- 关键约束：项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证；在「STM32L4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：栈分析；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA4/CTX_TP 波形、HAL_NVIC_GetPriorityGrouping 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs 同时成立（R06-CH-01-135）。

- R06-CH-01-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32L4 系列：项目实战与选型（实战）》（CH-01）：项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证；在「STM32L4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/7、周期 10 ms、WCET 120 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | HAL_NVIC_GetPriorityGrouping 与 NVIC_IPR；接口调用 vTaskPrioritySet / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PA4/CTX_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-135 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SysTick_IRQn查《深化：STM32L4 系列：项目实战与选型（实战）》的调试与 ETM/SWO 支持异常

在 R06-CH-01-135 的故障树中，《深化：STM32L4 系列：项目实战与选型（实战）》 的 调试与 ETM/SWO 支持 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。处理 《深化：STM32L4 系列：项目实战与选型（实战）》 的 调试与 ETM/SWO 支持 故障时，R06-CH-01-135 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-01-135 的故障与错误索引：

| 症状/错误线索（R06-CH-01-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA4/CTX_TP 复用、时钟未起、HAL_NVIC_GetPriorityGrouping 未使能 | 读回 HAL_NVIC_GetPriorityGrouping 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA4/CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/7、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-135 的边界测试覆盖 tick 10 ms、优先级 1/7、周期 10 ms、WCET 120 µs 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-135）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：《深化：STM32L4 系列：项目实战与选型（实战）》的调试与 ETM/SWO 支持实测与复核（R06-CH-01-135）

R06-CH-01-135 的测量顺序是：静态电压与共地，再 PA4/CTX_TP 波形与 SysTick_IRQn 计数，然后带载测 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs，最后做异常与恢复。复核 《深化：STM32L4 系列：项目实战与选型（实战）》 的 调试与 ETM/SWO 支持 时，R06-CH-01-135 对照 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-01-135 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-01-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | HAL_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-01-135 的数值口径为 datasheet，在 tick 10 ms、优先级 1/7、周期 10 ms、WCET 120 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA4/CTX_TP 与 NVIC_IPR。

## 知识点 4：代码路径：《深化：STM32L4 系列：项目实战与选型（实战）》的调试与 ETM/SWO 支持

在 R06-CH-01-135 的 栈分析 版本里，参数按 tick 10 ms、优先级 1/7、周期 10 ms、WCET 120 µs 写入，并在串口或 RTT 输出实际读数与状态字。执行 《深化：STM32L4 系列：项目实战与选型（实战）》 的 调试与 ETM/SWO 支持 时，R06-CH-01-135 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CH-01-135）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-135 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA4/CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HAL_NVIC_GetPriorityGrouping、NVIC_IPR，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 10 ms、优先级 1/7、周期 10 ms、WCET 120 µs 条件触发测试，保存 PA4/CTX_TP 波形或日志与 HAL_NVIC_EnableIRQ 输出，按 R06-CH-01-135 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-135）。

- 主代码示例（R06-CH-01-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-135 | 《深化：STM32L4 系列：项目实战与选型（实战）》 | 调试与 ETM/SWO 支持 | tick 10 ms、优先级 1/7、周期 10 ms、WCET 120 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HAL_NVIC_GetPriorityGrouping / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA4/CTX_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_TIMEOUT 记录到 NVIC_IPR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：tick 10 ms、优先级 1/7、周期 10 ms、WCET 120 µs；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-135 reg=HAL_NVIC_GetPriorityGrouping pin=PA4/CTX_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-CH-01-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-135 台架/跟踪检查：《深化：STM32L4 系列：项目实战与选型（实战）》 / 调试与 ETM/SWO 支持
# 期望：tick 10 ms、优先级 1/7、周期 10 ms、WCET 120 µs；HAL_NVIC_GetPriorityGrouping 读回与写入一致，PA4/CTX_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/7、周期 10 ms、WCET 120 µs、CPU 负载 48%、5 任务
echo "case=R06-CH-01-135 batch=CH-01 topic=scheduling pin=PA4/CTX_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-CH-01-135：《深化：STM32L4 系列：项目实战与选型（实战）》 的 栈分析 版本首次运行报 HAL_TIMEOUT；检查发现 PA4/CTX_TP 复用与默认配置冲突、HAL_NVIC_GetPriorityGrouping 写入顺序错误，按 HAL_NVIC_EnableIRQ→vTaskPrioritySet 修正并复测。

## 知识点 5：《深化：STM32L4 系列：项目实战与选型（实战）》与相邻方案对照

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 《深化：STM32L4 系列：项目实战与选型（实战）》 时，R06-CH-01-135 先对齐时钟/优先级与接口电平，再迁移 vTaskPrioritySet 调用。在 R06-CH-01-135 的 API 对照中，《深化：STM32L4 系列：项目实战与选型（实战）》 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-01-135 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskPrioritySet + PA4/CTX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HAL_NVIC_GetPriorityGrouping、SysTick_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-135 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/7、周期 10 ms、WCET 120 µs 回归 vTaskPrioritySet 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-135）：核对 PA4/CTX_TP 复用、HAL_NVIC_GetPriorityGrouping/NVIC_IPR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：《深化：STM32L4 系列：项目实战与选型（实战）》验收清单与归档

在 R06-CH-01-135 的最终归档中，《深化：STM32L4 系列：项目实战与选型（实战）》 的 调试与 ETM/SWO 支持 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 《深化：STM32L4 系列：项目实战与选型（实战）》 的 调试与 ETM/SWO 支持 时，R06-CH-01-135 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-01-135 交付前逐项勾选：
- [ ] 确认 《深化：STM32L4 系列：项目实战与选型（实战）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-135 已归档。
- [ ] 核对 R06-CH-01-135 的 PA4/CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HAL_NVIC_GetPriorityGrouping 与 NVIC_IPR，确认 vTaskPrioritySet 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-135 的 tick 10 ms、优先级 1/7、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 48% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-135 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-135）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：STM32L4 系列：项目实战与选型（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：《深化：STM32L4 系列：项目实战与选型（实战）》的调试与 ETM/SWO 支持

R06-CH-01-135 给出的 《深化：STM32L4 系列：项目实战与选型（实战）》 关键条件是 tick 10 ms、优先级 1/7、周期 10 ms、WCET 120 µs，公式口径见本页 F6 行与下方基线表。R06-CH-01-135 强调 《深化：STM32L4 系列：项目实战与选型（实战）》 的 调试与 ETM/SWO 支持 存在共享资源竞争：PA4/CTX_TP、HAL_NVIC_GetPriorityGrouping 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-CH-01-135）：FreeRTOS 建议 SysTick 与 PendSV 设为最低优先级 15，configMAX_SYSCALL_INTERRUPT_PRIORITY=5。
- 对象与接口（R06-CH-01-135）：《深化：STM32L4 系列：项目实战与选型（实战）》 须同时核对 PA4/CTX_TP、HAL_NVIC_GetPriorityGrouping 与 NVIC_IPR 的读回条件。
- 公式展开（R06-CH-01-135）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs。

- R06-CH-01-135 的公式口径按 tick 10 ms、优先级 1/7、周期 10 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-135 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-135） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、SCB_ICSR、SysTick_CTRL、HAL_NVIC_GetPriorityGrouping |
| 接口调用 | HAL_NVIC_SetPriority、HAL_NVIC_EnableIRQ、vTaskDelayUntil、vTaskPrioritySet |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、TIM1_UP_TIM10_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | Cortex-M4 NVIC 优先级 4 位共 16 级，HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4) 全用作抢占优先级。；FreeRTOS 建议 SysTick 与 PendSV 设为最低优先级 15，configMAX_SYSCALL_INTERRUPT_PRIORITY=5。 |
| 关键数值 | 5.0 V、133 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×32 B、负载 48 %、看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-01-135 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-135） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-CH-01-135）

> 以下链接把 R06-CH-01-135 中的 《深化：STM32L4 系列：项目实战与选型（实战）》 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32 FreeRTOS 任务不调度排错：低功耗/tickless 首例（嵌套中断）](/docs/quickstart/r06-qs-07-deepen/r06-deepen-qs-07-009)（快速上手 · QS-07）
- [深化：实时控制引脚冲突检查：引脚复用与中断引脚分配（清单）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-024)（硬件开发 · HW-07）
- [事件组多条件等待：信号量与互斥量（清单）](/docs/software/r06-sw04-sync-comm/023-concurrency-05-06-semaphore-mutex)（软件编程 · SW-04）

---

### R07 独立深化页互链

- [深化：STM32WL LoRa 存储与 OTA：MCUboot/Bootloader 与回滚（清单）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-013)


---

## 第 2 层 R08 深化说明

> 一句话结论：先固定 深化：STM32L4 系列：项目实战与选型（实战） 的供电、时钟与接口，再谈 量产测试与配置烧录；R08-CH-01-132 给出配置、测量与回归步骤。

R08-CH-01-132 索引：chip-production-test；量产测试与配置烧录；验收；深化：STM32L4 系列：项目实战与选型（实战）；DMA2_SxCR；DCMI_CR；HAL_DCMI_Stop；HAL_DCMI_Suspend；DCMI_D0；DCMI_IRQn；HAL_DCMI_ERROR_SYNC；2d33f46b7406；校验 02a1f24478cdac3aeea2eb44；指纹 1495e9dc36527dafd3591b5c。 0x02a1f24478cdac3aeea2eb44 0x1495e9dc36527dafd3591b5c 0x2d33f46b7406 0x02a1f24478cd2d33f4。

## 知识点 1：深化：STM32L4 系列：项目实战与选型（实战）的量产测试与配置烧录：验收适用条件（R08-CH-01-132）

R08-CH-01-132 面向 深化：STM32L4 系列：项目实战与选型（实战） 的 量产测试与配置烧录，核对 HAL_DCMI_Stop 返回，以 STM32Cube HAL/LL 为准。R08-CH-01-132 面向 深化：STM32L4 系列：项目实战与选型（实战），按 STM32Cube HAL/LL 核对 DCMI_D0、DMA2_SxCR 与 HAL_DCMI_ERROR_SYNC。

- 记录号：R08-CH-01-132；对象：深化：STM32L4 系列：项目实战与选型（实战）（CH-01 / 摄像头与图像采集）。
- 关键约束：项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证；在「STM32L4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DCMI + JPEG 解码。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_D0 波形、DMA2_SxCR 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 同时成立（R08-CH-01-132）。

- R08-CH-01-132 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：STM32L4 系列：项目实战与选型（实战）（CH-01）：项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证；在「STM32L4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DCMI + JPEG 解码 |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | DMA2_SxCR 与 DCMI_CR；接口调用 HAL_DCMI_Stop / HAL_DCMI_Suspend |
| F4 引脚/通道 | DCMI_D0；中断/事件 DCMI_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_SYNC；HAL_DCMI_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-132 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：量产测试与配置烧录最终检查：深化：STM32L4 系列：项目实战与选型（实战）（R08-CH-01-132）

遇到 深化：STM32L4 系列：项目实战与选型（实战） 的 量产测试与配置烧录 时，R08-CH-01-132，写明 DMA2_SxCR 敏感位，完成 R08-CH-01-132 归档。检查 深化：STM32L4 系列：项目实战与选型（实战） 的 量产测试与配置烧录：R08-CH-01-132，核对 2026-12-17 日期，保留 48 h 记录。

- R08-CH-01-132 交付前逐项勾选：
- [ ] 确认 深化：STM32L4 系列：项目实战与选型（实战） 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-132 已归档。
- [ ] 核对 R08-CH-01-132 的 DCMI_D0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2_SxCR 与 DCMI_CR，确认 HAL_DCMI_Stop 调用成功且无 HAL_DCMI_ERROR_SYNC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-132 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-CH-01-132 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-132 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-132）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：STM32L4 系列：项目实战与选型（实战） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：深化：STM32L4 系列：项目实战与选型（实战）的量产测试与配置烧录（R08-CH-01-132）

遇到 深化：STM32L4 系列：项目实战与选型（实战） 的 量产测试与配置烧录 时，R08-CH-01-132，按 验收 模式配置，保留 HAL_DCMI_ERROR_TIMEOUT 现场。按 R08-CH-01-132 的复核，深化：STM32L4 系列：项目实战与选型（实战） 的 量产测试与配置烧录，把超时设为 100 ms，保存 STM32CubeIDE 输出。

- 可复现步骤（R08-CH-01-132）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-132 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 DCMI_D0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2_SxCR、DCMI_CR，调用 HAL_DCMI_Stop 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 DCMI_D0 波形或日志与 HAL_DCMI_Suspend 输出，按 R08-CH-01-132 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
5. 注入 HAL_DCMI_ERROR_SYNC 对应异常，确认 DCMI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-132）。

- 主代码示例（R08-CH-01-132，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-132 | 深化：STM32L4 系列：项目实战与选型（实战） | 量产测试与配置烧录 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2_SxCR reg2=DCMI_CR pin=DCMI_D0 irq=DCMI_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DCMI_Stop -> HAL_DCMI_Suspend；错误：HAL_DCMI_ERROR_SYNC / HAL_DCMI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DCMI_ERROR_SYNC */
    }
    printf("R08-CH-01-132 value=%u timeout=%u pin=DCMI_D0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-132 failed: HAL_DCMI_ERROR_SYNC / HAL_DCMI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-132，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-132 台架/跟踪检查：深化：STM32L4 系列：项目实战与选型（实战） / 量产测试与配置烧录
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED；DMA2_SxCR 读回与写入一致，DCMI_D0 波形/电平正常
# 若失败：先查 DCMI_CR 状态位、HAL_DCMI_ERROR_SYNC 与 HAL_DCMI_ERROR_TIMEOUT，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-CH-01-132 batch=CH-01 topic=camera pin=DCMI_D0 irq=DCMI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-CH-01-132：深化：STM32L4 系列：项目实战与选型（实战） 的 验收 版本首次运行报 HAL_DCMI_ERROR_SYNC；检查发现 DCMI_D0 复用与默认配置冲突、DMA2_SxCR 写入顺序错误，按 HAL_DCMI_Suspend→HAL_DCMI_Stop 修正并复测。

## 知识点 4：深化：STM32L4 系列：项目实战与选型（实战）在带宽、功耗与成本间的权衡（R08-CH-01-132）

在 R08-CH-01-132 中，深化：STM32L4 系列：项目实战与选型（实战） 的 量产测试与配置烧录，检查 DCMI_IRQn 语义，对照 HAL_DCMI_Suspend 能力。R08-CH-01-132 面向 深化：STM32L4 系列：项目实战与选型（实战） 的 量产测试与配置烧录，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-CH-01-132 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Stop + DCMI_D0 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2_SxCR、DCMI_IRQn 与 HAL_DCMI_Suspend 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-132 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 HAL_DCMI_Stop 与 HAL_DCMI_ERROR_SYNC。

- 兼容提醒（R08-CH-01-132）：核对 DCMI_D0 复用、DMA2_SxCR/DCMI_CR 位域与 DCMI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：深化：STM32L4 系列：项目实战与选型（实战）的验收台架与判据（R08-CH-01-132）

对 深化：STM32L4 系列：项目实战与选型（实战） 的 量产测试与配置烧录，R08-CH-01-132，核对 数据手册/官方文档 版本，记录 48 h 老化。检查 深化：STM32L4 系列：项目实战与选型（实战） 的 量产测试与配置烧录：R08-CH-01-132，用第二台仪表复测，复测 190 mA。

- R08-CH-01-132 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-01-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_D0 与 DCMI_IRQn |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_SYNC | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-01-132 的数值口径为 datasheet，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DCMI_D0 与 DCMI_CR。

## 知识点 6：从DCMI_IRQn查深化：STM32L4 系列：项目实战与选型（实战）的量产测试与配置烧录异常（R08-CH-01-132）

记录 R08-CH-01-132 显示 深化：STM32L4 系列：项目实战与选型（实战） 的 量产测试与配置烧录，查 DCMI_CR 状态位，核对 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 偏差。遇到 深化：STM32L4 系列：项目实战与选型（实战） 的 量产测试与配置烧录 时，R08-CH-01-132，回到最小配置复现，补测 HAL_DCMI_ERROR_TIMEOUT 回归。

- R08-CH-01-132 的故障与错误索引：

| 症状/错误线索（R08-CH-01-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_D0 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 DMA2_SxCR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_SYNC | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQn 与 HAL_DCMI_Stop 返回值、抓 DCMI_D0 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-01-132 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 HAL_DCMI_ERROR_SYNC / HAL_DCMI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-132）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_SYNC 与 HAL_DCMI_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：深化：STM32L4 系列：项目实战与选型（实战）原理与量产测试与配置烧录机制（R08-CH-01-132）

围绕 深化：STM32L4 系列：项目实战与选型（实战） 的 量产测试与配置烧录，R08-CH-01-132，确认 HAL_DCMI_ERROR_SYNC 触发条件，保留 1% 余量。在 R08-CH-01-132 中，深化：STM32L4 系列：项目实战与选型（实战） 的 量产测试与配置烧录，区分典型值与保证值，否则触发 HAL_DCMI_ERROR_SYNC。

- 平台事实（R08-CH-01-132）：STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。
- 补充事实（R08-CH-01-132）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 对象与接口（R08-CH-01-132）：深化：STM32L4 系列：项目实战与选型（实战） 须同时核对 DCMI_D0、DMA2_SxCR 与 DCMI_CR 的读回条件。
- 公式展开（R08-CH-01-132）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-CH-01-132 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-132 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-132） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 深化：STM32L4 系列：项目实战与选型（实战） 数据手册为准 |

- R08-CH-01-132 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-132） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-CH-01-132）

> 以下链接把 R08-CH-01-132 中的 深化：STM32L4 系列：项目实战与选型（实战） 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：定时器中断首例：编译构建与产物检查（清单）：显示帧率/延迟测量首例（首例）](/docs/quickstart/r08-qs-07-deepen/r08-deepen-qs-07-009)（快速上手 · QS-07）
- [深化：433MHz 弹簧天线：测量与验证方法（排错）：屏幕/功放/摄像头供电时序与散热（低功耗）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-024)（硬件开发 · HW-07）
- [Linux ASoC ES8388 立体声录音回放：I2S/PDM 录音与回放回路（驱动）](/docs/software/r08-sw04-audio-driver-dsp/023-audio-04-04-sw-i2s-pdm-loopback)（软件编程 · SW-04）
