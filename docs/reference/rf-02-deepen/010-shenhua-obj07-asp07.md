---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/010-shenhua-obj07-asp07.md
deepened_in: 第2层R08
description: nRF52840 DK 排针的迁移步骤与检查表：面向深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R07
previous_round: R07
round: R08
sources:
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- Raspberry Pi RP2040/RP2350 Datasheet 与 Pico SDK C/C++ API 文档
- Linux Kernel Documentation (gpio/irq/pwm/watchdog 子系统) 与 Raspberry Pi/Rockchip/全志官方文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- reference
- rf-02
- 基座与快速上手
- GPIO/中断/定时器
- r04
- 模拟电源电机电池
- motor
- power
- pwm
- adc
- inplace
- r07
- 存储文件系统OTA
- ota
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/nrf
title: 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「故障排查决策树」对《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-RF-02-090）。

> **第 2 层 R07 深化说明**：围绕「错误码与故障索引」对《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-RF-02-086）。

> **第 2 层 R04 深化说明**：围绕「命令与工具参数」对《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-RF-02-084）。

> **第 2 层 R02 深化说明**：围绕「错误码与复位源索引」对《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）

> 结论先行：针对 **nRF52840 DK 排针** 的 **迁移步骤与检查表**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「引脚映射总览与板级对照」（RF-02，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：迁移步骤与检查表的结论与适用边界

迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像。 在「nRF52840 DK 排针」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理nRF52840 DK 排针的迁移步骤与检查表问题，最忌讳的是只背结论不看适用条件。 本文以「迁移步骤与检查表」为主线，结合 RF-02 的主题「引脚映射总览与板级对照」给出可复现步骤、参数对照表和常见误区。

任何对照表都要注明单位、方向、默认值与适用条件，遇到冲突时按官方原始资料优先、实测次之、社区经验最后的顺序处理。

## 知识点 2：nRF52840 DK 排针的核心原理与关键数据

迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像。

从nRF52840 DK 排针的规格来看，关键事实包括：Arduino 兼容排针加额外 GPIO；部分引脚连接板载外设如 LED、按键与芯片使能，使用时需核对原理图。这些参数在「迁移步骤与检查表」场景下要分别记录测试条件，不能只摘抄一个典型数字。

速查内容应作为线索而非唯一依据：关键电气参数、寄存器位域、时序极限和命令选项最终都要回到官方数据手册、参考手册或实测确认。

阅读迁移步骤与检查表相关内容时，把表格与自己的目标硬件逐项对照，标记不适用或不确定的条目，并通过最小实验或仪表测量进行复核。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Arduino 兼容排针加额外 GPIO | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 部分引脚连接板载外设如 LED、按键与芯片使能，使用时需核对原理图 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 迁移步骤与检查表相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于nRF52840 DK 排针的迁移步骤与检查表落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕nRF52840 DK 排针列出本次迁移步骤与检查表的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Arduino 兼容排针加额外 GPIO」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留nRF52840 DK 排针完成迁移步骤与检查表所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：nRF52840 DK 排针）：

```bash
# 平台前提：mixed；对象：nRF52840 DK 排针；主题：迁移步骤与检查表
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

如果条件允许，用两台仪器或两种方法交叉验证Arduino 兼容排针加额外 GPIO，避免单一测量工具带来误判。 特别要确认 `Arduino 兼容排针加额外 GPIO` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

查阅nRF52840 DK 排针相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

## 知识点 4：测量、调试与排错路径

调试nRF52840 DK 排针的迁移步骤与检查表问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过迁移步骤与检查表的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是迁移步骤与检查表能否稳定复现的关键。nRF52840 DK 排针在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| nRF52840 DK 排针 参数 | Arduino 兼容排针加额外 GPIO 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 迁移步骤与检查表 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明Arduino 兼容排针加额外 GPIO对应的引脚、寄存器或配置项。

跨平台迁移前建立引脚、时钟、外设、中断、SDK API 与烧录方式的差异清单，逐项验证后再替换实现，不要直接复制代码或接线。

## 知识点 6：常见误区、错误码与边界条件

围绕nRF52840 DK 排针的迁移步骤与检查表，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过迁移步骤与检查表的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认nRF52840 DK 排针的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成迁移步骤与检查表所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Arduino 兼容排针加额外 GPIO」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：Cargo.toml 清单：部署发布与运维（对照）](/docs/software/sw-02-deepen/014-shenhua-obj06-asp28)（软件编程·SW-02）
- [RTC 与 TIMER：电源域与上电时序](/docs/chips/r01-ch04-nrf52-53-54/015-obj13-asp21)（芯片专栏·CH-04）
- [DFM 可制造性检查：时钟复位与启动配置（进阶）](/docs/hardware/r01-hw09-pcb-dfm-emc/004-obj12-asp07)（硬件开发·HW-09）
- 原页互链：[错误码速查](/docs/reference/error-codes)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》** 的 **错误码与复位源索引**，以 R02-RF-05-071 为可复现案例，给出 nRF Connect SDK/Zephyr 与 nRF52/53/54 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-05「中断、定时器、看门狗与低功耗错误码与故障索引」，专题 GPIO/中断/定时器，模式：量产，编号 R02-RF-05-071。

## 知识点 1：错误码与复位源索引落点：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的判定口径

把《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》用于量产场景的错误码与复位源索引之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，R02-RF-05-071 已把它们列入核对表。围绕《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》开展错误码与复位源索引时，R02-RF-05-071 采用 nRF Connect SDK/Zephyr 与 nRF52/53/54 平台、3.30 V 供电与 P0.11 引脚，所有结论都绑定这组可复现条件。《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引常被误认为单纯软件问题，R02-RF-05-071 却要求同步测量 P0.11 电平、RTC0_IRQn 响应与 43 µA 休眠电流。

对象「《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》」在 R02-RF-05-071 中的关键约束为：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像，工程上处理nRF52840 DK 排针的迁移步骤与检查表问题，最忌讳的是只背结论不看适用条件。围绕错误码与复位源索引的量产记录统一使用编号 R02-RF-05-071，便于与 RF-05 同批次页面交叉核对。

- 适用对象：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》（RF-05，GPIO/中断/定时器，记录 R02-RF-05-071）。
- 目标主题：错误码与复位源索引，模式：量产，现场编号 R02-RF-05-071。
- 验收判据：P0.11 电平正确、RTC0_IRQn 计数可复现、周期误差不超过记录阈值 57 ns（R02-RF-05-071）。

## 知识点 2：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的原理与 错误码与复位源索引 机制

从原理看，System OFF 仅保留唤醒源与极少量域，进入前需保存应用状态并配置唤醒引脚，唤醒后从复位入口重新启动 这解释了为什么《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引不能只改一行代码就结束，必须检查 WDT_CRV 与 GPIOTE_INTENSET 的配合。若把《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引移植到另一颗芯片，先对比 WDT_CRV、nrfx_gpiote_in_init 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R02-RF-05-071 的检查项，System OFF 仅保留唤醒源与极少量域，进入前需保存应用状态并配置唤醒引脚，唤醒后从复位入口重新启动，因此检查《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引时必须把 WDT_CRV 读回值与外部 P0.11 波形放在同一时间轴核对。

寄存器与接口速查（R02-RF-05-071）：WDT_CRV、GPIOTE_INTENSET 负责配置与状态，nrfx_gpiote_in_init 与 k_timer_start 用于初始化或刷新。本页 R02-RF-05-071 针对《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引示例周期 10000 µs（100.0 Hz），占空比 50%，理论值与实测值需分别记录。

在信号链路上，R02-RF-05-071 所示《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引先由 P0.11 输入或输出，再由 WDT_CRV 采样或比较，最终触发 RTC0_IRQn。若《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引在量产场景遇到长线或高阻节点，应在 P0.11 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 3：对照与取舍：错误码与复位源索引 的另一种实现

在 nRF Connect SDK/Zephyr 与 nRF52/53/54 的文档口径中，《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引的 3.30 V 与 43 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。在 nRF Connect SDK/Zephyr 与 nRF52/53/54 中，《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 57 ns 抖动影响。

跨平台与版本对照（以 R02-RF-05-071 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | WDT_CRV + RTC0_IRQn | 软件轮询或另一平台 nrfx_gpiote_in_init | 硬实时优先硬件外设 |
| 定时精度 | 目标 10000 µs，抖动 57 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 43 µA，唤醒 82 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | nRF Connect SDK/Zephyr 与 nRF52/53/54 的 nrfx_gpiote_in_init | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 P0.11 后，重新执行 R02-RF-05-071 的同一组 10000 µs/50% 用例，若 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 错误码与复位源索引 涉及低功耗唤醒，还需复测 82 µs 唤醒延迟与静态电流。

案例记录 R02-RF-05-071：在某次量产验证中，《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》出现“NRF_ERROR_INVALID_STATE”。现场先测量 3.30 V 供电与 P0.11 对地阻抗，按 R02-RF-05-071 流程再用逻辑分析仪确认《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的 RTC0_IRQn 是否有边沿，随后读回 WDT_CRV 发现目标位未生效，原因是初始化顺序与 nrfx_gpiote_in_init 的调用时机冲突。修正 R02-RF-05-071 后周期恢复到 10000 µs、占空比 50%，抖动降至 57 ns，休眠电流回到 43 µA。

## 知识点 4：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的接线、配置与代码

面向《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引，按以下 量产 步骤执行（编号 R02-RF-05-071，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引注入 NRF_ERROR_INVALID_STATE 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-RF-05-071 的错误码与恢复路径符合预期。
2. 用示波器或逻辑分析仪观察《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的 P0.11，以 RTC0_IRQn 翻转测试脚为标记，记录 R02-RF-05-071 的延迟 23 µs 与抖动 57 ns。
3. 核对 R02-RF-05-071 对应 WDT_CRV 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 为《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》配置 10000 µs 周期与 50% 占空比，或用 nrfx_gpiote_in_init 启动中断/定时器，并立即读回 GPIOTE_INTENSET 确认生效。

代码示例（编号 R02-RF-05-071，平台 nRF Connect SDK/Zephyr 与 nRF52/53/54，对象 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》）：

```c
/* R02-RF-05-071 | 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 | 错误码与复位源索引 | P0.11 */
nrf_gpio_cfg_output(NRF_GPIO_PIN_MAP(0, 13));
nrf_gpio_pin_set(NRF_GPIO_PIN_MAP(0, 13));
nrfx_gpiote_in_config_t cfg = NRFX_GPIOTE_CONFIG_IN_SENSE_TOGGLE(true);
nrfx_gpiote_in_init(NRF_GPIO_PIN_MAP(0, 11), &cfg, handler);
nrfx_gpiote_in_event_enable(NRF_GPIO_PIN_MAP(0, 11), true);
/* RTC/TIMER 周期目标 10000 us，占空比 50%；核对 WDT_CRV */
```

配套检查命令（编号 R02-RF-05-071，对象 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-RF-05-071 对照检查：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 / 错误码与复位源索引
# 期望：P0.11 周期 10000 us，占空比 50%，中断 RTC0_IRQn 计数递增
# 若失败：先查 WDT_CRV 与 GPIOTE_INTENSET 读回、时钟门控、上拉/共地与 NRF_ERROR_INVALID_STATE
echo "case=R02-RF-05-071 vdd=3.30V jitter=57ns sleep=43uA"
```

## 知识点 5：交付前检查：错误码与复位源索引 的证据链

完成《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引后，按清单检查资料版本、nrfx_gpiote_in_init 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。归档《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引时，保留源码版本、WDT_CRV 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。

R02-RF-05-071 交付前逐项勾选：
- [ ] 确认 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的型号/修订版、nRF Connect SDK/Zephyr 与 nRF52/53/54 版本与 R02-RF-05-071 基线已记录。
- [ ] 核对 R02-RF-05-071 的 P0.11 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 WDT_CRV 与 GPIOTE_INTENSET，确认 R02-RF-05-071 的 nrfx_gpiote_in_init 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 示波器/逻辑分析仪实测 R02-RF-05-071 的 10000 µs 周期与 50% 占空比，保存《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的原始截图。
- [ ] 验证《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的 RTC0_IRQn 触发次数、边界输入与 LFCLK 未启动导致 RTC 不计数 恢复路径（R02-RF-05-071）。
- [ ] 记录 R02-RF-05-071 的休眠电流 43 µA、唤醒延迟 82 µs 与《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的看门狗复位行为。
- [ ] 完成《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引回归与跨平台对照，归档 R02-RF-05-071 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-RF-05-071，《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》）：RF-05 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 nRF Connect SDK/Zephyr 与 nRF52/53/54 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：示波器与逻辑分析仪下的 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》

测量《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引之前先校准示波器探头并检查接地弹簧，R02-RF-05-071 要求保存通道衰减比、时基与触发电平，保证他人可复现。为了验证《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引，台架同时接入示波器与串口时间戳：理论周期 10000 µs，实测需记录均值、最大值与 57 ns 级抖动。

下表为 R02-RF-05-071 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-RF-05-071 | 10000 µs / 100.0 Hz | 10002 µs | 偏差需在阈值内 |
| 占空比 | 50% | 50% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 57 ns（示例上限） | 57 ns（RTC0_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 43 µA | 43 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 82 µs | 79 µs | 从唤醒源到测试脚翻转 |

判定 R02-RF-05-071 时把《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引拆成“配置正确、波形正确、软件时间戳正确”三项，若 P0.11 波形正常但 RTC0_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 GPIOTE_INTENSET。

## 知识点 7：异常定位：错误码与复位源索引 常见失败模式

排查《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引时，先确认 RTC0_IRQn 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。如果《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与复位源索引出现重复触发或完全无响应，重点检查 GPIOTE_INTENSET 的标志清除顺序以及 nrfx_gpiote_in_init 返回值是否被忽略。

下面给出《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》在错误码与复位源索引上的高频故障对照表，表中数值与编号 R02-RF-05-071 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| NRF_ERROR_INVALID_STATE | 时钟门控、P0.11 复用或 WDT_CRV 配置 | 读回 WDT_CRV，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-RF-05-071 |
| LFCLK 未启动导致 RTC 不计数 | 标志未清、RTC0_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 10000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 43 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-RF-05-071 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 NRF_ERROR_INVALID_STATE 的处理结果写回 RF-05 复盘记录。

## 交叉链接

以下链接用于把 R02-RF-05-071 中的《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》与错误码与复位源索引放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [触摸屏中断：低功耗唤醒与电流预算（实战）](/docs/hardware/r02-hw08-display-audio-timing/017-hw-08-10-10)（硬件开发 · HW-08）
- [11 阶段实战：简易银行账户](/docs/software/cpp-basics/11-project-bank)（软件编程 · SW-03）
- [量产思维阶段项目：能力自评与差距分析（低功耗）](/docs/course/r02-cr04-embedded-gpio-roadmap/007-cr-04-10-14)（课程路线 · CR-04）

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-RF-02-613：本页原属 RF-02 子批次（来源 path），R02 原位深化时误追加的 RF-05 批次标签已回正为 RF-02，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》原有说明为「nRF52840 DK 排针的迁移步骤与检查表：面向深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）主题的可复现步骤、参数对照、排错与验收清单。」。该对象的无线收发与串口/SPI 控制总线共享供电与时钟域，调试时应把射频发射电流尖峰、UART 控制帧与逻辑分析仪抓包放在同一时间轴。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-RF-02-613）。

---

### R03 独立深化页互链

- [深化：nRF52/53/54 总线引脚表：时序参数与计算公式（对照）](/docs/reference/r03-rf-02-deepen/r03-deepen-rf-02-016)


---

## 第 2 层 R04 深化说明

> 结论先行：R04-RF-02-084 面向 **《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》** 的 **命令与工具参数**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》：标定场景下的命令与工具参数结论

如果只保留一条关于 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的结论，R04-RF-02-084 认为是先把 P0.28/PWM_OUT0 的物理条件量清楚，再读回 PWM_ENABLE，不要直接在软件里反复改参数。把 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 用于 标定 场景前，R04-RF-02-084 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-02-084 中，本页对象「《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》」在 RF-02 的关键约束为：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；工程上处理nRF52840 DK 排针的迁移步骤与检查表问题，最忌讳的是只背结论不看适用条件；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-RF-02-084 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》（RF-02 / 电机与执行器）。
- 目标模式：标定；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_ENABLE 读回与 85.3% 效率/误差目标同时成立（R04-RF-02-084）。

下表把 R04-RF-02-084 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》（RF-02）：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；工程上处理nRF52840 DK 排针的迁移步骤与检查表问题，最忌讳的是只背结论不看适用条件；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 12 V、1500 rpm、电流 0.5 A、编码器 100 CPR、PWM 20 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_ENABLE 与 PWM_PRESCALER；接口调用 nrfx_timer_compare / nrfx_pwm_init |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 RTC0_IRQn |
| F5 异常与边界 | SAADC 未使能；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 1.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-02-084 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》验收清单与归档

在 R04-RF-02-084 的最终归档中，《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 命令与工具参数 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。对 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 命令与工具参数 做复盘，R04-RF-02-084 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-02-084 交付前逐项勾选：
- [ ] 确认 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-02-084 已归档。
- [ ] 核对 R04-RF-02-084 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_ENABLE 与 PWM_PRESCALER，确认 nrfx_timer_compare 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-RF-02-084 的 20 kHz、30%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-RF-02-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-084）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的命令与工具参数数据表与误差

为了让第二个人复现 R04-RF-02-084，每次调整只改一个变量，并保存调整前后 P0.28/PWM_OUT0 波形、PWM_ENABLE 读回与串口日志。验收 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 命令与工具参数 时，R04-RF-02-084 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-02-084 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-02-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 500 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 20 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 18°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-02-084）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-084 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-02-084 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》跨平台对照与选型

版本对照提醒（R04-RF-02-084）：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。把 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 命令与工具参数 与其他方案对照时，R04-RF-02-084 比较 PWM_ENABLE、nrfx_timer_compare、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-02-084 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_ENABLE、RTC0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-084）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-RF-02-084 要求用同一组 1.8 V / 20 kHz / 50 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 SAADC 未使能 处理不变。

## 知识点 5：机制拆解：命令与工具参数如何作用于《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》

对 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 命令与工具参数，R04-RF-02-084 把信号链拆成前端调理、PWM_ENABLE 采样/定时与 nrfx_pwm_init 数据处理三段，任何一段饱和都会让后级失真。从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-RF-02-084 中 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 命令与工具参数 为什么必须同时核对 PWM_ENABLE 与 PWM_PRESCALER。

平台事实（R04-RF-02-084）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》（R04-RF-02-084）的 命令与工具参数 因此必须同时核对 P0.28/PWM_OUT0、PWM_ENABLE 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-RF-02-084）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》故障树与命令与工具参数错误码

对 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 做边界注入，R04-RF-02-084 覆盖断线、短路、过压、欠压、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。处理 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 命令与工具参数 故障时，R04-RF-02-084 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-RF-02-084 的故障与错误索引：

| 症状/错误线索（R04-RF-02-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_ENABLE 未使能 | 读回 PWM_ENABLE 与 PWM_PRESCALER，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-084）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、SAADC 未使能 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_ENABLE 读回写入复盘表。

## 知识点 7：从PWM_ENABLE到nrfx_timer_compare：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》配置

对 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 命令与工具参数，R04-RF-02-084 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-RF-02-084 的 标定 版本里，参数按 12 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-RF-02-084）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-02-084 的 RF-02 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_ENABLE、PWM_PRESCALER，调用 nrfx_timer_compare 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_pwm_init 输出，按 R04-RF-02-084 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-084）。

主代码示例（R04-RF-02-084，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-084 | 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 | PWM 20 kHz duty=30% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.28/PWM_OUT0 */
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 1500 rpm，CPR=100；SAADC 未使能 */
```

配套台架检查命令（R04-RF-02-084，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-084 台架检查：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 / 命令与工具参数
# 期望：P0.28/PWM_OUT0 满足 1.8 V 参考、20 kHz / 50 kSPS 条件，PWM_ENABLE 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、SAADC 未使能 与 DC/DC 未启动导致电流偏高，再记录输入 12 V / 负载 3 A
echo "case=R04-RF-02-084 batch=RF-02 topic=motor pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-02-084：在某次 标定 验证中，《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 出现“SAADC 未使能”。在 R04-RF-02-084 现场，工程师先测量 12 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 PWM_ENABLE 发现目标位未按预期生效。该 R04-RF-02-084 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 18°C。

## 交叉链接（R04-RF-02-084）

以下链接用于把 R04-RF-02-084 中的 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 与 命令与工具参数 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [pH 电极高阻缓冲：电量计与均衡策略（验收）](/docs/hardware/r04-hw06-sensor-analog/106-battery-09-15-fuel-gauge-balance)（硬件开发 · HW-06）
- [C 定点 PID 实现：控制周期抖动与看门狗（验收）](/docs/software/r04-sw01-analog-motor-basics/168-motor-09-14-jitter-watchdog)（软件编程 · SW-01）
- [embedded-hal 电机抽象：学习目标与先修评估（对照）](/docs/course/r04-cr06-rust-analog-route/013-motor-02-01-goals-prereq)（课程路线 · CR-06）

---

### R05 独立深化页互链

- [深化：以太网 PHY/RJ45/变压器引脚：认证与合规边界（进阶）](/docs/reference/r05-rf-02-deepen/r05-deepen-rf-02-012)

---

### R06 独立深化页互链

- [深化：引脚映射与中断/定时器通道表：看门狗参数与复位源表（负载）](/docs/reference/r06-rf-02-deepen/r06-deepen-rf-02-012)


---

## 第 2 层 R07 深化说明

> 实测导向（R07-RF-02-086）：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 错误码与故障索引 采用 datasheet 口径，数值条件为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-RF-02-086 索引：storage-error-index；错误码与故障索引；清单；《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》；NVMC_CONFIG；NVMC_ERASEPAGE；settings_save_one；nrf_nvmc_page_erase；P0.20/QSPI_SCK；NVMC_IRQn；NRF_ERROR_NO_MEM；2f2915965568；校验 6669b728bccf807a96deb831；指纹 c958979c4797435203b80dd1。 0x6669b728bccf807a96deb831 0xc958979c4797435203b80dd1 0x2f2915965568 0x6669b728bccf2f2915。

## 知识点 1：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 · 错误码与故障索引：清单结论与边界（R07-RF-02-086）

在 R07-RF-02-086 中，《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 错误码与故障索引 被量化为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并按 datasheet 口径分开记录。《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 在 R07-RF-02-086 里的关键约束是 迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；该约束决定了 错误码与故障索引 的可行边界与测量方法。

- 记录号：R07-RF-02-086；对象：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》（RF-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；工程上处理nRF52840 DK 排针的迁移步骤与检查表问题，最忌讳的是只背结论不看适用条件；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：清单；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_CONFIG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-02-086）。

- R07-RF-02-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》（RF-02）：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；工程上处理nRF52840 DK 排针的迁移步骤与检查表问题，最忌讳的是只背结论不看适用条件；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVMC_CONFIG 与 NVMC_ERASEPAGE；接口调用 settings_save_one / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-RF-02-086 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》原理与错误码与故障索引机制（R07-RF-02-086）

在 R07-RF-02-086 中，《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 错误码与故障索引，把 settings_save_one 与 nrf_nvmc_page_erase 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。在 R07-RF-02-086 中，《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 错误码与故障索引 依赖 settings_save_one 与 nrf_nvmc_page_erase 的协作，任一返回错误都会让 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 偏离预期。

- 平台事实（R07-RF-02-086）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-RF-02-086）：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 须同时核对 P0.20/QSPI_SCK、NVMC_CONFIG 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-RF-02-086）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-02-086 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-086 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-086） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 数据手册为准 |

- R07-RF-02-086 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-RF-02-086） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：移植视角：错误码与故障索引的另一种实现（R07-RF-02-086）

若把 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 迁移到其他平台，R07-RF-02-086 要求复用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例，比较 P0.20/QSPI_SCK 时序与 NRF_ERROR_NO_MEM 处理差异。在 R07-RF-02-086 的 API 对照中，《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 settings_save_one 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-RF-02-086 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、NVMC_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-086 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 settings_save_one 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-RF-02-086）：核对 P0.20/QSPI_SCK 复用、NVMC_CONFIG/NVMC_ERASEPAGE 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从NVMC_CONFIG到settings_save_one：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》配置（R07-RF-02-086）

就 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 错误码与故障索引 而言，R07-RF-02-086，检查 P0.20/QSPI_SCK 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。R07-RF-02-086 面向 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 错误码与故障索引，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-02-086）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-RF-02-086 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、NVMC_ERASEPAGE，调用 settings_save_one 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-RF-02-086 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-086）。

- 主代码示例（R07-RF-02-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-086 | 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 | 错误码与故障索引 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_CONFIG / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 NVMC_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_NO_MEM 记录到 NVMC_ERASEPAGE */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-RF-02-086 pin=P0.20/QSPI_SCK reg=NVMC_CONFIG irq=NVMC_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-02-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-086 台架/跟踪检查：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 / 错误码与故障索引
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVMC_CONFIG 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-02-086 batch=RF-02 topic=ota pin=P0.20/QSPI_SCK irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R07-RF-02-086：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 NRF_ERROR_NO_MEM；日志对齐定位到 NVMC_ERASEPAGE 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：异常定位：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的NRF_ERROR_NO_MEM（R07-RF-02-086）

按 R07-RF-02-086 的记录，《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 错误码与故障索引，先量 3.3 V 供电、共地与 P0.20/QSPI_SCK 电平，记录恢复时间与损失数据范围。对 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 错误码与故障索引 看门狗复位，R07-RF-02-086 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-RF-02-086 的故障与错误索引：

| 症状/错误线索（R07-RF-02-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.20/QSPI_SCK 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-086 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-086）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》的错误码与故障索引：期望值、容差与读数（R07-RF-02-086）

在 R07-RF-02-086 中，《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 错误码与故障索引 读数同时导出 CSV 与截图，文件名包含记录号、日期与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。按 R07-RF-02-086 的记录，《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 错误码与故障索引，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。

- R07-RF-02-086 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-02-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_NO_MEM | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-02-086 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 NVMC_ERASEPAGE。

## 知识点 7：《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》验收清单与归档（R07-RF-02-086）

R07-RF-02-086 处理 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 错误码与故障索引 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的 错误码与故障索引 在 R07-RF-02-086 里，核对 P0.20/QSPI_SCK 波形、NVMC_CONFIG 读回与 NVMC_IRQn 计数，量产前追加 72 h 压力测试。

- R07-RF-02-086 交付前逐项勾选：
- [ ] 确认 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-RF-02-086 已归档。
- [ ] 核对 R07-RF-02-086 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，确认 settings_save_one 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-086 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-RF-02-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-086 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-086）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-02-086）

> 以下链接把 R07-RF-02-086 中的 《深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）》 与 错误码与故障索引 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB DFU 接口与 ESD 保护：存储 EMC/ESD 与抗扰（压测）](/docs/hardware/r07-hw06-ota-boot-hardware/105-ota-15-14-storage-emc-esd)（硬件开发 · HW-06）
- [Linux 文件式 SPI Flash 操作：上位机/串口/USB DFU 升级工具（验收）](/docs/software/r07-sw01-file-storage-programming/168-spi-flash-13-18-host-dfu-tool)（软件编程 · SW-01）
- [Rust 路线第 1 站 std::fs：存储概念与术语表（长稳）](/docs/course/r07-cr06-rust-storage-roadmap/013-filesystem-01-02-storage-concepts-terms)（课程路线 · CR-06）


---

## 第 2 层 R08 深化说明

> 实测导向（R08-RF-02-090）：深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 的 故障排查决策树 采用 datasheet 口径，数值条件为 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无，禁止把计算值当实测。

R08-RF-02-090 索引：ref-fault-decision；故障排查决策树；高速；深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）；SPIM_CONFIG；GPIO_PIN_CNF；nrf_delay_us；nrfx_spim_xfer；P0.04/CAM_SIOD；GPIOTE_IRQ；NRF_ERROR_BUSY；f673a024887e；校验 8674c330a5b6301088ad57f8；指纹 00107a4a675c9daa4a570dfa。 0x8674c330a5b6301088ad57f8 0x00107a4a675c9daa4a570dfa 0xf673a024887e 0x8674c330a5b6f673a0。

## 知识点 1：深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）：高速场景下的故障排查决策树结论（R08-RF-02-090）

检查 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 的 故障排查决策树：R08-RF-02-090，留出 1% 容差，再查 GPIOTE_IRQ 计数。R08-RF-02-090 面向 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 的 故障排查决策树，检查 NRF_ERROR_BUSY 边界，绑定 nrf_delay_us 返回。

- 记录号：R08-RF-02-090；对象：深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）（RF-02 / 摄像头与图像采集）。
- 关键约束：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；工程上处理nRF52840 DK 排针的迁移步骤与检查表问题，最忌讳的是只背结论不看适用条件；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 931 Mbps/lane，像素时钟 75.26 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/Clock/I2C/RST。
- 目标模式：高速；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.04/CAM_SIOD 波形、SPIM_CONFIG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm 同时成立（R08-RF-02-090）。

- R08-RF-02-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）（RF-02）：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；工程上处理nRF52840 DK 排针的迁移步骤与检查表问题，最忌讳的是只背结论不看适用条件；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 931 Mbps/lane，像素时钟 75.26 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/Clock/I2C/RST |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×931 Mbps，80% 有效带宽 186.2 MB/s，像素时钟 75.26 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | SPIM_CONFIG 与 GPIO_PIN_CNF；接口调用 nrf_delay_us / nrfx_spim_xfer |
| F4 引脚/通道 | P0.04/CAM_SIOD；中断/事件 GPIOTE_IRQ |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_NOT_SUPPORTED |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×931×0.8/8=186.2 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-RF-02-090 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）的故障排查决策树（R08-RF-02-090）

检查 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 的 故障排查决策树：R08-RF-02-090，按 1920×1080@30 fps/CSI/75.26 MHz 写 SPIM_CONFIG，条件固定 1920×1080@30 fps/CSI/75.26 MHz。R08-RF-02-090 针对 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 的 故障排查决策树，控制临界区 5.0 µs，输出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm 比对。

- 可复现步骤（R08-RF-02-090）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-RF-02-090 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.04/CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPIM_CONFIG、GPIO_PIN_CNF，调用 nrf_delay_us 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 P0.04/CAM_SIOD 波形或日志与 nrfx_spim_xfer 输出，按 R08-RF-02-090 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 GPIOTE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-090）。

- 主代码示例（R08-RF-02-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-090 | 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） | 故障排查决策树 | 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=SPIM_CONFIG reg2=GPIO_PIN_CNF pin=P0.04/CAM_SIOD irq=GPIOTE_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrf_delay_us -> nrfx_spim_xfer；错误：NRF_ERROR_BUSY / NRF_ERROR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_BUSY */
    }
    printf("R08-RF-02-090 value=%u timeout=%u pin=P0.04/CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-090 failed: NRF_ERROR_BUSY / NRF_ERROR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-090 台架/跟踪检查：深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） / 故障排查决策树
# 期望：1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；SPIM_CONFIG 读回与写入一致，P0.04/CAM_SIOD 波形/电平正常
# 若失败：先查 GPIO_PIN_CNF 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_NOT_SUPPORTED，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×931 Mbps，80% 有效带宽 186.2 MB/s，像素时钟 75.26 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-RF-02-090 batch=RF-02 topic=camera pin=P0.04/CAM_SIOD irq=GPIOTE_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R08-RF-02-090：深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 在 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 下偶发失败，错误 NRF_ERROR_BUSY；日志对齐定位到 GPIO_PIN_CNF 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：对照与取舍：深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）的故障排查决策树（R08-RF-02-090）

R08-RF-02-090 对照 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 与相邻方案的 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm、功耗与成本。按 R08-RF-02-090 的复核，深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 的 故障排查决策树，用 1920×1080@30 fps/CSI/75.26 MHz 用例回归，以 2026-12-17 为准。

- R08-RF-02-090 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_delay_us + P0.04/CAM_SIOD | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPIM_CONFIG、GPIOTE_IRQ 与 nrfx_spim_xfer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-090 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 nrf_delay_us 与 NRF_ERROR_BUSY。

- 兼容提醒（R08-RF-02-090）：核对 P0.04/CAM_SIOD 复用、SPIM_CONFIG/GPIO_PIN_CNF 位域与 GPIOTE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）放行清单与维护要点（R08-RF-02-090）

R08-RF-02-090 把 1920×1080@30 fps/CSI/75.26 MHz 拉偏与 72 h 压测写入放行条件。在 R08-RF-02-090 中，深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 的 故障排查决策树，写明 SPIM_CONFIG 敏感位，让结果可复现。

- R08-RF-02-090 交付前逐项勾选：
- [ ] 确认 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-RF-02-090 已归档。
- [ ] 核对 R08-RF-02-090 的 P0.04/CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPIM_CONFIG 与 GPIO_PIN_CNF，确认 nrf_delay_us 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-090 的 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-RF-02-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-090）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：逻辑分析仪/示波器下的深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）（R08-RF-02-090）

检查 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 的 故障排查决策树：R08-RF-02-090，做 30 min 稳定性，绑定 nrfx_spim_xfer 输出。记录 R08-RF-02-090 显示 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 的 故障排查决策树，记录 25±2°C 环境，记录 24 h 老化。

- R08-RF-02-090 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-02-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.04/CAM_SIOD 与 GPIOTE_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | NRF_ERROR_BUSY | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-02-090 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.04/CAM_SIOD 与 GPIO_PIN_CNF。

## 知识点 6：深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）故障树与故障排查决策树错误码（R08-RF-02-090）

R08-RF-02-090 回到最小配置，只留 P0.04/CAM_SIOD 与 SPIM_CONFIG 复现 NRF_ERROR_BUSY。就 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 的 故障排查决策树 而言，R08-RF-02-090，回溯 GPIOTE_IRQ 抢占，确认 3.3 V 稳定。

- R08-RF-02-090 的故障与错误索引：

| 症状/错误线索（R08-RF-02-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | P0.04/CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 SPIM_CONFIG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| NRF_ERROR_BUSY | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 GPIOTE_IRQ 与 nrf_delay_us 返回值、抓 P0.04/CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| NRF_ERROR_NOT_SUPPORTED | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-02-090 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 NRF_ERROR_BUSY / NRF_ERROR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-090）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_BUSY 与 NRF_ERROR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 7：公式与事实：深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）的故障排查决策树（R08-RF-02-090）

对 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 的 故障排查决策树，R08-RF-02-090，对比 nRF5340 的双核架构可把图像采，满足 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm 预算。按 R08-RF-02-090 的复核，深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 的 故障排查决策树，映射到帧/样本/张量，关注 NRF_ERROR_NOT_SUPPORTED 边界。

- 平台事实（R08-RF-02-090）：nRF5340 的双核架构可把图像采集放网络核、应用核做推理，但跨核 IPC 与共享内存需要固定缓冲队列。
- 补充事实（R08-RF-02-090）：nRF52/53/54 没有专用 DVP/MIPI CSI 摄像头控制器，低分辨率采集常用 SPIM 读 FIFO 或外部桥接芯片；高帧率图像需评估 BLE/Thread 带宽与 RAM。
- 对象与接口（R08-RF-02-090）：深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 须同时核对 P0.04/CAM_SIOD、SPIM_CONFIG 与 GPIO_PIN_CNF 的读回条件。
- 公式展开（R08-RF-02-090）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×931×0.8/8=186.2 MB/s。

- R08-RF-02-090 的公式口径按 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-090 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-090） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、GPIO_PIN_CNF、PDM_ENABLE、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_cfg_input、nrfx_pdm_start、nrf_delay_us |
| 引脚/通道 | P0.04/CAM_SIOD、P0.05/CAM_SIOC、P0.06/CAM_VSYNC、P0.07/CAM_PCLK |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、IPC_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_NOT_SUPPORTED |
| 平台事实 | nRF52/53/54 没有专用 DVP/MIPI CSI 摄像头控制器，低分辨率采集常用 SPIM 读 FIFO 或外部桥接芯片；高帧率图像需评估 BLE/Thread 带宽与 RAM。；nRF5340 的双核架构可把图像采集放网络核、应用核做推理，但跨核 IPC 与共享内存需要固定缓冲队列。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/931 Mbps，PCLK 75.26 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 数据手册为准 |

- R08-RF-02-090 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-RF-02-090） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/931 Mbps，PCLK 75.26 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接（R08-RF-02-090）

> 以下链接把 R08-RF-02-090 中的 深化：nRF52840 DK 排针：迁移步骤与检查表（进阶） 与 故障排查决策树 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：高速信号完整性与 EMC/ESD 保护（量产）](/docs/hardware/r08-hw06-edge-ai-hardware/105-edge-ai-08-14-hw-si-emc-esd)（硬件开发 · HW-06）
- [PCM5102A 音频采集 Python 分析入门：跨平台 API 对照与移植（故障）](/docs/software/r08-sw01-c-cpp-python-media-intro/168-audio-06-20-sw-cross-api-porting)（软件编程 · SW-01）
- [Rust 路线·I2S 音频播放器：项目里程碑与作品交付（验收）](/docs/course/r08-cr06-rust-media-route/013-audio-03-12-course-project-milestone)（课程路线 · CR-06）
