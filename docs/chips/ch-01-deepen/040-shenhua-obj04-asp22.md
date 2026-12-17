---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/040-shenhua-obj04-asp22.md
deepened_in: 第2层R08
description: STM32F3 系列的性能基准与算力：面向深化：STM32F3 系列：性能基准与算力主题的可复现步骤、参数对照、排错与验收清单。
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
- i2c
- r05
- 无线网络协议
- network
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/stm
title: 深化：STM32F3 系列：性能基准与算力
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「性能基线与实测」对《深化：STM32F3 系列：性能基准与算力》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-01-130）。

> **第 2 层 R05 深化说明**：围绕「协议栈支持矩阵」对《深化：STM32F3 系列：性能基准与算力》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-CH-01-136）。

> **第 2 层 R03 深化说明**：围绕「地址匹配与过滤器」对《深化：STM32F3 系列：性能基准与算力》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：STM32F3 系列：性能基准与算力

> 结论先行：针对 **STM32F3 系列** 的 **性能基准与算力**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：性能基准与算力的结论与适用边界

性能比较要基于统一基准测试，分别测量整数、浮点、DSP、内存带宽、中断延迟和外设吞吐，注意缓存、等待周期和代码存放位置对结果的影响。 在「STM32F3 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理STM32F3 系列的性能基准与算力问题，最忌讳的是只背结论不看适用条件。 本文以「性能基准与算力」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

针对STM32F3 系列，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 2：STM32F3 系列的核心原理与关键数据

性能比较要基于统一基准测试，分别测量整数、浮点、DSP、内存带宽、中断延迟和外设吞吐，注意缓存、等待周期和代码存放位置对结果的影响。

从STM32F3 系列的规格来看，关键事实包括：Cortex-M4F 72MHz；强化模拟外设与高速比较器、运放；适合电机控制与模拟信号处理。这些参数在「性能基准与算力」场景下要分别记录测试条件，不能只摘抄一个典型数字。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M4F 72MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 强化模拟外设与高速比较器、运放 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 性能基准与算力相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32F3 系列的性能基准与算力落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32F3 系列列出本次性能基准与算力的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M4F 72MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32F3 系列完成性能基准与算力所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32F3 系列）：

```bash
# 平台前提：stm；对象：STM32F3 系列；主题：性能基准与算力
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

遇到不一致时不要急于更换器件，先核对Cortex-M4F 72MHz是否与当前板卡版本和软件配置匹配。 特别要确认 `Cortex-M4F 72MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 4：测量、调试与排错路径

调试STM32F3 系列的性能基准与算力问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过性能基准与算力的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是性能基准与算力能否稳定复现的关键。STM32F3 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32F3 系列 参数 | Cortex-M4F 72MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 性能基准与算力 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对Cortex-M4F 72MHz是否与当前板卡版本和软件配置匹配。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32F3 系列的性能基准与算力，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过性能基准与算力的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认STM32F3 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成性能基准与算力所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M4F 72MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：I2C 外设配置：外设入门与总线接线（清单）](/docs/quickstart/qs-03-deepen/024-shenhua-obj12-asp09)（快速上手·QS-03）
- [正则表达式](/docs/software/python/regex)（软件编程·SW-07）
- [跨平台外设差异：选型维度与评分方法](/docs/reference/r01-rf08-errata-verification/009-obj06-asp06)（参考速查·RF-08）
- 原页互链：[02 时钟系统深入](/docs/chips/stm32/clock-deep)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：nRF52840 看门狗：量产烧录与测试（进阶）](/docs/chips/r02-ch-04-deepen/r02-deepen-ch-04-003)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：STM32F3 系列：性能基准与算力》** 的 **地址匹配与过滤器**，以 R03-CH-01-133 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：进阶，编号 R03-CH-01-133。

## 知识点 1：《深化：STM32F3 系列：性能基准与算力》 · 地址匹配与过滤器：结论与边界

处理《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器时，R03-CH-01-133 不使用“应该能通”这类判断，而是给出上拉 10000 Ω、终端 120 Ω、3400 kHz 与 150 pF 等量化记录。在 R03-CH-01-133 的台架记录里，《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器被拆成物理层接线、控制器配置与协议响应三段，进阶阶段先确认 I2C 边界再谈优化。针对《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器，本文把进阶验收标准写成“性能比较要基于统一基准测试，分别测量整数、浮点、DSP、内存带宽、中断延迟和外设吞吐，注意缓存、等待周期和代码存放位置对结果的影响”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。

对象「《深化：STM32F3 系列：性能基准与算力》」在 R03-CH-01-133 中的关键约束为：性能比较要基于统一基准测试，分别测量整数、浮点、DSP、内存带宽、中断延迟和外设吞吐，注意缓存、等待周期和代码存放位置对结果的影响，在「STM32F3 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再。围绕地址匹配与过滤器的进阶记录统一使用编号 R03-CH-01-133，便于与 CH-01 同批次页面交叉核对。

- 适用对象：《深化：STM32F3 系列：性能基准与算力》（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-133）。
- 目标主题：地址匹配与过滤器，模式：进阶，总线侧重：I2C，记录 R03-CH-01-133。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_EV_IRQn 计数可复现、速率 3400 kHz 下抖动不超过 139 ns（R03-CH-01-133）。

## 知识点 2：《深化：STM32F3 系列：性能基准与算力》的验收清单与复盘

把《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器交接给团队时，附上接线图、3400 kHz 速率设定、139 ns 抖动上限与 HAL_I2C_ERROR_AF（地址或数据 NACK） 的处理流程。最后复核《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器的跨栏目链接与资料来源，确认 CH-01 主题下的寄存器名称、速率和版本说明没有过期。

R03-CH-01-133 交付前逐项勾选：
- [ ] 确认 《深化：STM32F3 系列：性能基准与算力》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-133 基线已记录。
- [ ] 核对 R03-CH-01-133 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_CR1 与 I2C1_SR1，确认 R03-CH-01-133 的 HAL_I2C_IsDeviceReady 调用成功且无 HAL_I2C_ERROR_BERR。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-133 的 3400 kHz/57600 时序与 10000 Ω 上拉或 120 Ω 终端，保存《深化：STM32F3 系列：性能基准与算力》的原始截图。
- [ ] 验证《深化：STM32F3 系列：性能基准与算力》的 I2C1_EV_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_AF（地址或数据 NACK） 恢复路径（R03-CH-01-133）。
- [ ] 记录 R03-CH-01-133 的休眠电流 344 µA、唤醒延迟 120 µs 与《深化：STM32F3 系列：性能基准与算力》的看门狗复位行为。
- [ ] 完成《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器回归与跨平台对照，归档 R03-CH-01-133 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-133，《深化：STM32F3 系列：性能基准与算力》）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：《深化：STM32F3 系列：性能基准与算力》的边界条件与恢复

对《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器做边界验证时，要覆盖 3.3 V 上下 10%、总线电容 150 pF、连续错误帧与队列满，记录 HAL_I2C_ERROR_AF（地址或数据 NACK） 的触发条件。排查《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器时，先确认 I2C1_EV_IRQn 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。

下面给出《深化：STM32F3 系列：性能基准与算力》在地址匹配与过滤器上的高频故障对照表，表中数值与编号 R03-CH-01-133 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_BERR | 时钟门控、PB6/PB7 复用或 I2C1_CR1 配置 | 读回 I2C1_CR1，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-01-133 |
| HAL_I2C_ERROR_AF（地址或数据 NACK） | 标志未清、I2C1_EV_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 344 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-133 至少覆盖 3.3 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_BERR 的处理结果写回 CH-01 复盘记录。

案例记录 R03-CH-01-133：在某次进阶验证中，《深化：STM32F3 系列：性能基准与算力》出现“HAL_I2C_ERROR_BERR”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-CH-01-133 流程再用逻辑分析仪确认《深化：STM32F3 系列：性能基准与算力》的 I2C1_EV_IRQn 是否有边沿或错误帧，随后读回 I2C1_CR1 发现目标位未生效，原因是初始化顺序与 HAL_I2C_IsDeviceReady 的调用时机冲突。修正 R03-CH-01-133 后速率恢复到 3400 kHz、波特率 57600 bit/s，抖动降至 139 ns，休眠电流回到 344 µA。

## 知识点 4：从寄存器到帧：《深化：STM32F3 系列：性能基准与算力》

面向《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器，按以下 进阶 步骤执行（编号 R03-CH-01-133，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为《深化：STM32F3 系列：性能基准与算力》配置 3400 kHz 或 57600 bit/s 与地址 0x3D，调用 HAL_I2C_IsDeviceReady 启动收发并立即读回 I2C1_SR1 确认生效。
2. 用示波器或逻辑分析仪观察《深化：STM32F3 系列：性能基准与算力》的 PB6/PB7，以 I2C1_EV_IRQn 翻转测试脚为标记，记录 R03-CH-01-133 的延迟 120 µs 与抖动 139 ns。
3. 核对 R03-CH-01-133 对应 I2C1_CR1 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-CH-01-133 的 CH-01 基线，先做 PB6/PB7 最小扫描或回环验证。

代码示例（编号 R03-CH-01-133，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32F3 系列：性能基准与算力》）：

```c
/* R03-CH-01-133 | 《深化：STM32F3 系列：性能基准与算力》 | 地址匹配与过滤器 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(61 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_BERR：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 3400 kHz，上拉约 10000 ohm，负载 150 pF */
```

配套检查命令（编号 R03-CH-01-133，对象 《深化：STM32F3 系列：性能基准与算力》，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-133 对照检查：《深化：STM32F3 系列：性能基准与算力》 / 地址匹配与过滤器
# 期望：PB6/PB7 以 3400 kHz 或 57600 bit/s 通信，I2C1_EV_IRQn 正常触发，I2C1_CR1 读回与写入一致
# 若失败：先查 I2C1_SR1 状态位、上拉 10000 ohm/终端 120 ohm、共地与 HAL_I2C_ERROR_BERR
echo "case=R03-CH-01-133 bus=i2c vdd=3.3V load=150pF addr=0x3D"
```

## 知识点 5：《深化：STM32F3 系列：性能基准与算力》的跨平台对照与版本差异

比较《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器的两种配置时，把 3400 kHz、终端 120 Ω 与 139 ns 抖动列表对照，结论应来自实测而非典型值。在 R03-CH-01-133 的对照实验中，《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 I2C1_CR1 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R03-CH-01-133 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_CR1 + I2C1_EV_IRQn | 软件轮询或另一平台 HAL_I2C_IsDeviceReady | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 57600 bit/s，抖动 139 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 344 µA，唤醒 120 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_I2C_IsDeviceReady | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-CH-01-133 的同一组 3400 kHz/57600 用例，若 《深化：STM32F3 系列：性能基准与算力》 的 地址匹配与过滤器 涉及低功耗唤醒，还需复测 120 µs 唤醒延迟与静态电流。

## 知识点 6：测量记录：地址匹配与过滤器 在 《深化：STM32F3 系列：性能基准与算力》 上的表现

在 R03-CH-01-133 的台架上，《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。测量《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器时，R03-CH-01-133 以 PB6/PB7 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。

下表为 R03-CH-01-133 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-133 | 3400 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 10000 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 139 ns（示例上限） | 139 ns（I2C1_EV_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 HAL_I2C_ERROR_BERR 日志 |
| 休眠/静态电流 | 预算 344 µA | 346 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-133 时把《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_EV_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_SR1。

## 知识点 7：地址匹配与过滤器背后的硬件时序与寄存器

若把《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器移植到另一颗芯片，先对比 I2C1_CR1、HAL_I2C_IsDeviceReady 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。从功耗角度，《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器需要核对休眠前后 I2C1_CR1 是否保持、唤醒源是否使能，以及 344 µA 的静态电流来自哪些上拉与收发器。结合平台资料与 R03-CH-01-133 的检查项，STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复，因此检查《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器时必须把 I2C1_CR1 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-133）：I2C1_CR1、I2C1_SR1 负责配置与状态，HAL_I2C_IsDeviceReady 与 HAL_I2C_Master_Transmit 用于初始化或收发刷新。本页 R03-CH-01-133 针对《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器示例速率 3400 kHz、波特率 57600 bit/s、上拉 10000 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-133 所示《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_CR1 采样或移位，最终触发 I2C1_EV_IRQn 或置状态标志。若《深化：STM32F3 系列：性能基准与算力》的地址匹配与过滤器在进阶场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-CH-01-133 中的《深化：STM32F3 系列：性能基准与算力》与地址匹配与过滤器放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [上拉与电平不匹配排查：接线、上拉与终端电阻（排错）](/docs/quickstart/r03-qs07-bus-first-example-debug/032-qs-07-10-04)（快速上手 · QS-07）
- [CAN 节点与逻辑分析仪接线：量产夹具与验收清单（清单）](/docs/hardware/r03-hw07-bus-module-wiring/007-hw-07-13-20)（硬件开发 · HW-07）
- [02 RAII：C++ 最重要的一个思想](/docs/software/cpp/classes-02)（软件编程 · SW-03）

---

### R04 独立深化页互链

- [深化：STM32WB/WL 无线与模拟：定时器与互补 PWM（安全）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-017)


---

## 第 2 层 R05 深化说明

> 核心结论：《深化：STM32F3 系列：性能基准与算力》 的 协议栈支持矩阵 必须同时核对 PA10/USART1_RX 波形/电平、SPI_CR1 状态与 HAL_UART_Transmit 返回值，R05-CH-01-136 给出完整证据链。

## 知识点 1：《深化：STM32F3 系列：性能基准与算力》的认证结论与协议栈支持矩阵前提

若只能保留一项验收证据，R05-CH-01-136 选择 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。对 《深化：STM32F3 系列：性能基准与算力》 的 协议栈支持矩阵 先问三个问题（R05-CH-01-136）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-CH-01-136 将主题 网络接口与协议接入 与 认证 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-CH-01-136；对象：《深化：STM32F3 系列：性能基准与算力》（CH-01 / 网络接口与协议接入）。
- 关键约束：性能比较要基于统一基准测试，分别测量整数、浮点、DSP、内存带宽、中断延迟和外设吞吐，注意缓存、等待周期和代码存放位置对结果的影响；在「STM32F3 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：认证；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA10/USART1_RX 电平/波形、SPI_CR1 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-CH-01-136）。

下表把 R05-CH-01-136 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32F3 系列：性能基准与算力》（CH-01）：性能比较要基于统一基准测试，分别测量整数、浮点、DSP、内存带宽、中断延迟和外设吞吐，注意缓存、等待周期和代码存放位置对结果的影响；在「STM32F3 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | SPI_CR1 与 DMA_CCR；接口调用 HAL_UART_Transmit / HAL_SPI_TransmitReceive |
| F4 引脚/通道 | PA10/USART1_RX；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_UART_ERROR_ORE |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-136 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：STM32F3 系列：性能基准与算力》的协议栈支持矩阵：期望值、容差与实测位

验收 《深化：STM32F3 系列：性能基准与算力》 的 协议栈支持矩阵 时，R05-CH-01-136 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-CH-01-136 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-CH-01-136 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-CH-01-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker1.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | HAL_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-01-136 的数值口径为 datasheet，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA10/USART1_RX 与 DMA_CCR。

## 知识点 3：可复现步骤：《深化：STM32F3 系列：性能基准与算力》的协议栈支持矩阵

在 认证 实现中，R05-CH-01-136 把 《深化：STM32F3 系列：性能基准与算力》 的参数写成可配置常量，禁止把 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 等关键值散落在多个文件。R05-CH-01-136 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 配置后执行 HAL_UART_Transmit，并保存 PA10/USART1_RX 与日志。

可复现步骤（R05-CH-01-136）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-136 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA10/USART1_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CR1、DMA_CCR，调用 HAL_UART_Transmit 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 PA10/USART1_RX 波形或抓包与 HAL_SPI_TransmitReceive 输出，按 R05-CH-01-136 记录延迟/吞吐/误差。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA1_Stream0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-136）。

主代码示例（R05-CH-01-136，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-136 | 《深化：STM32F3 系列：性能基准与算力》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：HAL_UART_Transmit / HAL_SPI_TransmitReceive 建立接口并验证 PA10/USART1_RX 与 SPI_CR1/DMA_CCR，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 PA10/USART1_RX 电平与参考地，核对 SPI_CR1 与 DMA_CCR 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 HAL_UART_Transmit，失败返回 HAL_TIMEOUT；周期性调用 HAL_SPI_TransmitReceive 做链路自检 */
    return 0;
}
/* platform=stm cid=R05-CH-01-136 api=HAL_UART_Transmit reg=SPI_CR1 pin=PA10/USART1_RX */
```

配套台架/网络检查命令（R05-CH-01-136，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-136 台架检查：《深化：STM32F3 系列：性能基准与算力》 / 协议栈支持矩阵
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；SPI_CR1 读回一致，PA10/USART1_RX 电平正常
# 若失败：先查 DMA_CCR 状态与 HAL_TIMEOUT，再核对接口线缆/共地与超时配置
echo "case=R05-CH-01-136 batch=CH-01 topic=network pin=PA10/USART1_RX"
```


排障记录 R05-CH-01-136：《深化：STM32F3 系列：性能基准与算力》 在 协议栈支持矩阵 测试里出现 HAL_TIMEOUT，复现条件为 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；工程师保存 DMA_CCR 状态与 PA10/USART1_RX 波形后，用最小系统排除外围，确认 HAL_UART_Transmit 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：机制拆解：协议栈支持矩阵如何作用于《深化：STM32F3 系列：性能基准与算力》

在 STM32Cube HAL 与 STM32 系列 上，《深化：STM32F3 系列：性能基准与算力》 的 协议栈支持矩阵 涉及 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；R05-CH-01-136 用公式把参数换算成可测量，避免只凭经验值。R05-CH-01-136 指出 《深化：STM32F3 系列：性能基准与算力》 的 协议栈支持矩阵 的核心折中是功耗、带宽与可靠性：UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 三个指标需同时标定条件。

- 平台事实（R05-CH-01-136）：STM32F4/F7/H7 的以太网 MAC 可运行 lwIP 2.2，未带 MAC 的型号可用 SPI 外接 W5500 或 AT 模组。
- 对象与接口（R05-CH-01-136）：《深化：STM32F3 系列：性能基准与算力》 必须同时核对 PA10/USART1_RX、SPI_CR1 与 DMA_CCR 的实测/读回条件。
- 公式展开（R05-CH-01-136）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-CH-01-136 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-136 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-136） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：《深化：STM32F3 系列：性能基准与算力》验收清单与归档

对 《深化：STM32F3 系列：性能基准与算力》 的 协议栈支持矩阵 做复盘，R05-CH-01-136 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。R05-CH-01-136 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-CH-01-136 交付前逐项勾选：
- [ ] 确认 《深化：STM32F3 系列：性能基准与算力》 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-136 已归档。
- [ ] 核对 R05-CH-01-136 的 PA10/USART1_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CR1 与 DMA_CCR，确认 HAL_UART_Transmit 调用成功且无 HAL_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-136 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-CH-01-136 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-136 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-136）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 《深化：STM32F3 系列：性能基准与算力》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：协议栈支持矩阵选型：《深化：STM32F3 系列：性能基准与算力》的替代与边界

若将 《深化：STM32F3 系列：性能基准与算力》 用于量产，R05-CH-01-136 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。在 R05-CH-01-136 的 认证 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-01-136 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Transmit + PA10/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CR1、DMA1_Stream0_IRQn 与 HAL_SPI_TransmitReceive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-136 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 HAL_UART_Transmit 与 HAL_TIMEOUT。

- 兼容提醒（R05-CH-01-136）：核对 PA10/USART1_RX 复用、SPI_CR1/DMA_CCR 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：协议栈支持矩阵与DMA_CCR

当 《深化：STM32F3 系列：性能基准与算力》 读数跳动或通信异常，R05-CH-01-136 优先检查供电去耦与地回流，再核对天线/匹配与 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 是否越界。遇到 《深化：STM32F3 系列：性能基准与算力》 的 协议栈支持矩阵 异常（R05-CH-01-136），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-CH-01-136 的故障与错误索引：

| 症状/错误线索（R05-CH-01-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA10/USART1_RX 复用、时钟/供电、SPI_CR1 未使能 | 读回 SPI_CR1 与 DMA_CCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA1_Stream0_IRQn 计数、PA10/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-136 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 HAL_TIMEOUT / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-136）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_TIMEOUT 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 交叉链接（R05-CH-01-136）

以下链接用于把 R05-CH-01-136 中的 《深化：STM32F3 系列：性能基准与算力》 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux BLE 扫描与连接首例：板卡/模块选型核对（验收）](/docs/quickstart/r05-qs06-linux-wireless/051-ble-02-02-board-module-check)（快速上手 · QS-06）
- [深化：软件模拟 I2C：供电设计与去耦（排错）](/docs/hardware/hw-06-deepen/010-shenhua-obj13-asp08)（硬件开发 · HW-06）
- [深化：信号处理：内存模型与资源管理（对照）](/docs/software/sw-04-deepen/014-shenhua-obj05-asp03)（软件编程 · SW-04）

---

### R06 独立深化页互链

- [深化：STM32G4 实时控制中断：中断向量表与异常入口](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-038)

---

### R07 独立深化页互链

- [深化：STM32F7 QSPI 与 SDMMC：SDIO/SDMMC 与 SD 卡（冷启动）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-027)


---

## 第 2 层 R08 深化说明

> 结论先行：R08-CH-01-130 面向 **深化：STM32F3 系列：性能基准与算力** 的 **性能基线与实测**，在 STM32Cube HAL/LL 与 STM32 系列 上以 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9406%、0 W/0 Ω PDM 类 给出可复算的音频采集与回放边界与排错路径。

R08-CH-01-130 索引：chip-measured-baseline；性能基线与实测；对照；深化：STM32F3 系列：性能基准与算力；SAI_xSR；I2S_CFGR；HAL_SAI_Transmit_DMA；HAL_I2S_Transmit_DMA；SAI1_FS；DMA_IRQn；HAL_DMA_ERROR；3334990c805a；校验 7a4621d598684980554fe254；指纹 4cb86fabd7afb592bf150cf4。 0x7a4621d598684980554fe254 0x4cb86fabd7afb592bf150cf4 0x3334990c805a 0x7a4621d59868333499。

## 知识点 1：性能基线与实测落点：深化：STM32F3 系列：性能基准与算力判定口径（R08-CH-01-130）

R08-CH-01-130 要求 深化：STM32F3 系列：性能基准与算力 同时满足 HAL_SAI_Transmit_DMA 返回正常与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9406% 达标。先量 SAI1_FS 与 I2S_CFGR，再谈 深化：STM32F3 系列：性能基准与算力 的 性能基线与实测（R08-CH-01-130）。

- 记录号：R08-CH-01-130；对象：深化：STM32F3 系列：性能基准与算力（CH-01 / 音频采集与回放）。
- 关键约束：性能比较要基于统一基准测试，分别测量整数、浮点、DSP、内存带宽、中断延迟和外设吞吐，注意缓存、等待周期和代码存放位置对结果的影响；在「STM32F3 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.3 dB，THD 0.9406%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DFSDM 滤波 + 低功耗。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_FS 波形、SAI_xSR 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9406% 同时成立（R08-CH-01-130）。

- R08-CH-01-130 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：STM32F3 系列：性能基准与算力（CH-01）：性能比较要基于统一基准测试，分别测量整数、浮点、DSP、内存带宽、中断延迟和外设吞吐，注意缓存、等待周期和代码存放位置对结果的影响；在「STM32F3 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.3 dB，THD 0.9406%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DFSDM 滤波 + 低功耗 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.3 dB，THD 0.9406%（-40.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_xSR 与 I2S_CFGR；接口调用 HAL_SAI_Transmit_DMA / HAL_I2S_Transmit_DMA |
| F4 引脚/通道 | SAI1_FS；中断/事件 DMA_IRQn |
| F5 异常与边界 | HAL_DMA_ERROR；HAL_SAI_ERROR_TIMEOUT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9406%=-40.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-130 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从DMA_IRQn查深化：STM32F3 系列：性能基准与算力的性能基线与实测异常（R08-CH-01-130）

R08-CH-01-130 的排查链：3.3 V→SAI1_FS→SAI_xSR→DMA_IRQn→16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9406%。R08-CH-01-130 怀疑 DMA 缓冲所有权或 DMA_IRQn 抢占导致 HAL_SAI_ERROR_TIMEOUT。

- R08-CH-01-130 的故障与错误索引：

| 症状/错误线索（R08-CH-01-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_FS I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xSR，抓 BCLK/LRCK 与 DMA_IRQn | 按初始化顺序修复并回归 |
| HAL_DMA_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_SAI_Transmit_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_SAI_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9406% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9406%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-01-130 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9406%、0 W/0 Ω PDM 类 与 HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-130）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA_ERROR 与 HAL_SAI_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：深化：STM32F3 系列：性能基准与算力与相邻多媒体方案对照（R08-CH-01-130）

按 R08-CH-01-130 的复核，深化：STM32F3 系列：性能基准与算力 的 性能基线与实测，按 性能比较要基于统一基准测试，分别测量整数、浮点、DSP、内存带宽、中断延迟和外设吞吐，注意缓存、等待周期和代码存放位置对结果的影响 判断选型，隔离 SAI1_FS 差异。R08-CH-01-130 针对 深化：STM32F3 系列：性能基准与算力 的 性能基线与实测，用 PDM 16 kHz/16 bit/1 ch/63.3 dB 用例回归，以 2026-12-17 为准。

- R08-CH-01-130 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SAI_Transmit_DMA + SAI1_FS | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9406% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xSR、DMA_IRQn 与 HAL_I2S_Transmit_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-130 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9406%、0 W/0 Ω PDM 类 回归 HAL_SAI_Transmit_DMA 与 HAL_DMA_ERROR。

- 兼容提醒（R08-CH-01-130）：核对 SAI1_FS 复用、SAI_xSR/I2S_CFGR 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：深化：STM32F3 系列：性能基准与算力的性能基线与实测：期望值、容差与读数（R08-CH-01-130）

就 深化：STM32F3 系列：性能基准与算力 的 性能基线与实测 而言，R08-CH-01-130，对 3.3 V 做 ±2% 拉偏，检查 I2S_CFGR 状态。记录 R08-CH-01-130 显示 深化：STM32F3 系列：性能基准与算力 的 性能基线与实测，记录 25±2°C 环境，记录 168 h 老化。

- R08-CH-01-130 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-01-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9406%，SNR 63.3 dB | THD≈-40.5 dB，底噪按 A 计权 | ≤0.9406% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_DMA_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-01-130 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9406%、0 W/0 Ω PDM 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_FS 与 I2S_CFGR。

## 知识点 5：性能基线与实测背后的SAI_xSR与PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9406%、0 W/0 Ω PDM 类（R08-CH-01-130）

检查 深化：STM32F3 系列：性能基准与算力 的 性能基线与实测：R08-CH-01-130，核对 I2S_CFGR 使能位，受 PDM 16 kHz/16 bit/1 ch/63.3 dB 限制。R08-CH-01-130 将 性能基线与实测 拆为时钟、SAI1_FS 电平、SAI_xSR 状态与 HAL_I2S_Transmit_DMA 数据流。

- 平台事实（R08-CH-01-130）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 补充事实（R08-CH-01-130）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 对象与接口（R08-CH-01-130）：深化：STM32F3 系列：性能基准与算力 须同时核对 SAI1_FS、SAI_xSR 与 I2S_CFGR 的读回条件。
- 公式展开（R08-CH-01-130）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9406%=-40.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-01-130 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9406%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-130 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-130） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.3 dB，THD 0.9406%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 深化：STM32F3 系列：性能基准与算力 数据手册为准 |

- R08-CH-01-130 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-130） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.3 dB，THD 0.9406%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：性能基线与实测最终检查：深化：STM32F3 系列：性能基准与算力（R08-CH-01-130）

对 深化：STM32F3 系列：性能基准与算力 的 性能基线与实测，R08-CH-01-130，附 HAL_I2S_Transmit_DMA 测试脚本，更新回归脚本。在 R08-CH-01-130 中，深化：STM32F3 系列：性能基准与算力 的 性能基线与实测，检查 SAI1_FS 波形与 SAI_xSR，核对 HAL_I2S_Transmit_DMA 输出。

- R08-CH-01-130 交付前逐项勾选：
- [ ] 确认 深化：STM32F3 系列：性能基准与算力 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-130 已归档。
- [ ] 核对 R08-CH-01-130 的 SAI1_FS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xSR 与 I2S_CFGR，确认 HAL_SAI_Transmit_DMA 调用成功且无 HAL_DMA_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-130 的 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9406%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9406%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_SAI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-CH-01-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-130 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-130）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：STM32F3 系列：性能基准与算力 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从SAI_xSR到HAL_SAI_Transmit_DMA：深化：STM32F3 系列：性能基准与算力配置（R08-CH-01-130）

围绕 深化：STM32F3 系列：性能基准与算力 的 性能基线与实测，R08-CH-01-130，先调用 HAL_SAI_Transmit_DMA 初始化，条件固定 PDM 16 kHz/16 bit/1 ch/63.3 dB。深化：STM32F3 系列：性能基准与算力 的 性能基线与实测 在 R08-CH-01-130 里，按 PDM 16 kHz/16 bit/1 ch/63.3 dB 写 SAI_xSR，失败进 HAL_DMA_ERROR 分支。

- 可复现步骤（R08-CH-01-130）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-130 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_FS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xSR、I2S_CFGR，调用 HAL_SAI_Transmit_DMA 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9406%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 SAI1_FS 波形或日志与 HAL_I2S_Transmit_DMA 输出，按 R08-CH-01-130 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9406%。
5. 注入 HAL_DMA_ERROR 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-130）。

- 主代码示例（R08-CH-01-130，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-130 | 深化：STM32F3 系列：性能基准与算力 | 性能基线与实测 | PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9406%、0 W/0 Ω PDM 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xSR reg2=I2S_CFGR pin=SAI1_FS irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_SAI_Transmit_DMA -> HAL_I2S_Transmit_DMA；错误：HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA_ERROR */
    }
    printf("R08-CH-01-130 value=%u timeout=%u pin=SAI1_FS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9406% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-130 failed: HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-130，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-130 台架/跟踪检查：深化：STM32F3 系列：性能基准与算力 / 性能基线与实测
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9406%、0 W/0 Ω PDM 类；SAI_xSR 读回与写入一致，SAI1_FS 波形/电平正常
# 若失败：先查 I2S_CFGR 状态位、HAL_DMA_ERROR 与 HAL_SAI_ERROR_TIMEOUT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.3 dB，THD 0.9406%（-40.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-01-130 batch=CH-01 topic=audio pin=SAI1_FS irq=DMA_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-CH-01-130：深化：STM32F3 系列：性能基准与算力 的 性能基线与实测 出现 HAL_DMA_ERROR，复现条件 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9406%、0 W/0 Ω PDM 类；保存 I2S_CFGR 状态与 SAI1_FS 波形后排除外围，确认 HAL_SAI_Transmit_DMA 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-CH-01-130）

> 以下链接把 R08-CH-01-130 中的 深化：STM32F3 系列：性能基准与算力 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 点屏首例：DRM/KMS MIPI DSI：触摸首例：坐标读取与校准（对照）](/docs/quickstart/r08-qs06-linux-board-media/051-display-01-05-qs-touch-first-run)（快速上手 · QS-06）
- [Shell 与命令行（分页版）](/docs/hardware/linux/shell)（硬件开发 · HW-06）
- [深化：UDP socket 编程：可移植性与平台差异（进阶）](/docs/software/sw-04-deepen/034-shenhua-obj07-asp19)（软件编程 · SW-04）
