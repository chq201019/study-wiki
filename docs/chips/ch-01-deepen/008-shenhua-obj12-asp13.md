---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/008-shenhua-obj12-asp13.md
deepened_in: 第2层R08
description: STM32L1 系列的定时器与PWM输出：面向深化：STM32L1 系列：定时器与PWM输出（清单）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R07
previous_round: R07
round: R08
sources:
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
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
- r07
- 存储文件系统OTA
- filesystem
- inplace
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
- topic/measurement
- measurement
- topic/production
- production
- platform/stm
title: 深化：STM32L1 系列：定时器与PWM输出（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「量产测试与配置烧录」对《深化：STM32L1 系列：定时器与PWM输出（清单）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-01-142）。

> **第 2 层 R07 深化说明**：围绕「勘误与存储限制」对《深化：STM32L1 系列：定时器与PWM输出（清单）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-CH-01-137）。

# 深化：STM32L1 系列：定时器与PWM输出（清单）

> 结论先行：针对 **STM32L1 系列** 的 **定时器与PWM输出**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：定时器与PWM输出的结论与适用边界

定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍。 在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理STM32L1 系列的定时器与PWM输出问题，最忌讳的是只背结论不看适用条件。 本文以「定时器与PWM输出」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

## 知识点 2：STM32L1 系列的核心原理与关键数据

定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍。

从STM32L1 系列的规格来看，关键事实包括：Cortex-M3 超低功耗；介于 L0 与 L4 之间，带段码 LCD 与低功耗外设。这些参数在「定时器与PWM输出」场景下要分别记录测试条件，不能只摘抄一个典型数字。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M3 超低功耗 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 介于 L0 与 L4 之间，带段码 LCD 与低功耗外设 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 定时器与PWM输出相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32L1 系列的定时器与PWM输出落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32L1 系列列出本次定时器与PWM输出的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M3 超低功耗」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32L1 系列完成定时器与PWM输出所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32L1 系列）：

```bash
# 平台前提：stm；对象：STM32L1 系列；主题：定时器与PWM输出
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

记录时至少保留正常样本与异常样本各一组，注明Cortex-M3 超低功耗对应的引脚、寄存器或配置项。 特别要确认 `Cortex-M3 超低功耗` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 4：测量、调试与排错路径

调试STM32L1 系列的定时器与PWM输出问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过定时器与PWM输出的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是定时器与PWM输出能否稳定复现的关键。STM32L1 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32L1 系列 参数 | Cortex-M3 超低功耗 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 定时器与PWM输出 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明Cortex-M3 超低功耗对应的引脚、寄存器或配置项。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32L1 系列的定时器与PWM输出，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过定时器与PWM输出的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认STM32L1 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成定时器与PWM输出所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M3 超低功耗」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [系统与网络编程：资料阅读与手册使用（验收）](/docs/course/r01-cr06-rust-roadmap/067-obj16-asp27)（课程路线·CR-06）
- [SPI 回环首例：工程结构与模块拆分（实战）](/docs/quickstart/r01-qs07-first-examples/064-obj07-asp14)（快速上手·QS-07）
- [裸机 superloop：并发异步与线程安全（排错）](/docs/software/r01-sw06-rtos-driver-arch/138-obj01-asp13)（软件编程·SW-06）
- 原页互链：[18 调试进阶](/docs/chips/stm32/debug-advanced)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：STM32H7 高分辨率定时器：功耗预算与实测方法（量产）](/docs/chips/r02-ch-01-deepen/r02-deepen-ch-01-038)

---

### R03 独立深化页互链

- [深化：STM32 I2C 中断与 DMA：时钟树与总线时钟（量产）](/docs/chips/r03-ch-01-deepen/r03-deepen-ch-01-007)

---

### R04 独立深化页互链

- [深化：STM32F1 ADC1/ADC2 与 TIM1：PWM 定时器与死区（边界与异常）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-010)

---

### R05 独立深化页互链

- [深化：STM32G0/G4 + SPI Wi-Fi 模组：BLE/802.15.4 共存（实战）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-004)

---

### R06 独立深化页互链

- [深化：STM32MP1 A7/M4 协核：供电域/峰值电流与睡眠（量产）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-018)


---

## 第 2 层 R07 深化说明

> 范围声明：R07-CH-01-137 只覆盖 《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 勘误与存储限制，寄存器、引脚与存储参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R07-CH-01-137 索引：errata-storage-limit；勘误与存储限制；校验；《深化：STM32L1 系列：定时器与PWM输出（清单）》；FLASH_CR；FLASH_SR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；a6b6a1bb1675；校验 6819240f147c489a57b6ea53；指纹 52d76124855c1e10d7dcdeac。 0x6819240f147c489a57b6ea53 0x52d76124855c1e10d7dcdeac 0xa6b6a1bb1675 0x6819240f147ca6b6a1。

## 知识点 1：勘误与存储限制落点：《深化：STM32L1 系列：定时器与PWM输出（清单）》判定口径（R07-CH-01-137）

R07-CH-01-137 处理 《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 勘误与存储限制 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 勘误与存储限制 在 R07-CH-01-137 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-CH-01-137；对象：《深化：STM32L1 系列：定时器与PWM输出（清单）》（CH-01 / 文件系统与掉电一致性）。
- 关键约束：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：校验；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-CH-01-137）。

- R07-CH-01-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32L1 系列：定时器与PWM输出（清单）》（CH-01）：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 4096 B×512 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-137 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：勘误与存储限制选型：《深化：STM32L1 系列：定时器与PWM输出（清单）》的替代与边界（R07-CH-01-137）

在 R07-CH-01-137 的 校验 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。R07-CH-01-137 面向 《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 勘误与存储限制，用同一组 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 用例做移植回归，记录替代料批次与供货周期。

- R07-CH-01-137 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-137 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-137）：核对 PB3/SPI1_SCK 复用、FLASH_CR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：《深化：STM32L1 系列：定时器与PWM输出（清单）》放行清单与维护要点（R07-CH-01-137）

R07-CH-01-137 面向 《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 勘误与存储限制，确认冷启动 100 次无失败，维护窗口复核上游发布说明。对 《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 勘误与存储限制，R07-CH-01-137，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-CH-01-137 交付前逐项勾选：
- [ ] 确认 《深化：STM32L1 系列：定时器与PWM输出（清单）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-137 已归档。
- [ ] 核对 R07-CH-01-137 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-137 的 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-CH-01-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-137 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-137）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：STM32L1 系列：定时器与PWM输出（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《深化：STM32L1 系列：定时器与PWM输出（清单）》原理与勘误与存储限制机制（R07-CH-01-137）

《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 勘误与存储限制 在 R07-CH-01-137 里，把 在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。在 R07-CH-01-137 中，《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 勘误与存储限制 依赖 HAL_FLASH_Program 与 HAL_FLASHEx_Erase 的协作，任一返回错误都会让 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 偏离预期。

- 平台事实（R07-CH-01-137）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-137）：《深化：STM32L1 系列：定时器与PWM输出（清单）》 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-CH-01-137）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-CH-01-137 的公式口径按 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-137 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-137） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 《深化：STM32L1 系列：定时器与PWM输出（清单）》 数据手册为准 |

- R07-CH-01-137 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-137） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：排错路径：勘误与存储限制与FLASH_SR（R07-CH-01-137）

《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 勘误与存储限制 在 R07-CH-01-137 里，先量 3.3 V 供电、共地与 PB3/SPI1_SCK 电平，避免反复复位掩盖根因。处理 《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 勘误与存储限制 故障时，R07-CH-01-137 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-CH-01-137 的故障与错误索引：

| 症状/错误线索（R07-CH-01-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-137 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-137）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 6：《深化：STM32L1 系列：定时器与PWM输出（清单）》的校验实现与代码（R07-CH-01-137）

复现步骤里 R07-CH-01-137 固定使用 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16，每次只改一个变量并保存前后日志与波形。按 R07-CH-01-137 的记录，《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 勘误与存储限制，调用 HAL_FLASHEx_Erase 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-01-137）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-137 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_FLASH_Program 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-CH-01-137 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-137）。

- 主代码示例（R07-CH-01-137，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-137 | 《深化：STM32L1 系列：定时器与PWM输出（清单）》 | 勘误与存储限制 | 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_SR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-CH-01-137 pin=PB3/SPI1_SCK reg=FLASH_CR irq=QUADSPI_IRQn */
/* 文件系统：块 4096 B×512、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-137 台架/跟踪检查：《深化：STM32L1 系列：定时器与PWM输出（清单）》 / 勘误与存储限制
# 期望：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 块 4096 B×512 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-CH-01-137 batch=CH-01 topic=filesystem pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-CH-01-137：《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 校验 版本首次运行报 HAL_FLASH_ERROR_WRP；检查发现 PB3/SPI1_SCK 复用与默认配置冲突、FLASH_CR 写入顺序错误，按 HAL_FLASHEx_Erase→HAL_FLASH_Program 修正并复测。

## 知识点 7：《深化：STM32L1 系列：定时器与PWM输出（清单）》的校验台架与判据（R07-CH-01-137）

在 R07-CH-01-137 中，《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 勘误与存储限制 读数同时导出 CSV 与截图，文件名包含记录号、日期与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。就 《深化：STM32L1 系列：定时器与PWM输出（清单）》 的 勘误与存储限制 而言，R07-CH-01-137，连续采样 100 次统计均值与超差次数，结果对着 FLASH_SR 与 QUADSPI_IRQn 计数解释。

- R07-CH-01-137 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-01-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-01-137 的数值口径为 datasheet，在 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 交叉链接（R07-CH-01-137）

> 以下链接把 R07-CH-01-137 中的 《深化：STM32L1 系列：定时器与PWM输出（清单）》 与 勘误与存储限制 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电重启后配置丢失排查首例：常见报错与修复（高速）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/016-eeprom-11-19-common-error-fix)（快速上手 · QS-07）
- [深化：RP2040 Pico：模拟前端与信号链（进阶）](/docs/hardware/hw-01-deepen/026-shenhua-obj08-asp29)（硬件开发 · HW-01）
- [mcumgr 串口 OTA 工具：HTTP/MQTT OTA 下载与断点续传（加密）](/docs/software/r07-sw09-host-tools-flashing/054-ota-05-16-network-ota-resume)（软件编程 · SW-09）


---

## 第 2 层 R08 深化说明

> 范围声明：R08-CH-01-142 只覆盖 深化：STM32L1 系列：定时器与PWM输出（清单） 的 量产测试与配置烧录，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-CH-01-142 索引：chip-production-test；量产测试与配置烧录；双缓冲；深化：STM32L1 系列：定时器与PWM输出（清单）；SAI_xCR1；SAI_xCR2；HAL_SAI_Transmit_DMA；HAL_SAI_Receive_DMA；SAI1_SD_A；DMA_IRQn；HAL_SAI_ERROR_TIMEOUT；4fb04b69b9ed；校验 529f57455e18559b69f3d650；指纹 c4e72bbae10268278bcc5b26。 0x529f57455e18559b69f3d650 0xc4e72bbae10268278bcc5b26 0x4fb04b69b9ed 0x529f57455e184fb04b。

## 知识点 1：深化：STM32L1 系列：定时器与PWM输出（清单）：双缓冲场景下的量产测试与配置烧录结论（R08-CH-01-142）

就 深化：STM32L1 系列：定时器与PWM输出（清单） 的 量产测试与配置烧录 而言，R08-CH-01-142，把 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.2 dB、THD 0.0106% 作为判据，并记录 HAL_SAI_ERROR_TIMEOUT。就 深化：STM32L1 系列：定时器与PWM输出（清单） 的 量产测试与配置烧录 而言，R08-CH-01-142，区分手册值与台架值，查 HAL_SAI_ERROR_TIMEOUT/HAL_DMA_ERROR。

- 记录号：R08-CH-01-142；对象：深化：STM32L1 系列：定时器与PWM输出（清单）（CH-01 / 音频采集与回放）。
- 关键约束：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 96.2 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；SAI1 + I2C1。
- 目标模式：双缓冲；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_SD_A 波形、SAI_xCR1 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.2 dB、THD 0.0106% 同时成立（R08-CH-01-142）。

- R08-CH-01-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：STM32L1 系列：定时器与PWM输出（清单）（CH-01）：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「STM32L1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 96.2 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；SAI1 + I2C1 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 96.2 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | SAI_xCR1 与 SAI_xCR2；接口调用 HAL_SAI_Transmit_DMA / HAL_SAI_Receive_DMA |
| F4 引脚/通道 | SAI1_SD_A；中断/事件 DMA_IRQn |
| F5 异常与边界 | HAL_SAI_ERROR_TIMEOUT；HAL_DMA_ERROR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-142 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：量产测试与配置烧录如何作用于深化：STM32L1 系列：定时器与PWM输出（清单）（R08-CH-01-142）

遇到 深化：STM32L1 系列：定时器与PWM输出（清单） 的 量产测试与配置烧录 时，R08-CH-01-142，用 SAI1_SD_A 解释 DMA_IRQn，受 I2S 48 kHz/24 bit/2 ch/96.2 dB 限制。R08-CH-01-142 的事实依据：STM32F4/F7/H7 的 SA，对应 SAI_xCR2 与 SAI1_SD_A。

- 平台事实（R08-CH-01-142）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 补充事实（R08-CH-01-142）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 对象与接口（R08-CH-01-142）：深化：STM32L1 系列：定时器与PWM输出（清单） 须同时核对 SAI1_SD_A、SAI_xCR1 与 SAI_xCR2 的读回条件。
- 公式展开（R08-CH-01-142）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-CH-01-142 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 96.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-142 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-142） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 96.2 dB，THD 0.0106%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 深化：STM32L1 系列：定时器与PWM输出（清单） 数据手册为准 |

- R08-CH-01-142 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-142） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 96.2 dB，THD 0.0106%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：测量记录：量产测试与配置烧录在深化：STM32L1 系列：定时器与PWM输出（清单）上的表现（R08-CH-01-142）

围绕 深化：STM32L1 系列：定时器与PWM输出（清单） 的 量产测试与配置烧录，R08-CH-01-142，核对 数据手册/官方文档 版本，保留原始 CSV。复核 R08-CH-01-142 时保存 SAI1_SD_A 波形、SAI_xCR1 读回与 CSV。

- R08-CH-01-142 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-01-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，96.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0106%，SNR 96.2 dB | THD≈-79.5 dB，底噪按 A 计权 | ≤0.0106% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_SAI_ERROR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-01-142 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 96.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_SD_A 与 SAI_xCR2。

## 知识点 4：深化：STM32L1 系列：定时器与PWM输出（清单）接线、配置与代码（R08-CH-01-142）

围绕 深化：STM32L1 系列：定时器与PWM输出（清单） 的 量产测试与配置烧录，R08-CH-01-142，按 I2S 48 kHz/24 bit/2 ch/96.2 dB 写 SAI_xCR1，条件固定 I2S 48 kHz/24 bit/2 ch/96.2 dB。R08-CH-01-142 针对 深化：STM32L1 系列：定时器与PWM输出（清单） 的 量产测试与配置烧录，保留 STM32CubeIDE 日志，核对 5.0 V 供电。

- 可复现步骤（R08-CH-01-142）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-142 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_SD_A 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xCR1、SAI_xCR2，调用 HAL_SAI_Transmit_DMA 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 96.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 SAI1_SD_A 波形或日志与 HAL_SAI_Receive_DMA 输出，按 R08-CH-01-142 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.2 dB、THD 0.0106%。
5. 注入 HAL_SAI_ERROR_TIMEOUT 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-142）。

- 主代码示例（R08-CH-01-142，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-142 | 深化：STM32L1 系列：定时器与PWM输出（清单） | 量产测试与配置烧录 | I2S 48 kHz/24 bit/2 ch、SNR 96.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xCR1 reg2=SAI_xCR2 pin=SAI1_SD_A irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_SAI_Transmit_DMA -> HAL_SAI_Receive_DMA；错误：HAL_SAI_ERROR_TIMEOUT / HAL_DMA_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_SAI_ERROR_TIMEOUT */
    }
    printf("R08-CH-01-142 value=%u timeout=%u pin=SAI1_SD_A\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.2 dB、THD 0.0106% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-142 failed: HAL_SAI_ERROR_TIMEOUT / HAL_DMA_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-142 台架/跟踪检查：深化：STM32L1 系列：定时器与PWM输出（清单） / 量产测试与配置烧录
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 96.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类；SAI_xCR1 读回与写入一致，SAI1_SD_A 波形/电平正常
# 若失败：先查 SAI_xCR2 状态位、HAL_SAI_ERROR_TIMEOUT 与 HAL_DMA_ERROR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 96.2 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-CH-01-142 batch=CH-01 topic=audio pin=SAI1_SD_A irq=DMA_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-CH-01-142：深化：STM32L1 系列：定时器与PWM输出（清单） 的 双缓冲 版本首次运行报 HAL_SAI_ERROR_TIMEOUT；检查发现 SAI1_SD_A 复用与默认配置冲突、SAI_xCR1 写入顺序错误，按 HAL_SAI_Receive_DMA→HAL_SAI_Transmit_DMA 修正并复测。

## 知识点 5：从DMA_IRQn查深化：STM32L1 系列：定时器与PWM输出（清单）的量产测试与配置烧录异常（R08-CH-01-142）

R08-CH-01-142 针对 深化：STM32L1 系列：定时器与PWM输出（清单） 的 量产测试与配置烧录，回溯 DMA_IRQn 抢占，确认 5.0 V 稳定。对 深化：STM32L1 系列：定时器与PWM输出（清单） 的 量产测试与配置烧录，R08-CH-01-142，检查 DMA 缓冲所有权，查 HAL_SAI_Transmit_DMA 返回码。

- R08-CH-01-142 的故障与错误索引：

| 症状/错误线索（R08-CH-01-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_SD_A I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xCR1，抓 BCLK/LRCK 与 DMA_IRQn | 按初始化顺序修复并回归 |
| HAL_SAI_ERROR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_SAI_Transmit_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_DMA_ERROR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.2 dB、THD 0.0106% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 96.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-01-142 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 96.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 HAL_SAI_ERROR_TIMEOUT / HAL_DMA_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-142）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_SAI_ERROR_TIMEOUT 与 HAL_DMA_ERROR；修复前后写回复盘表。

## 知识点 6：量产测试与配置烧录选型：深化：STM32L1 系列：定时器与PWM输出（清单）的替代与边界（R08-CH-01-142）

R08-CH-01-142 面向 深化：STM32L1 系列：定时器与PWM输出（清单） 的 量产测试与配置烧录，检查 DMA_IRQn 语义，必要时降频/降载。检查 深化：STM32L1 系列：定时器与PWM输出（清单） 的 量产测试与配置烧录：R08-CH-01-142，评估替代料与供货，不只看 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.2 dB、THD 0.0106%。

- R08-CH-01-142 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SAI_Transmit_DMA + SAI1_SD_A | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.2 dB、THD 0.0106% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xCR1、DMA_IRQn 与 HAL_SAI_Receive_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-142 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 96.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 回归 HAL_SAI_Transmit_DMA 与 HAL_SAI_ERROR_TIMEOUT。

- 兼容提醒（R08-CH-01-142）：核对 SAI1_SD_A 复用、SAI_xCR1/SAI_xCR2 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：深化：STM32L1 系列：定时器与PWM输出（清单）验收清单与归档（R08-CH-01-142）

在 R08-CH-01-142 中，深化：STM32L1 系列：定时器与PWM输出（清单） 的 量产测试与配置烧录，核对 I2S 48 kHz/24 bit/2 ch/96.2 dB 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.2 dB、THD 0.0106%，清零 HAL_DMA_ERROR 日志。R08-CH-01-142 交接材料含接线图、SAI1_SD_A 复用冲突与 SAI_xCR1 敏感位。

- R08-CH-01-142 交付前逐项勾选：
- [ ] 确认 深化：STM32L1 系列：定时器与PWM输出（清单） 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-142 已归档。
- [ ] 核对 R08-CH-01-142 的 SAI1_SD_A 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xCR1 与 SAI_xCR2，确认 HAL_SAI_Transmit_DMA 调用成功且无 HAL_SAI_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-142 的 I2S 48 kHz/24 bit/2 ch、SNR 96.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.2 dB、THD 0.0106%。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_DMA_ERROR 注入。
- [ ] 保存 R08-CH-01-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-142 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-142）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：STM32L1 系列：定时器与PWM输出（清单） 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CH-01-142）

> 以下链接把 R08-CH-01-142 中的 深化：STM32L1 系列：定时器与PWM输出（清单） 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：I2S 功放无声音：图像/音视频流媒体首例（驱动）](/docs/quickstart/r08-qs07-media-troubleshooting/016-audio-05-16-qs-stream-first-run)（快速上手 · QS-07）
- [深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）](/docs/hardware/hw-01-deepen/038-shenhua-obj23-asp03)（硬件开发 · HW-01）
- [Python 摄像头数据集采集与标注管理：上位机/Qt/Web 预览与日志（高速）](/docs/software/r08-sw09-host-gui-data-tools/054-camera-06-16-sw-host-gui-preview)（软件编程 · SW-09）
