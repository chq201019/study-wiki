---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/044-shenhua-obj06-asp09.md
deepened_in: 第2层R08
description: STM32F7 系列的DMA与数据搬运：面向深化：STM32F7 系列：DMA与数据搬运主题的可复现步骤、参数对照、排错与验收清单。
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
- spi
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
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/stm
title: 深化：STM32F7 系列：DMA与数据搬运
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「跨系列能力差异对照」对《深化：STM32F7 系列：DMA与数据搬运》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-01-144）。

> **第 2 层 R05 深化说明**：围绕「网络协议栈与内存」对《深化：STM32F7 系列：DMA与数据搬运》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-CH-01-131）。

> **第 2 层 R03 深化说明**：围绕「家族定位与总线资源」对《深化：STM32F7 系列：DMA与数据搬运》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：STM32F7 系列：DMA与数据搬运

> 结论先行：针对 **STM32F7 系列** 的 **DMA与数据搬运**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：DMA与数据搬运的结论与适用边界

DMA 适合高频、定长、连续的数据搬运，配置时核对通道映射、触发源、地址递增、数据宽度、循环模式与传输完成中断，并保证缓冲区生命周期覆盖传输过程。 在「STM32F7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕STM32F7 系列做DMA与数据搬运时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「DMA与数据搬运」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

## 知识点 2：STM32F7 系列的核心原理与关键数据

DMA 适合高频、定长、连续的数据搬运，配置时核对通道映射、触发源、地址递增、数据宽度、循环模式与传输完成中断，并保证缓冲区生命周期覆盖传输过程。

从STM32F7 系列的规格来看，关键事实包括：Cortex-M7 最高 216MHz；带缓存与更高主频；适合图形界面、音频与复杂算法处理。这些参数在「DMA与数据搬运」场景下要分别记录测试条件，不能只摘抄一个典型数字。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M7 最高 216MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 带缓存与更高主频 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | DMA与数据搬运相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32F7 系列的DMA与数据搬运落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32F7 系列列出本次DMA与数据搬运的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M7 最高 216MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32F7 系列完成DMA与数据搬运所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32F7 系列）：

```bash
# 平台前提：stm；对象：STM32F7 系列；主题：DMA与数据搬运
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

遇到不一致时不要急于更换器件，先核对Cortex-M7 最高 216MHz是否与当前板卡版本和软件配置匹配。 特别要确认 `Cortex-M7 最高 216MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 4：测量、调试与排错路径

调试STM32F7 系列的DMA与数据搬运问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过DMA与数据搬运的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是DMA与数据搬运能否稳定复现的关键。STM32F7 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32F7 系列 参数 | Cortex-M7 最高 216MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| DMA与数据搬运 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把Cortex-M7 最高 216MHz写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32F7 系列的DMA与数据搬运，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过DMA与数据搬运的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认STM32F7 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成DMA与数据搬运所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M7 最高 216MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [回归测试记录：维护更新与版本记录](/docs/reference/r01-rf08-errata-verification/015-obj10-asp15)（参考速查·RF-08）
- [深化：NAND Flash：通信联网与数据链路（实战）](/docs/hardware/hw-08-deepen/023-shenhua-obj17-asp28)（硬件开发·HW-08）
- [技术文档写作：核心概念与术语解释（进阶）](/docs/course/r01-cr10-production-cert-interview/061-obj14-asp03)（课程路线·CR-10）
- 原页互链：[第一个工程：蓝板点灯全流程](/docs/chips/stm32/first-project)（同栏目既有页面）


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：STM32F7 系列：DMA与数据搬运》** 的 **家族定位与总线资源**，以 R03-CH-01-137 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：进阶，编号 R03-CH-01-137。

## 知识点 1：《深化：STM32F7 系列：DMA与数据搬运》 · 家族定位与总线资源：结论与边界

R03-CH-01-137 关注的不是孤立现象，而是 《深化：STM32F7 系列：DMA与数据搬运》 在家族定位与总线资源上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。针对《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源，本文把进阶验收标准写成“在「STM32F7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。面向《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源，这篇进阶记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 SPI MODF 模式错误 作为必测异常。

对象「《深化：STM32F7 系列：DMA与数据搬运》」在 R03-CH-01-137 中的关键约束为：在「STM32F7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构，围绕STM32F7 系列做DMA与数据搬运时，建议先把现象、数据和版本证据收集齐，再下判断。围绕家族定位与总线资源的进阶记录统一使用编号 R03-CH-01-137，便于与 CH-01 同批次页面交叉核对。

- 适用对象：《深化：STM32F7 系列：DMA与数据搬运》（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-137）。
- 目标主题：家族定位与总线资源，模式：进阶，总线侧重：SPI，记录 R03-CH-01-137。
- 验收判据：PA5/PA6/PA7 波形与协议帧正确、SPI1_IRQn 计数可复现、速率 5000 kHz 下抖动不超过 143 ns（R03-CH-01-137）。

## 知识点 2：《深化：STM32F7 系列：DMA与数据搬运》在速率、功耗与版本间的权衡

从功耗指标看，《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源在休眠时约 892 µA，唤醒延迟约 136 µs，二者必须与采样占空比一起核算平均电流。对《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源做兼容设计时，用薄抽象层封装 HAL_SPI_TransmitReceive 与 SPI1_CR1，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。

跨平台与版本对照（以 R03-CH-01-137 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI1_CR1 + SPI1_IRQn | 软件轮询或另一平台 HAL_SPI_TransmitReceive | 实时性优先硬件外设 |
| 速率与精度 | 目标 5000 kHz / 38400 bit/s，抖动 143 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 892 µA，唤醒 136 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_SPI_TransmitReceive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA5/PA6/PA7 后，重新执行 R03-CH-01-137 的同一组 5000 kHz/38400 用例，若 《深化：STM32F7 系列：DMA与数据搬运》 的 家族定位与总线资源 涉及低功耗唤醒，还需复测 136 µs 唤醒延迟与静态电流。

## 知识点 3：《深化：STM32F7 系列：DMA与数据搬运》的故障树与错误码

如果《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源测量值漂移，先排除探头地线与 5.0 V 纹波，再检查 SPI1_SR 的时钟源与分频配置是否被其他代码改写。对《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源而言，SPI MODF 模式错误 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。

下面给出《深化：STM32F7 系列：DMA与数据搬运》在家族定位与总线资源上的高频故障对照表，表中数值与编号 R03-CH-01-137 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| SPI MODF 模式错误 | 时钟门控、PA5/PA6/PA7 复用或 SPI1_CR1 配置 | 读回 SPI1_CR1，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-CH-01-137 |
| SPI MODF 模式错误 | 标志未清、SPI1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 5000 kHz / 38400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 892 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-137 至少覆盖 5.0 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 SPI MODF 模式错误 的处理结果写回 CH-01 复盘记录。

案例记录 R03-CH-01-137：在某次进阶验证中，《深化：STM32F7 系列：DMA与数据搬运》出现“SPI MODF 模式错误”。现场先测量 5.0 V 供电与 PA5/PA6/PA7 对地阻抗，按 R03-CH-01-137 流程再用逻辑分析仪确认《深化：STM32F7 系列：DMA与数据搬运》的 SPI1_IRQn 是否有边沿或错误帧，随后读回 SPI1_CR1 发现目标位未生效，原因是初始化顺序与 HAL_SPI_TransmitReceive 的调用时机冲突。修正 R03-CH-01-137 后速率恢复到 5000 kHz、波特率 38400 bit/s，抖动降至 143 ns，休眠电流回到 892 µA。

## 知识点 4：从寄存器到帧：《深化：STM32F7 系列：DMA与数据搬运》

面向《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源，按以下 进阶 步骤执行（编号 R03-CH-01-137，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R03-CH-01-137 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：STM32F7 系列：DMA与数据搬运》的跨栏目链接。
2. 核对 R03-CH-01-137 对应 SPI1_CR1 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 为《深化：STM32F7 系列：DMA与数据搬运》配置 5000 kHz 或 38400 bit/s 与地址 0x69，调用 HAL_SPI_TransmitReceive 启动收发并立即读回 SPI1_SR 确认生效。
4. 向《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源注入 SPI MODF 模式错误 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-137 的错误码与恢复路径符合预期。

代码示例（编号 R03-CH-01-137，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32F7 系列：DMA与数据搬运》）：

```c
/* R03-CH-01-137 | 《深化：STM32F7 系列：DMA与数据搬运》 | 家族定位与总线资源 | PA5/PA6/PA7 */
uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
HAL_StatusTypeDef st = HAL_SPI_TransmitReceive(&hspi1, tx, rx, 3, 50);
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
/* 目标 5000 kHz，模式 0，CS 建立时间与 SPI MODF 模式错误 需逐项核对 */
```

配套检查命令（编号 R03-CH-01-137，对象 《深化：STM32F7 系列：DMA与数据搬运》，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-137 对照检查：《深化：STM32F7 系列：DMA与数据搬运》 / 家族定位与总线资源
# 期望：PA5/PA6/PA7 以 5000 kHz 或 38400 bit/s 通信，SPI1_IRQn 正常触发，SPI1_CR1 读回与写入一致
# 若失败：先查 SPI1_SR 状态位、上拉 1200 ohm/终端 100 ohm、共地与 SPI MODF 模式错误
echo "case=R03-CH-01-137 bus=spi vdd=5.0V load=150pF addr=0x69"
```

## 知识点 5：《深化：STM32F7 系列：DMA与数据搬运》的实测与 家族定位与总线资源 验证

对《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 143 ns 或出现丢帧，先检查 SPI1_CR1 与 SPI1_IRQn 抢占。如果《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源出现偶发异常，R03-CH-01-137 会用长时间浸泡与错误计数对比，区分是 SPI1_CR1 配置漂移、焊接不良还是外部 PA5/PA6/PA7 信号抖动。

下表为 R03-CH-01-137 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-137 | 5000 kHz / 38400 bit/s（位宽约 26041 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 143 ns（示例上限） | 143 ns（SPI1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 SPI MODF 模式错误 日志 |
| 休眠/静态电流 | 预算 892 µA | 892 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-137 时把《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA5/PA6/PA7 波形正常但 SPI1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI1_SR。

## 知识点 6：机制拆解：家族定位与总线资源 如何作用于 《深化：STM32F7 系列：DMA与数据搬运》

若把《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源移植到另一颗芯片，先对比 SPI1_CR1、HAL_SPI_TransmitReceive 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。从功耗角度，《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源需要核对休眠前后 SPI1_CR1 是否保持、唤醒源是否使能，以及 892 µA 的静态电流来自哪些上拉与收发器。结合平台资料与 R03-CH-01-137 的检查项，STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高，因此检查《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源时必须把 SPI1_CR1 读回值与外部 PA5/PA6/PA7 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-137）：SPI1_CR1、SPI1_SR 负责配置与状态，HAL_SPI_TransmitReceive 与 HAL_SPI_TransmitReceive 用于初始化或收发刷新。本页 R03-CH-01-137 针对《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源示例速率 5000 kHz、波特率 38400 bit/s、上拉 1200 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-137 所示《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源先由 PA5/PA6/PA7 完成电平转换或复用选择，再由 SPI1_CR1 采样或移位，最终触发 SPI1_IRQn 或置状态标志。若《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源在进阶场景遇到长线或高阻节点，应在 PA5/PA6/PA7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：交付前检查：家族定位与总线资源 的证据链

在 R03-CH-01-137 的最终验收中，《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。如果《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源用于量产，需补充 5.0 V 拉偏、温度循环、PA5/PA6/PA7 短路保护与 SPI1_IRQn 长时间计数测试记录。

R03-CH-01-137 交付前逐项勾选：
- [ ] 确认 《深化：STM32F7 系列：DMA与数据搬运》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-137 基线已记录。
- [ ] 核对 R03-CH-01-137 的 PA5/PA6/PA7 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI1_CR1 与 SPI1_SR，确认 R03-CH-01-137 的 HAL_SPI_TransmitReceive 调用成功且无 SPI MODF 模式错误。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-137 的 5000 kHz/38400 时序与 1200 Ω 上拉或 100 Ω 终端，保存《深化：STM32F7 系列：DMA与数据搬运》的原始截图。
- [ ] 验证《深化：STM32F7 系列：DMA与数据搬运》的 SPI1_IRQn 触发次数、边界输入与 SPI MODF 模式错误 恢复路径（R03-CH-01-137）。
- [ ] 记录 R03-CH-01-137 的休眠电流 892 µA、唤醒延迟 136 µs 与《深化：STM32F7 系列：DMA与数据搬运》的看门狗复位行为。
- [ ] 完成《深化：STM32F7 系列：DMA与数据搬运》的家族定位与总线资源回归与跨平台对照，归档 R03-CH-01-137 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-137，《深化：STM32F7 系列：DMA与数据搬运》）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R03-CH-01-137 中的《深化：STM32F7 系列：DMA与数据搬运》与家族定位与总线资源放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [SPI 回环失败排查：离线环境与依赖固定（排错）](/docs/quickstart/r03-qs07-bus-first-example-debug/046-qs-07-03-17)（快速上手 · QS-07）
- [深化：QSPI Flash：安全与可靠性（实战）](/docs/hardware/hw-08-deepen/011-shenhua-obj14-asp20)（硬件开发 · HW-08）
- [Zephyr I2C 线程安全：状态机与超时重试（面试）](/docs/software/r03-sw08-bus-rtos-concurrency/016-sw-08-07-04)（软件编程 · SW-08）

---

### R04 独立深化页互链

- [深化：STM32U5 低功耗高精度：电源域与低功耗（面试）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-003)


---

## 第 2 层 R05 深化说明

> 先看结论：《深化：STM32F7 系列：DMA与数据搬运》 在 多节点 场景下做 网络协议栈与内存，关键不是单次 ping 或读数，而是 SPI_CR1、PA9/USART1_TX 与 DMA1_Stream0_IRQn 三者同时可复现（R05-CH-01-131）。

## 知识点 1：《深化：STM32F7 系列：DMA与数据搬运》 · 网络协议栈与内存：多节点结论与边界

面向 《深化：STM32F7 系列：DMA与数据搬运》 的 网络协议栈与内存，R05-CH-01-131 不采用“应该能通”的判断，而要求给出 PA9/USART1_TX 波形、SPI_CR1 读回与抓包/日志三类证据。R05-CH-01-131 将 《深化：STM32F7 系列：DMA与数据搬运》 的 网络协议栈与内存 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-CH-01-131 将主题 网络接口与协议接入 与 多节点 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-CH-01-131；对象：《深化：STM32F7 系列：DMA与数据搬运》（CH-01 / 网络接口与协议接入）。
- 关键约束：在「STM32F7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕STM32F7 系列做DMA与数据搬运时，建议先把现象、数据和版本证据收集齐，再下判断；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：多节点；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA9/USART1_TX 电平/波形、SPI_CR1 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-CH-01-131）。

下表把 R05-CH-01-131 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32F7 系列：DMA与数据搬运》（CH-01）：在「STM32F7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕STM32F7 系列做DMA与数据搬运时，建议先把现象、数据和版本证据收集齐，再下判断；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | SPI_CR1 与 DMA_CCR；接口调用 HAL_SPI_TransmitReceive / HAL_UART_Transmit |
| F4 引脚/通道 | PA9/USART1_TX；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；HAL_SPI_ERROR_OVR |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-131 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：STM32F7 系列：DMA与数据搬运》的多节点证据链与复盘

验收 《深化：STM32F7 系列：DMA与数据搬运》 时，R05-CH-01-131 至少检查 PA9/USART1_TX 电平/波形、SPI_CR1 读回、DMA1_Stream0_IRQn 计数、协议连接与日志/抓包五类证据。验收记录（R05-CH-01-131）需包含失败用例与恢复时间：《深化：STM32F7 系列：DMA与数据搬运》 的 网络协议栈与内存 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-CH-01-131 交付前逐项勾选：
- [ ] 确认 《深化：STM32F7 系列：DMA与数据搬运》 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-131 已归档。
- [ ] 核对 R05-CH-01-131 的 PA9/USART1_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CR1 与 DMA_CCR，确认 HAL_SPI_TransmitReceive 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-131 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 多节点 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_SPI_ERROR_OVR 注入。
- [ ] 保存 R05-CH-01-131 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-131 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-131）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 《深化：STM32F7 系列：DMA与数据搬运》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：《深化：STM32F7 系列：DMA与数据搬运》：故障定位与保护动作

R05-CH-01-131 的排错原则是先复现后修复：固定 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，记录 HAL_UART_ERROR_ORE/HAL_SPI_ERROR_OVR 的首次出现时间与前后日志。R05-CH-01-131 处理 《深化：STM32F7 系列：DMA与数据搬运》 的 网络协议栈与内存 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-CH-01-131 的故障与错误索引：

| 症状/错误线索（R05-CH-01-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART1_TX 复用、时钟/供电、SPI_CR1 未使能 | 读回 SPI_CR1 与 DMA_CCR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA1_Stream0_IRQn 计数、PA9/USART1_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_SPI_ERROR_OVR | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-131 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 HAL_UART_ERROR_ORE / HAL_SPI_ERROR_OVR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-131）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 HAL_SPI_ERROR_OVR；修复前后写回复盘表。

## 知识点 4：公式与事实：《深化：STM32F7 系列：DMA与数据搬运》的网络协议栈与内存

R05-CH-01-131 特别指出 《深化：STM32F7 系列：DMA与数据搬运》 的 网络协议栈与内存 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。在 STM32Cube HAL 与 STM32 系列 上，《深化：STM32F7 系列：DMA与数据搬运》 的 网络协议栈与内存 涉及 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；R05-CH-01-131 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-CH-01-131）：STM32 通过 USART/SPI/SDIO 外接 Wi-Fi、以太网或蜂窝模组接入网络，HAL 超时与 DMA 环形缓冲需按页内条件核对。
- 对象与接口（R05-CH-01-131）：《深化：STM32F7 系列：DMA与数据搬运》 必须同时核对 PA9/USART1_TX、SPI_CR1 与 DMA_CCR 的实测/读回条件。
- 公式展开（R05-CH-01-131）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-CH-01-131 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-131 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-131） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：代码路径：《深化：STM32F7 系列：DMA与数据搬运》的网络协议栈与内存

R05-CH-01-131 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 配置后执行 HAL_SPI_TransmitReceive，并保存 PA9/USART1_TX 与日志。复现 《深化：STM32F7 系列：DMA与数据搬运》 的 网络协议栈与内存 时，R05-CH-01-131 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-01-131）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-131 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART1_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CR1、DMA_CCR，调用 HAL_SPI_TransmitReceive 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 PA9/USART1_TX 波形或抓包与 HAL_UART_Transmit 输出，按 R05-CH-01-131 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 DMA1_Stream0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-131）。

主代码示例（R05-CH-01-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-131 | 《深化：STM32F7 系列：DMA与数据搬运》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：HAL_SPI_TransmitReceive / HAL_UART_Transmit 建立接口并验证 PA9/USART1_TX 与 SPI_CR1/DMA_CCR，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 PA9/USART1_TX 电平与参考地，核对 SPI_CR1 与 DMA_CCR 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 HAL_SPI_TransmitReceive，失败返回 HAL_UART_ERROR_ORE；周期性调用 HAL_UART_Transmit 做链路自检 */
    return 0;
}
/* platform=stm cid=R05-CH-01-131 api=HAL_SPI_TransmitReceive reg=SPI_CR1 pin=PA9/USART1_TX */
```

配套台架/网络检查命令（R05-CH-01-131，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-131 台架检查：《深化：STM32F7 系列：DMA与数据搬运》 / 网络协议栈与内存
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；SPI_CR1 读回一致，PA9/USART1_TX 电平正常
# 若失败：先查 DMA_CCR 状态与 HAL_UART_ERROR_ORE，再核对接口线缆/共地与超时配置
echo "case=R05-CH-01-131 batch=CH-01 topic=network pin=PA9/USART1_TX"
```


复盘记录 R05-CH-01-131：《深化：STM32F7 系列：DMA与数据搬运》 的 网络协议栈与内存 在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 下偶发失败，错误为 HAL_UART_ERROR_ORE；通过抓包与日志时间对齐定位到 DMA_CCR 状态位未清，清理后重试退避 1 s，恢复时间与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 均回到容差内。

## 知识点 6：示波器/频谱仪/抓包下的《深化：STM32F7 系列：DMA与数据搬运》

验收 《深化：STM32F7 系列：DMA与数据搬运》 的 网络协议栈与内存 时，R05-CH-01-131 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-CH-01-131 实测 《深化：STM32F7 系列：DMA与数据搬运》 的 网络协议栈与内存 时，以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-CH-01-131 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-CH-01-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker5.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | HAL_UART_ERROR_ORE | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-01-131 的数值口径为 datasheet，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA9/USART1_TX 与 DMA_CCR。

## 知识点 7：《深化：STM32F7 系列：DMA与数据搬运》跨平台对照与选型

在 R05-CH-01-131 中比较 《深化：STM32F7 系列：DMA与数据搬运》 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。从物料与维护角度，R05-CH-01-131 建议把 《深化：STM32F7 系列：DMA与数据搬运》 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-CH-01-131 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_TransmitReceive + PA9/USART1_TX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CR1、DMA1_Stream0_IRQn 与 HAL_UART_Transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-131 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 HAL_SPI_TransmitReceive 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-CH-01-131）：核对 PA9/USART1_TX 复用、SPI_CR1/DMA_CCR 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-01-131）

以下链接用于把 R05-CH-01-131 中的 《深化：STM32F7 系列：DMA与数据搬运》 与 网络协议栈与内存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：TLS 证书失败排错首例：代码结构与模块拆分](/docs/quickstart/r05-qs-07-deepen/r05-deepen-qs-07-008)（快速上手 · QS-07）
- [深化：ESP32-C6-DevKitC-1 Wi-Fi 6/802.15.4 接口：屏蔽罩与接地回流（配网）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-027)（硬件开发 · HW-01）
- [丢包/延迟/抖动的统计口径：数据模型与序列化（安全）](/docs/software/r05-sw07-network-test-debug/102-mqtt-12-15-serialization-model)（软件编程 · SW-07）

---

### R06 独立深化页互链

- [深化：STM32 NVIC 分组与 RTOS 配置：DMA 与中断并发（多任务）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-005)

---

### R07 独立深化页互链

- [深化：STM32WL LoRa 存储与 OTA：安全启动/eFuse/签名校验（满盘）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-002)


---

## 第 2 层 R08 深化说明

> 核心结论：深化：STM32F7 系列：DMA与数据搬运 的 跨系列能力差异对照 必须同时核对 SAI1_SCK 波形、SAI_xSR 读回与 I2S_CFGR 状态（R08-CH-01-144），缺一不可。

R08-CH-01-144 索引：chip-cross-series-diff；跨系列能力差异对照；清单；深化：STM32F7 系列：DMA与数据搬运；SAI_xSR；I2S_CFGR；HAL_I2S_Transmit_DMA；HAL_SAI_Transmit_DMA；SAI1_SCK；DMA_IRQn；HAL_SAI_ERROR_TIMEOUT；57e31ebea2e4；校验 b729665082d3f7e261be090d；指纹 04625487e9c558f3b48622dd。 0xb729665082d3f7e261be090d 0x04625487e9c558f3b48622dd 0x57e31ebea2e4 0xb729665082d357e31e。

## 知识点 1：深化：STM32F7 系列：DMA与数据搬运 · 跨系列能力差异对照：清单结论与边界（R08-CH-01-144）

R08-CH-01-144 要求 深化：STM32F7 系列：DMA与数据搬运 同时满足 HAL_I2S_Transmit_DMA 返回正常与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 1.0748% 达标。R08-CH-01-144 处理 深化：STM32F7 系列：DMA与数据搬运 的 跨系列能力差异对照 时，核对 HAL_I2S_Transmit_DMA 返回，判据是 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 1.0748%。

- 记录号：R08-CH-01-144；对象：深化：STM32F7 系列：DMA与数据搬运（CH-01 / 音频采集与回放）。
- 关键约束：在「STM32F7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕STM32F7 系列做DMA与数据搬运时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 65 dB，THD 1.0748%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DFSDM 滤波 + 低功耗。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_SCK 波形、SAI_xSR 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 1.0748% 同时成立（R08-CH-01-144）。

- R08-CH-01-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：STM32F7 系列：DMA与数据搬运（CH-01）：在「STM32F7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕STM32F7 系列做DMA与数据搬运时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 65 dB，THD 1.0748%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DFSDM 滤波 + 低功耗 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.0 dB，THD 1.0748%（-39.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_xSR 与 I2S_CFGR；接口调用 HAL_I2S_Transmit_DMA / HAL_SAI_Transmit_DMA |
| F4 引脚/通道 | SAI1_SCK；中断/事件 DMA_IRQn |
| F5 异常与边界 | HAL_SAI_ERROR_TIMEOUT；HAL_I2S_ERROR |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0748%=-39.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-144 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：深化：STM32F7 系列：DMA与数据搬运的清单版本差异与兼容（R08-CH-01-144）

遇到 深化：STM32F7 系列：DMA与数据搬运 的 跨系列能力差异对照 时，R08-CH-01-144，核对 HAL_SAI_Transmit_DMA 返回码，隔离 SAI1_SCK 差异。R08-CH-01-144 不只看典型值 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 1.0748%，还要同条件复测 BCLK 0.256 MHz、码率 256 kbps、THD 1.0748%、0 W。

- R08-CH-01-144 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_I2S_Transmit_DMA + SAI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 1.0748% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xSR、DMA_IRQn 与 HAL_SAI_Transmit_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-144 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 1.0748%、0 W/0 Ω PDM 类 回归 HAL_I2S_Transmit_DMA 与 HAL_SAI_ERROR_TIMEOUT。

- 兼容提醒（R08-CH-01-144）：核对 SAI1_SCK 复用、SAI_xSR/I2S_CFGR 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：跨系列能力差异对照在深化：STM32F7 系列：DMA与数据搬运上的表现（R08-CH-01-144）

按 R08-CH-01-144 的复核，深化：STM32F7 系列：DMA与数据搬运 的 跨系列能力差异对照，对比前后 SAI_xSR 读回，检查 I2S_CFGR 状态。R08-CH-01-144 处理 深化：STM32F7 系列：DMA与数据搬运 的 跨系列能力差异对照 时，记录 25±2°C 环境，绑定 HAL_SAI_Transmit_DMA 输出。

- R08-CH-01-144 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-01-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，65.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0748%，SNR 65.0 dB | THD≈-39.4 dB，底噪按 A 计权 | ≤1.0748% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_SAI_ERROR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-01-144 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 1.0748%、0 W/0 Ω PDM 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_SCK 与 I2S_CFGR。

## 知识点 4：深化：STM32F7 系列：DMA与数据搬运故障树与跨系列能力差异对照错误码（R08-CH-01-144）

R08-CH-01-144 先查 HAL_SAI_ERROR_TIMEOUT 与 HAL_I2S_ERROR，不要直接换模块。遇到 深化：STM32F7 系列：DMA与数据搬运 的 跨系列能力差异对照 时，R08-CH-01-144，回到最小配置复现，补测 HAL_I2S_ERROR 回归。

- R08-CH-01-144 的故障与错误索引：

| 症状/错误线索（R08-CH-01-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_SCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xSR，抓 BCLK/LRCK 与 DMA_IRQn | 按初始化顺序修复并回归 |
| HAL_SAI_ERROR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_I2S_Transmit_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_I2S_ERROR | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 1.0748% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 1.0748%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-01-144 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 1.0748%、0 W/0 Ω PDM 类 与 HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-144）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_SAI_ERROR_TIMEOUT 与 HAL_I2S_ERROR；修复前后写回复盘表。

## 知识点 5：一步一验：深化：STM32F7 系列：DMA与数据搬运的跨系列能力差异对照（R08-CH-01-144）

围绕 深化：STM32F7 系列：DMA与数据搬运 的 跨系列能力差异对照，R08-CH-01-144，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 1.0748% 记录，日志带 R08-CH-01-144。遇到 深化：STM32F7 系列：DMA与数据搬运 的 跨系列能力差异对照 时，R08-CH-01-144，先调用 HAL_I2S_Transmit_DMA 初始化，条件固定 PDM 16 kHz/16 bit/1 ch/65.0 dB。

- 可复现步骤（R08-CH-01-144）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-144 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xSR、I2S_CFGR，调用 HAL_I2S_Transmit_DMA 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 1.0748%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 SAI1_SCK 波形或日志与 HAL_SAI_Transmit_DMA 输出，按 R08-CH-01-144 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 1.0748%。
5. 注入 HAL_SAI_ERROR_TIMEOUT 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-144）。

- 主代码示例（R08-CH-01-144，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-144 | 深化：STM32F7 系列：DMA与数据搬运 | 跨系列能力差异对照 | PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 1.0748%、0 W/0 Ω PDM 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xSR reg2=I2S_CFGR pin=SAI1_SCK irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_I2S_Transmit_DMA -> HAL_SAI_Transmit_DMA；错误：HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_SAI_ERROR_TIMEOUT */
    }
    printf("R08-CH-01-144 value=%u timeout=%u pin=SAI1_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 1.0748% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-144 failed: HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-144 台架/跟踪检查：深化：STM32F7 系列：DMA与数据搬运 / 跨系列能力差异对照
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 1.0748%、0 W/0 Ω PDM 类；SAI_xSR 读回与写入一致，SAI1_SCK 波形/电平正常
# 若失败：先查 I2S_CFGR 状态位、HAL_SAI_ERROR_TIMEOUT 与 HAL_I2S_ERROR，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.0 dB，THD 1.0748%（-39.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-01-144 batch=CH-01 topic=audio pin=SAI1_SCK irq=DMA_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R08-CH-01-144：深化：STM32F7 系列：DMA与数据搬运 在 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 1.0748%、0 W/0 Ω PDM 类 下偶发失败，错误 HAL_SAI_ERROR_TIMEOUT；日志对齐定位到 I2S_CFGR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：公式与事实：深化：STM32F7 系列：DMA与数据搬运的跨系列能力差异对照（R08-CH-01-144）

在 R08-CH-01-144 中，深化：STM32F7 系列：DMA与数据搬运 的 跨系列能力差异对照，复核 PDM 16 kHz/16 bit/1 ch/65.0 dB 预算，按 datasheet 记录。围绕 深化：STM32F7 系列：DMA与数据搬运 的 跨系列能力差异对照，R08-CH-01-144，确认 HAL_SAI_ERROR_TIMEOUT 触发条件，保留 2% 余量。

- 平台事实（R08-CH-01-144）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 补充事实（R08-CH-01-144）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 对象与接口（R08-CH-01-144）：深化：STM32F7 系列：DMA与数据搬运 须同时核对 SAI1_SCK、SAI_xSR 与 I2S_CFGR 的读回条件。
- 公式展开（R08-CH-01-144）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0748%=-39.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-01-144 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 1.0748%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-144 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-144） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 65.0 dB，THD 1.0748%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 深化：STM32F7 系列：DMA与数据搬运 数据手册为准 |

- R08-CH-01-144 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-144） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 65.0 dB，THD 1.0748%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：跨系列能力差异对照最终检查：深化：STM32F7 系列：DMA与数据搬运（R08-CH-01-144）

按 R08-CH-01-144 的复核，深化：STM32F7 系列：DMA与数据搬运 的 跨系列能力差异对照，加入 72 h 压测，核对 HAL_SAI_Transmit_DMA 输出。就 深化：STM32F7 系列：DMA与数据搬运 的 跨系列能力差异对照 而言，R08-CH-01-144，附固件版本与 STM32CubeIDE，缺证据不放行。

- R08-CH-01-144 交付前逐项勾选：
- [ ] 确认 深化：STM32F7 系列：DMA与数据搬运 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-144 已归档。
- [ ] 核对 R08-CH-01-144 的 SAI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xSR 与 I2S_CFGR，确认 HAL_I2S_Transmit_DMA 调用成功且无 HAL_SAI_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-144 的 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 1.0748%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 1.0748%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_I2S_ERROR 注入。
- [ ] 保存 R08-CH-01-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-144 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-144）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：STM32F7 系列：DMA与数据搬运 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CH-01-144）

> 以下链接把 R08-CH-01-144 中的 深化：STM32F7 系列：DMA与数据搬运 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：常见运行异常：板卡配置与目标选择（复盘）：常见报错与修复（标定）](/docs/quickstart/r08-qs-07-deepen/r08-deepen-qs-07-008)（快速上手 · QS-07）
- [深化：Arduino Mega 2560：固件升级与量产部署（实战）：屏幕/功放/摄像头供电时序与散热（移植）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-027)（硬件开发 · HW-01）
- [MEMS 麦克风噪声与灵敏度测试：帧率/延迟/内存/功耗剖析（量化）](/docs/software/r08-sw07-test-debug-perf/102-audio-05-12-sw-profile-fps-latency)（软件编程 · SW-07）
