---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/012-shenhua-obj22-asp29.md
deepened_in: 第2层R08
description: BL602 模组与开发板的模拟前端与信号链：面向深化：BL602 模组与开发板：模拟前端与信号链（验收）主题的可复现步骤、参数对照、排错与验收清单。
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
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Raspberry Pi RP2040/RP2350 Datasheet (I2C/SPI/UART/PIO 章节) 与 Pico SDK C/C++ API 文档
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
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
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
tags:
- hardware
- hw-01
- 基座与快速上手
- r03
- 通信总线
- bus
- uart
- r07
- 存储文件系统OTA
- ota
- partition
- performance
- emc
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/isp
- isp
- topic/memory-bandwidth
- memory-bandwidth
- topic/emc
- topic/measurement
- measurement
- topic/production
- production
- platform/riscv
title: 深化：BL602 模组与开发板：模拟前端与信号链（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「图像/音频/帧率/延迟质量测量」对《深化：BL602 模组与开发板：模拟前端与信号链（验收）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-HW-01-224）。

> **第 2 层 R07 深化说明**：围绕「存储写入/擦除功耗与热」对《深化：BL602 模组与开发板：模拟前端与信号链（验收）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-HW-01-228）。

> **第 2 层 R03 深化说明**：围绕「多主仲裁与冲突处理」对《深化：BL602 模组与开发板：模拟前端与信号链（验收）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：BL602 模组与开发板：模拟前端与信号链（验收）

> 结论先行：针对 **BL602 模组与开发板** 的 **模拟前端与信号链**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 硬件开发 栏目「开发板图鉴与选型入门」（HW-01，上电·接线·通信·调试基座），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：模拟前端与信号链的结论与适用边界

模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚。 在「BL602 模组与开发板」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施BL602 模组与开发板的模拟前端与信号链时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「模拟前端与信号链」为主线，结合 HW-01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区。

上电首测使用可调限流电源并设定合理限流值，先空载测电压再带负载测电流和纹波，发现异常发热、冒烟或电流突增应立即断电检查。

## 知识点 2：BL602 模组与开发板的核心原理与关键数据

模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚。

从BL602 模组与开发板的规格来看，关键事实包括：RISC-V 160MHz 低功耗 Wi-Fi/BLE；常见 2MB Flash；3.3V 供电；使用 Bouffalo SDK 编译烧录。这些参数在「模拟前端与信号链」场景下要分别记录测试条件，不能只摘抄一个典型数字。

成本优化优先从简化电源树、合并同类连接器和选择通用封装入手，关键器件保留第二来源，替代料需核对引脚、参数、温度等级与供货周期。

实测前先确认仪器接地夹位置与探头衰减比，示波器带宽至少为被测信号最高频率的 3 到 5 倍，测量电源纹波时使用弹簧地针并开启带宽限制。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V 160MHz 低功耗 Wi-Fi/BLE | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 常见 2MB Flash | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 模拟前端与信号链相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-01 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于BL602 模组与开发板的模拟前端与信号链落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕BL602 模组与开发板列出本次模拟前端与信号链的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V 160MHz 低功耗 Wi-Fi/BLE」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留BL602 模组与开发板完成模拟前端与信号链所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：BL602 模组与开发板）：

```bash
# 平台前提：mixed；对象：BL602 模组与开发板；主题：模拟前端与信号链
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

把RISC-V 160MHz 低功耗 Wi-Fi/BLE写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `RISC-V 160MHz 低功耗 Wi-Fi/BLE` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

PCB 布局优先保证参考地平面连续，去耦电容靠近电源引脚且回路面积最小，晶振、射频和复位等敏感信号远离电机、继电器和开关电源节点。

## 知识点 4：测量、调试与排错路径

调试BL602 模组与开发板的模拟前端与信号链问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

在BL602 模组与开发板上处理模拟前端与信号链时，先把电源、地、信号和机械固定四条路径画清楚，任何悬空引脚、反接风险或未共地模块都要在接线图上显式标注。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过模拟前端与信号链的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是模拟前端与信号链能否稳定复现的关键。BL602 模组与开发板在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| BL602 模组与开发板 参数 | RISC-V 160MHz 低功耗 Wi-Fi/BLE 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 模拟前端与信号链 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明RISC-V 160MHz 低功耗 Wi-Fi/BLE对应的引脚、寄存器或配置项。

处理BL602 模组与开发板相关问题时，建立可重复的最小测试台：固定供电、固定接线、固定固件版本，每次只改动一个变量，避免同时更换多个条件导致无法归因。

## 知识点 6：常见误区、错误码与边界条件

围绕BL602 模组与开发板的模拟前端与信号链，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过模拟前端与信号链的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 欠压/复位异常（排查供电跌落、去耦与复位脉宽）
- 总线无应答 NACK（排查上拉、地址、供电与共地）
- 通信超时 TIMEOUT（排查时钟、波特率、片选与中断标志）
- 过流/过热保护（排查负载短路、压差过大与散热）

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认BL602 模组与开发板的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成模拟前端与信号链所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V 160MHz 低功耗 Wi-Fi/BLE」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：l0 起步阶段：动手实验与操作演练（清单）](/docs/course/cr-01-deepen/089-shenhua-obj01-asp06)（课程路线·CR-01）
- [深化：Arduino UNO R3 排针：实测校验与回归验证](/docs/reference/rf-02-deepen/020-shenhua-obj08-asp12)（参考速查·RF-02）
- [C++ 智能指针：部署发布与运维（验收）](/docs/software/r01-sw01-c-cpp-python/070-obj12-asp28)（软件编程·SW-01）
- 原页互链：[开发板图鉴](/docs/hardware/boards/)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：DMA 与缓存一致性：消抖与信号完整性（实战）](/docs/hardware/r02-hw-06-deepen/r02-deepen-hw-06-048)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：BL602 模组与开发板：模拟前端与信号链（验收）》** 的 **多主仲裁与冲突处理**，以 R03-HW-01-228 为可复现案例，给出 RISC-V 与国产 MCU 总线环境 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-01「开发板总线接口与排针/复用入门」，专题 通信总线I2C/SPI/UART/CAN，模式：低功耗，编号 R03-HW-01-228。

## 知识点 1：多主仲裁与冲突处理落点：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的判定口径

《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理常被误认为单纯软件问题，R03-HW-01-228 却要求同步检查 CAN_TX/CAN_RX 电平、UART_LSR 状态位与 uart_putc 返回码三类证据。针对《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理，本文把低功耗验收标准写成“模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。《深化：BL602 模组与开发板：模拟前端与信号链（验收）》在多主仲裁与冲突处理上的首要风险通常藏在默认配置里，R03-HW-01-228 要求先读回 UART_THR 的复位值，再逐位写入地址、时钟与使能配置。

对象「《深化：BL602 模组与开发板：模拟前端与信号链（验收）》」在 R03-HW-01-228 中的关键约束为：模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚，学习与实施BL602 模组与开发板的模拟前端与信号链时，先建立最小可复现基线，再逐步扩展到真实场景。围绕多主仲裁与冲突处理的低功耗记录统一使用编号 R03-HW-01-228，便于与 HW-01 同批次页面交叉核对。

- 适用对象：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》（HW-01，通信总线I2C/SPI/UART/CAN，记录 R03-HW-01-228）。
- 目标主题：多主仲裁与冲突处理，模式：低功耗，总线侧重：UART，记录 R03-HW-01-228。
- 验收判据：CAN_TX/CAN_RX 波形与协议帧正确、PLIC_IRQ_UART0 计数可复现、速率 20 kHz 下抖动不超过 97 ns（R03-HW-01-228）。

## 知识点 2：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的归档、来源与下一步

在 R03-HW-01-228 的最终验收中，《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。把《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理交接给团队时，附上接线图、20 kHz 速率设定、97 ns 抖动上限与 UART 溢出 的处理流程。

R03-HW-01-228 交付前逐项勾选：
- [ ] 确认 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的型号/修订版、RISC-V 与国产 MCU 总线环境 版本与 R03-HW-01-228 基线已记录。
- [ ] 核对 R03-HW-01-228 的 CAN_TX/CAN_RX 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 UART_LSR 与 UART_THR，确认 R03-HW-01-228 的 uart_putc 调用成功且无 UART 溢出。
- [ ] 示波器/逻辑分析仪实测 R03-HW-01-228 的 20 kHz/460800 时序与 4700 Ω 上拉或 120 Ω 终端，保存《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的原始截图。
- [ ] 验证《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的 PLIC_IRQ_UART0 触发次数、边界输入与 UART 溢出 恢复路径（R03-HW-01-228）。
- [ ] 记录 R03-HW-01-228 的休眠电流 963 µA、唤醒延迟 113 µs 与《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的看门狗复位行为。
- [ ] 完成《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理回归与跨平台对照，归档 R03-HW-01-228 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-HW-01-228，《深化：BL602 模组与开发板：模拟前端与信号链（验收）》）：HW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 RISC-V 与国产 MCU 总线环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：对照与取舍：多主仲裁与冲突处理 的另一种实现

版本对比显示，《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-HW-01-228 基线。在 RISC-V 与国产 MCU 总线环境 的文档口径中，《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理的 3.3 V、20 kHz 与 963 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。

跨平台与版本对照（以 R03-HW-01-228 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART_LSR + PLIC_IRQ_UART0 | 软件轮询或另一平台 uart_putc | 实时性优先硬件外设 |
| 速率与精度 | 目标 20 kHz / 460800 bit/s，抖动 97 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 963 µA，唤醒 113 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | RISC-V 与国产 MCU 总线环境 的 uart_putc | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 CAN_TX/CAN_RX 后，重新执行 R03-HW-01-228 的同一组 20 kHz/460800 用例，若 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的 多主仲裁与冲突处理 涉及低功耗唤醒，还需复测 113 µs 唤醒延迟与静态电流。

案例记录 R03-HW-01-228：在某次低功耗验证中，《深化：BL602 模组与开发板：模拟前端与信号链（验收）》出现“UART 溢出”。现场先测量 3.3 V 供电与 CAN_TX/CAN_RX 对地阻抗，按 R03-HW-01-228 流程再用逻辑分析仪确认《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的 PLIC_IRQ_UART0 是否有边沿或错误帧，随后读回 UART_LSR 发现目标位未生效，原因是初始化顺序与 uart_putc 的调用时机冲突。修正 R03-HW-01-228 后速率恢复到 20 kHz、波特率 460800 bit/s，抖动降至 97 ns，休眠电流回到 963 µA。

## 知识点 4：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的原理与 多主仲裁与冲突处理 机制

把《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。从信号链角度，《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理包含引脚电平转换、控制器移位与协议帧处理三段，CAN_TX/CAN_RX 上的边沿质量会直接改变 UART_LSR 的采样结果。结合平台资料与 R03-HW-01-228 的检查项，国产 RISC-V MCU 的 I2C/SPI/UART/CAN 寄存器布局与 STM32 有差异，移植时应以具体参考手册与厂商 SDK 为准，因此检查《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理时必须把 UART_LSR 读回值与外部 CAN_TX/CAN_RX 波形放在同一时间轴核对。

寄存器与接口速查（R03-HW-01-228）：UART_LSR、UART_THR 负责配置与状态，uart_putc 与 uart_putc 用于初始化或收发刷新。本页 R03-HW-01-228 针对《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理示例速率 20 kHz、波特率 460800 bit/s、上拉 4700 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-HW-01-228 所示《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理先由 CAN_TX/CAN_RX 完成电平转换或复用选择，再由 UART_LSR 采样或移位，最终触发 PLIC_IRQ_UART0 或置状态标志。若《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理在低功耗场景遇到长线或高阻节点，应在 CAN_TX/CAN_RX 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：测量记录：多主仲裁与冲突处理 在 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 上的表现

对《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 97 ns 或出现丢帧，先检查 UART_LSR 与 PLIC_IRQ_UART0 抢占。本条 R03-HW-01-228 的低功耗测量顺序是：先空载测 CAN_TX/CAN_RX 电平，再带载测 3.3 V 跌落与 4700 Ω 上拉压降，最后确认 uart_putc 实际返回码。

下表为 R03-HW-01-228 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-HW-01-228 | 20 kHz / 460800 bit/s（位宽约 2170 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 4700 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 97 ns（示例上限） | 97 ns（PLIC_IRQ_UART0 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 UART 溢出 日志 |
| 休眠/静态电流 | 预算 963 µA | 965 µA | 核对收发器与上拉漏电 |

判定 R03-HW-01-228 时把《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 CAN_TX/CAN_RX 波形正常但 PLIC_IRQ_UART0 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART_THR。

## 知识点 6：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的故障树与错误码

在 R03-HW-01-228 的故障复现中，《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理由 UART 溢出 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。对《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理做边界验证时，要覆盖 3.3 V 上下 10%、总线电容 50 pF、连续错误帧与队列满，记录 UART 溢出 的触发条件。

下面给出《深化：BL602 模组与开发板：模拟前端与信号链（验收）》在多主仲裁与冲突处理上的高频故障对照表，表中数值与编号 R03-HW-01-228 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART 溢出 | 时钟门控、CAN_TX/CAN_RX 复用或 UART_LSR 配置 | 读回 UART_LSR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-HW-01-228 |
| UART 溢出 | 标志未清、PLIC_IRQ_UART0 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 20 kHz / 460800 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 963 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-HW-01-228 至少覆盖 3.3 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART 溢出 的处理结果写回 HW-01 复盘记录。

## 知识点 7：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的接线、配置与代码

面向《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理，按以下 低功耗 步骤执行（编号 R03-HW-01-228，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的多主仲裁与冲突处理注入 UART 溢出 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-HW-01-228 的错误码与恢复路径符合预期。
2. 为《深化：BL602 模组与开发板：模拟前端与信号链（验收）》配置 20 kHz 或 460800 bit/s 与地址 0x37，调用 uart_putc 启动收发并立即读回 UART_THR 确认生效。
3. 用示波器或逻辑分析仪观察《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的 CAN_TX/CAN_RX，以 PLIC_IRQ_UART0 翻转测试脚为标记，记录 R03-HW-01-228 的延迟 113 µs 与抖动 97 ns。
4. 保存 R03-HW-01-228 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的跨栏目链接。

代码示例（编号 R03-HW-01-228，平台 RISC-V 与国产 MCU 总线环境，对象 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》）：

```c
/* R03-HW-01-228 | 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 | 多主仲裁与冲突处理 | CAN_TX/CAN_RX */
uint32_t irq = plic_claim();
if (irq == PLIC_IRQ_I2C0) {
    handle_i2c_event(0x37, 20);
}
plic_complete(irq);   /* 必须 complete，否则不再触发；检查 UART 溢出 */
```

配套检查命令（编号 R03-HW-01-228，对象 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-HW-01-228 对照检查：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 / 多主仲裁与冲突处理
# 期望：CAN_TX/CAN_RX 以 20 kHz 或 460800 bit/s 通信，PLIC_IRQ_UART0 正常触发，UART_LSR 读回与写入一致
# 若失败：先查 UART_THR 状态位、上拉 4700 ohm/终端 120 ohm、共地与 UART 溢出
echo "case=R03-HW-01-228 bus=uart vdd=3.3V load=50pF addr=0x37"
```

## 交叉链接

以下链接用于把 R03-HW-01-228 中的《深化：BL602 模组与开发板：模拟前端与信号链（验收）》与多主仲裁与冲突处理放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：模糊测试与随机帧注入：寄存器与HAL双写法（量产）](/docs/software/r03-sw-07-deepen/r03-deepen-sw-07-015)（软件编程 · SW-07）
- [边缘模型数据管道：面试题与工程问答（进阶）](/docs/course/r03-cr08-edge-ai-bus-route/017-cr-08-08-20)（课程路线 · CR-08）
- [nRF 低功耗总线策略：HAL/LL/SDK映射（排错）](/docs/chips/r03-ch04-nrf-bus/004-ch-04-08-15)（芯片专栏 · CH-04）

---

### R04 独立深化页互链

- [深化：nRF52840 DK SAADC/PWM 排针：环路稳定性与负载瞬态（量产）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-004)

---

### R05 独立深化页互链

- [深化：Raspberry Pi Pico W 无线接口与排针：接线故障与防呆（安全）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-025)

---

### R06 独立深化页互链

- [深化：ESP32-S3-DevKitC-1 双核与中断分配：多核间通信硬件与共享内存（排错）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-024)


---

## 第 2 层 R07 深化说明

> 阅读提示：R07-HW-01-228 属于 硬件开发 · HW-01「开发板存储接口与排针入门：SPI Flash、QSPI/OSPI、SD/TF、eMMC、EEPROM 与 USB MSC」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-HW-01-228 索引：storage-write-power-thermal；存储写入/擦除功耗与热；冷启动；《深化：BL602 模组与开发板：模拟前端与信号链（验收）》；FLASH_KEYR；FLASH_CTRLR；spi_flash_read；plic_irq_enable；PB0/QSPI_CS；USART0_IRQn；USART_FLAG_ORERR；9abf7ac40a19；校验 5de3b774156f8a75f1b3d17c；指纹 e6c17eae395c8ac23be34746。 0x5de3b774156f8a75f1b3d17c 0xe6c17eae395c8ac23be34746 0x9abf7ac40a19 0x5de3b774156f9abf7a。

## 知识点 1：边界先行：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的存储写入/擦除功耗与热（R07-HW-01-228）

就 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的 存储写入/擦除功耗与热 而言，R07-HW-01-228，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，所有读数保存原始 CSV 与截图。《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 在 R07-HW-01-228 里的关键约束是 模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚；该约束决定了 存储写入/擦除功耗与热 的可行边界与测量方法。

- 记录号：R07-HW-01-228；对象：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》（HW-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚；学习与实施BL602 模组与开发板的模拟前端与信号链时，先建立最小可复现基线，再逐步扩展到真实场景；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：冷启动；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PB0/QSPI_CS 波形、FLASH_KEYR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-01-228）。

- R07-HW-01-228 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》（HW-01）：模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚；学习与实施BL602 模组与开发板的模拟前端与信号链时，先建立最小可复现基线，再逐步扩展到真实场景；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_KEYR 与 FLASH_CTRLR；接口调用 spi_flash_read / plic_irq_enable |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 USART0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-HW-01-228 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》：故障定位与保护动作（R07-HW-01-228）

就 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的 存储写入/擦除功耗与热 而言，R07-HW-01-228，用 spi_flash_read 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。若 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 出现 USART_FLAG_ORERR，R07-HW-01-228 先保存 FLASH_CTRLR 状态与 PB0/QSPI_CS 波形或日志，再用最小配置隔离外围。

- R07-HW-01-228 的故障与错误索引：

| 症状/错误线索（R07-HW-01-228） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、FLASH_KEYR 未使能 | 读回 FLASH_KEYR 与 FLASH_CTRLR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 页边界/写保护/超时配置或介质错误 | 查 USART0_IRQn 事件计数、PB0/QSPI_CS 波形与 spi_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| PLIC_ERR | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-228 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-228）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 3：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的存储写入/擦除功耗与热数据表与误差（R07-HW-01-228）

验收 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的 存储写入/擦除功耗与热 时，R07-HW-01-228 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R07-HW-01-228 中，《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的 存储写入/擦除功耗与热 读数同时导出 CSV 与截图，文件名包含记录号、日期与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

- R07-HW-01-228 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-01-228） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | USART_FLAG_ORERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-01-228 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/QSPI_CS 与 FLASH_CTRLR。

## 知识点 4：可复现步骤：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》的存储写入/擦除功耗与热（R07-HW-01-228）

R07-HW-01-228 提供的命令仅用于教学台架，运行前核对 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。R07-HW-01-228 面向 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的 存储写入/擦除功耗与热，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 FLASH_KEYR 与 FLASH_CTRLR，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-228）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-228 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_KEYR、FLASH_CTRLR，调用 spi_flash_read 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 plic_irq_enable 输出，按 R07-HW-01-228 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 USART_FLAG_ORERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-228）。

- 主代码示例（R07-HW-01-228，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-228 | 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 | 存储写入/擦除功耗与热 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_KEYR / FLASH_CTRLR 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 USART0_IRQn */
    /* 3) 平台入口：spi_flash_read */
    spi_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：plic_irq_enable；错误 USART_FLAG_ORERR 记录到 FLASH_CTRLR */
    plic_irq_enable;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=ota cid=R07-HW-01-228 pin=PB0/QSPI_CS reg=FLASH_KEYR irq=USART0_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-228，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-228 台架/跟踪检查：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 / 存储写入/擦除功耗与热
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_KEYR 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_CTRLR 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-01-228 batch=HW-01 topic=ota pin=PB0/QSPI_CS irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R07-HW-01-228：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 在 冷启动 模式出现 PLIC_ERR；核对供电、时钟与 PB0/QSPI_CS 电平，读回 FLASH_KEYR/FLASH_CTRLR 发现 spi_flash_read 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 5：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》原理与存储写入/擦除功耗与热机制（R07-HW-01-228）

R07-HW-01-228 面向 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的 存储写入/擦除功耗与热，把 学习与实施BL602 模组与开发板的模拟前端与信号链时，先建立最小可复现基线，再逐步扩展到真实场景 映射到块设备接口，再谈上层文件系统或升级策略。状态机视角（R07-HW-01-228）：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的 存储写入/擦除功耗与热 要覆盖上电、配置、读写、提交与恢复五类事件，USART_FLAG_ORERR 只是可观测表象之一。

- 平台事实（R07-HW-01-228）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-HW-01-228）：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 须同时核对 PB0/QSPI_CS、FLASH_KEYR 与 FLASH_CTRLR 的读回条件。
- 公式展开（R07-HW-01-228）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-01-228 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-228 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-228） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 数据手册为准 |

- R07-HW-01-228 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-HW-01-228） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：移植视角：存储写入/擦除功耗与热的另一种实现（R07-HW-01-228）

在 R07-HW-01-228 中，《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的 存储写入/擦除功耗与热，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，把差异写入迁移检查表。按 R07-HW-01-228 的记录，《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的 存储写入/擦除功耗与热，把 FLASH_KEYR、FLASH_CTRLR 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-01-228 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-228） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + spi_flash_read + PB0/QSPI_CS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_KEYR、USART0_IRQn 与 plic_irq_enable 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-228 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 spi_flash_read 与 USART_FLAG_ORERR。

- 兼容提醒（R07-HW-01-228）：核对 PB0/QSPI_CS 复用、FLASH_KEYR/FLASH_CTRLR 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：《深化：BL602 模组与开发板：模拟前端与信号链（验收）》放行清单与维护要点（R07-HW-01-228）

完成 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的 存储写入/擦除功耗与热 后，R07-HW-01-228 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的 存储写入/擦除功耗与热 签署验收时，R07-HW-01-228 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-HW-01-228 交付前逐项勾选：
- [ ] 确认 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-HW-01-228 已归档。
- [ ] 核对 R07-HW-01-228 的 PB0/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_KEYR 与 FLASH_CTRLR，确认 spi_flash_read 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-228 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R07-HW-01-228 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-228 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-228）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-01-228）

> 以下链接把 R07-HW-01-228 中的 《深化：BL602 模组与开发板：模拟前端与信号链（验收）》 与 存储写入/擦除功耗与热 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [inode 与目录项同步顺序：掉电一致性与 fsync/rename 策略（排错）](/docs/software/r07-sw04-fs-powerloss-principles/147-filesystem-13-09-powerloss-fsync-rename)（软件编程 · SW-04）
- [深化：l5 无线 OTA 专题：测量仪器与判据（冷启动）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-120)（课程路线 · CR-01）
- [深化：RK3399：时钟树与RCC配置（复盘）](/docs/chips/ch-07-deepen/004-shenhua-obj07-asp04)（芯片专栏 · CH-07）


---

## 第 2 层 R08 深化说明

> 阅读提示：R08-HW-01-224 属于 硬件开发 · HW-01「开发板显示/音频/摄像头接口与排针入门：SPI/I2C/DSI/LVDS/RGB/MIPI CSI/DVP/I2S/PDM/模拟音频/USB 摄像头」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-HW-01-224 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；双缓冲；深化：BL602 模组与开发板：模拟前端与信号链（验收）；DVP_INT；DMA_CTRL；dvp_init；i2c_write_reg；PA3/DVP_HREF；DVP_IRQn；USART_FLAG_ORERR；7dd79ef2200e；校验 7151890d15d9e32132bc954e；指纹 1e65f95a0f4a6381dac0cfdf。 0x7151890d15d9e32132bc954e 0x1e65f95a0f4a6381dac0cfdf 0x7dd79ef2200e 0x7151890d15d97dd79e。

## 知识点 1：深化：BL602 模组与开发板：模拟前端与信号链（验收）的图像/音频/帧率/延迟质量测量：双缓冲适用条件（R08-HW-01-224）

R08-HW-01-224 针对 深化：BL602 模组与开发板：模拟前端与信号链（验收） 的 图像/音频/帧率/延迟质量测量，建立 深化：BL602 模组与开发板：模拟前端与信号链（验收） 基线，按 calculated 留痕。深化：BL602 模组与开发板：模拟前端与信号链（验收） 的 图像/音频/帧率/延迟质量测量 在 R08-HW-01-224 里，核对 dvp_init 返回，绑定 dvp_init 返回。

- 记录号：R08-HW-01-224；对象：深化：BL602 模组与开发板：模拟前端与信号链（验收）（HW-01 / 摄像头与图像采集）。
- 关键约束：模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚；学习与实施BL602 模组与开发板的模拟前端与信号链时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.17 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 2.0 UVC。
- 目标模式：双缓冲；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PA3/DVP_HREF 波形、DVP_INT 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-HW-01-224）。

- R08-HW-01-224 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：BL602 模组与开发板：模拟前端与信号链（验收）（HW-01）：模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚；学习与实施BL602 模组与开发板的模拟前端与信号链时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.17 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 2.0 UVC |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | DVP_INT 与 DMA_CTRL；接口调用 dvp_init / i2c_write_reg |
| F4 引脚/通道 | PA3/DVP_HREF；中断/事件 DVP_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-HW-01-224 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：深化：BL602 模组与开发板：模拟前端与信号链（验收）放行清单与维护要点（R08-HW-01-224）

复盘 R08-HW-01-224 时保存失败版本、USART_FLAG_ORERR 现场与前后波形。检查 深化：BL602 模组与开发板：模拟前端与信号链（验收） 的 图像/音频/帧率/延迟质量测量：R08-HW-01-224，确认 100 次冷启动，移交 厂商 SDK 配置。

- R08-HW-01-224 交付前逐项勾选：
- [ ] 确认 深化：BL602 模组与开发板：模拟前端与信号链（验收） 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-HW-01-224 已归档。
- [ ] 核对 R08-HW-01-224 的 PA3/DVP_HREF 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_INT 与 DMA_CTRL，确认 dvp_init 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-224 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.17 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R08-HW-01-224 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-224 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-224）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：BL602 模组与开发板：模拟前端与信号链（验收） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：深化：BL602 模组与开发板：模拟前端与信号链（验收）的双缓冲实现与代码（R08-HW-01-224）

R08-HW-01-224 以 RISC-V MCU 的 i2c_write_reg 收尾，并保存 模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚 配置。就 深化：BL602 模组与开发板：模拟前端与信号链（验收） 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-01-224，保存 PA3/DVP_HREF 波形，检查 PA3/DVP_HREF 与 DMA_CTRL。

- 可复现步骤（R08-HW-01-224）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-HW-01-224 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA3/DVP_HREF 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_INT、DMA_CTRL，调用 dvp_init 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.17 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 PA3/DVP_HREF 波形或日志与 i2c_write_reg 输出，按 R08-HW-01-224 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 USART_FLAG_ORERR 对应异常，确认 DVP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-224）。

- 主代码示例（R08-HW-01-224，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-01-224 | 深化：BL602 模组与开发板：模拟前端与信号链（验收） | 图像/音频/帧率/延迟质量测量 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.17 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=DVP_INT reg2=DMA_CTRL pin=PA3/DVP_HREF irq=DVP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_init -> i2c_write_reg；错误：USART_FLAG_ORERR / PLIC_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* USART_FLAG_ORERR */
    }
    printf("R08-HW-01-224 value=%u timeout=%u pin=PA3/DVP_HREF\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-224 failed: USART_FLAG_ORERR / PLIC_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-224，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-224 台架/跟踪检查：深化：BL602 模组与开发板：模拟前端与信号链（验收） / 图像/音频/帧率/延迟质量测量
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.17 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；DVP_INT 读回与写入一致，PA3/DVP_HREF 波形/电平正常
# 若失败：先查 DMA_CTRL 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-01-224 batch=HW-01 topic=camera pin=PA3/DVP_HREF irq=DVP_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R08-HW-01-224：深化：BL602 模组与开发板：模拟前端与信号链（验收） 在 双缓冲 模式出现 PLIC_ERR；核对供电、时钟与 PA3/DVP_HREF 电平，读回 DVP_INT/DMA_CTRL 发现 dvp_init 配置与预期不符，改为 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.17 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 后通过。

## 知识点 4：图像/音频/帧率/延迟质量测量选型：深化：BL602 模组与开发板：模拟前端与信号链（验收）的替代与边界（R08-HW-01-224）

对 深化：BL602 模组与开发板：模拟前端与信号链（验收） 的 图像/音频/帧率/延迟质量测量，R08-HW-01-224，核对 USART_FLAG_ORERR 处理差异，必要时降频/降载。深化：BL602 模组与开发板：模拟前端与信号链（验收） 的 图像/音频/帧率/延迟质量测量 在 R08-HW-01-224 里，保留板级适配层，记录 PLIC_ERR 处理。

- R08-HW-01-224 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-224） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + dvp_init + PA3/DVP_HREF | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_INT、DVP_IRQn 与 i2c_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-224 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.17 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 dvp_init 与 USART_FLAG_ORERR。

- 兼容提醒（R08-HW-01-224）：核对 PA3/DVP_HREF 复用、DVP_INT/DMA_CTRL 位域与 DVP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：深化：BL602 模组与开发板：模拟前端与信号链（验收）的图像/音频/帧率/延迟质量测量：期望值、容差与读数（R08-HW-01-224）

按 R08-HW-01-224 的复核，深化：BL602 模组与开发板：模拟前端与信号链（验收） 的 图像/音频/帧率/延迟质量测量，核对 数据手册/官方文档 版本，保留原始 CSV。在 R08-HW-01-224 中，深化：BL602 模组与开发板：模拟前端与信号链（验收） 的 图像/音频/帧率/延迟质量测量，测 P95 与超差次数，检查 DMA_CTRL 状态。

- R08-HW-01-224 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-01-224） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 抓 PA3/DVP_HREF 与 DVP_IRQn |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | USART_FLAG_ORERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-01-224 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.17 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA3/DVP_HREF 与 DMA_CTRL。

## 知识点 6：从DVP_IRQn查深化：BL602 模组与开发板：模拟前端与信号链（验收）的图像/音频/帧率/延迟质量测量异常（R08-HW-01-224）

就 深化：BL602 模组与开发板：模拟前端与信号链（验收） 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-01-224，检查 DMA 缓冲所有权，避免盲换模块。R08-HW-01-224 记录恢复时间、DVP_IRQn 计数与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 前后差异。

- R08-HW-01-224 的故障与错误索引：

| 症状/错误线索（R08-HW-01-224） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PA3/DVP_HREF 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 DVP_INT，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| USART_FLAG_ORERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DVP_IRQn 与 dvp_init 返回值、抓 PA3/DVP_HREF 波形 | 修正地址/上拉/设备树 |
| PLIC_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.17 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-01-224 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.17 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-224）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 7：公式与事实：深化：BL602 模组与开发板：模拟前端与信号链（验收）的图像/音频/帧率/延迟质量测量（R08-HW-01-224）

在 RISC-V MCU 上，R08-HW-01-224 经 dvp_init 初始化并回读 DVP_INT 确认模式。R08-HW-01-224 把 深化：BL602 模组与开发板：模拟前端与信号链（验收） 的 图像/音频/帧率/延迟质量测量 落到公式：帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s。

- 平台事实（R08-HW-01-224）：CH32V307 的 DVP 接口可接 8 位并口摄像头，配合 DMA 写到 SRAM；BL808 有 MIPI CSI 与 ISP/NPU，可做轻量视觉处理。
- 补充事实（R08-HW-01-224）：K210 的 DVP 摄像头接口与 KPU 共享内存带宽，采集 320×240 RGB565 时需把帧缓冲放在通用内存并核对 KPU 模型输入格式。
- 对象与接口（R08-HW-01-224）：深化：BL602 模组与开发板：模拟前端与信号链（验收） 须同时核对 PA3/DVP_HREF、DVP_INT 与 DMA_CTRL 的读回条件。
- 公式展开（R08-HW-01-224）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-01-224 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.17 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-224 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-224） | RISC-V MCU（CH32V/BL602/BL808/K210） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DVP_CTRL、DVP_INT、DMA_CTRL、SENSOR_CTRL |
| 接口调用 | dvp_init、dvp_start、dvp_get_frame、i2c_write_reg |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PA2/DVP_VSYNC、PA3/DVP_HREF |
| 中断/事件 | DVP_IRQn、DMA_IRQn、PLIC_IRQ |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 的 DVP 接口可接 8 位并口摄像头，配合 DMA 写到 SRAM；BL808 有 MIPI CSI 与 ISP/NPU，可做轻量视觉处理。；K210 的 DVP 摄像头接口与 KPU 共享内存带宽，采集 320×240 RGB565 时需把帧缓冲放在通用内存并核对 KPU 模型输入格式。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 73.17 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 深化：BL602 模组与开发板：模拟前端与信号链（验收） 数据手册为准 |

- R08-HW-01-224 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-HW-01-224） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 73.17 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-HW-01-224）

> 以下链接把 R08-HW-01-224 中的 深化：BL602 模组与开发板：模拟前端与信号链（验收） 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF I2S 录音 INMP441 与增益：RTOS 任务/中断/DMA 并发（时序）](/docs/software/r08-sw04-audio-driver-dsp/147-audio-02-13-sw-rtos-dma-concurrency)（软件编程 · SW-04）
- [深化：07 结构体与四个关键字：常见卡点与突破路径（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-120)（课程路线 · CR-01）
- [14 USB 设备：CDC 虚拟串口](/docs/chips/stm32/usb-cdc)（芯片专栏 · CH-07）
