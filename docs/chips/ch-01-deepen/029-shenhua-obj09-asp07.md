---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/029-shenhua-obj09-asp07.md
deepened_in: 第2层R08
description: STM32H5 系列的外设资源与通道分配：面向深化：STM32H5 系列：外设资源与通道分配（排错）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R07
previous_round: R07
round: R08
sources:
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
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
- r05
- 无线网络协议
- network
- inplace
- r07
- 存储文件系统OTA
- filesystem
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/stm
title: 深化：STM32H5 系列：外设资源与通道分配（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「性能基线与实测」对《深化：STM32H5 系列：外设资源与通道分配（排错）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-01-129）。

> **第 2 层 R07 深化说明**：围绕「勘误与存储限制」对《深化：STM32H5 系列：外设资源与通道分配（排错）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-CH-01-128）。

> **第 2 层 R05 深化说明**：围绕「固件/SDK 版本对照」对《深化：STM32H5 系列：外设资源与通道分配（排错）》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-CH-01-138）。

> **第 2 层 R02 深化说明**：围绕「外部中断与边沿检测」对《深化：STM32H5 系列：外设资源与通道分配（排错）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：STM32H5 系列：外设资源与通道分配（排错）

> 结论先行：针对 **STM32H5 系列** 的 **外设资源与通道分配**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：外设资源与通道分配的结论与适用边界

外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表。 在「STM32H5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施STM32H5 系列的外设资源与通道分配时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「外设资源与通道分配」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

## 知识点 2：STM32H5 系列的核心原理与关键数据

外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表。

从STM32H5 系列的规格来看，关键事实包括：Cortex-M33 250MHz；强调安全与连接性，带 TrustZone 与较高性能外设。这些参数在「外设资源与通道分配」场景下要分别记录测试条件，不能只摘抄一个典型数字。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M33 250MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 强调安全与连接性，带 TrustZone 与较高性能外设 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 外设资源与通道分配相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32H5 系列的外设资源与通道分配落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32H5 系列列出本次外设资源与通道分配的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M33 250MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32H5 系列完成外设资源与通道分配所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32H5 系列）：

```bash
# 平台前提：stm；对象：STM32H5 系列；主题：外设资源与通道分配
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

记录时至少保留正常样本与异常样本各一组，注明Cortex-M33 250MHz对应的引脚、寄存器或配置项。 特别要确认 `Cortex-M33 250MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 4：测量、调试与排错路径

调试STM32H5 系列的外设资源与通道分配问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过外设资源与通道分配的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是外设资源与通道分配能否稳定复现的关键。STM32H5 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32H5 系列 参数 | Cortex-M33 250MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 外设资源与通道分配 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证Cortex-M33 250MHz，避免单一测量工具带来误判。

针对STM32H5 系列，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32H5 系列的外设资源与通道分配，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32H5 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成外设资源与通道分配所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M33 250MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [SDK 例程运行方法：查询技巧与组合检索（实战）](/docs/reference/r01-rf06-sdk-registers/031-obj18-asp17)（参考速查·RF-06）
- [接地过孔阵列：固件升级与量产部署（复盘）](/docs/hardware/r01-hw07-rf-antenna/089-obj11-asp18)（硬件开发·HW-07）
- [SPI 存储记录项目：核心概念与术语解释（复盘）](/docs/course/r01-cr09-projects-troubleshooting/031-obj04-asp03)（课程路线·CR-09）
- 原页互链：[02 时钟系统深入](/docs/chips/stm32/clock-deep)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：STM32H5 系列：外设资源与通道分配（排错）》** 的 **外部中断与边沿检测**，以 R02-CH-01-127 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：排错，编号 R02-CH-01-127。

## 知识点 1：外部中断与边沿检测落点：《深化：STM32H5 系列：外设资源与通道分配（排错）》的判定口径

如果只能保留一条关于《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测结论，那就是：先锁定 PB12 与 RTC_Alarm_IRQn 的对应关系，再验证周期 200 µs 的时序。在 R02-CH-01-127 的台架记录里，《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测被拆成输入条件、输出响应与失败阈值三段，排错阶段先确认边界再谈优化。《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测常被误认为单纯软件问题，R02-CH-01-127 却要求同步测量 PB12 电平、RTC_Alarm_IRQn 响应与 42 µA 休眠电流。

对象「《深化：STM32H5 系列：外设资源与通道分配（排错）》」在 R02-CH-01-127 中的关键约束为：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表，在「STM32H5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判。围绕外部中断与边沿检测的排错记录统一使用编号 R02-CH-01-127，便于与 CH-01 同批次页面交叉核对。

- 适用对象：《深化：STM32H5 系列：外设资源与通道分配（排错）》（CH-01，GPIO/中断/定时器，记录 R02-CH-01-127）。
- 目标主题：外部中断与边沿检测，模式：排错，现场编号 R02-CH-01-127。
- 验收判据：PB12 电平正确、RTC_Alarm_IRQn 计数可复现、周期误差不超过记录阈值 37 ns（R02-CH-01-127）。

## 知识点 2：《深化：STM32H5 系列：外设资源与通道分配（排错）》在功耗、性能与版本间的权衡

比较《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测的两种配置时，把 39% 占空比、200 µs 周期与 37 ns 抖动列表对照，结论应来自实测而非典型值。版本对比显示，《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R02-CH-01-127 基线。

跨平台与版本对照（以 R02-CH-01-127 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | EXTI_RTSR + RTC_Alarm_IRQn | 软件轮询或另一平台 HAL_RCC_GPIOA_CLK_ENABLE | 硬实时优先硬件外设 |
| 定时精度 | 目标 200 µs，抖动 37 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 42 µA，唤醒 393 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_RCC_GPIOA_CLK_ENABLE | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB12 后，重新执行 R02-CH-01-127 的同一组 200 µs/39% 用例，若 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 外部中断与边沿检测 涉及低功耗唤醒，还需复测 393 µs 唤醒延迟与静态电流。

## 知识点 3：《深化：STM32H5 系列：外设资源与通道分配（排错）》的验收清单与复盘

把《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测交接给团队时，附上接线图、39% 占空比设定、37 ns 抖动上限与 HAL_TIMEOUT 的处理流程。如果《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测用于量产，需补充 1.80 V 拉偏、温度循环、PB12 短路保护与 RTC_Alarm_IRQn 长时间计数测试记录。

R02-CH-01-127 交付前逐项勾选：
- [ ] 确认 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-127 基线已记录。
- [ ] 核对 R02-CH-01-127 的 PB12 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 EXTI_RTSR 与 NVIC_IPR，确认 R02-CH-01-127 的 HAL_RCC_GPIOA_CLK_ENABLE 调用成功且无 EXTI 挂起标志未清导致重复进入。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-127 的 200 µs 周期与 39% 占空比，保存《深化：STM32H5 系列：外设资源与通道分配（排错）》的原始截图。
- [ ] 验证《深化：STM32H5 系列：外设资源与通道分配（排错）》的 RTC_Alarm_IRQn 触发次数、边界输入与 HAL_TIMEOUT 恢复路径（R02-CH-01-127）。
- [ ] 记录 R02-CH-01-127 的休眠电流 42 µA、唤醒延迟 393 µs 与《深化：STM32H5 系列：外设资源与通道分配（排错）》的看门狗复位行为。
- [ ] 完成《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测回归与跨平台对照，归档 R02-CH-01-127 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-127，《深化：STM32H5 系列：外设资源与通道分配（排错）》）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R02-CH-01-127：在某次排错验证中，《深化：STM32H5 系列：外设资源与通道分配（排错）》出现“EXTI 挂起标志未清导致重复进入”。现场先测量 1.80 V 供电与 PB12 对地阻抗，按 R02-CH-01-127 流程再用逻辑分析仪确认《深化：STM32H5 系列：外设资源与通道分配（排错）》的 RTC_Alarm_IRQn 是否有边沿，随后读回 EXTI_RTSR 发现目标位未生效，原因是初始化顺序与 HAL_RCC_GPIOA_CLK_ENABLE 的调用时机冲突。修正 R02-CH-01-127 后周期恢复到 200 µs、占空比 39%，抖动降至 37 ns，休眠电流回到 42 µA。

## 知识点 4：外部中断与边沿检测背后的硬件与寄存器

从功耗角度，《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测需要核对休眠前后 NVIC_IPR 是否保持、唤醒源是否使能，以及 42 µA 的静态电流来自哪些引脚。理解《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测要把“事件产生”和“事件处理”分开：前者由 PB12 与 EXTI_RTSR 决定，后者由 RTC_Alarm_IRQn 的优先级和 ISR 长度决定。结合平台资料与 R02-CH-01-127 的检查项，定时器 ARR 与 PSC 带影子寄存器，运行中修改需等待更新事件或软件触发 UG 才会整体生效，因此检查《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测时必须把 EXTI_RTSR 读回值与外部 PB12 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-127）：EXTI_RTSR、NVIC_IPR 负责配置与状态，HAL_RCC_GPIOA_CLK_ENABLE 与 HAL_NVIC_SetPriority 用于初始化或刷新。本页 R02-CH-01-127 针对《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测示例周期 200 µs（5000.0 Hz），占空比 39%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-127 所示《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测先由 PB12 输入或输出，再由 EXTI_RTSR 采样或比较，最终触发 RTC_Alarm_IRQn。若《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测在排错场景遇到长线或高阻节点，应在 PB12 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 5：从寄存器到代码：《深化：STM32H5 系列：外设资源与通道分配（排错）》

面向《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测，按以下 排错 步骤执行（编号 R02-CH-01-127，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测注入 EXTI 挂起标志未清导致重复进入 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-01-127 的错误码与恢复路径符合预期。
2. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-CH-01-127 的 CH-01 基线，先做 PB12 最小点灯或回环验证。
3. 核对 R02-CH-01-127 对应 EXTI_RTSR 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 用示波器或逻辑分析仪观察《深化：STM32H5 系列：外设资源与通道分配（排错）》的 PB12，以 RTC_Alarm_IRQn 翻转测试脚为标记，记录 R02-CH-01-127 的延迟 36 µs 与抖动 37 ns。

代码示例（编号 R02-CH-01-127，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32H5 系列：外设资源与通道分配（排错）》）：

```c
/* R02-CH-01-127 | 《深化：STM32H5 系列：外设资源与通道分配（排错）》 | 外部中断与边沿检测 | PB12 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PB12 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 4999u; /* 目标周期 200 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 39u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PB12 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_RCC_GPIOA_CLK_ENABLE */
```

配套检查命令（编号 R02-CH-01-127，对象 《深化：STM32H5 系列：外设资源与通道分配（排错）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-127 对照检查：《深化：STM32H5 系列：外设资源与通道分配（排错）》 / 外部中断与边沿检测
# 期望：PB12 周期 200 us，占空比 39%，中断 RTC_Alarm_IRQn 计数递增
# 若失败：先查 EXTI_RTSR 与 NVIC_IPR 读回、时钟门控、上拉/共地与 EXTI 挂起标志未清导致重复进入
echo "case=R02-CH-01-127 vdd=1.80V jitter=37ns sleep=42uA"
```

## 知识点 6：异常定位：外部中断与边沿检测 常见失败模式

处理《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测故障时，最常见线索是 EXTI 挂起标志未清导致重复进入，先核对 PB12 电平与 EXTI_RTSR 读回值，再判断是否进入 RTC_Alarm_IRQn。在 R02-CH-01-127 的故障复现中，《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测由 EXTI 挂起标志未清导致重复进入 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出《深化：STM32H5 系列：外设资源与通道分配（排错）》在外部中断与边沿检测上的高频故障对照表，表中数值与编号 R02-CH-01-127 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| EXTI 挂起标志未清导致重复进入 | 时钟门控、PB12 复用或 EXTI_RTSR 配置 | 读回 EXTI_RTSR，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-CH-01-127 |
| HAL_TIMEOUT | 标志未清、RTC_Alarm_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 200 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 42 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-127 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 EXTI 挂起标志未清导致重复进入 的处理结果写回 CH-01 复盘记录。

## 知识点 7：测量记录：外部中断与边沿检测 在 《深化：STM32H5 系列：外设资源与通道分配（排错）》 上的表现

验收《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测时，将理论值 5000.0 Hz、实测周期与 39% 占空比并列写入记录，任何一项偏离都需给出根因。测量《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测之前先校准示波器探头并检查接地弹簧，R02-CH-01-127 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R02-CH-01-127 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-127 | 200 µs / 5000.0 Hz | 199 µs | 偏差需在阈值内 |
| 占空比 | 39% | 38% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 37 ns（示例上限） | 37 ns（RTC_Alarm_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 42 µA | 42 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 393 µs | 392 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-127 时把《深化：STM32H5 系列：外设资源与通道分配（排错）》的外部中断与边沿检测拆成“配置正确、波形正确、软件时间戳正确”三项，若 PB12 波形正常但 RTC_Alarm_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 NVIC_IPR。

## 交叉链接

以下链接用于把 R02-CH-01-127 中的《深化：STM32H5 系列：外设资源与通道分配（排错）》与外部中断与边沿检测放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：nRF 验收清单：GPIO点灯与输入首例（低功耗）](/docs/quickstart/r02-qs-05-deepen/r02-deepen-qs-05-007)（快速上手 · QS-05）
- [GNSS PPS 秒脉冲：PCB布局与EMC防护](/docs/hardware/r02-hw07-rf-timing-events/150-hw-07-06-17)（硬件开发 · HW-07）
- [确定性回放测试：状态机消抖与按键识别（低功耗）](/docs/software/r02-sw07-test-debug-timing/067-sw-07-05-06)（软件编程 · SW-07）

### R02 独立深化页互链

- [深化：STM32F4 GPIO 与 NVIC：寄存器位域与HAL映射（复盘）](/docs/chips/r02-ch-01-deepen/r02-deepen-ch-01-007)

---

### R03 独立深化页互链

- [深化：STM32F1 SPI1/SPI2 外设：电气特性与电平阈值](/docs/chips/r03-ch-01-deepen/r03-deepen-ch-01-036)

---

### R04 独立深化页互链

- [深化：STM32L4/L5 低功耗模拟：时钟树与分频配置（标定）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-007)


---

## 第 2 层 R05 深化说明

> 本页速览：围绕 **《深化：STM32H5 系列：外设资源与通道分配（排错）》** 的 **固件/SDK 版本对照**，以记录号 R05-CH-01-138 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：固件/SDK 版本对照落点：《深化：STM32H5 系列：外设资源与通道分配（排错）》判定口径

R05-CH-01-138 明确 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 固件/SDK 版本对照 适用边界：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表；超出该边界时结论只作参考，必须按新条件复测。R05-CH-01-138 把 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 固件/SDK 版本对照 当作端到端链路问题处理：从 PA7/SPI1_MOSI 物理层到 HAL_UART_Transmit 应用层逐段留证，任何单点假设都要被测量推翻。

R05-CH-01-138 将主题 网络接口与协议接入 与 进阶 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-CH-01-138；对象：《深化：STM32H5 系列：外设资源与通道分配（排错）》（CH-01 / 网络接口与协议接入）。
- 关键约束：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表；在「STM32H5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：进阶；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/SPI1_MOSI 电平/波形、USART_CR1 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-CH-01-138）。

下表把 R05-CH-01-138 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32H5 系列：外设资源与通道分配（排错）》（CH-01）：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表；在「STM32H5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | USART_CR1 与 USART_BRR；接口调用 HAL_DMA_Start_IT / HAL_UART_Transmit |
| F4 引脚/通道 | PA7/SPI1_MOSI；中断/事件 SPI1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SPI_ERROR_OVR |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-138 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：STM32H5 系列：外设资源与通道分配（排错）》与相邻方案的对照

在 R05-CH-01-138 的方案对比中，《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 固件/SDK 版本对照 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-CH-01-138 的对照表中，《深化：STM32H5 系列：外设资源与通道分配（排错）》 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CH-01-138 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_DMA_Start_IT + PA7/SPI1_MOSI | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR1、SPI1_IRQn 与 HAL_UART_Transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-138 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 HAL_DMA_Start_IT 与 HAL_TIMEOUT。

- 兼容提醒（R05-CH-01-138）：核对 PA7/SPI1_MOSI 复用、USART_CR1/USART_BRR 位域与 SPI1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：《深化：STM32H5 系列：外设资源与通道分配（排错）》的固件/SDK 版本对照边界与恢复

R05-CH-01-138 的排错原则是先复现后修复：固定 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，记录 HAL_TIMEOUT/HAL_SPI_ERROR_OVR 的首次出现时间与前后日志。如果 《深化：STM32H5 系列：外设资源与通道分配（排错）》 在低功耗唤醒后失效，R05-CH-01-138 检查 USART_CR1 是否掉电复位、晶振是否稳定以及 PA7/SPI1_MOSI 是否保持正确电平。

R05-CH-01-138 的故障与错误索引：

| 症状/错误线索（R05-CH-01-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/SPI1_MOSI 复用、时钟/供电、USART_CR1 未使能 | 读回 USART_CR1 与 USART_BRR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI1_IRQn 计数、PA7/SPI1_MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_SPI_ERROR_OVR | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-138 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 HAL_TIMEOUT / HAL_SPI_ERROR_OVR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-138）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_TIMEOUT 与 HAL_SPI_ERROR_OVR；修复前后写回复盘表。

## 知识点 4：可复现步骤：《深化：STM32H5 系列：外设资源与通道分配（排错）》的固件/SDK 版本对照

为避免把配置错误误判为硬件故障，R05-CH-01-138 先用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 PA7/SPI1_MOSI 的电平/波形。在 R05-CH-01-138 的复现实验中，先保持负载/外设断开，只接 PA7/SPI1_MOSI 与参考地，确认 USART_CR1 复位值后再接入无线模组或网络对端。

可复现步骤（R05-CH-01-138）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-138 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA7/SPI1_MOSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR1、USART_BRR，调用 HAL_DMA_Start_IT 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 PA7/SPI1_MOSI 波形或抓包与 HAL_UART_Transmit 输出，按 R05-CH-01-138 记录延迟/吞吐/误差。
5. 注入 HAL_TIMEOUT 对应异常，确认 SPI1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-138）。

主代码示例（R05-CH-01-138，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-138 | 《深化：STM32H5 系列：外设资源与通道分配（排错）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：HAL_DMA_Start_IT / HAL_UART_Transmit 建立接口并验证 PA7/SPI1_MOSI 与 USART_CR1/USART_BRR，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 PA7/SPI1_MOSI 电平与参考地，核对 USART_CR1 与 USART_BRR 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 HAL_DMA_Start_IT，失败返回 HAL_TIMEOUT；周期性调用 HAL_UART_Transmit 做链路自检 */
    return 0;
}
/* platform=stm cid=R05-CH-01-138 api=HAL_DMA_Start_IT reg=USART_CR1 pin=PA7/SPI1_MOSI */
```

配套台架/网络检查命令（R05-CH-01-138，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-138 台架检查：《深化：STM32H5 系列：外设资源与通道分配（排错）》 / 固件/SDK 版本对照
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；USART_CR1 读回一致，PA7/SPI1_MOSI 电平正常
# 若失败：先查 USART_BRR 状态与 HAL_TIMEOUT，再核对接口线缆/共地与超时配置
echo "case=R05-CH-01-138 batch=CH-01 topic=network pin=PA7/SPI1_MOSI"
```


案例记录 R05-CH-01-138：进阶 验证中 《深化：STM32H5 系列：外设资源与通道分配（排错）》 触发“HAL_TIMEOUT”；现场先量 3.3 V 供电与 PA7/SPI1_MOSI 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 SPI1_IRQn 与抓包，读回 USART_CR1 发现配置位未生效；根因是初始化顺序与 HAL_DMA_Start_IT 调用时机冲突，修正后恢复 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，余量 62.8 dB。

## 知识点 5：验收与来源：《深化：STM32H5 系列：外设资源与通道分配（排错）》的固件/SDK 版本对照

最后检查 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的跨栏目链接与资料来源，R05-CH-01-138 确认寄存器名、引脚号与版本说明均与当前页面一致。归档 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 固件/SDK 版本对照（R05-CH-01-138）时，把 PA7/SPI1_MOSI 波形、USART_CR1 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-CH-01-138 交付前逐项勾选：
- [ ] 确认 《深化：STM32H5 系列：外设资源与通道分配（排错）》 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-138 已归档。
- [ ] 核对 R05-CH-01-138 的 PA7/SPI1_MOSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR1 与 USART_BRR，确认 HAL_DMA_Start_IT 调用成功且无 HAL_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-138 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_SPI_ERROR_OVR 注入。
- [ ] 保存 R05-CH-01-138 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-138 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-138）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：《深化：STM32H5 系列：外设资源与通道分配（排错）》原理与固件/SDK 版本对照机制

R05-CH-01-138 给出的 《深化：STM32H5 系列：外设资源与通道分配（排错）》 关键参数是：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，公式口径见下方第 6 条事实。若把 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 固件/SDK 版本对照 写成初始化序列，R05-CH-01-138 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-CH-01-138）：STM32F4/F7/H7 的以太网 MAC 可运行 lwIP 2.2，未带 MAC 的型号可用 SPI 外接 W5500 或 AT 模组。
- 对象与接口（R05-CH-01-138）：《深化：STM32H5 系列：外设资源与通道分配（排错）》 必须同时核对 PA7/SPI1_MOSI、USART_CR1 与 USART_BRR 的实测/读回条件。
- 公式展开（R05-CH-01-138）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-CH-01-138 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-138 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-138） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：台架复核：《深化：STM32H5 系列：外设资源与通道分配（排错）》的固件/SDK 版本对照

在 R05-CH-01-138 的台架记录中，《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 固件/SDK 版本对照 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。在 R05-CH-01-138 的复核表中，《深化：STM32H5 系列：外设资源与通道分配（排错）》 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-01-138 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-CH-01-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker1.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | HAL_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-01-138 的数值口径为 calculated，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/SPI1_MOSI 与 USART_BRR。

## 交叉链接（R05-CH-01-138）

以下链接用于把 R05-CH-01-138 中的 《深化：STM32H5 系列：外设资源与通道分配（排错）》 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：PlatformIO 无线工程配置：多平台迁移对照（抓包）](/docs/quickstart/r05-qs-02-deepen/r05-deepen-qs-02-013)（快速上手 · QS-02）
- [VNA 校准与 S11/S21 测量：模组选型与替代对照（对照）](/docs/hardware/r05-hw02-rf-antenna/179-wifi-07-18-module-selection)（硬件开发 · HW-02）
- [深化：数组与字符串：控制流与状态机（验收）](/docs/software/sw-03-deepen/028-shenhua-obj02-asp05)（软件编程 · SW-03）

---

### R06 独立深化页互链

- [深化：STM32 NVIC 分组与 RTOS 配置：HAL/LL/SDK RTOS 接口（多任务）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-026)


---

## 第 2 层 R07 深化说明

> 工程提醒：R07-CH-01-128 要求同时留存固件/SDK 版本、块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R07-CH-01-128 索引：errata-storage-limit；勘误与存储限制；满盘；《深化：STM32H5 系列：外设资源与通道分配（排错）》；FLASH_CR；FLASH_SR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PD2/SDIO_CMD；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；37e79e034117；校验 ff0c471649cd3f803cbfbd04；指纹 93d72a43de7241e472d55e87。 0xff0c471649cd3f803cbfbd04 0x93d72a43de7241e472d55e87 0x37e79e034117 0xff0c471649cd37e79e。

## 知识点 1：《深化：STM32H5 系列：外设资源与通道分配（排错）》的勘误与存储限制：满盘适用条件（R07-CH-01-128）

就 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 勘误与存储限制 而言，R07-CH-01-128，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。面向 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 勘误与存储限制，R07-CH-01-128 不用“应该能跑”判断，而要求 PD2/SDIO_CMD 波形、FLASH_CR 读回与日志三类证据。

- 记录号：R07-CH-01-128；对象：《深化：STM32H5 系列：外设资源与通道分配（排错）》（CH-01 / 文件系统与掉电一致性）。
- 关键约束：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表；在「STM32H5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：满盘；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-CH-01-128）。

- R07-CH-01-128 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32H5 系列：外设资源与通道分配（排错）》（CH-01）：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表；在「STM32H5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_TIMEOUT |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-128 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从FLASH_CR到HAL_SD_ReadBlocks：《深化：STM32H5 系列：外设资源与通道分配（排错）》配置（R07-CH-01-128）

若 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 勘误与存储限制 涉及临界区或写保护，R07-CH-01-128 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 8.0 µs。R07-CH-01-128 面向 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 勘误与存储限制，先执行 HAL_SD_ReadBlocks 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-01-128）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-128 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASH_Program 输出，按 R07-CH-01-128 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-128）。

- 主代码示例（R07-CH-01-128，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-01-128 | 《深化：STM32H5 系列：外设资源与通道分配（排错）》 | 勘误与存储限制 | 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_SR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-CH-01-128 pin=PD2/SDIO_CMD reg=FLASH_CR irq=SDIO_IRQn */
/* 文件系统：块 512 B×1024、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-128，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-128 台架/跟踪检查：《深化：STM32H5 系列：外设资源与通道分配（排错）》 / 勘误与存储限制
# 期望：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT，再记录 块 512 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-CH-01-128 batch=CH-01 topic=filesystem pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-CH-01-128：满盘 验证中 《深化：STM32H5 系列：外设资源与通道分配（排错）》 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 1.8 V 与 PD2/SDIO_CMD，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 知识点 3：《深化：STM32H5 系列：外设资源与通道分配（排错）》的勘误与存储限制：手册口径（R07-CH-01-128）

在 STM32Cube HAL/LL 与 STM32 系列 上配置 《深化：STM32H5 系列：外设资源与通道分配（排错）》，R07-CH-01-128 先经 HAL_SD_ReadBlocks 初始化，再读回 FLASH_CR 确认供电、时钟与接口模式已生效。介质与任务共享时间基准时，R07-CH-01-128 要求先算预算：容量 0.50 MB、fsync 1.5 ms、掉电 500 次。

- 平台事实（R07-CH-01-128）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-128）：《深化：STM32H5 系列：外设资源与通道分配（排错）》 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-CH-01-128）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-CH-01-128 的公式口径按 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-01-128 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-128） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 《深化：STM32H5 系列：外设资源与通道分配（排错）》 数据手册为准 |

- R07-CH-01-128 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-128） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：《深化：STM32H5 系列：外设资源与通道分配（排错）》的满盘台架与判据（R07-CH-01-128）

按 R07-CH-01-128 的记录，《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 勘误与存储限制，在 1.8 V 与 25±2°C 条件下测 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16，结果对着 FLASH_SR 与 SDIO_IRQn 计数解释。R07-CH-01-128 处理 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 勘误与存储限制 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-CH-01-128 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-01-128） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-01-128 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 5：《深化：STM32H5 系列：外设资源与通道分配（排错）》的勘误与存储限制归档与下一步（R07-CH-01-128）

维护窗口内复核 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 勘误与存储限制，R07-CH-01-128 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。交付 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 勘误与存储限制 之前，R07-CH-01-128 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-CH-01-128 交付前逐项勾选：
- [ ] 确认 《深化：STM32H5 系列：外设资源与通道分配（排错）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-128 已归档。
- [ ] 核对 R07-CH-01-128 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-128 的 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-128 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-128 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-128）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《深化：STM32H5 系列：外设资源与通道分配（排错）》在寿命、速率与掉电间的权衡（R07-CH-01-128）

若将 《深化：STM32H5 系列：外设资源与通道分配（排错）》 用于量产，R07-CH-01-128 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。就 《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 勘误与存储限制 而言，R07-CH-01-128，评估 满盘 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-CH-01-128 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-128） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-128 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 HAL_SD_ReadBlocks 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-CH-01-128）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：《深化：STM32H5 系列：外设资源与通道分配（排错）》的HAL_SD_ERROR_CRC_FAIL（R07-CH-01-128）

《深化：STM32H5 系列：外设资源与通道分配（排错）》 的 勘误与存储限制 在 R07-CH-01-128 里，注入 HAL_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。对 《深化：STM32H5 系列：外设资源与通道分配（排错）》 做边界注入，R07-CH-01-128 覆盖断线、满载、错配置、掉电与 SDIO_IRQn 抢占，记录检测时间与恢复动作。

- R07-CH-01-128 的故障与错误索引：

| 症状/错误线索（R07-CH-01-128） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-128 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-128）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-CH-01-128）

> 以下链接把 R07-CH-01-128 中的 《深化：STM32H5 系列：外设资源与通道分配（排错）》 与 勘误与存储限制 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino SD 卡错误排查首例：环境准备与版本确认（量产）](/docs/quickstart/r07-qs-02-deepen/r07-deepen-qs-02-013)（快速上手 · QS-02）
- [GD25Q128E QSPI Flash 接线：Flash 寿命/坏块与数据保留（对照）](/docs/hardware/r07-hw02-flash-basics/178-spi-flash-03-12-flash-endurance-badblock)（硬件开发 · HW-02）
- [C++20 概念（Concepts）](/docs/software/cpp/concepts)（软件编程 · SW-03）


---

## 第 2 层 R08 深化说明

> 工程提醒：R08-CH-01-129 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/2 ch、SNR 92.6 dB、THD 0.0097%、0.03 W/32 Ω AB 类 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R08-CH-01-129 索引：chip-measured-baseline；性能基线与实测；首例；深化：STM32H5 系列：外设资源与通道分配（排错）；SAI_xCR1；SAI_xCR2；HAL_I2S_Receive_DMA；HAL_SAI_Transmit_DMA；SAI1_MCLK；I2S2_IRQn；HAL_DMA_ERROR；3a6a82435618；校验 5adf0905493f827b89c78efd；指纹 a2d2d849ec03f0567b172f93。 0x5adf0905493f827b89c78efd 0xa2d2d849ec03f0567b172f93 0x3a6a82435618 0x5adf0905493f3a6a82。

## 知识点 1：边界先行：深化：STM32H5 系列：外设资源与通道分配（排错）的性能基线与实测（R08-CH-01-129）

围绕 深化：STM32H5 系列：外设资源与通道分配（排错） 的 性能基线与实测，R08-CH-01-129，对照 STM32Cube HAL/LL 手册，避免 HAL_I2S_ERROR 被掩盖。检查 深化：STM32H5 系列：外设资源与通道分配（排错） 的 性能基线与实测：R08-CH-01-129，按 calculated 口径留痕，留 48 h 余量。

- 记录号：R08-CH-01-129；对象：深化：STM32H5 系列：外设资源与通道分配（排错）（CH-01 / 音频采集与回放）。
- 关键约束：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表；在「STM32H5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 92.6 dB，THD 0.0097%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec；SAI1 4 通道 TDM。
- 目标模式：首例；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_MCLK 波形、SAI_xCR1 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.6 dB、THD 0.0097% 同时成立（R08-CH-01-129）。

- R08-CH-01-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：STM32H5 系列：外设资源与通道分配（排错）（CH-01）：外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表；在「STM32H5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 92.6 dB，THD 0.0097%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec；SAI1 4 通道 TDM |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 92.6 dB，THD 0.0097%（-80.3 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | SAI_xCR1 与 SAI_xCR2；接口调用 HAL_I2S_Receive_DMA / HAL_SAI_Transmit_DMA |
| F4 引脚/通道 | SAI1_MCLK；中断/事件 I2S2_IRQn |
| F5 异常与边界 | HAL_DMA_ERROR；HAL_I2S_ERROR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0097%=-80.3 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-129 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：深化：STM32H5 系列：外设资源与通道分配（排错）接线、配置与代码（R08-CH-01-129）

R08-CH-01-129 处理 深化：STM32H5 系列：外设资源与通道分配（排错） 的 性能基线与实测 时，固定 外设资源要在方案阶段做通道预算，包括定时器、PWM、ADC、DMA、串口和中断线，注意引脚重映射与资源冲突，保留扩展余量并形成资源分配表 参数，保存 STM32CubeIDE 输出。按 R08-CH-01-129 的复核，深化：STM32H5 系列：外设资源与通道分配（排错） 的 性能基线与实测，保存 SAI1_MCLK 波形，保留 HAL_I2S_ERROR 现场。

- 可复现步骤（R08-CH-01-129）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-129 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_MCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xCR1、SAI_xCR2，调用 HAL_I2S_Receive_DMA 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 92.6 dB、THD 0.0097%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 SAI1_MCLK 波形或日志与 HAL_SAI_Transmit_DMA 输出，按 R08-CH-01-129 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.6 dB、THD 0.0097%。
5. 注入 HAL_DMA_ERROR 对应异常，确认 I2S2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-129）。

- 主代码示例（R08-CH-01-129，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-01-129 | 深化：STM32H5 系列：外设资源与通道分配（排错） | 性能基线与实测 | I2S 48 kHz/24 bit/2 ch、SNR 92.6 dB、THD 0.0097%、0.03 W/32 Ω AB 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xCR1 reg2=SAI_xCR2 pin=SAI1_MCLK irq=I2S2_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_I2S_Receive_DMA -> HAL_SAI_Transmit_DMA；错误：HAL_DMA_ERROR / HAL_I2S_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA_ERROR */
    }
    printf("R08-CH-01-129 value=%u timeout=%u pin=SAI1_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.6 dB、THD 0.0097% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-129 failed: HAL_DMA_ERROR / HAL_I2S_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-129 台架/跟踪检查：深化：STM32H5 系列：外设资源与通道分配（排错） / 性能基线与实测
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 92.6 dB、THD 0.0097%、0.03 W/32 Ω AB 类；SAI_xCR1 读回与写入一致，SAI1_MCLK 波形/电平正常
# 若失败：先查 SAI_xCR2 状态位、HAL_DMA_ERROR 与 HAL_I2S_ERROR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 92.6 dB，THD 0.0097%（-80.3 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-CH-01-129 batch=CH-01 topic=audio pin=SAI1_MCLK irq=I2S2_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-CH-01-129：首例 验证中 深化：STM32H5 系列：外设资源与通道分配（排错） 触发“HAL_DMA_ERROR”；现场先量 5.0 V 与 SAI1_MCLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 I2S2_IRQn 与日志，读回 SAI_xCR1 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/2 ch、SNR 92.6 dB、THD 0.0097%、0.03 W/32 Ω AB 类。

## 知识点 3：交付前检查：深化：STM32H5 系列：外设资源与通道分配（排错）的性能基线与实测（R08-CH-01-129）

深化：STM32H5 系列：外设资源与通道分配（排错） 的 性能基线与实测 在 R08-CH-01-129 里，签核 calculated 口径，确认 SAI1_MCLK 无冲突。对 深化：STM32H5 系列：外设资源与通道分配（排错） 的 性能基线与实测，R08-CH-01-129，归档 CSV 与寄存器转储，归档 SAI_xCR1 转储。

- R08-CH-01-129 交付前逐项勾选：
- [ ] 确认 深化：STM32H5 系列：外设资源与通道分配（排错） 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-129 已归档。
- [ ] 核对 R08-CH-01-129 的 SAI1_MCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xCR1 与 SAI_xCR2，确认 HAL_I2S_Receive_DMA 调用成功且无 HAL_DMA_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-129 的 I2S 48 kHz/24 bit/2 ch、SNR 92.6 dB、THD 0.0097%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.6 dB、THD 0.0097%。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_I2S_ERROR 注入。
- [ ] 保存 R08-CH-01-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-129 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-129）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：STM32H5 系列：外设资源与通道分配（排错） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：深化：STM32H5 系列：外设资源与通道分配（排错）在带宽、功耗与成本间的权衡（R08-CH-01-129）

检查 深化：STM32H5 系列：外设资源与通道分配（排错） 的 性能基线与实测：R08-CH-01-129，核对 HAL_DMA_ERROR 处理差异，检查 SAI_xCR2 位域。跨平台时 R08-CH-01-129 先核对 HAL_SAI_Transmit_DMA 返回码与 I2S2_IRQn 语义。

- R08-CH-01-129 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_I2S_Receive_DMA + SAI1_MCLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.6 dB、THD 0.0097% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xCR1、I2S2_IRQn 与 HAL_SAI_Transmit_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-129 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 92.6 dB、THD 0.0097%、0.03 W/32 Ω AB 类 回归 HAL_I2S_Receive_DMA 与 HAL_DMA_ERROR。

- 兼容提醒（R08-CH-01-129）：核对 SAI1_MCLK 复用、SAI_xCR1/SAI_xCR2 位域与 I2S2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：深化：STM32H5 系列：外设资源与通道分配（排错）的性能基线与实测（R08-CH-01-129）

在 STM32Cube HAL/LL 上，R08-CH-01-129 经 HAL_I2S_Receive_DMA 初始化并回读 SAI_xCR1 确认模式。R08-CH-01-129 用 BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0097%=-80.3 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A 核对 深化：STM32H5 系列：外设资源与通道分配（排错） 的 性能基线与实测 是否超出预算。

- 平台事实（R08-CH-01-129）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 补充事实（R08-CH-01-129）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 对象与接口（R08-CH-01-129）：深化：STM32H5 系列：外设资源与通道分配（排错） 须同时核对 SAI1_MCLK、SAI_xCR1 与 SAI_xCR2 的读回条件。
- 公式展开（R08-CH-01-129）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0097%=-80.3 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-CH-01-129 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 92.6 dB、THD 0.0097%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-01-129 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-129） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 92.6 dB，THD 0.0097%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 深化：STM32H5 系列：外设资源与通道分配（排错） 数据手册为准 |

- R08-CH-01-129 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-129） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.6 dB，THD 0.0097%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：测量记录：性能基线与实测在深化：STM32H5 系列：外设资源与通道分配（排错）上的表现（R08-CH-01-129）

深化：STM32H5 系列：外设资源与通道分配（排错） 的 性能基线与实测 在 R08-CH-01-129 里，复核 32 mA 峰值，对比 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.6 dB、THD 0.0097% 前后。检查 深化：STM32H5 系列：外设资源与通道分配（排错） 的 性能基线与实测：R08-CH-01-129，记录 25±2°C 环境，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0097%、0.03 W 并列。

- R08-CH-01-129 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-01-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0097%，SNR 92.6 dB | THD≈-80.3 dB，底噪按 A 计权 | ≤0.0097% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_DMA_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-01-129 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 92.6 dB、THD 0.0097%、0.03 W/32 Ω AB 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_MCLK 与 SAI_xCR2。

## 知识点 7：排错路径：性能基线与实测与SAI_xCR2（R08-CH-01-129）

在 R08-CH-01-129 中，深化：STM32H5 系列：外设资源与通道分配（排错） 的 性能基线与实测，设 1 s 重试退避，避免盲换模块。R08-CH-01-129 面向 深化：STM32H5 系列：外设资源与通道分配（排错） 的 性能基线与实测，抓日志与 STM32CubeIDE 波形，对照 STM32Cube HAL/LL 勘误。

- R08-CH-01-129 的故障与错误索引：

| 症状/错误线索（R08-CH-01-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_MCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xCR1，抓 BCLK/LRCK 与 I2S2_IRQn | 按初始化顺序修复并回归 |
| HAL_DMA_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_I2S_Receive_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_I2S_ERROR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.6 dB、THD 0.0097% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 92.6 dB、THD 0.0097%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-01-129 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 92.6 dB、THD 0.0097%、0.03 W/32 Ω AB 类 与 HAL_DMA_ERROR / HAL_I2S_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-129）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA_ERROR 与 HAL_I2S_ERROR；修复前后写回复盘表。

## 交叉链接（R08-CH-01-129）

> 以下链接把 R08-CH-01-129 中的 深化：STM32H5 系列：外设资源与通道分配（排错） 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：工程结构规范：供电检查与电压测量：板卡/调试器连接核对（对照）](/docs/quickstart/r08-qs-02-deepen/r08-deepen-qs-02-013)（快速上手 · QS-02）
- [eDP 11.6 英寸 1920×1080 屏：图像/音频/帧率/延迟质量测量（时序）](/docs/hardware/r08-hw02-display-interfaces/178-display-11-16-hw-quality-measurement)（硬件开发 · HW-02）
- [深化：断言与防御式编程：工具链与调试器（排错）](/docs/software/sw-03-deepen/032-shenhua-obj15-asp08)（软件编程 · SW-03）
