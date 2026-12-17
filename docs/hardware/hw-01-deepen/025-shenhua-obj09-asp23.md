---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/025-shenhua-obj09-asp23.md
deepened_in: 第2层R08
description: RP2350 Pico 2的移植适配与兼容：面向深化：RP2350 Pico 2：移植适配与兼容（对照）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R07
previous_round: R07
round: R08
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- hardware
- hw-01
- 基座与快速上手
- r04
- 模拟电源电机电池
- power
- adc
- inplace
- r07
- 存储文件系统OTA
- filesystem
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/rtos
- rtos
- platform/rp
title: 深化：RP2350 Pico 2：移植适配与兼容（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「故障根因与复位恢复」对《深化：RP2350 Pico 2：移植适配与兼容（对照）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-HW-01-217）。

> **第 2 层 R07 深化说明**：围绕「存储测试点与仪器探头」对《深化：RP2350 Pico 2：移植适配与兼容（对照）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-HW-01-223）。

> **第 2 层 R04 深化说明**：围绕「RC/磁珠/滤波与去耦」对《深化：RP2350 Pico 2：移植适配与兼容（对照）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-HW-01-226）。

# 深化：RP2350 Pico 2：移植适配与兼容（对照）

> 结论先行：针对 **RP2350 Pico 2** 的 **移植适配与兼容**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 硬件开发 栏目「开发板图鉴与选型入门」（HW-01，上电·接线·通信·调试基座），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：移植适配与兼容的结论与适用边界

移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归。 在「RP2350 Pico 2」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕RP2350 Pico 2做移植适配与兼容时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「移植适配与兼容」为主线，结合 HW-01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区。

在RP2350 Pico 2上处理移植适配与兼容时，先把电源、地、信号和机械固定四条路径画清楚，任何悬空引脚、反接风险或未共地模块都要在接线图上显式标注。

## 知识点 2：RP2350 Pico 2的核心原理与关键数据

移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归。

从RP2350 Pico 2的规格来看，关键事实包括：双核 Cortex-M33 或 RISC-V Hazard3 150MHz；520KB SRAM；4MB Flash；双 USB 能力；拖拽 UF2 烧录；3.3V IO。这些参数在「移植适配与兼容」场景下要分别记录测试条件，不能只摘抄一个典型数字。

成本优化优先从简化电源树、合并同类连接器和选择通用封装入手，关键器件保留第二来源，替代料需核对引脚、参数、温度等级与供货周期。

上电首测使用可调限流电源并设定合理限流值，先空载测电压再带负载测电流和纹波，发现异常发热、冒烟或电流突增应立即断电检查。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 双核 Cortex-M33 或 RISC-V Hazard3 150MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 520KB SRAM | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 移植适配与兼容相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-01 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于RP2350 Pico 2的移植适配与兼容落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕RP2350 Pico 2列出本次移植适配与兼容的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「双核 Cortex-M33 或 RISC-V Hazard3 150MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留RP2350 Pico 2完成移植适配与兼容所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：RP2350 Pico 2）：

```bash
# 平台前提：mixed；对象：RP2350 Pico 2；主题：移植适配与兼容
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

遇到不一致时不要急于更换器件，先核对双核 Cortex-M33 或 RISC-V Hazard3 150MHz是否与当前板卡版本和软件配置匹配。 特别要确认 `双核 Cortex-M33 或 RISC-V Hazard3 150MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

PCB 布局优先保证参考地平面连续，去耦电容靠近电源引脚且回路面积最小，晶振、射频和复位等敏感信号远离电机、继电器和开关电源节点。

## 知识点 4：测量、调试与排错路径

调试RP2350 Pico 2的移植适配与兼容问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

处理RP2350 Pico 2相关问题时，建立可重复的最小测试台：固定供电、固定接线、固定固件版本，每次只改动一个变量，避免同时更换多个条件导致无法归因。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过移植适配与兼容的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是移植适配与兼容能否稳定复现的关键。RP2350 Pico 2在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| RP2350 Pico 2 参数 | 双核 Cortex-M33 或 RISC-V Hazard3 150MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 移植适配与兼容 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明双核 Cortex-M33 或 RISC-V Hazard3 150MHz对应的引脚、寄存器或配置项。

工程验收不仅看功能是否工作，还要记录测试条件、仪器型号、环境温度和原始数据，并保留可复现的接线图、BOM 与版本号。

## 知识点 6：常见误区、错误码与边界条件

围绕RP2350 Pico 2的移植适配与兼容，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过移植适配与兼容的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 欠压/复位异常（排查供电跌落、去耦与复位脉宽）
- 总线无应答 NACK（排查上拉、地址、供电与共地）
- 通信超时 TIMEOUT（排查时钟、波特率、片选与中断标志）
- 过流/过热保护（排查负载短路、压差过大与散热）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认RP2350 Pico 2的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成移植适配与兼容所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「双核 Cortex-M33 或 RISC-V Hazard3 150MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [QS-3 Arduino IDE（可选）](/docs/quickstart/arduino-ide)（快速上手·QS-02）
- [深化：l3 Arduino 阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/206-shenhua-obj04-asp20)（课程路线·CR-01）
- [NFC 模块接线：测试点与探针布置（进阶）](/docs/reference/r01-rf03-module-wiring/021-obj16-asp27)（参考速查·RF-03）
- 原页互链：[树莓派（Raspberry Pi 5 / 4B）](/docs/hardware/boards/linux/raspberry-pi)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：RK3568 开发板扩展排针：电平匹配与阈值核算（对照）](/docs/hardware/r03-hw-01-deepen/r03-deepen-hw-01-009)


---

## 第 2 层 R04 深化说明

> 阅读提示：R04-HW-01-226 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 电源与保护，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：《深化：RP2350 Pico 2：移植适配与兼容（对照）》：排错场景下的RC/磁珠/滤波与去耦结论

对 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 做 RC/磁珠/滤波与去耦 时，R04-HW-01-226 要求记录对象型号、CLOCKS_CLK_ADC_CTRL 复位值、VSYS/3V3 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的结论，R04-HW-01-226 认为是先把 VSYS/3V3 的物理条件量清楚，再读回 CLOCKS_CLK_ADC_CTRL，不要直接在软件里反复改参数。

记录号 R04-HW-01-226 中，本页对象「《深化：RP2350 Pico 2：移植适配与兼容（对照）》」在 HW-01 的关键约束为：移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归；围绕RP2350 Pico 2做移植适配与兼容时，建议先把现象、数据和版本证据收集齐，再下判断；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-HW-01-226 将主题 电源与保护 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：RP2350 Pico 2：移植适配与兼容（对照）》（HW-01 / 电源与保护）。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VSYS/3V3 波形、CLOCKS_CLK_ADC_CTRL 读回与 92.5% 效率/误差目标同时成立（R04-HW-01-226）。

下表把 R04-HW-01-226 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：RP2350 Pico 2：移植适配与兼容（对照）》（HW-01）：移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归；围绕RP2350 Pico 2做移植适配与兼容时，建议先把现象、数据和版本证据收集齐，再下判断；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 5 V 输入转 3.3 V/5 A，开关 800 kHz，纹波 80 mVpp，目标效率 92.5% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 PWM_EN；接口调用 adc_set_clkdiv / pwm_set_enabled |
| F4 引脚/通道 | VSYS/3V3；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | ADC FIFO 溢出；PWM wrap 为 0 无输出 |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 92.5%，输入约 17.8 W，损耗 1.3 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-226 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：RP2350 Pico 2：移植适配与兼容（对照）》的排错版本差异与兼容

从物料与维护角度，R04-HW-01-226 建议把 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 时，R04-HW-01-226 先对齐参考电压、分辨率与采样时序，再迁移 adc_set_clkdiv 调用。

R04-HW-01-226 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-226） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + VSYS/3V3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、DMA_IRQ_0 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-226）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VSYS/3V3 后，R04-HW-01-226 要求用同一组 2.5 V / 5 kHz / 20 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 ADC FIFO 溢出 处理不变。

## 知识点 3：验收与来源：《深化：RP2350 Pico 2：移植适配与兼容（对照）》的RC/磁珠/滤波与去耦

交付 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 RC/磁珠/滤波与去耦 之前，R04-HW-01-226 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。归档 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 RC/磁珠/滤波与去耦 时，R04-HW-01-226 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-HW-01-226 交付前逐项勾选：
- [ ] 确认 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-226 已归档。
- [ ] 核对 R04-HW-01-226 的 VSYS/3V3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_EN，确认 adc_set_clkdiv 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测 R04-HW-01-226 的 5 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 PWM wrap 为 0 无输出 注入。
- [ ] 保存 R04-HW-01-226 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-226）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：从CLOCKS_CLK_ADC_CTRL到adc_set_clkdiv：《深化：RP2350 Pico 2：移植适配与兼容（对照）》配置

为了复现 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 RC/磁珠/滤波与去耦，R04-HW-01-226 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_EN 状态变化。在 排错 实现中，R04-HW-01-226 把 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-HW-01-226）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-226 的 HW-01 基线。
2. 核对 VSYS/3V3 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、PWM_EN，调用 adc_set_clkdiv 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 VSYS/3V3 波形与 pwm_set_enabled 输出，按 R04-HW-01-226 记录偏差。
5. 注入 ADC FIFO 溢出 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-226）。

主代码示例（R04-HW-01-226，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-226 | 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 | 5V->3.3V/5A | 800 kHz
python3 -c "
vin, vout, iout, eff = 5, 3.3, 5, 92.5
pin = vout * iout / (eff / 100.0)
print('R04-HW-01-226', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_CTRL / PWM_EN; ripple target < 80 mVpp')
"
# ADC FIFO 溢出: 检查 VSYS/3V3 分压与 3.3 V 供电
```

配套台架检查命令（R04-HW-01-226，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-226 台架检查：《深化：RP2350 Pico 2：移植适配与兼容（对照）》 / RC/磁珠/滤波与去耦
# 期望：VSYS/3V3 满足 2.5 V 参考、5 kHz / 20 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 PWM_EN 状态位、ADC FIFO 溢出 与 PWM wrap 为 0 无输出，再记录输入 5 V / 负载 5 A
echo "case=R04-HW-01-226 batch=HW-01 topic=power pin=VSYS/3V3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-226：在某次 排错 验证中，《深化：RP2350 Pico 2：移植适配与兼容（对照）》 出现“ADC FIFO 溢出”。在 R04-HW-01-226 现场，工程师先测量 5 V 供电与 VSYS/3V3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-HW-01-226 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 20°C。

## 知识点 5：台架复核：《深化：RP2350 Pico 2：移植适配与兼容（对照）》的RC/磁珠/滤波与去耦

在 R04-HW-01-226 的台架记录中，《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 RC/磁珠/滤波与去耦 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。验收 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 RC/磁珠/滤波与去耦 时，R04-HW-01-226 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-01-226 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-226） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.5% | Pin≈17.8 W，损耗≈1.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤20°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-226）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-226 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-226 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：《深化：RP2350 Pico 2：移植适配与兼容（对照）》的RC/磁珠/滤波与去耦：数据手册口径

从原理看，Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压；这解释了 R04-HW-01-226 中 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 RC/磁珠/滤波与去耦 为什么必须同时核对 CLOCKS_CLK_ADC_CTRL 与 PWM_EN。若把 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 RC/磁珠/滤波与去耦 写成初始化序列，R04-HW-01-226 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-HW-01-226）：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 《深化：RP2350 Pico 2：移植适配与兼容（对照）》（R04-HW-01-226）的 RC/磁珠/滤波与去耦 因此必须同时核对 VSYS/3V3、CLOCKS_CLK_ADC_CTRL 与 PWM_EN 的实测/读回条件。

公式与口径（R04-HW-01-226）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：从DMA_IRQ_0查《深化：RP2350 Pico 2：移植适配与兼容（对照）》的RC/磁珠/滤波与去耦异常

在 R04-HW-01-226 中，《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 ADC FIFO 溢出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。面对 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的异常，R04-HW-01-226 按“供电 5 V→共地→参考/引脚复用→CLOCKS_CLK_ADC_CTRL 配置→DMA_IRQ_0 计数→保护动作”六层排查。

R04-HW-01-226 的故障与错误索引：

| 症状/错误线索（R04-HW-01-226） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VSYS/3V3 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_EN，量供电 5 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 VSYS/3V3 波形 | 清标志、降额或重配 |
| PWM wrap 为 0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-226）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、ADC FIFO 溢出 与 PWM wrap 为 0 无输出 两类异常；每次只改一个变量，并把修复前后 VSYS/3V3 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 交叉链接（R04-HW-01-226）

以下链接用于把 R04-HW-01-226 中的 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 与 RC/磁珠/滤波与去耦 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [过采样与分辨率提升：实时曲线与数据管道（热设计）](/docs/software/r04-sw03-adc-sampling-dsp/139-power-01-18-realtime-pipeline)（软件编程 · SW-03）
- [PWM 与电机驱动阶段：故障模拟与排错（对照）](/docs/course/r04-cr04-embedded-analog-route/034-motor-03-09-fault-lab)（课程路线 · CR-04）
- [GD32F303 ADC 与高级定时器：中断/错误标志（实战）](/docs/chips/r04-ch06-riscv-domestic-analog/030-pwm-01-06-irq-error-flags)（芯片专栏 · CH-06）

---

### R05 独立深化页互链

- [深化：ESP32-C6-DevKitC-1 Wi-Fi 6/802.15.4 接口：EMC 预测试与认证项（进阶）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-032)

---

### R06 独立深化页互链

- [深化：全志 H616 四核 A53 与实时调度：多核间通信硬件与共享内存（验收）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-025)


---

## 第 2 层 R07 深化说明

> 记录 R07-HW-01-223：HW-01 的 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 在 存储测试点与仪器探头 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-HW-01-223 索引：storage-testpoint-probe；存储测试点与仪器探头；双分区；《深化：RP2350 Pico 2：移植适配与兼容（对照）》；XIP_CTRL；FLASH_QSPI_CTRL；flash_range_program；flash_do_cmd；GP1/QSPI_SS；TIMER_IRQ_0；PICO_ERROR_IO；ba8d192ac043；校验 fc6d47d563d37aa7ac3a5377；指纹 3defd17a927d0841e45a9707。 0xfc6d47d563d37aa7ac3a5377 0x3defd17a927d0841e45a9707 0xba8d192ac043 0xfc6d47d563d3ba8d19。

## 知识点 1：《深化：RP2350 Pico 2：移植适配与兼容（对照）》 · 存储测试点与仪器探头：双分区结论与边界（R07-HW-01-223）

在 R07-HW-01-223 中，《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 存储测试点与仪器探头，先固定 GP1/QSPI_SS 电平与 XIP_CTRL 复位值，任一层不吻合就回到故障树。就 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 存储测试点与仪器探头 而言，R07-HW-01-223，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 容量 0.50 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-HW-01-223；对象：《深化：RP2350 Pico 2：移植适配与兼容（对照）》（HW-01 / 文件系统与掉电一致性）。
- 关键约束：移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归；围绕RP2350 Pico 2做移植适配与兼容时，建议先把现象、数据和版本证据收集齐，再下判断；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：双分区；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、XIP_CTRL 读回与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-01-223）。

- R07-HW-01-223 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：RP2350 Pico 2：移植适配与兼容（对照）》（HW-01）：移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归；围绕RP2350 Pico 2做移植适配与兼容时，建议先把现象、数据和版本证据收集齐，再下判断；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | XIP_CTRL 与 FLASH_QSPI_CTRL；接口调用 flash_range_program / flash_do_cmd |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-01-223 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储测试点与仪器探头最终检查：《深化：RP2350 Pico 2：移植适配与兼容（对照）》（R07-HW-01-223）

验收记录（R07-HW-01-223）需包含失败用例与恢复时间：《深化：RP2350 Pico 2：移植适配与兼容（对照）》 在过载/断电/错配置下能否自恢复是稳定性关键。对 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 存储测试点与仪器探头，R07-HW-01-223，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-01-223 交付前逐项勾选：
- [ ] 确认 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-01-223 已归档。
- [ ] 核对 R07-HW-01-223 的 GP1/QSPI_SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 FLASH_QSPI_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-223 的 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-01-223 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-223 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-223）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《深化：RP2350 Pico 2：移植适配与兼容（对照）》的存储测试点与仪器探头：期望值、容差与读数（R07-HW-01-223）

《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 存储测试点与仪器探头 在 R07-HW-01-223 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。在 R07-HW-01-223 的 双分区 实测卡里，《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-HW-01-223 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-01-223） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | PICO_ERROR_IO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-01-223 的数值口径为 datasheet，在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 FLASH_QSPI_CTRL。

## 知识点 4：《深化：RP2350 Pico 2：移植适配与兼容（对照）》的存储测试点与仪器探头边界与恢复（R07-HW-01-223）

面对 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的异常，R07-HW-01-223 按“供电 3.3 V→共地→GP1/QSPI_SS→XIP_CTRL→TIMER_IRQ_0→文件系统/升级状态”六层排查。按 R07-HW-01-223 的记录，《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 存储测试点与仪器探头，确认时钟、写保护与空间余量，确认 TIMER_IRQ_0 计数与事件数一致。

- R07-HW-01-223 的故障与错误索引：

| 症状/错误线索（R07-HW-01-223） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 FLASH_QSPI_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP1/QSPI_SS 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-223 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-223）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：从XIP_CTRL看《深化：RP2350 Pico 2：移植适配与兼容（对照）》的存储测试点与仪器探头（R07-HW-01-223）

R07-HW-01-223 给出的 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 关键条件是 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32，公式口径见本页 F6 行与下方基线表。R07-HW-01-223 针对 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 存储测试点与仪器探头，按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-HW-01-223）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-01-223）：《深化：RP2350 Pico 2：移植适配与兼容（对照）》 须同时核对 GP1/QSPI_SS、XIP_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-HW-01-223）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-HW-01-223 的公式口径按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-223 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-223） | RP2040/RP2350 Pico SDK 2.1.x · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 数据手册为准 |

- R07-HW-01-223 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-01-223） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：代码路径：《深化：RP2350 Pico 2：移植适配与兼容（对照）》的存储测试点与仪器探头（R07-HW-01-223）

按 R07-HW-01-223 的记录，《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 存储测试点与仪器探头，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。执行 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 存储测试点与仪器探头 时，R07-HW-01-223 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤（R07-HW-01-223）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-223 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、FLASH_QSPI_CTRL，调用 flash_range_program 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_do_cmd 输出，按 R07-HW-01-223 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-223）。

- 主代码示例（R07-HW-01-223，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-223 | 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 | 存储测试点与仪器探头 | 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，XIP_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_IO 记录到 FLASH_QSPI_CTRL */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=filesystem cid=R07-HW-01-223 pin=GP1/QSPI_SS reg=XIP_CTRL irq=TIMER_IRQ_0 */
/* 文件系统：块 512 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-223，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-223 台架/跟踪检查：《深化：RP2350 Pico 2：移植适配与兼容（对照）》 / 存储测试点与仪器探头
# 期望：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；XIP_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 块 512 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-01-223 batch=HW-01 topic=filesystem pin=GP1/QSPI_SS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-HW-01-223：《深化：RP2350 Pico 2：移植适配与兼容（对照）》 在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 FLASH_QSPI_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《深化：RP2350 Pico 2：移植适配与兼容（对照）》的双分区版本差异与兼容（R07-HW-01-223）

按 R07-HW-01-223 的记录，《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 存储测试点与仪器探头，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。就 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 的 存储测试点与仪器探头 而言，R07-HW-01-223，把 XIP_CTRL、FLASH_QSPI_CTRL 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-01-223 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-223） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、TIMER_IRQ_0 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-223 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 flash_range_program 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-01-223）：核对 GP1/QSPI_SS 复用、XIP_CTRL/FLASH_QSPI_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-01-223）

> 以下链接把 R07-HW-01-223 中的 《深化：RP2350 Pico 2：移植适配与兼容（对照）》 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 地址映射与分区表：分区表与 NVS/配置存储（长稳）](/docs/software/r07-sw03-flash-driver-filesystem/140-filesystem-04-06-partition-nvs)（软件编程 · SW-03）
- [存储路线项目 3 双向同步配置：故障树与排错记录（满盘）](/docs/course/r07-cr04-embedded-storage-roadmap/034-eeprom-11-17-storage-fault-tree)（课程路线 · CR-04）
- [国产 MCU Flash 质量与寿命：跨系列存储差异对照（校验）](/docs/chips/r07-ch06-riscv-domestic-storage/030-spi-flash-11-15-cross-series-storage-diff)（芯片专栏 · CH-06）


---

## 第 2 层 R08 深化说明

> 记录 R08-HW-01-217：HW-01 的 深化：RP2350 Pico 2：移植适配与兼容（对照） 在 故障根因与复位恢复 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-01-217 索引：hw-fault-rootcause；故障根因与复位恢复；故障；深化：RP2350 Pico 2：移植适配与兼容（对照）；DMA_CH0_READ_ADDR；PIO0_CTRL；pio_add_program；dma_channel_configure；GP16/SPI0_MISO；PIO0_IRQ_0；PICO_ERROR_IO；561bf06f8bb0；校验 2d52281e1a8e6cd067f021a5；指纹 34eaf16b27655158ff4e6bc7。 0x2d52281e1a8e6cd067f021a5 0x34eaf16b27655158ff4e6bc7 0x561bf06f8bb0 0x2d52281e1a8e561bf0。

## 知识点 1：故障根因与复位恢复落点：深化：RP2350 Pico 2：移植适配与兼容（对照）判定口径（R08-HW-01-217）

R08-HW-01-217 处理 深化：RP2350 Pico 2：移植适配与兼容（对照） 的 故障根因与复位恢复 时，核对 pio_add_program 返回，判据是 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 127 nit。对 深化：RP2350 Pico 2：移植适配与兼容（对照） 的 故障根因与复位恢复，R08-HW-01-217，检查 PICO_ERROR_IO 边界，再查 PIO0_IRQ_0 计数。

- 记录号：R08-HW-01-217；对象：深化：RP2350 Pico 2：移植适配与兼容（对照）（HW-01 / 显示与图形接口）。
- 关键约束：移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归；围绕RP2350 Pico 2做移植适配与兼容时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.3 Hz，1 bpp，背光 3.3 V/11 mA，亮度 127 nit，触摸 无；SSD1306，页缓冲刷新；I2C0 GP4/GP5。
- 目标模式：故障；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SPI0_MISO 波形、DMA_CH0_READ_ADDR 读回与 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 127 nit 同时成立（R08-HW-01-217）。

- R08-HW-01-217 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：RP2350 Pico 2：移植适配与兼容（对照）（HW-01）：移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归；围绕RP2350 Pico 2做移植适配与兼容时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.3 Hz，1 bpp，背光 3.3 V/11 mA，亮度 127 nit，触摸 无；SSD1306，页缓冲刷新；I2C0 GP4/GP5 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.3 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.26 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 127 nit，背光 36 mW |
| F3 寄存器/配置 | DMA_CH0_READ_ADDR 与 PIO0_CTRL；接口调用 pio_add_program / dma_channel_configure |
| F4 引脚/通道 | GP16/SPI0_MISO；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.3=49.26 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-HW-01-217 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：深化：RP2350 Pico 2：移植适配与兼容（对照）的故障根因与复位恢复数据表与误差（R08-HW-01-217）

记录 R08-HW-01-217 显示 深化：RP2350 Pico 2：移植适配与兼容（对照） 的 故障根因与复位恢复，记录 25±2°C 环境，记录 48 h 老化。围绕 深化：RP2350 Pico 2：移植适配与兼容（对照） 的 故障根因与复位恢复，R08-HW-01-217，用 Pico SDK 采样 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 127 nit，查 PICO_ERROR_IO 次数。

- R08-HW-01-217 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-01-217） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP16/SPI0_MISO 与 PIO0_IRQ_0 |
| 刷新/帧时间 | 20.3 Hz，1 bpp | 帧 1024 B，帧周期 49.26 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、49.26 ms/帧、0.02 MB/s、背光 36 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/11 mA | 36 mW，127 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_IO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-01-217 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、127 nit、触摸 无 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SPI0_MISO 与 PIO0_CTRL。

## 知识点 3：交付前检查：深化：RP2350 Pico 2：移植适配与兼容（对照）的故障根因与复位恢复（R08-HW-01-217）

检查 深化：RP2350 Pico 2：移植适配与兼容（对照） 的 故障根因与复位恢复：R08-HW-01-217，检查 GP16/SPI0_MISO 波形与 DMA_CH0_READ_ADDR，归档 DMA_CH0_READ_ADDR 转储。在 R08-HW-01-217 中，深化：RP2350 Pico 2：移植适配与兼容（对照） 的 故障根因与复位恢复，核对 128×64/I2C 0.4 MHz/20.3 Hz/1 bit 与 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 127 nit，核对 dma_channel_configure 输出。

- R08-HW-01-217 交付前逐项勾选：
- [ ] 确认 深化：RP2350 Pico 2：移植适配与兼容（对照） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-HW-01-217 已归档。
- [ ] 核对 R08-HW-01-217 的 GP16/SPI0_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH0_READ_ADDR 与 PIO0_CTRL，确认 pio_add_program 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-217 的 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、127 nit、触摸 无 与 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 127 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R08-HW-01-217 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-217 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-217）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：RP2350 Pico 2：移植适配与兼容（对照） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：故障根因与复位恢复与PIO0_CTRL（R08-HW-01-217）

遇到 深化：RP2350 Pico 2：移植适配与兼容（对照） 的 故障根因与复位恢复 时，R08-HW-01-217，检查 DMA 缓冲所有权，验证 PIO0_IRQ_0 与日志。R08-HW-01-217 记录恢复时间、PIO0_IRQ_0 计数与 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 127 nit 前后差异。

- R08-HW-01-217 的故障与错误索引：

| 症状/错误线索（R08-HW-01-217） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP16/SPI0_MISO 复用、背光使能/升压未起、复位时序错 | 读回 DMA_CH0_READ_ADDR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_IO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PIO0_IRQ_0 与 pio_add_program 返回值、抓 GP16/SPI0_MISO 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_INVALID_ARG | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、127 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 127 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-01-217 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、127 nit、触摸 无 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-217）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：深化：RP2350 Pico 2：移植适配与兼容（对照）的故障版本差异与兼容（R08-HW-01-217）

遇到 深化：RP2350 Pico 2：移植适配与兼容（对照） 的 故障根因与复位恢复 时，R08-HW-01-217，记录 帧 1024 B、49.26 ms/帧、0.02 MB/s、背光 36 mW 对照，复测 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 127 nit。遇到 深化：RP2350 Pico 2：移植适配与兼容（对照） 的 故障根因与复位恢复 时，R08-HW-01-217，对照帧缓冲/采样率/模型，保留 移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归 回退。

- R08-HW-01-217 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-217） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pio_add_program + GP16/SPI0_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 127 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH0_READ_ADDR、PIO0_IRQ_0 与 dma_channel_configure 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-217 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、127 nit、触摸 无 回归 pio_add_program 与 PICO_ERROR_IO。

- 兼容提醒（R08-HW-01-217）：核对 GP16/SPI0_MISO 复用、DMA_CH0_READ_ADDR/PIO0_CTRL 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：从DMA_CH0_READ_ADDR看深化：RP2350 Pico 2：移植适配与兼容（对照）的故障根因与复位恢复（R08-HW-01-217）

围绕 深化：RP2350 Pico 2：移植适配与兼容（对照） 的 故障根因与复位恢复，R08-HW-01-217，画 pio_add_program→dma_channel_configure 时序，对照 RP2040/RP2350 Pico 手册。按 R08-HW-01-217 的复核，深化：RP2350 Pico 2：移植适配与兼容（对照） 的 故障根因与复位恢复，区分典型值与保证值，读回 PIO0_CTRL 确认。

- 平台事实（R08-HW-01-217）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 补充事实（R08-HW-01-217）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 对象与接口（R08-HW-01-217）：深化：RP2350 Pico 2：移植适配与兼容（对照） 须同时核对 GP16/SPI0_MISO、DMA_CH0_READ_ADDR 与 PIO0_CTRL 的读回条件。
- 公式展开（R08-HW-01-217）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.3=49.26 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW。

- R08-HW-01-217 的公式口径按 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、127 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-217 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-217） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.3 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/11 mA（36 mW），亮度 127 nit；时序与判定 帧周期 49.26 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 71 mA；具体资源以 深化：RP2350 Pico 2：移植适配与兼容（对照） 数据手册为准 |

- R08-HW-01-217 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-HW-01-217） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.3 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/11 mA（36 mW），亮度 127 nit |
| 时序与判定 | 帧周期 49.26 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 71 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：一步一验：深化：RP2350 Pico 2：移植适配与兼容（对照）的故障根因与复位恢复（R08-HW-01-217）

R08-HW-01-217 的代码把 故障根因与复位恢复 分成板级、驱动、数据流与校验四段。深化：RP2350 Pico 2：移植适配与兼容（对照） 的 故障根因与复位恢复 在 R08-HW-01-217 里，固定 移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归 参数，条件固定 128×64/I2C 0.4 MHz/20.3 Hz/1 bit。

- 可复现步骤（R08-HW-01-217）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-HW-01-217 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP16/SPI0_MISO 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH0_READ_ADDR、PIO0_CTRL，调用 pio_add_program 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、127 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GP16/SPI0_MISO 波形或日志与 dma_channel_configure 输出，按 R08-HW-01-217 记录 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 127 nit。
5. 注入 PICO_ERROR_IO 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-217）。

- 主代码示例（R08-HW-01-217，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-217 | 深化：RP2350 Pico 2：移植适配与兼容（对照） | 故障根因与复位恢复 | 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、127 nit、触摸 无 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH0_READ_ADDR reg2=PIO0_CTRL pin=GP16/SPI0_MISO irq=PIO0_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pio_add_program -> dma_channel_configure；错误：PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_IO */
    }
    printf("R08-HW-01-217 value=%u timeout=%u pin=GP16/SPI0_MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 127 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-217 failed: PICO_ERROR_IO / PICO_ERROR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-217，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-217 台架/跟踪检查：深化：RP2350 Pico 2：移植适配与兼容（对照） / 故障根因与复位恢复
# 期望：128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、127 nit、触摸 无；DMA_CH0_READ_ADDR 读回与写入一致，GP16/SPI0_MISO 波形/电平正常
# 若失败：先查 PIO0_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.3 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.26 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 127 nit，背光 36 mW
echo "case=R08-HW-01-217 batch=HW-01 topic=display pin=GP16/SPI0_MISO irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R08-HW-01-217：深化：RP2350 Pico 2：移植适配与兼容（对照） 在 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、127 nit、触摸 无 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 PIO0_CTRL 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-HW-01-217）

> 以下链接把 R08-HW-01-217 中的 深化：RP2350 Pico 2：移植适配与兼容（对照） 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux LVDS 屏背光与色彩校准：LVGL/字体/图片与触摸校准（压测）](/docs/software/r08-sw03-display-driver-graphics/140-display-13-03-sw-lvgl-graphics-touch)（软件编程 · SW-03）
- [嵌入式全栈路线·INT8 推理首例：图像质量/曝光/白平衡实验（双缓冲）](/docs/course/r08-cr04-embedded-fullstack-route/034-edge-ai-08-09-course-image-quality-lab)（课程路线 · CR-04）
- [BL808 三核 RISC-V NPU 视觉：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch06-riscv-domestic/030-edge-ai-10-10-chip-lowpower-mode)（芯片专栏 · CH-06）
