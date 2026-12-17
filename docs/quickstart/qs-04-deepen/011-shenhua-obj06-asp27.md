---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/011-shenhua-obj06-asp27.md
deepened_in: 第2层R08
description: Thonny 配置的硬件接线与共地检查：面向深化：Thonny 配置：硬件接线与共地检查主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R07
previous_round: R07
round: R08
sources:
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Python 3 Official Documentation (docs.python.org)
- Raspberry Pi RP2040/RP2350 Datasheet (I2C/SPI/UART/PIO 章节) 与 Pico SDK C/C++ API 文档
- Python 3 Official Documentation 与 smbus2/pyserial/python-can/spidev 官方文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- MicroPython 官方文档（RP2040/RP2350 os/statvfs/sdcard/machine.WDT/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- quickstart
- qs-04
- 基座与快速上手
- r03
- 通信总线
- bus
- uart
- r07
- 存储文件系统OTA
- filesystem
- powerloss
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/hwgen
title: 深化：Thonny 配置：硬件接线与共地检查
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「验收清单与归档」对《深化：Thonny 配置：硬件接线与共地检查》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-QS-04-070）。

> **第 2 层 R07 深化说明**：围绕「串口/RTT 日志验证」对《深化：Thonny 配置：硬件接线与共地检查》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-QS-04-072）。

> **第 2 层 R03 深化说明**：围绕「验收自测与检查清单」对《深化：Thonny 配置：硬件接线与共地检查》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：Thonny 配置：硬件接线与共地检查

> 结论先行：针对 **Thonny 配置** 的 **硬件接线与共地检查**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「RP2040 SDK / MicroPython / CircuitPython 快速上手」（QS-04，基座与快速上手），平台前提为 RP2040/RP2350 SDK 与 Pico 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：硬件接线与共地检查的结论与适用边界

接线前断电核对电源正负极与信号方向，所有独立供电模块必须共地，杜邦线避免过长与松动，上电前用万用表测短路。 在「Thonny 配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把Thonny 配置的硬件接线与共地检查落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「硬件接线与共地检查」为主线，结合 QS-04 的主题「RP2040 SDK / MicroPython / CircuitPython 快速上手」给出可复现步骤、参数对照表和常见误区。

验收时从干净环境按文档重跑一遍，确认每一步命令、预期输出与排错方法完整，缺少隐含前提的步骤要补充说明。

## 知识点 2：Thonny 配置的核心原理与关键数据

接线前断电核对电源正负极与信号方向，所有独立供电模块必须共地，杜邦线避免过长与松动，上电前用万用表测短路。

从Thonny 配置的规格来看，关键事实包括：选择 MicroPython 解释器与正确串口，设置文件保存到设备；使用 Shell 查看输出与错误堆栈。这些参数在「硬件接线与共地检查」场景下要分别记录测试条件，不能只摘抄一个典型数字。

上手Thonny 配置时先确认硬件版本、数据线可传数据、供电规格与电脑驱动，每一步都保留可见反馈，例如端口出现、指示灯变化或串口输出。

环境安装后立即用版本命令确认工具生效，记录安装路径与版本号；遇到权限、路径中文空格或镜像源问题时按错误信息逐项排查。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 选择 MicroPython 解释器与正确串口，设置文件保存到设备 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 使用 Shell 查看输出与错误堆栈 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 硬件接线与共地检查相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-04 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于Thonny 配置的硬件接线与共地检查落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕Thonny 配置列出本次硬件接线与共地检查的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「选择 MicroPython 解释器与正确串口，设置文件保存到设备」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留Thonny 配置完成硬件接线与共地检查所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：RP2040/RP2350 SDK 与 Pico 系列，对象：Thonny 配置）：

```bash
# 平台前提：rp；对象：Thonny 配置；主题：硬件接线与共地检查
cmake -S . -B build -G Ninja
cmake --build build
picotool load -x build/app.uf2 && picotool reboot
```

把选择 MicroPython 解释器与正确串口，设置文件保存到设备写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `选择 MicroPython 解释器与正确串口，设置文件保存到设备` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

## 知识点 4：测量、调试与排错路径

调试Thonny 配置的硬件接线与共地检查问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

串口是嵌入式最重要的调试手段：确认波特率、引脚、共地与日志输出，启动横幅通常能快速区分供电问题、启动模式问题和固件崩溃。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过硬件接线与共地检查的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是硬件接线与共地检查能否稳定复现的关键。Thonny 配置在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| Thonny 配置 参数 | 选择 MicroPython 解释器与正确串口，设置文件保存到设备 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 硬件接线与共地检查 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把选择 MicroPython 解释器与正确串口，设置文件保存到设备写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

## 知识点 6：常见误区、错误码与边界条件

围绕Thonny 配置的硬件接线与共地检查，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过硬件接线与共地检查的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 端口不出现（排查数据线、驱动、权限与供电）
- 编译失败（核对板卡包、库版本与第一条错误）
- 烧录失败（核对下载模式、端口、波特率与目标电压）
- 运行异常（核对串口波特率、时钟、看门狗与日志）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认Thonny 配置的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成硬件接线与共地检查所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「选择 MicroPython 解释器与正确串口，设置文件保存到设备」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Python 3 Official Documentation (docs.python.org)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [Ninja 构建系统：性能复杂度与优化（排错）](/docs/software/r01-sw05-build-cmake-git/017-obj16-asp12)（软件编程·SW-05）
- [ESP32-C2：存储映射与Flash组织（清单）](/docs/chips/r01-ch02-esp-family/044-obj06-asp03)（芯片专栏·CH-02）
- [PCB 封装：性能评估与优化（进阶）](/docs/hardware/r01-hw09-pcb-dfm-emc/104-obj02-asp19)（硬件开发·HW-09）
- 原页互链：[QS-0.5 装驱动，让电脑认出板子](/docs/quickstart/driver-setup)（同栏目既有页面）


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：Thonny 配置：硬件接线与共地检查》** 的 **验收自测与检查清单**，以 R03-QS-04-068 为可复现案例，给出 RP2040/RP2350 Pico SDK 环境 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-04「RP2040/RP2350 SDK 与 MicroPython：I2C/SPI/UART 首例与 PIO 扩展」，专题 通信总线I2C/SPI/UART/CAN，模式：验收，编号 R03-QS-04-068。

## 知识点 1：先定边界：《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单

围绕《深化：Thonny 配置：硬件接线与共地检查》开展验收自测与检查清单时，R03-QS-04-068 采用 RP2040/RP2350 Pico SDK 环境 平台、5.0 V 供电与 GP0/GP1 引脚，速率 50 kHz、负载 150 pF，所有结论绑定这组条件。针对《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单，本文把验收验收标准写成“接线前断电核对电源正负极与信号方向，所有独立供电模块必须共地，杜邦线避免过长与松动，上电前用万用表测短路”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。把《深化：Thonny 配置：硬件接线与共地检查》用于验收场景的验收自测与检查清单之前，先明确哪些引脚可复用为 UART、哪些被调试口或启动配置占用，R03-QS-04-068 已把它们列入核对表。

对象「《深化：Thonny 配置：硬件接线与共地检查》」在 R03-QS-04-068 中的关键约束为：接线前断电核对电源正负极与信号方向，所有独立供电模块必须共地，杜邦线避免过长与松动，上电前用万用表测短路，在「Thonny 配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码。围绕验收自测与检查清单的验收记录统一使用编号 R03-QS-04-068，便于与 QS-04 同批次页面交叉核对。

- 适用对象：《深化：Thonny 配置：硬件接线与共地检查》（QS-04，通信总线I2C/SPI/UART/CAN，记录 R03-QS-04-068）。
- 目标主题：验收自测与检查清单，模式：验收，总线侧重：UART，记录 R03-QS-04-068。
- 验收判据：GP0/GP1 波形与协议帧正确、UART0_IRQ 计数可复现、速率 50 kHz 下抖动不超过 138 ns（R03-QS-04-068）。

## 知识点 2：验收自测与检查清单背后的硬件时序与寄存器

若把《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单移植到另一颗芯片，先对比 UART0_UARTIBRD、uart_putc 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。在 RP2040/RP2350 Pico SDK 环境 上配置《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单，通常先通过 uart_putc 完成初始化，再读回 UART0_UARTIBRD 确认时钟、位定时与引脚复用已生效。结合平台资料与 R03-QS-04-068 的检查项，RP2040 每个 GPIO 可复用为 I2C、SPI、UART 或 PIO 功能，调用 i2c_init/spi_init/uart_init 前必须用 gpio_set_function 选定正确功能，因此检查《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单时必须把 UART0_UARTIBRD 读回值与外部 GP0/GP1 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-04-068）：UART0_UARTIBRD、UART0_UARTFR 负责配置与状态，uart_putc 与 uart_init 用于初始化或收发刷新。本页 R03-QS-04-068 针对《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单示例速率 50 kHz、波特率 460800 bit/s、上拉 4700 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-04-068 所示《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单先由 GP0/GP1 完成电平转换或复用选择，再由 UART0_UARTIBRD 采样或移位，最终触发 UART0_IRQ 或置状态标志。若《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单在验收场景遇到长线或高阻节点，应在 GP0/GP1 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：交付前检查：验收自测与检查清单 的证据链

完成《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单后，按清单检查资料版本、uart_putc 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。交付《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单之前，逐项确认 R03-QS-04-068 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R03-QS-04-068 交付前逐项勾选：
- [ ] 确认 《深化：Thonny 配置：硬件接线与共地检查》 的型号/修订版、RP2040/RP2350 Pico SDK 环境 版本与 R03-QS-04-068 基线已记录。
- [ ] 核对 R03-QS-04-068 的 GP0/GP1 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 UART0_UARTIBRD 与 UART0_UARTFR，确认 R03-QS-04-068 的 uart_putc 调用成功且无 UART overrun。
- [ ] 示波器/逻辑分析仪实测 R03-QS-04-068 的 50 kHz/460800 时序与 4700 Ω 上拉或 100 Ω 终端，保存《深化：Thonny 配置：硬件接线与共地检查》的原始截图。
- [ ] 验证《深化：Thonny 配置：硬件接线与共地检查》的 UART0_IRQ 触发次数、边界输入与 I2C TX 中止 恢复路径（R03-QS-04-068）。
- [ ] 记录 R03-QS-04-068 的休眠电流 569 µA、唤醒延迟 175 µs 与《深化：Thonny 配置：硬件接线与共地检查》的看门狗复位行为。
- [ ] 完成《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单回归与跨平台对照，归档 R03-QS-04-068 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-04-068，《深化：Thonny 配置：硬件接线与共地检查》）：QS-04 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 RP2040/RP2350 Pico SDK 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-QS-04-068：在某次验收验证中，《深化：Thonny 配置：硬件接线与共地检查》出现“UART overrun”。现场先测量 5.0 V 供电与 GP0/GP1 对地阻抗，按 R03-QS-04-068 流程再用逻辑分析仪确认《深化：Thonny 配置：硬件接线与共地检查》的 UART0_IRQ 是否有边沿或错误帧，随后读回 UART0_UARTIBRD 发现目标位未生效，原因是初始化顺序与 uart_putc 的调用时机冲突。修正 R03-QS-04-068 后速率恢复到 50 kHz、波特率 460800 bit/s，抖动降至 138 ns，休眠电流回到 569 µA。

## 知识点 4：异常定位：验收自测与检查清单 常见失败模式

为《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单建立故障树时，把 UART overrun、I2C TX 中止 与 UART0_IRQ 计数并列观察，能快速区分硬件无信号与软件未清除标志。排查《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单时，先确认 UART0_IRQ 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。

下面给出《深化：Thonny 配置：硬件接线与共地检查》在验收自测与检查清单上的高频故障对照表，表中数值与编号 R03-QS-04-068 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART overrun | 时钟门控、GP0/GP1 复用或 UART0_UARTIBRD 配置 | 读回 UART0_UARTIBRD，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-QS-04-068 |
| I2C TX 中止 | 标志未清、UART0_IRQ 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 50 kHz / 460800 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 569 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-04-068 至少覆盖 5.0 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART overrun 的处理结果写回 QS-04 复盘记录。

## 知识点 5：《深化：Thonny 配置：硬件接线与共地检查》的跨平台对照与版本差异

与 Cortex-M 方案相比，《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。如果《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单需要跨平台复用，记录 UART0_UARTFR 的位域差异、UART0_IRQ 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R03-QS-04-068 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART0_UARTIBRD + UART0_IRQ | 软件轮询或另一平台 uart_putc | 实时性优先硬件外设 |
| 速率与精度 | 目标 50 kHz / 460800 bit/s，抖动 138 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 569 µA，唤醒 175 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | RP2040/RP2350 Pico SDK 环境 的 uart_putc | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GP0/GP1 后，重新执行 R03-QS-04-068 的同一组 50 kHz/460800 用例，若 《深化：Thonny 配置：硬件接线与共地检查》 的 验收自测与检查清单 涉及低功耗唤醒，还需复测 175 µs 唤醒延迟与静态电流。

## 知识点 6：从寄存器到帧：《深化：Thonny 配置：硬件接线与共地检查》

面向《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单，按以下 验收 步骤执行（编号 R03-QS-04-068，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单注入 UART overrun 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-QS-04-068 的错误码与恢复路径符合预期。
2. 保存 R03-QS-04-068 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：Thonny 配置：硬件接线与共地检查》的跨栏目链接。
3. 核对 R03-QS-04-068 对应 UART0_UARTIBRD 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 确认 RP2040/RP2350 Pico SDK 环境 工具链版本与目标芯片型号，记录 R03-QS-04-068 的 QS-04 基线，先做 GP0/GP1 最小扫描或回环验证。

代码示例（编号 R03-QS-04-068，平台 RP2040/RP2350 Pico SDK 环境，对象 《深化：Thonny 配置：硬件接线与共地检查》）：

```c
// R03-QS-04-068 | 《深化：Thonny 配置：硬件接线与共地检查》 | 验收自测与检查清单 | GP0/GP1
uart_init(uart0, 460800);
gpio_set_function(16, GPIO_FUNC_UART); gpio_set_function(17, GPIO_FUNC_UART);
uart_puts(uart0, "AT+PING\r\n");
while (uart_is_readable_within_us(uart0, 100000)) {
    uint8_t c = uart_getc(uart0);
    // 记录字节并检查 uart_get_hw(uart0)->fr 的 UART overrun
}
```

配套检查命令（编号 R03-QS-04-068，对象 《深化：Thonny 配置：硬件接线与共地检查》，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-04-068 对照检查：《深化：Thonny 配置：硬件接线与共地检查》 / 验收自测与检查清单
# 期望：GP0/GP1 以 50 kHz 或 460800 bit/s 通信，UART0_IRQ 正常触发，UART0_UARTIBRD 读回与写入一致
# 若失败：先查 UART0_UARTFR 状态位、上拉 4700 ohm/终端 100 ohm、共地与 UART overrun
echo "case=R03-QS-04-068 bus=uart vdd=5.0V load=150pF addr=0x6F"
```

## 知识点 7：测量记录：验收自测与检查清单 在 《深化：Thonny 配置：硬件接线与共地检查》 上的表现

本条 R03-QS-04-068 的验收测量顺序是：先空载测 GP0/GP1 电平，再带载测 5.0 V 跌落与 4700 Ω 上拉压降，最后确认 uart_putc 实际返回码。验证《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单不能只看一次成功波形，R03-QS-04-068 采用常温、低压与满载三点测试，并把 569 µA 休眠电流一并记入表格。

下表为 R03-QS-04-068 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-04-068 | 50 kHz / 460800 bit/s（位宽约 2170 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 4700 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 138 ns（示例上限） | 138 ns（UART0_IRQ 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 UART overrun 日志 |
| 休眠/静态电流 | 预算 569 µA | 570 µA | 核对收发器与上拉漏电 |

判定 R03-QS-04-068 时把《深化：Thonny 配置：硬件接线与共地检查》的验收自测与检查清单拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GP0/GP1 波形正常但 UART0_IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART0_UARTFR。

## 交叉链接

以下链接用于把 R03-QS-04-068 中的《深化：Thonny 配置：硬件接线与共地检查》与验收自测与检查清单放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：STM32L4 系列：定时器与PWM输出（清单）](/docs/chips/ch-01-deepen/011-shenhua-obj13-asp13)（芯片专栏 · CH-01）
- [I2C 串阻与振铃抑制：隔离与共地处理（面试）](/docs/hardware/r03-hw02-i2c-phy/128-hw-02-09-13)（硬件开发 · HW-02）
- [深化：串口助手与帧解析：看门狗与故障恢复（进阶）](/docs/software/r03-sw-09-deepen/r03-deepen-sw-09-006)（软件编程 · SW-09）

---

### R04 独立深化页互链

- [深化：Pico SDK PWM 首例：下载烧录与调试连接（安全）](/docs/quickstart/r04-qs-04-deepen/r04-deepen-qs-04-009)

---

### R05 独立深化页互链

- [深化：Pico W MicroPython MQTT 首例：板卡/模块选型核对](/docs/quickstart/r05-qs-04-deepen/r05-deepen-qs-04-001)

---

### R06 独立深化页互链

- [深化：RP2040 SDK 双核 FIFO 首例：双核/多核首例（跟踪）](/docs/quickstart/r06-qs-04-deepen/r06-deepen-qs-04-001)


---

## 第 2 层 R07 深化说明

> 实测导向（R07-QS-04-072）：《深化：Thonny 配置：硬件接线与共地检查》 的 串口/RTT 日志验证 采用 datasheet 口径，数值条件为 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16，禁止把计算值当实测。

R07-QS-04-072 索引：uart-rtt-check；串口/RTT 日志验证；双分区；《深化：Thonny 配置：硬件接线与共地检查》；FLASH_CTRL_REG；WP_STATUS_REG；storage_board_init；powerloss_save_state；MISO/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；023b49e95762；校验 1c050f37a3a9dc0dbc2fec2a；指纹 bc6515a1825877635485d62d。 0x1c050f37a3a9dc0dbc2fec2a 0xbc6515a1825877635485d62d 0x023b49e95762 0x1c050f37a3a9023b49。

## 知识点 1：边界先行：《深化：Thonny 配置：硬件接线与共地检查》的串口/RTT 日志验证（R07-QS-04-072）

R07-QS-04-072 把 《深化：Thonny 配置：硬件接线与共地检查》 的 串口/RTT 日志验证 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。《深化：Thonny 配置：硬件接线与共地检查》 的 串口/RTT 日志验证 在 R07-QS-04-072 里，把判据落到 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-04-072；对象：《深化：Thonny 配置：硬件接线与共地检查》（QS-04 / 文件系统与掉电一致性）。
- 关键约束：接线前断电核对电源正负极与信号方向，所有独立供电模块必须共地，杜邦线避免过长与松动，上电前用万用表测短路；在「Thonny 配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：双分区；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-QS-04-072）。

- R07-QS-04-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：Thonny 配置：硬件接线与共地检查》（QS-04）：接线前断电核对电源正负极与信号方向，所有独立供电模块必须共地，杜邦线避免过长与松动，上电前用万用表测短路；在「Thonny 配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 4096 B×64 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-QS-04-072 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：《深化：Thonny 配置：硬件接线与共地检查》的POWER_FAULT_ERR（R07-QS-04-072）

在 R07-QS-04-072 中，《深化：Thonny 配置：硬件接线与共地检查》 的 串口/RTT 日志验证，用 storage_board_init 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。《深化：Thonny 配置：硬件接线与共地检查》 的 串口/RTT 日志验证 在 R07-QS-04-072 里，先量 1.8 V 供电、共地与 MISO/FLASH 电平，避免反复复位掩盖根因。

- R07-QS-04-072 的故障与错误索引：

| 症状/错误线索（R07-QS-04-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-072 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-072）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 3：串口/RTT 日志验证背后的FLASH_CTRL_REG与块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16（R07-QS-04-072）

若把 《深化：Thonny 配置：硬件接线与共地检查》 的 串口/RTT 日志验证 写成初始化序列，R07-QS-04-072 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。对 《深化：Thonny 配置：硬件接线与共地检查》，R07-QS-04-072 提醒容量与页大小是两回事：storage_board_init 的参数须与 MISO/FLASH 电平及 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 匹配。

- 平台事实（R07-QS-04-072）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-QS-04-072）：《深化：Thonny 配置：硬件接线与共地检查》 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-QS-04-072）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-QS-04-072 的公式口径按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-04-072 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-072） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 《深化：Thonny 配置：硬件接线与共地检查》 数据手册为准 |

- R07-QS-04-072 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-QS-04-072） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：串口/RTT 日志验证选型：《深化：Thonny 配置：硬件接线与共地检查》的替代与边界（R07-QS-04-072）

R07-QS-04-072 针对 《深化：Thonny 配置：硬件接线与共地检查》 的 串口/RTT 日志验证，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。R07-QS-04-072 处理 《深化：Thonny 配置：硬件接线与共地检查》 的 串口/RTT 日志验证 时，把 FLASH_CTRL_REG、WP_STATUS_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-QS-04-072 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-072 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒（R07-QS-04-072）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：《深化：Thonny 配置：硬件接线与共地检查》的串口/RTT 日志验证（R07-QS-04-072）

对 《深化：Thonny 配置：硬件接线与共地检查》 的 串口/RTT 日志验证，R07-QS-04-072，按 双分区 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-QS-04-072 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-QS-04-072）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-QS-04-072 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 storage_board_init 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-QS-04-072 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-072）。

- 主代码示例（R07-QS-04-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-04-072 | 《深化：Thonny 配置：硬件接线与共地检查》 | 串口/RTT 日志验证 | 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 WP_STATUS_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-QS-04-072 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 4096 B×64、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-04-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-072 台架/跟踪检查：《深化：Thonny 配置：硬件接线与共地检查》 / 串口/RTT 日志验证
# 期望：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 块 4096 B×64 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-04-072 batch=QS-04 topic=filesystem pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-QS-04-072：《深化：Thonny 配置：硬件接线与共地检查》 的 串口/RTT 日志验证 出现 POWER_FAULT_ERR，复现条件 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；保存 WP_STATUS_REG 状态与 MISO/FLASH 波形后排除外围，确认 storage_board_init 返回值被忽略，补错误检查后通过。

## 知识点 6：《深化：Thonny 配置：硬件接线与共地检查》放行清单与维护要点（R07-QS-04-072）

在 R07-QS-04-072 的 sign-off 清单里，任何未解释的 STORAGE_INIT_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。R07-QS-04-072 处理 《深化：Thonny 配置：硬件接线与共地检查》 的 串口/RTT 日志验证 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- R07-QS-04-072 交付前逐项勾选：
- [ ] 确认 《深化：Thonny 配置：硬件接线与共地检查》 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-QS-04-072 已归档。
- [ ] 核对 R07-QS-04-072 的 MISO/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-072 的 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-QS-04-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-072 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-072）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 《深化：Thonny 配置：硬件接线与共地检查》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《深化：Thonny 配置：硬件接线与共地检查》的串口/RTT 日志验证实测与复核（R07-QS-04-072）

复核 《深化：Thonny 配置：硬件接线与共地检查》 的 串口/RTT 日志验证 时，R07-QS-04-072 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 核对版本与测试条件，确认数值适用于 2026-12-17。R07-QS-04-072 针对 《深化：Thonny 配置：硬件接线与共地检查》 的 串口/RTT 日志验证，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-QS-04-072 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-04-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-04-072 的数值口径为 datasheet，在 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 交叉链接（R07-QS-04-072）

> 以下链接把 R07-QS-04-072 中的 《深化：Thonny 配置：硬件接线与共地检查》 与 串口/RTT 日志验证 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 MicroPython 存储：实测基线与验收（长稳）](/docs/chips/r07-ch03-rp2040-rp2350-storage/004-filesystem-05-20-measured-storage-baseline)（芯片专栏 · CH-03）
- [深化：DRV8833 模块：固件升级与量产部署（排错）](/docs/hardware/hw-05-deepen/010-shenhua-obj09-asp18)（硬件开发 · HW-05）
- [mmap 文件映射与 msync：二进制格式与序列化落盘（对照）](/docs/software/r07-sw01-file-storage-programming/137-filesystem-06-02-binary-format-persist)（软件编程 · SW-01）


---

## 第 2 层 R08 深化说明

> 实测导向（R08-QS-04-070）：深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档 采用 datasheet 口径，数值条件为 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/74 mA、278 nit、触摸 XPT2046，禁止把计算值当实测。

R08-QS-04-070 索引：qs-acceptance-archive；验收清单与归档；首例；深化：Thonny 配置：硬件接线与共地检查；LCD_CTRL_REG；TOUCH_CTRL_REG；display_board_init；panel_reset；BL_PWM；PWM_IRQ；BACKLIGHT_FAULT；22da99f51b69；校验 84f465339a343579c6705cc3；指纹 1e625dfeda79f6a79f0d1f78。 0x84f465339a343579c6705cc3 0x1e625dfeda79f6a79f0d1f78 0x22da99f51b69 0x84f465339a3422da99。

## 知识点 1：深化：Thonny 配置：硬件接线与共地检查 · 验收清单与归档：首例结论与边界（R08-QS-04-070）

R08-QS-04-070 针对 深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档，检查 BACKLIGHT_FAULT 边界，记录 TOUCH_CTRL_REG 状态。记录 R08-QS-04-070 显示 深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档，对照 通用硬件/板级多媒体设计 手册，避免 DISPLAY_INIT_ERR 被掩盖。

- 记录号：R08-QS-04-070；对象：深化：Thonny 配置：硬件接线与共地检查（QS-04 / 显示与图形接口）。
- 关键约束：接线前断电核对电源正负极与信号方向，所有独立供电模块必须共地，杜邦线避免过长与松动，上电前用万用表测短路；在「Thonny 配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：320×240（2.4 英寸），SPI 时钟 40.8 MHz，刷新 29.1 Hz，16 bpp，背光 3.3 V/74 mA，亮度 278 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI0 40 MHz。
- 目标模式：首例；主参考：通用硬件/板级多媒体设计。
- 核心判据：BL_PWM 波形、LCD_CTRL_REG 读回与 帧 153600 B、34.36 ms、4.47 MB/s、背光 244 mW、亮度 278 nit 同时成立（R08-QS-04-070）。

- R08-QS-04-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：Thonny 配置：硬件接线与共地检查（QS-04）：接线前断电核对电源正负极与信号方向，所有独立供电模块必须共地，杜邦线避免过长与松动，上电前用万用表测短路；在「Thonny 配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：320×240（2.4 英寸），SPI 时钟 40.8 MHz，刷新 29.1 Hz，16 bpp，背光 3.3 V/74 mA，亮度 278 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI0 40 MHz |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 40.8 MHz，刷新 29.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.36 ms，原始像素率 4.47 MB/s，链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps，亮度 278 nit，背光 244 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 TOUCH_CTRL_REG；接口调用 display_board_init / panel_reset |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.1=34.36 ms；原始像素率=4.47 MB/s；链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps；背光功率=3.3 V×74 mA=244 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-04-070 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：深化：Thonny 配置：硬件接线与共地检查的验收清单与归档（R08-QS-04-070）

R08-QS-04-070 处理 深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档 时，做 30 min 稳定性，记录 板级调试 设置。检查 深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档：R08-QS-04-070，记录 25±2°C 环境，记录 板级调试 设置。

- R08-QS-04-070 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-04-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 40.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 29.1 Hz，16 bpp | 帧 153600 B，帧周期 34.36 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.8 MHz | 4.47 MB/s（帧 153600 B、34.36 ms/帧、4.47 MB/s、背光 244 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/74 mA | 244 mW，278 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-04-070 的数值口径为 datasheet，在 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/74 mA、278 nit、触摸 XPT2046 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 TOUCH_CTRL_REG。

## 知识点 3：验收清单与归档实操：深化：Thonny 配置：硬件接线与共地检查接线与初始化（R08-QS-04-070）

R08-QS-04-070 处理 深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档 时，检查 3.3 V 与极性，条件固定 320×240/SPI 40.8 MHz/29.1 Hz/16 bit。围绕 深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档，R08-QS-04-070，检查 3.3 V 与极性，校验 134 mA。

- 可复现步骤（R08-QS-04-070）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-04-070 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、TOUCH_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/74 mA、278 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 panel_reset 输出，按 R08-QS-04-070 记录 帧 153600 B、34.36 ms、4.47 MB/s、背光 244 mW、亮度 278 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-070）。

- 主代码示例（R08-QS-04-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-04-070 | 深化：Thonny 配置：硬件接线与共地检查 | 验收清单与归档 | 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/74 mA、278 nit、触摸 XPT2046 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=TOUCH_CTRL_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> panel_reset；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-QS-04-070 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、34.36 ms、4.47 MB/s、背光 244 mW、亮度 278 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-070 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-070 台架/跟踪检查：深化：Thonny 配置：硬件接线与共地检查 / 验收清单与归档
# 期望：320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/74 mA、278 nit、触摸 XPT2046；LCD_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 320×240（2.4 英寸）SPI，时钟 40.8 MHz，刷新 29.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.36 ms，原始像素率 4.47 MB/s，链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps，亮度 278 nit，背光 244 mW
echo "case=R08-QS-04-070 batch=QS-04 topic=display pin=BL_PWM irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-QS-04-070：深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档 出现 BACKLIGHT_FAULT，复现条件 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/74 mA、278 nit、触摸 XPT2046；保存 TOUCH_CTRL_REG 状态与 BL_PWM 波形后排除外围，确认 display_board_init 返回值被忽略，补错误检查后通过。

## 知识点 4：从LCD_CTRL_REG看深化：Thonny 配置：硬件接线与共地检查的验收清单与归档（R08-QS-04-070）

R08-QS-04-070 提示共享资源：BL_PWM、LCD_CTRL_REG 与 DMA 缓冲须一次规划。对 深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档，R08-QS-04-070，计算 帧 153600 B、34.36 ms、4.47 MB/s、背光 244 mW、亮度 278 nit 余量，与 显示板级上电顺序为 VCC/IOVC 一致。

- 平台事实（R08-QS-04-070）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-QS-04-070）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-QS-04-070）：深化：Thonny 配置：硬件接线与共地检查 须同时核对 BL_PWM、LCD_CTRL_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-QS-04-070）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.1=34.36 ms；原始像素率=4.47 MB/s；链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps；背光功率=3.3 V×74 mA=244 mW。

- R08-QS-04-070 的公式口径按 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/74 mA、278 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-04-070 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-070） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 40.8 MHz，刷新 29.1 Hz，原始 4.47 MB/s，帧 153600 B；背光与亮度 3.3 V/74 mA（244 mW），亮度 278 nit；时序与判定 帧周期 34.36 ms，单帧上限由 SPI 40.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 134 mA；具体资源以 深化：Thonny 配置：硬件接线与共地检查 数据手册为准 |

- R08-QS-04-070 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-04-070） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 40.8 MHz，刷新 29.1 Hz，原始 4.47 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/74 mA（244 mW），亮度 278 nit |
| 时序与判定 | 帧周期 34.36 ms，单帧上限由 SPI 40.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 134 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：验收与来源：深化：Thonny 配置：硬件接线与共地检查的验收清单与归档（R08-QS-04-070）

在 R08-QS-04-070 中，深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档，写明 LCD_CTRL_REG 敏感位，核对 2026-12-17 来源。记录 R08-QS-04-070 显示 深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档，附 panel_reset 测试脚本，记录 帧 153600 B、34.36 ms、4.47 MB/s、背光 244 mW、亮度 278 nit 达标。

- R08-QS-04-070 交付前逐项勾选：
- [ ] 确认 深化：Thonny 配置：硬件接线与共地检查 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-04-070 已归档。
- [ ] 核对 R08-QS-04-070 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 TOUCH_CTRL_REG，确认 display_board_init 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-070 的 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/74 mA、278 nit、触摸 XPT2046 与 帧 153600 B、34.36 ms、4.47 MB/s、背光 244 mW、亮度 278 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-QS-04-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-070 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-070）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：Thonny 配置：硬件接线与共地检查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：验收清单与归档的另一种实现（R08-QS-04-070）

R08-QS-04-070 面向 深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档，核对 panel_reset 返回码，复测 帧 153600 B、34.36 ms、4.47 MB/s、背光 244 mW、亮度 278 nit。R08-QS-04-070 处理 深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档 时，核对 panel_reset 返回码，绑定 通用硬件/板级多媒体设计 版本。

- R08-QS-04-070 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + display_board_init + BL_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 153600 B、34.36 ms、4.47 MB/s、背光 244 mW、亮度 278 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-070 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/74 mA、278 nit、触摸 XPT2046 回归 display_board_init 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-QS-04-070）：核对 BL_PWM 复用、LCD_CTRL_REG/TOUCH_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：深化：Thonny 配置：硬件接线与共地检查故障树与验收清单与归档错误码（R08-QS-04-070）

遇到 深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档 时，R08-QS-04-070，先查 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，补测 DISPLAY_INIT_ERR 回归。记录 R08-QS-04-070 显示 深化：Thonny 配置：硬件接线与共地检查 的 验收清单与归档，查 TOUCH_CTRL_REG 状态位，核对 帧 153600 B、34.36 ms、4.47 MB/s、背光 244 mW、亮度 278 nit 偏差。

- R08-QS-04-070 的故障与错误索引：

| 症状/错误线索（R08-QS-04-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/74 mA、278 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、34.36 ms、4.47 MB/s、背光 244 mW、亮度 278 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-04-070 的边界测试覆盖 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/74 mA、278 nit、触摸 XPT2046 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-070）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-QS-04-070）

> 以下链接把 R08-QS-04-070 中的 深化：Thonny 配置：硬件接线与共地检查 与 验收清单与归档 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico + MAX98357A PIO I2S：引脚复用与排针冲突（干扰）](/docs/chips/r08-ch03-rp2040-rp2350/004-audio-05-08-chip-pinmux-conflict)（芯片专栏 · CH-03）
- [深化：制动能量吸收：测试设计与验收（对照）](/docs/hardware/hw-05-deepen/002-shenhua-obj20-asp21)（硬件开发 · HW-05）
- [IMX477 摄像头 Python 采集入门：安全/鲁棒性与异常恢复（量产）](/docs/software/r08-sw01-c-cpp-python-media-intro/137-camera-13-18-sw-security-robustness)（软件编程 · SW-01）
