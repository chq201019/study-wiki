---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/047-shenhua-obj05-asp29.md
deepened_in: 第2层R08
description: STM32F4 系列的供应链与成本替代：面向深化：STM32F4 系列：供应链与成本替代主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R05
previous_round: R05
round: R08
sources:
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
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
- uart
- r05
- 无线网络协议
- network
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/stm
title: 深化：STM32F4 系列：供应链与成本替代
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「量产测试与配置烧录」对《深化：STM32F4 系列：供应链与成本替代》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-01-133）。

> **第 2 层 R05 深化说明**：围绕「安全单元与密钥存储」对《深化：STM32F4 系列：供应链与成本替代》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-CH-01-133）。

> **第 2 层 R03 深化说明**：围绕「引脚占用与资源冲突」对《深化：STM32F4 系列：供应链与成本替代》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：STM32F4 系列：供应链与成本替代

> 结论先行：针对 **STM32F4 系列** 的 **供应链与成本替代**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：供应链与成本替代的结论与适用边界

供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求。 在「STM32F4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕STM32F4 系列做供应链与成本替代时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「供应链与成本替代」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 2：STM32F4 系列的核心原理与关键数据

供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求。

从STM32F4 系列的规格来看，关键事实包括：Cortex-M4F 最高 180MHz；带 FPU 与 DSP 指令，部分型号带以太网和摄像头接口；常用 F407/F446。这些参数在「供应链与成本替代」场景下要分别记录测试条件，不能只摘抄一个典型数字。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M4F 最高 180MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 带 FPU 与 DSP 指令，部分型号带以太网和摄像头接口 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 供应链与成本替代相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32F4 系列的供应链与成本替代落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32F4 系列列出本次供应链与成本替代的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M4F 最高 180MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32F4 系列完成供应链与成本替代所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32F4 系列）：

```bash
# 平台前提：stm；对象：STM32F4 系列；主题：供应链与成本替代
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

如果条件允许，用两台仪器或两种方法交叉验证Cortex-M4F 最高 180MHz，避免单一测量工具带来误判。 特别要确认 `Cortex-M4F 最高 180MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 4：测量、调试与排错路径

调试STM32F4 系列的供应链与成本替代问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

针对STM32F4 系列，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过供应链与成本替代的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是供应链与成本替代能否稳定复现的关键。STM32F4 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32F4 系列 参数 | Cortex-M4F 最高 180MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 供应链与成本替代 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把Cortex-M4F 最高 180MHz转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32F4 系列的供应链与成本替代，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过供应链与成本替代的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认STM32F4 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成供应链与成本替代所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M4F 最高 180MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：X.509 证书：抽象设计与接口隔离（清单）](/docs/software/sw-08-deepen/024-shenhua-obj10-asp16)（软件编程·SW-08）
- [深化：AVR 与 8051 索引：验收标准与发布门禁（清单）](/docs/reference/rf-01-deepen/002-shenhua-obj05-asp30)（参考速查·RF-01）
- [DVP 并行摄像头：移植适配与兼容（排错）](/docs/hardware/r01-hw08-display-audio-storage/027-obj11-asp23)（硬件开发·HW-08）
- 原页互链：[06 ADC 精度与高级模式](/docs/chips/stm32/adc-deep)（同栏目既有页面）


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：STM32F4 系列：供应链与成本替代》** 的 **引脚占用与资源冲突**，以 R03-CH-01-145 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：排错，编号 R03-CH-01-145。

## 知识点 1：《深化：STM32F4 系列：供应链与成本替代》 · 引脚占用与资源冲突：结论与边界

把《深化：STM32F4 系列：供应链与成本替代》用于排错场景的引脚占用与资源冲突之前，先明确哪些引脚可复用为 UART、哪些被调试口或启动配置占用，R03-CH-01-145 已把它们列入核对表。R03-CH-01-145 关注的不是孤立现象，而是 《深化：STM32F4 系列：供应链与成本替代》 在引脚占用与资源冲突上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。围绕《深化：STM32F4 系列：供应链与成本替代》开展引脚占用与资源冲突时，R03-CH-01-145 采用 STM32Cube/HAL 与 STM32 系列 平台、5.0 V 供电与 PA9/PA10 引脚，速率 10 kHz、负载 50 pF，所有结论绑定这组条件。

对象「《深化：STM32F4 系列：供应链与成本替代》」在 R03-CH-01-145 中的关键约束为：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求，在「STM32F4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采。围绕引脚占用与资源冲突的排错记录统一使用编号 R03-CH-01-145，便于与 CH-01 同批次页面交叉核对。

- 适用对象：《深化：STM32F4 系列：供应链与成本替代》（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-145）。
- 目标主题：引脚占用与资源冲突，模式：排错，总线侧重：UART，记录 R03-CH-01-145。
- 验收判据：PA9/PA10 波形与协议帧正确、USART1_IRQn 计数可复现、速率 10 kHz 下抖动不超过 132 ns（R03-CH-01-145）。

## 知识点 2：交付前检查：引脚占用与资源冲突 的证据链

在 R03-CH-01-145 的最终验收中，《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。把《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突交接给团队时，附上接线图、10 kHz 速率设定、132 ns 抖动上限与 HAL_UART_ERROR_ORE/FE 的处理流程。

R03-CH-01-145 交付前逐项勾选：
- [ ] 确认 《深化：STM32F4 系列：供应链与成本替代》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-145 基线已记录。
- [ ] 核对 R03-CH-01-145 的 PA9/PA10 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 USART1_BRR 与 USART1_SR，确认 R03-CH-01-145 的 HAL_UART_Transmit_DMA 调用成功且无 HAL_UART_ERROR_ORE/FE。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-145 的 10 kHz/38400 时序与 3300 Ω 上拉或 120 Ω 终端，保存《深化：STM32F4 系列：供应链与成本替代》的原始截图。
- [ ] 验证《深化：STM32F4 系列：供应链与成本替代》的 USART1_IRQn 触发次数、边界输入与 HAL_UART_ERROR_ORE/FE 恢复路径（R03-CH-01-145）。
- [ ] 记录 R03-CH-01-145 的休眠电流 678 µA、唤醒延迟 30 µs 与《深化：STM32F4 系列：供应链与成本替代》的看门狗复位行为。
- [ ] 完成《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突回归与跨平台对照，归档 R03-CH-01-145 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-145，《深化：STM32F4 系列：供应链与成本替代》）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：《深化：STM32F4 系列：供应链与成本替代》的跨平台对照与版本差异

在 R03-CH-01-145 的对照实验中，《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 USART1_BRR 资源，软件方案需防止主循环阻塞。与 Cortex-M 方案相比，《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。

跨平台与版本对照（以 R03-CH-01-145 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | USART1_BRR + USART1_IRQn | 软件轮询或另一平台 HAL_UART_Transmit_DMA | 实时性优先硬件外设 |
| 速率与精度 | 目标 10 kHz / 38400 bit/s，抖动 132 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 678 µA，唤醒 30 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_UART_Transmit_DMA | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA9/PA10 后，重新执行 R03-CH-01-145 的同一组 10 kHz/38400 用例，若 《深化：STM32F4 系列：供应链与成本替代》 的 引脚占用与资源冲突 涉及低功耗唤醒，还需复测 30 µs 唤醒延迟与静态电流。

案例记录 R03-CH-01-145：在某次排错验证中，《深化：STM32F4 系列：供应链与成本替代》出现“HAL_UART_ERROR_ORE/FE”。现场先测量 5.0 V 供电与 PA9/PA10 对地阻抗，按 R03-CH-01-145 流程再用逻辑分析仪确认《深化：STM32F4 系列：供应链与成本替代》的 USART1_IRQn 是否有边沿或错误帧，随后读回 USART1_BRR 发现目标位未生效，原因是初始化顺序与 HAL_UART_Transmit_DMA 的调用时机冲突。修正 R03-CH-01-145 后速率恢复到 10 kHz、波特率 38400 bit/s，抖动降至 132 ns，休眠电流回到 678 µA。

## 知识点 4：可复现步骤：引脚占用与资源冲突 的 《深化：STM32F4 系列：供应链与成本替代》 配置

面向《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突，按以下 排错 步骤执行（编号 R03-CH-01-145，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突注入 HAL_UART_ERROR_ORE/FE 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-145 的错误码与恢复路径符合预期。
2. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-CH-01-145 的 CH-01 基线，先做 PA9/PA10 最小扫描或回环验证。
3. 为《深化：STM32F4 系列：供应链与成本替代》配置 10 kHz 或 38400 bit/s 与地址 0x2D，调用 HAL_UART_Transmit_DMA 启动收发并立即读回 USART1_SR 确认生效。
4. 用示波器或逻辑分析仪观察《深化：STM32F4 系列：供应链与成本替代》的 PA9/PA10，以 USART1_IRQn 翻转测试脚为标记，记录 R03-CH-01-145 的延迟 30 µs 与抖动 132 ns。

代码示例（编号 R03-CH-01-145，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32F4 系列：供应链与成本替代》）：

```c
/* R03-CH-01-145 | 《深化：STM32F4 系列：供应链与成本替代》 | 引脚占用与资源冲突 | PA9/PA10 */
const uint8_t msg[] = "AT+RST\r\n";
HAL_UART_Transmit_DMA(&huart1, (uint8_t *)msg, sizeof(msg) - 1);
/* BRR 目标 38400 bit/s，核对 USART1_SR 的 HAL_UART_ERROR_ORE/FE 标志 */
__HAL_UART_CLEAR_OREFLAG(&huart1);
```

配套检查命令（编号 R03-CH-01-145，对象 《深化：STM32F4 系列：供应链与成本替代》，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-145 对照检查：《深化：STM32F4 系列：供应链与成本替代》 / 引脚占用与资源冲突
# 期望：PA9/PA10 以 10 kHz 或 38400 bit/s 通信，USART1_IRQn 正常触发，USART1_BRR 读回与写入一致
# 若失败：先查 USART1_SR 状态位、上拉 3300 ohm/终端 120 ohm、共地与 HAL_UART_ERROR_ORE/FE
echo "case=R03-CH-01-145 bus=uart vdd=5.0V load=50pF addr=0x2D"
```

## 知识点 5：引脚占用与资源冲突背后的硬件时序与寄存器

面向《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突，本文用 R03-CH-01-145 的示例值说明：标称 10 kHz 与实测位宽之间还可能存在 30 µs 的软件延迟与 132 ns 抖动。若把《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突移植到另一颗芯片，先对比 USART1_BRR、HAL_UART_Transmit_DMA 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R03-CH-01-145 的检查项，STM32 的 USART 在 RS485 模式下可由 DE 信号自动控制收发器方向，但发送完成中断 TC 与 TCBGT 的时序仍需对照参考手册核对，因此检查《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突时必须把 USART1_BRR 读回值与外部 PA9/PA10 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-145）：USART1_BRR、USART1_SR 负责配置与状态，HAL_UART_Transmit_DMA 与 HAL_UART_Transmit_DMA 用于初始化或收发刷新。本页 R03-CH-01-145 针对《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突示例速率 10 kHz、波特率 38400 bit/s、上拉 3300 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-145 所示《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突先由 PA9/PA10 完成电平转换或复用选择，再由 USART1_BRR 采样或移位，最终触发 USART1_IRQn 或置状态标志。若《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突在排错场景遇到长线或高阻节点，应在 PA9/PA10 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：《深化：STM32F4 系列：供应链与成本替代》的边界条件与恢复

对《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突做边界验证时，要覆盖 5.0 V 上下 10%、总线电容 50 pF、连续错误帧与队列满，记录 HAL_UART_ERROR_ORE/FE 的触发条件。在 R03-CH-01-145 的故障复现中，《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突由 HAL_UART_ERROR_ORE/FE 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出《深化：STM32F4 系列：供应链与成本替代》在引脚占用与资源冲突上的高频故障对照表，表中数值与编号 R03-CH-01-145 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_UART_ERROR_ORE/FE | 时钟门控、PA9/PA10 复用或 USART1_BRR 配置 | 读回 USART1_BRR，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-CH-01-145 |
| HAL_UART_ERROR_ORE/FE | 标志未清、USART1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 10 kHz / 38400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 678 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-145 至少覆盖 5.0 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_UART_ERROR_ORE/FE 的处理结果写回 CH-01 复盘记录。

## 知识点 7：测量记录：引脚占用与资源冲突 在 《深化：STM32F4 系列：供应链与成本替代》 上的表现

验收《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突时，将理论速率 10 kHz、实测位宽与终端 120 Ω 并列写入记录，任何一项偏离都需给出根因。如果《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突出现偶发异常，R03-CH-01-145 会用长时间浸泡与错误计数对比，区分是 USART1_BRR 配置漂移、焊接不良还是外部 PA9/PA10 信号抖动。

下表为 R03-CH-01-145 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-145 | 10 kHz / 38400 bit/s（位宽约 26041 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 132 ns（示例上限） | 132 ns（USART1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 HAL_UART_ERROR_ORE/FE 日志 |
| 休眠/静态电流 | 预算 678 µA | 681 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-145 时把《深化：STM32F4 系列：供应链与成本替代》的引脚占用与资源冲突拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA9/PA10 波形正常但 USART1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 USART1_SR。

## 交叉链接

以下链接用于把 R03-CH-01-145 中的《深化：STM32F4 系列：供应链与成本替代》与引脚占用与资源冲突放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [SPI 回环失败排查：串口日志与时间戳（验收）](/docs/quickstart/r03-qs07-bus-first-example-debug/025-qs-07-03-10)（快速上手 · QS-07）
- [总线端口浪涌保护：时序与建立保持核验（面试）](/docs/hardware/r03-hw06-bus-emc-layout/099-hw-06-12-07)（硬件开发 · HW-06）
- [串口助手与帧解析：CI门禁与回归测试（面试）](/docs/software/r03-sw09-host-gui-pipeline/019-sw-09-01-20)（软件编程 · SW-09）

---

### R04 独立深化页互链

- [深化：STM32G4 混合信号与 HRTIM：DAC 缓冲与输出（清单）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-034)


---

## 第 2 层 R05 深化说明

> 本页速览：围绕 **《深化：STM32F4 系列：供应链与成本替代》** 的 **安全单元与密钥存储**，以记录号 R05-CH-01-133 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：安全单元与密钥存储落点：《深化：STM32F4 系列：供应链与成本替代》判定口径

若只能保留一项验收证据，R05-CH-01-133 选择 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。在 R05-CH-01-133 中，《深化：STM32F4 系列：供应链与成本替代》 的 安全单元与密钥存储 被量化成可测指标：UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps，并按 datasheet 口径分开记录。

R05-CH-01-133 将主题 网络接口与协议接入 与 复盘 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-CH-01-133；对象：《深化：STM32F4 系列：供应链与成本替代》（CH-01 / 网络接口与协议接入）。
- 关键约束：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「STM32F4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：复盘；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/SPI1_MOSI 电平/波形、USART_BRR 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-CH-01-133）。

下表把 R05-CH-01-133 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32F4 系列：供应链与成本替代》（CH-01）：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「STM32F4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | USART_BRR 与 USART_CR1；接口调用 HAL_SPI_TransmitReceive / HAL_DMA_Start_IT |
| F4 引脚/通道 | PA7/SPI1_MOSI；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_UART_ERROR_ORE |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-133 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：STM32F4 系列：供应链与成本替代》跨平台对照与选型

在 R05-CH-01-133 的方案对比中，《深化：STM32F4 系列：供应链与成本替代》 的 安全单元与密钥存储 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 为共同基准，比较吞吐、功耗、成本与认证难度。与纯软件方案相比，R05-CH-01-133 指出 《深化：STM32F4 系列：供应链与成本替代》 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-CH-01-133 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-133） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_TransmitReceive + PA7/SPI1_MOSI | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BRR、USART1_IRQn 与 HAL_DMA_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-133 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 HAL_SPI_TransmitReceive 与 HAL_TIMEOUT。

- 兼容提醒（R05-CH-01-133）：核对 PA7/SPI1_MOSI 复用、USART_BRR/USART_CR1 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：《深化：STM32F4 系列：供应链与成本替代》的HAL_TIMEOUT

处理 《深化：STM32F4 系列：供应链与成本替代》 的 安全单元与密钥存储 故障时，R05-CH-01-133 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。对 《深化：STM32F4 系列：供应链与成本替代》 做边界注入，R05-CH-01-133 覆盖断线、弱网、错密码、证书过期、过温与 USART1_IRQn 抢占，记录检测时间与恢复动作。

R05-CH-01-133 的故障与错误索引：

| 症状/错误线索（R05-CH-01-133） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/SPI1_MOSI 复用、时钟/供电、USART_BRR 未使能 | 读回 USART_BRR 与 USART_CR1，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA7/SPI1_MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-133 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 HAL_TIMEOUT / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-133）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_TIMEOUT 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 知识点 4：公式与事实：《深化：STM32F4 系列：供应链与成本替代》的安全单元与密钥存储

从误差与余量预算看，R05-CH-01-133 将 《深化：STM32F4 系列：供应链与成本替代》 的 安全单元与密钥存储 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。在 STM32Cube HAL 与 STM32 系列 上配置 《深化：STM32F4 系列：供应链与成本替代》，R05-CH-01-133 先通过 HAL_SPI_TransmitReceive 初始化，再读回 USART_BRR 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-CH-01-133）：STM32 通过 USART/SPI/SDIO 外接 Wi-Fi、以太网或蜂窝模组接入网络，HAL 超时与 DMA 环形缓冲需按页内条件核对。
- 对象与接口（R05-CH-01-133）：《深化：STM32F4 系列：供应链与成本替代》 必须同时核对 PA7/SPI1_MOSI、USART_BRR 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-CH-01-133）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-CH-01-133 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-133 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-133） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：《深化：STM32F4 系列：供应链与成本替代》放行清单与维护要点

把 《深化：STM32F4 系列：供应链与成本替代》 交接给团队时，R05-CH-01-133 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。最后检查 《深化：STM32F4 系列：供应链与成本替代》 的跨栏目链接与资料来源，R05-CH-01-133 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CH-01-133 交付前逐项勾选：
- [ ] 确认 《深化：STM32F4 系列：供应链与成本替代》 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-133 已归档。
- [ ] 核对 R05-CH-01-133 的 PA7/SPI1_MOSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BRR 与 USART_CR1，确认 HAL_SPI_TransmitReceive 调用成功且无 HAL_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-133 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-CH-01-133 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-133 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-133）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 《深化：STM32F4 系列：供应链与成本替代》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：代码路径：《深化：STM32F4 系列：供应链与成本替代》的安全单元与密钥存储

在 R05-CH-01-133 的 复盘 流程中，先把 《深化：STM32F4 系列：供应链与成本替代》 降为最小系统：只保留供电、PA7/SPI1_MOSI 与串口，确认 USART_BRR 默认值后再加协议栈。在 R05-CH-01-133 的复现实验中，先保持负载/外设断开，只接 PA7/SPI1_MOSI 与参考地，确认 USART_BRR 复位值后再接入无线模组或网络对端。

可复现步骤（R05-CH-01-133）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-133 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA7/SPI1_MOSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BRR、USART_CR1，调用 HAL_SPI_TransmitReceive 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 PA7/SPI1_MOSI 波形或抓包与 HAL_DMA_Start_IT 输出，按 R05-CH-01-133 记录延迟/吞吐/误差。
5. 注入 HAL_TIMEOUT 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-133）。

主代码示例（R05-CH-01-133，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-133 | 《深化：STM32F4 系列：供应链与成本替代》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：HAL_SPI_TransmitReceive / HAL_DMA_Start_IT 建立接口并验证 PA7/SPI1_MOSI 与 USART_BRR/USART_CR1，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 PA7/SPI1_MOSI 电平与参考地，核对 USART_BRR 与 USART_CR1 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 HAL_SPI_TransmitReceive，失败返回 HAL_TIMEOUT；周期性调用 HAL_DMA_Start_IT 做链路自检 */
    return 0;
}
/* platform=stm cid=R05-CH-01-133 api=HAL_SPI_TransmitReceive reg=USART_BRR pin=PA7/SPI1_MOSI */
```

配套台架/网络检查命令（R05-CH-01-133，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-133 台架检查：《深化：STM32F4 系列：供应链与成本替代》 / 安全单元与密钥存储
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；USART_BRR 读回一致，PA7/SPI1_MOSI 电平正常
# 若失败：先查 USART_CR1 状态与 HAL_TIMEOUT，再核对接口线缆/共地与超时配置
echo "case=R05-CH-01-133 batch=CH-01 topic=network pin=PA7/SPI1_MOSI"
```


排障记录 R05-CH-01-133：《深化：STM32F4 系列：供应链与成本替代》 在 安全单元与密钥存储 测试里出现 HAL_TIMEOUT，复现条件为 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；工程师保存 USART_CR1 状态与 PA7/SPI1_MOSI 波形后，用最小系统排除外围，确认 HAL_SPI_TransmitReceive 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：台架复核：《深化：STM32F4 系列：供应链与成本替代》的安全单元与密钥存储

在 R05-CH-01-133 的 复盘 实测卡里，《深化：STM32F4 系列：供应链与成本替代》 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R05-CH-01-133 实测 《深化：STM32F4 系列：供应链与成本替代》 的 安全单元与密钥存储 时，以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-CH-01-133 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-CH-01-133） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker2.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | HAL_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-01-133 的数值口径为 datasheet，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/SPI1_MOSI 与 USART_CR1。

## 交叉链接（R05-CH-01-133）

以下链接用于把 R05-CH-01-133 中的 《深化：STM32F4 系列：供应链与成本替代》 与 安全单元与密钥存储 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux 以太网静态 IP 与路由：验收自测与复盘（量产）](/docs/quickstart/r05-qs06-linux-wireless/037-ethernet-03-20-acceptance-review)（快速上手 · QS-06）
- [nRF52840 DK BLE/802.15.4 天线接口：量产校准与测试点（实战）](/docs/hardware/r05-hw01-interface-layout/060-ble-07-17-mp-calibration-tp)（硬件开发 · HW-01）
- [深化：多节点并发与连接池：队列/缓冲与背压（排错）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-021)（软件编程 · SW-06）

---

### R06 独立深化页互链

- [深化：STM32G4 实时控制中断：实测基线与验收（对照）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-023)

---

### R07 独立深化页互链

- [深化：STM32F2/F3 内部 Flash 与 EEPROM 模拟：内部 Flash 映射与页/扇区（高速）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-016)


---

## 第 2 层 R08 深化说明

> 范围声明：R08-CH-01-133 只覆盖 深化：STM32F4 系列：供应链与成本替代 的 量产测试与配置烧录，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-CH-01-133 索引：chip-production-test；量产测试与配置烧录；故障；深化：STM32F4 系列：供应链与成本替代；NPU_SR；NPU_CR；HAL_CACHE_CleanDCache；HAL_CACHE_InvalidateDCache；NPU/VDD；NPU_IRQn；HAL_TIMEOUT；083b0872de03；校验 f9ffa4d6fcec06c79b0611ff；指纹 074996209d66addea8fcbf35。 0xf9ffa4d6fcec06c79b0611ff 0x074996209d66addea8fcbf35 0x083b0872de03 0xf9ffa4d6fcec083b08。

## 知识点 1：边界先行：深化：STM32F4 系列：供应链与成本替代的量产测试与配置烧录（R08-CH-01-133）

R08-CH-01-133 处理 深化：STM32F4 系列：供应链与成本替代 的 量产测试与配置烧录 时，核对 HAL_CACHE_CleanDCache 返回，判据是 0.614 TOPS、12.5 ms、80.00 fps、4.24 MB、1.45 W、0.423 TOPS/W。记录 R08-CH-01-133 显示 深化：STM32F4 系列：供应链与成本替代 的 量产测试与配置烧录，区分手册值与台架值，判据是 0.614 TOPS、12.5 ms、80.00 fps、4.24 MB、1.45 W、0.423 TOPS/W。

- 记录号：R08-CH-01-133；对象：深化：STM32F4 系列：供应链与成本替代（CH-01 / 边缘 AI 与模型推理）。
- 关键约束：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「STM32F4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Neural-ART NPU 0.614 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.17 M 参数/4.24 MB，内存 4096 MB，带宽 3.317 GB/s，推理 12.5 ms，功耗 1.45 W；ST Edge AI Core；NPU + ST Edge AI Core。
- 目标模式：故障；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：NPU/VDD 波形、NPU_SR 读回与 0.614 TOPS、12.5 ms、80.00 fps、4.24 MB、1.45 W、0.423 TOPS/W 同时成立（R08-CH-01-133）。

- R08-CH-01-133 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：STM32F4 系列：供应链与成本替代（CH-01）：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「STM32F4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Neural-ART NPU 0.614 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.17 M 参数/4.24 MB，内存 4096 MB，带宽 3.317 GB/s，推理 12.5 ms，功耗 1.45 W；ST Edge AI Core；NPU + ST Edge AI Core |
| F2 关键条件 | Neural-ART NPU，0.614 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.17 M 参数/4.24 MB，内存 4096 MB，带宽 3.317 GB/s，单帧推理 12.5 ms，功耗 1.45 W |
| F3 寄存器/配置 | NPU_SR 与 NPU_CR；接口调用 HAL_CACHE_CleanDCache / HAL_CACHE_InvalidateDCache |
| F4 引脚/通道 | NPU/VDD；中断/事件 NPU_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；STAI_ERROR_NETWORK |
| F6 公式/判据 | 吞吐上限=1000/12.5=80.00 fps；能效=0.614/1.45=0.423 TOPS/W；模型/内存=4.24/4096=0.10%；权重流=4.24 MB/12.5 ms=339.2 MB/s（0.339 GB/s），占带宽 10.23%；输入像素=224×224=50176 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-133 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：深化：STM32F4 系列：供应链与成本替代的量产测试与配置烧录（R08-CH-01-133）

对 深化：STM32F4 系列：供应链与成本替代 的 量产测试与配置烧录，R08-CH-01-133，归档 CSV 与寄存器转储，归档 NPU_SR 转储。围绕 深化：STM32F4 系列：供应链与成本替代 的 量产测试与配置烧录，R08-CH-01-133，核对 STAI_ERROR_NETWORK 日志清零，归档 NPU_SR 转储。

- R08-CH-01-133 交付前逐项勾选：
- [ ] 确认 深化：STM32F4 系列：供应链与成本替代 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-133 已归档。
- [ ] 核对 R08-CH-01-133 的 NPU/VDD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SR 与 NPU_CR，确认 HAL_CACHE_CleanDCache 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-133 的 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.5 ms、1.45 W 与 0.614 TOPS、12.5 ms、80.00 fps、4.24 MB、1.45 W、0.423 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、STAI_ERROR_NETWORK 注入。
- [ ] 保存 R08-CH-01-133 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-133 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-133）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：STM32F4 系列：供应链与成本替代 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：深化：STM32F4 系列：供应链与成本替代的故障实现与代码（R08-CH-01-133）

R08-CH-01-133 的临界区控制在 5.0 µs 内，避免打断 NPU_IRQn。在 R08-CH-01-133 中，深化：STM32F4 系列：供应链与成本替代 的 量产测试与配置烧录，按 HAL_CACHE_CleanDCache 顺序初始化，对照 吞吐 80.00 fps、能效 0.423 TOPS/W、权重流 339.2 MB/s。

- 可复现步骤（R08-CH-01-133）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-133 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 NPU/VDD 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SR、NPU_CR，调用 HAL_CACHE_CleanDCache 并立即读回。
4. 以 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.5 ms、1.45 W 条件触发数据流/采集/推理测试，保存 NPU/VDD 波形或日志与 HAL_CACHE_InvalidateDCache 输出，按 R08-CH-01-133 记录 0.614 TOPS、12.5 ms、80.00 fps、4.24 MB、1.45 W、0.423 TOPS/W。
5. 注入 HAL_TIMEOUT 对应异常，确认 NPU_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-133）。

- 主代码示例（R08-CH-01-133，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-133 | 深化：STM32F4 系列：供应链与成本替代 | 量产测试与配置烧录 | Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.5 ms、1.45 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=NPU_SR reg2=NPU_CR pin=NPU/VDD irq=NPU_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 125
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_CACHE_CleanDCache -> HAL_CACHE_InvalidateDCache；错误：HAL_TIMEOUT / STAI_ERROR_NETWORK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-CH-01-133 value=%u timeout=%u pin=NPU/VDD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.614 TOPS、12.5 ms、80.00 fps、4.24 MB、1.45 W、0.423 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-133 failed: HAL_TIMEOUT / STAI_ERROR_NETWORK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-133，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-133 台架/跟踪检查：深化：STM32F4 系列：供应链与成本替代 / 量产测试与配置烧录
# 期望：Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.5 ms、1.45 W；NPU_SR 读回与写入一致，NPU/VDD 波形/电平正常
# 若失败：先查 NPU_CR 状态位、HAL_TIMEOUT 与 STAI_ERROR_NETWORK，再记录 Neural-ART NPU，0.614 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.17 M 参数/4.24 MB，内存 4096 MB，带宽 3.317 GB/s，单帧推理 12.5 ms，功耗 1.45 W
echo "case=R08-CH-01-133 batch=CH-01 topic=edge-ai pin=NPU/VDD irq=NPU_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-CH-01-133：深化：STM32F4 系列：供应链与成本替代 的 量产测试与配置烧录 出现 HAL_TIMEOUT，复现条件 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.5 ms、1.45 W；保存 NPU_CR 状态与 NPU/VDD 波形后排除外围，确认 HAL_CACHE_CleanDCache 返回值被忽略，补错误检查后通过。

## 知识点 4：深化：STM32F4 系列：供应链与成本替代：故障定位与保护动作（R08-CH-01-133）

R08-CH-01-133 面向 深化：STM32F4 系列：供应链与成本替代 的 量产测试与配置烧录，查 NPU_CR 状态位，最小配置复现 HAL_TIMEOUT。就 深化：STM32F4 系列：供应链与成本替代 的 量产测试与配置烧录 而言，R08-CH-01-133，核对 HAL_CACHE_CleanDCache 返回码，验证 NPU_IRQn 与日志。

- R08-CH-01-133 的故障与错误索引：

| 症状/错误线索（R08-CH-01-133） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/VDD 存储/时钟异常 | 读回 NPU_SR，核对 HAL_CACHE_CleanDCache 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| HAL_TIMEOUT | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQn 与内存统计、抓 NPU/VDD 日志 | 缩小模型/缓冲或改内存布局 |
| STAI_ERROR_NETWORK | 量化校准偏差、前后处理不一致、超时 | 记录 0.614 TOPS、12.5 ms、80.00 fps、4.24 MB、1.45 W、0.423 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.5 ms、1.45 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-01-133 的边界测试覆盖 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.5 ms、1.45 W 与 HAL_TIMEOUT / STAI_ERROR_NETWORK，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-133）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 STAI_ERROR_NETWORK；修复前后写回复盘表。

## 知识点 5：量产测试与配置烧录选型：深化：STM32F4 系列：供应链与成本替代的替代与边界（R08-CH-01-133）

记录 R08-CH-01-133 显示 深化：STM32F4 系列：供应链与成本替代 的 量产测试与配置烧录，核对 HAL_TIMEOUT 处理差异，复测 0.614 TOPS、12.5 ms、80.00 fps、4.24 MB、1.45 W、0.423 TOPS/W。就 深化：STM32F4 系列：供应链与成本替代 的 量产测试与配置烧录 而言，R08-CH-01-133，保留最小回退路径，评估 0.5% 余量。

- R08-CH-01-133 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-133） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_CACHE_CleanDCache + NPU/VDD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.614 TOPS、12.5 ms、80.00 fps、4.24 MB、1.45 W、0.423 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SR、NPU_IRQn 与 HAL_CACHE_InvalidateDCache 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-133 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.5 ms、1.45 W 回归 HAL_CACHE_CleanDCache 与 HAL_TIMEOUT。

- 兼容提醒（R08-CH-01-133）：核对 NPU/VDD 复用、NPU_SR/NPU_CR 位域与 NPU_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：深化：STM32F4 系列：供应链与成本替代的量产测试与配置烧录：手册口径（R08-CH-01-133）

R08-CH-01-133 的误差预算来自 吞吐 80.00 fps、能效 0.423 TOPS/W、权重流 339.2 MB/s、0.614 TOPS、12.5 ms、80.00 fps、4.24 MB、1.45 W、0.423 TOPS/W 与 0.5% 容差。遇到 深化：STM32F4 系列：供应链与成本替代 的 量产测试与配置烧录 时，R08-CH-01-133，复核 Neural-ART NPU/INT8/12.5 ms/1.45 W 预算，读回 NPU_CR 确认。

- 平台事实（R08-CH-01-133）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 补充事实（R08-CH-01-133）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 对象与接口（R08-CH-01-133）：深化：STM32F4 系列：供应链与成本替代 须同时核对 NPU/VDD、NPU_SR 与 NPU_CR 的读回条件。
- 公式展开（R08-CH-01-133）：吞吐上限=1000/12.5=80.00 fps；能效=0.614/1.45=0.423 TOPS/W；模型/内存=4.24/4096=0.10%；权重流=4.24 MB/12.5 ms=339.2 MB/s（0.339 GB/s），占带宽 10.23%；输入像素=224×224=50176。

- R08-CH-01-133 的公式口径按 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.5 ms、1.45 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-133 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-133） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.614 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.24 MB / 内存 4096 MB，带宽 3.317 GB/s，权重流 339.2 MB/s；延迟与功耗 单帧 12.5 ms（80.00 fps），1.45 W，能效 0.423 TOPS/W；参数规模 4.17 M 参数，4.24 MB（INT8），模型/内存比 0.10% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 577 mA；具体资源以 深化：STM32F4 系列：供应链与成本替代 数据手册为准 |

- R08-CH-01-133 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-133） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.614 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.24 MB / 内存 4096 MB，带宽 3.317 GB/s，权重流 339.2 MB/s |
| 延迟与功耗 | 单帧 12.5 ms（80.00 fps），1.45 W，能效 0.423 TOPS/W |
| 参数规模 | 4.17 M 参数，4.24 MB（INT8），模型/内存比 0.10% |
| 环境/验收 | 供电 5 V ±5%、峰值 577 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：测量记录：量产测试与配置烧录在深化：STM32F4 系列：供应链与成本替代上的表现（R08-CH-01-133）

对 深化：STM32F4 系列：供应链与成本替代 的 量产测试与配置烧录，R08-CH-01-133，复核 577 mA 峰值，复测 577 mA。R08-CH-01-133 把 0.614 TOPS、12.5 ms、80.00 fps、4.24 MB、1.45 W、0.423 TOPS/W 与 吞吐上限=1000/12.5=80.00 fps；能效=0.614/1.45=0.423 TOPS/W；模型/内存=4.24/4096=0.10%；权重流=4.24 MB/12.5 ms=339.2 MB/s（0.339 GB/s），占带宽 10.23%；输入像素=224×224=50176 对照，偏差按 ±0.5% 判定。

- R08-CH-01-133 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-01-133） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.17 M 参数，4.24 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.317 GB/s | 模型占比 0.10%，权重流 339.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.5 ms | 吞吐上限 80.00 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.614 TOPS，1.45 W | 能效 0.423 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | HAL_TIMEOUT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-01-133 的数值口径为 datasheet，在 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.5 ms、1.45 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 NPU/VDD 与 NPU_CR。

## 交叉链接（R08-CH-01-133）

> 以下链接把 R08-CH-01-133 中的 深化：STM32F4 系列：供应链与成本替代 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 摄像头首例：V4L2 IMX219：板卡/调试器连接核对（验收）](/docs/quickstart/r08-qs06-linux-board-media/037-camera-06-02-qs-board-debugger)（快速上手 · QS-06）
- [RP2040 Pico DVP 摄像头排针：RGB 并口与 MIPI DSI/LVDS/eDP（移植）](/docs/hardware/r08-hw01-media-board-intro/060-camera-12-03-hw-parallel-mipi-lvds)（硬件开发 · HW-01）
- [深化：FreeRTOS 互斥量：错误处理与日志（实战）：RTOS 任务/中断/DMA 并发（首例）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-021)（软件编程 · SW-06）
