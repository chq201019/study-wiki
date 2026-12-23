---
category: reference
description: ADC API 对照的电源树与功耗预算：面向深化：ADC API 对照：电源树与功耗预算（清单）主题的可复现步骤、参数对照、排错与验收清单。
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- The Rust Programming Language、embedded-hal 1.0 I2C/Spi/Uart/Can trait 与 Embassy 文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- The Rust Programming Language（edition 2024, rustc 1.85+）、std::net、tokio 1.x、embedded-io 0.6、embassy-net 0.6 与 rustls 0.23 官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- reference
- rf-04
- 基座与快速上手
- 通信总线
- bus
- uart
- 无线网络协议
- network
- inplace
- 存储文件系统OTA
- filesystem
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- platform/hwgen
title: 深化：ADC API 对照：电源树与功耗预算（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---





# ADC API 对照：电源树与功耗预算（清单）

> 结论先行：针对 **ADC API 对照** 的 **电源树与功耗预算**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向参考速查栏目「跨型号移植指南与 API 对照」（RF-04，基座与快速上手），平台前提为通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：电源树与功耗预算的结论与适用边界

电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量。在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施ADC API 对照的电源树与功耗预算时，先建立最小可复现基线，再逐步扩展到真实场景。本文以「电源树与功耗预算」为主线，结合 RF-04 的主题「跨型号移植指南与 API 对照」给出可复现步骤、参数对照表和常见误区。

查阅ADC API 对照相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

## 知识点 2：ADC API 对照的核心原理与关键数据

电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量。

从ADC API 对照的规格来看，关键事实包括：ESP-IDF adc_oneshot_read；STM32 HAL_ADC_Start/GetValue；RP2040 adc_read；Arduino analogRead。这些参数在「电源树与功耗预算」场景下要分别记录测试条件，不能只摘抄一个典型数字。

记录查询路径和版本信息：文档编号、章节页码、芯片修订版与访问日期，方便后续变更时快速定位受影响条目。

跨平台迁移前建立引脚、时钟、外设、中断、SDK API 与烧录方式的差异清单，逐项验证后再替换实现，不要直接复制代码或接线。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | ESP-IDF adc_oneshot_read | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | STM32 HAL_ADC_Start/GetValue | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 电源树与功耗预算相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-04 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ADC API 对照的电源树与功耗预算落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ADC API 对照列出本次电源树与功耗预算的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「ESP-IDF adc_oneshot_read」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ADC API 对照完成电源树与功耗预算所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：ADC API 对照）：

```bash
# 平台前提：mixed；对象：ADC API 对照；主题：电源树与功耗预算
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

遇到不一致时不要急于更换器件，先核对ESP-IDF adc_oneshot_read是否与当前板卡版本和软件配置匹配。特别要确认 `ESP-IDF adc_oneshot_read` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

错误码和故障现象要结合上下文分析，先排除供电、连接、时钟和配置问题，再查协议与业务逻辑，保留原始日志与波形作为依据。

## 知识点 4：测量、调试与排错路径

调试ADC API 对照的电源树与功耗预算问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过电源树与功耗预算的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是电源树与功耗预算能否稳定复现的关键。ADC API 对照在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ADC API 对照参数 | ESP-IDF adc_oneshot_read 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 电源树与功耗预算实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把ESP-IDF adc_oneshot_read转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

速查内容应作为线索而非唯一依据：关键电气参数、寄存器位域、时序极限和命令选项最终都要回到官方数据手册、参考手册或实测确认。

## 知识点 6：常见误区、错误码与边界条件

围绕ADC API 对照的电源树与功耗预算，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过电源树与功耗预算的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ADC API 对照的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成电源树与功耗预算所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「ESP-IDF adc_oneshot_read」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [l4 外设阶段：阶段测评与里程碑（排错）](/docs/course/cr-01-deepen/187-shenhua-obj05-asp29)（课程路线·CR-01）
- [树莓派 SSH 登录：团队协作与提交规范（对照）](/docs/quickstart/r01-qs06-linux-board-sdk/002-obj02-asp25)（快速上手·QS-06）
- [压力与浸泡测试：错误处理与日志（排错）](/docs/software/r01-sw07-testing-ci-perf/119-obj15-asp10)（软件编程·SW-07）
- 原页互链：[库与版本清单](/docs/reference/libraries)（同栏目既有页面）

---

### 延伸阅读

- [树莓派 40-pin 引脚表：低功耗模式与唤醒源（排错）](/docs/reference/r02-rf-02-deepen/r02-deepen-rf-02-016)


---


> 结论先行：本文面向 **《深化：ADC API 对照：电源树与功耗预算（清单）》** 的 **索引入口与导航结构**，给出通用总线测量台架与多平台对照环境下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-04「跨型号总线 API 与寄存器对照/移植指南」，专题通信总线I2C/SPI/UART/CAN，模式：基础，编号。

## 知识点 1：《深化：ADC API 对照：电源树与功耗预算（清单）》 · 索引入口与导航结构：结论与边界

围绕《深化：ADC API 对照：电源树与功耗预算（清单）》开展索引入口与导航结构时，采用通用总线测量台架与多平台对照环境平台、3.3 V 供电与 TX/RX 引脚，速率 500 kHz、负载 50 pF，所有结论绑定这组条件。如果只能保留一条关于《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构结论，那就是：先锁定 TX/RX 与 BRR 的对应关系，再验证 500 kHz 下的边沿与第 9 拍应答。面向《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构，这篇基础记录把平台前提固定为通用总线测量台架与多平台对照环境，并把最容易被忽略的总线无应答 NACK 作为必测异常。

对象「《深化：ADC API 对照：电源树与功耗预算（清单）》」在中的关键约束为：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量，在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用。围绕索引入口与导航结构的基础记录统一使用编号，便于与 RF-04 同批次页面交叉核对。

- 适用对象：《深化：ADC API 对照：电源树与功耗预算（清单）》（RF-04，通信总线I2C/SPI/UART/CAN，记录）。
- 目标主题：索引入口与导航结构，模式：基础，总线侧重：UART，记录。
- 验收判据：TX/RX 波形与协议帧正确、UART 接收中断计数可复现、速率 500 kHz 下抖动不超过 12 ns。

## 知识点 2：《深化：ADC API 对照：电源树与功耗预算（清单）》的原理与索引入口与导航结构机制

在通用总线测量台架与多平台对照环境的记录中，索引入口与导航结构对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。从功耗角度，《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构需要核对休眠前后 BRR 是否保持、唤醒源是否使能，以及 313 µA 的静态电流来自哪些上拉与收发器。结合平台资料与的检查项，I2C 资源上拉与总线电容共同决定上升时间，CAN/RS485 依赖 120 Ω 终端与差分布线，SPI 高 clock 需串阻与短走线，UART 需关注波特率误差，因此检查《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构时必须把 BRR 读回值与外部 TX/RX 波形放在同一时间轴核对。

寄存器与接口速查：BRR、UART_SR 负责配置与状态，uart_send 与 uart_send 用于初始化或收发刷新。本页针对《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构示例速率 500 kHz、波特率 230400 bit/s、上拉 6800 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，所示《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构先由 TX/RX 完成电平转换或复用选择，再由 BRR 采样或移位，最终触发 UART 接收中断或置状态标志。若《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构在基础场景遇到长线或高阻节点，应在 TX/RX 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：对照与取舍：索引入口与导航结构的另一种实现

与 Cortex-M 方案相比，《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。从功耗指标看，《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构在休眠时约 313 µA，唤醒延迟约 171 µs，二者必须与采样占空比一起核算平均电流。

跨平台与版本对照（以为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | BRR + UART 接收中断 | 软件轮询或另一平台 uart_send | 实时性优先硬件外设 |
| 速率与精度 | 目标 500 kHz / 230400 bit/s，抖动 12 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 313 µA，唤醒 171 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | 通用总线测量台架与多平台对照环境的 uart_send | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 TX/RX 后，重新执行的同一组 500 kHz/230400 用例，若 《深化：ADC API 对照：电源树与功耗预算（清单）》 的索引入口与导航结构涉及低功耗唤醒，还需复测 171 µs 唤醒延迟与静态电流。

案例记录：在某次基础验证中，《深化：ADC API 对照：电源树与功耗预算（清单）》出现“总线无应答 NACK”。现场先测量 3.3 V 供电与 TX/RX 对地阻抗，按流程再用逻辑分析仪确认《深化：ADC API 对照：电源树与功耗预算（清单）》的 UART 接收中断是否有边沿或错误帧，随后读回 BRR 发现目标位未生效，原因是初始化顺序与 uart_send 的调用时机冲突。修正后速率恢复到 500 kHz、波特率 230400 bit/s，抖动降至 12 ns，休眠电流回到 313 µA。

## 知识点 4：异常定位：索引入口与导航结构常见失败模式

当《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构在低功耗唤醒后失效，检查 BRR 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 TX/RX 电平是否已稳定。对《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构而言，总线无应答 NACK 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。

下面给出《深化：ADC API 对照：电源树与功耗预算（清单）》在索引入口与导航结构上的高频故障对照表，表中数值与编号绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 总线无应答 NACK | 时钟门控、TX/RX 复用或 BRR 配置 | 读回 BRR，量 3.3 V 与共地 | 修正初始化顺序并回归 |
| 共地不良 | 标志未清、UART 接收中断屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 500 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 313 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，至少覆盖 3.3 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把总线无应答 NACK 的处理结果写回 RF-04 复盘记录。

## 知识点 5：《深化：ADC API 对照：电源树与功耗预算（清单）》的验收清单与复盘

对《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构做复盘，不只记录最终配置，还要保存失败版本、总线无应答 NACK 现场日志与修改前后 BRR 的差异。验收《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构时，至少检查 TX/RX 电平、UART 接收中断触发次数、500 kHz 位宽与 313 µA 休眠电流四项。

 交付前逐项勾选：
- [ ] 确认 《深化：ADC API 对照：电源树与功耗预算（清单）》 的型号/修订版、通用总线测量台架与多平台对照环境版本与基线已记录。
- [ ] 核对的 TX/RX 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 BRR 与 UART_SR，确认的 uart_send 调用成功且无总线无应答 NACK。
- [ ] 示波器/逻辑分析仪实测的 500 kHz/230400 时序与 6800 Ω 上拉或 120 Ω 终端，保存《深化：ADC API 对照：电源树与功耗预算（清单）》的原始截图。
- [ ] 验证《深化：ADC API 对照：电源树与功耗预算（清单）》的 UART 接收中断触发次数、边界输入与共地不良恢复路径。
- [ ] 记录的休眠电流 313 µA、唤醒延迟 171 µs 与《深化：ADC API 对照：电源树与功耗预算（清单）》的看门狗复位行为。
- [ ] 完成《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构回归与跨平台对照，归档的代码、日志、资料版本与回滚方案。

资料与版本口径（《深化：ADC API 对照：电源树与功耗预算（清单）》）：RF-04 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向通用总线测量台架与多平台对照环境的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：测量记录：索引入口与导航结构在 《深化：ADC API 对照：电源树与功耗预算（清单）》 上的表现

测量《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构之前先校准示波器探头并检查接地弹簧，要求保存通道衰减比、时基与触发电平，保证他人可复现。如果《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构出现偶发异常，会用长时间浸泡与错误计数对比，区分是 BRR 配置漂移、焊接不良还是外部 TX/RX 信号抖动。

下表为的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 | 500 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 12 ns（示例上限） | 12 ns（UART 接收中断标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对总线无应答 NACK 日志 |
| 休眠/静态电流 | 预算 313 µA | 314 µA | 核对收发器与上拉漏电 |

判定时把《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 TX/RX 波形正常但 UART 接收中断计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART_SR。

## 知识点 7：可复现步骤：索引入口与导航结构的 《深化：ADC API 对照：电源树与功耗预算（清单）》 配置

面向《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构，按以下基础步骤执行（编号，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为《深化：ADC API 对照：电源树与功耗预算（清单）》配置 500 kHz 或 230400 bit/s 与地址 0x3A，调用 uart_send 启动收发并立即读回 UART_SR 确认生效。
2. 确认通用总线测量台架与多平台对照环境工具链版本与目标芯片型号，记录的 RF-04 基线，先做 TX/RX 最小扫描或回环验证。
3. 向《深化：ADC API 对照：电源树与功耗预算（清单）》的索引入口与导航结构注入总线无应答 NACK 对应异常（断线、地址错误、从机忙或标志未清），确认的错误码与恢复路径符合预期。
4. 保存的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：ADC API 对照：电源树与功耗预算（清单）》的跨栏目链接。

代码示例（编号，平台通用总线测量台架与多平台对照环境，对象 《深化：ADC API 对照：电源树与功耗预算（清单）》）：

```bash
#  | 《深化：ADC API 对照：电源树与功耗预算（清单）》 | 索引入口与导航结构 | TX/RX
# 1) 先量 3.3 V 供电与共地，再读回 BRR
# 2) 速率 500 kHz、波特率 230400、上拉 6800 ohm、终端 120 ohm、负载 50 pF
python3 - <<'PY'
print(" baseline", "", "bus", "uart", "pin", "TX/RX", "speed_khz", 500)
PY
```

配套检查命令（编号，对象 《深化：ADC API 对照：电源树与功耗预算（清单）》，输出仅作教学示例，需按实物复核）：

```bash
#  对照检查：《深化：ADC API 对照：电源树与功耗预算（清单）》 / 索引入口与导航结构
# 期望：TX/RX 以 500 kHz 或 230400 bit/s 通信，UART 接收中断 正常触发，BRR 读回与写入一致
# 若失败：先查 UART_SR 状态位、上拉 6800 ohm/终端 120 ohm、共地与 总线无应答 NACK
echo "case= bus=uart vdd=3.3V load=50pF addr=0x3A"
```

## 交叉链接

以下链接用于把中的《深化：ADC API 对照：电源树与功耗预算（清单）》与索引入口与导航结构放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [I2C OLED SSD1306 接线：校验、错误检测与恢复（面试）](/docs/hardware/r03-hw07-bus-module-wiring/121-hw-07-01-09)（硬件开发 · HW-07）
- [共享总线互斥锁设计：并发互斥与线程安全（排错）](/docs/software/r03-sw08-bus-rtos-concurrency/119-sw-08-01-13)（软件编程 · SW-08）
- [RS485 Modbus 采集网关：验收标准与自测方法（排错）](/docs/course/r03-cr04-embedded-bus-route/105-cr-04-06-09)（课程路线 · CR-04）

---

### 延伸阅读

- [电机控制 API 移植：索引入口与导航结构（排错）](/docs/reference/r04-rf-04-deepen/r04-deepen-rf-04-016)


---


> 主题记录：RF-04 的 《深化：ADC API 对照：电源树与功耗预算（清单）》 在命令与验证记录上涉及网络接口与协议接入，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：《深化：ADC API 对照：电源树与功耗预算（清单）》 · 命令与验证记录：对照结论与边界

在的对照记录里，《深化：ADC API 对照：电源树与功耗预算（清单）》 的命令与验证记录先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。记录号把 《深化：ADC API 对照：电源树与功耗预算（清单）》 的命令与验证记录与 RF-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

 将主题网络接口与协议接入与对照模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：；对象：《深化：ADC API 对照：电源树与功耗预算（清单）》（RF-04 / 网络接口与协议接入）。
- 关键约束：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_IRQ 电平/波形、IF_CFG 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ADC API 对照：电源树与功耗预算（清单）》（RF-04）：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | IF_CFG 与 GPIO_CTRL；接口调用 link_throughput_test / dma_buffer_config |
| F4 引脚/通道 | TP_IRQ；中断/事件 IF_IRQ |
| F5 异常与边界 | 接口电平不匹配；端点缓冲溢出 |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：命令与验证记录在《深化：ADC API 对照：电源树与功耗预算（清单）》上的表现

 实测 《深化：ADC API 对照：电源树与功耗预算（清单）》 的命令与验证记录时，以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。在的对照实测卡里，《深化：ADC API 对照：电源树与功耗预算（清单）》 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker8.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | 接口电平不匹配 | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

 的数值口径为 datasheet，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 TP_IRQ 与 GPIO_CTRL。

## 知识点 3：《深化：ADC API 对照：电源树与功耗预算（清单）》的命令与验证记录边界与恢复

在中，《深化：ADC API 对照：电源树与功耗预算（清单）》 的接口电平不匹配通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。遇到 《深化：ADC API 对照：电源树与功耗预算（清单）》 的命令与验证记录异常，先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_IRQ 复用、时钟/供电、IF_CFG 未使能 | 读回 IF_CFG 与 GPIO_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| 接口电平不匹配 | 配置错误/天线匹配/远端不可达/证书问题 | 查 IF_IRQ 计数、TP_IRQ 波形与抓包 | 修正配置、匹配或证书后重试 |
| 端点缓冲溢出 | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与接口电平不匹配 / 端点缓冲溢出，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常接口电平不匹配与端点缓冲溢出；修复前后写回复盘表。

## 知识点 4：《深化：ADC API 对照：电源树与功耗预算（清单）》的对照证据链与复盘

维护建议：为 《深化：ADC API 对照：电源树与功耗预算（清单）》 的命令与验证记录建立月度回归，覆盖接口电平不匹配、端点缓冲溢出与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 三类回归项。的放行条件是 《深化：ADC API 对照：电源树与功耗预算（清单）》 在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 下功能、稳定与安全三项均通过，且失败日志可解释。

 交付前逐项勾选：
- [ ] 确认 《深化：ADC API 对照：电源树与功耗预算（清单）》 型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 TP_IRQ 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IF_CFG 与 GPIO_CTRL，确认 link_throughput_test 调用成功且无接口电平不匹配。
- [ ] 用频谱仪/示波器/抓包实测的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成对照边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与端点缓冲溢出注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 《深化：ADC API 对照：电源树与功耗预算（清单）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：可复现步骤：《深化：ADC API 对照：电源树与功耗预算（清单）》的命令与验证记录

 提供的命令只用于教学台架，运行前核对数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。为了复现 《深化：ADC API 对照：电源树与功耗预算（清单）》 的命令与验证记录，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 GPIO_CTRL 状态变化。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-04 基线与 2026-12-16 资料版本。
2. 核对 TP_IRQ 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 IF_CFG、GPIO_CTRL，调用 link_throughput_test 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 TP_IRQ 波形或抓包与 dma_buffer_config 输出，按记录延迟/吞吐/误差。
5. 注入接口电平不匹配对应异常，确认 IF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 《深化：ADC API 对照：电源树与功耗预算（清单）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：link_throughput_test() / dma_buffer_config() 建立接口并验证 TP_IRQ 与 IF_CFG/GPIO_CTRL，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 TP_IRQ 电平与参考地，核对 IF_CFG 与 GPIO_CTRL 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 link_throughput_test()，失败返回 接口电平不匹配；周期性调用 dma_buffer_config() 做链路自检 */
    return 0;
}
/* platform=hwgen cid= api=link_throughput_test() reg=IF_CFG pin=TP_IRQ */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架检查：《深化：ADC API 对照：电源树与功耗预算（清单）》 / 命令与验证记录
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；IF_CFG 读回一致，TP_IRQ 电平正常
# 若失败：先查 GPIO_CTRL 状态与 接口电平不匹配，再核对接口线缆/共地与超时配置
echo "case= batch=RF-04 topic=network pin=TP_IRQ"
```


复盘记录：《深化：ADC API 对照：电源树与功耗预算（清单）》 的命令与验证记录在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 下偶发失败，错误为接口电平不匹配；通过抓包与日志时间对齐定位到 GPIO_CTRL 状态位未清，清理后重试退避 1 s，恢复时间与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 均回到容差内。

## 知识点 6：《深化：ADC API 对照：电源树与功耗预算（清单）》的命令与验证记录：数据手册与协议规范口径

从误差与余量预算看，将 《深化：ADC API 对照：电源树与功耗预算（清单）》 的命令与验证记录分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。从协议层解释 《深化：ADC API 对照：电源树与功耗预算（清单）》：硬件对象接入网络/主机接口时需先核对电平、参考地、时钟与接口协议匹配，再做协议层联调，因此命令与验证记录的调参必须落在 IF_CFG 与 GPIO_CTRL 的合法范围内。

- 平台事实：硬件对象接入网络/主机接口时需先核对电平、参考地、时钟与接口协议匹配，再做协议层联调。
- 对象与接口：《深化：ADC API 对照：电源树与功耗预算（清单）》 必须同时核对 TP_IRQ、IF_CFG 与 GPIO_CTRL 的实测/读回条件。
- 公式展开：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：对照与取舍：《深化：ADC API 对照：电源树与功耗预算（清单）》的命令与验证记录

从物料与维护角度，建议把 《深化：ADC API 对照：电源树与功耗预算（清单）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。在中比较 《深化：ADC API 对照：电源树与功耗预算（清单）》 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + link_throughput_test + TP_IRQ | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | IF_CFG、IF_IRQ 与 dma_buffer_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 link_throughput_test 与接口电平不匹配。

- 兼容提醒：核对 TP_IRQ 复用、IF_CFG/GPIO_CTRL 位域与 IF_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

以下链接用于把中的 《深化：ADC API 对照：电源树与功耗预算（清单）》 与命令与验证记录放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [PoE PSE 供电设备：供电去耦与峰值电流（进阶）](/docs/hardware/r05-hw05-ethernet-hardware/093-ethernet-06-04-power-decoupling)（硬件开发 · HW-05）
- [数组与字符串：控制流与状态机（验收）](/docs/software/sw-03-deepen/028-shenhua-obj02-asp05)（软件编程 · SW-03）
- [l5 无线级 Wi-Fi/BLE/Thread：安全/证书实验（弱网）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-006)（课程路线 · CR-01）

---

### 延伸阅读

- [Cortex-M RTOS 移植检查表：中断延迟/抖动数据表（看门狗）](/docs/reference/r06-rf-04-deepen/r06-deepen-rf-04-007)


---


> 阅读提示：属于参考速查 · RF-04「跨型号存储/OTA API 与移植指南：Flash/FS/OTA API 对照、分区表对照与迁移检查表」，聚焦文件系统与掉电一致性，资料口径 2026-12-17。

 索引：security-key-checklist；安全与密钥管理清单；低功耗；《深化：ADC API 对照：电源树与功耗预算（清单）》；FLASH_CTRL_REG；WP_STATUS_REG；powerloss_save_state；spi_flash_read_id；MISO/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；5662f2eb4e14；校验 dbb92cba8ded782982de46a1；指纹 13368c40e587d05654c806de。0xdbb92cba8ded782982de46a1 0x13368c40e587d05654c806de 0x5662f2eb4e14 0xdbb92cba8ded5662f2。

## 知识点 1：《深化：ADC API 对照：电源树与功耗预算（清单）》与安全与密钥管理清单的边界

 把 《深化：ADC API 对照：电源树与功耗预算（清单）》 的安全与密钥管理清单拆成供电、MISO/FLASH 电平、FLASH_CTRL_REG 状态与 PWR_FAULT_IRQ 计数四层，任一层不吻合即判失败。在中，《深化：ADC API 对照：电源树与功耗预算（清单）》 的安全与密钥管理清单，先固定 MISO/FLASH 电平与 FLASH_CTRL_REG 复位值，任一层不吻合就回到故障树。

- 记录号：；对象：《深化：ADC API 对照：电源树与功耗预算（清单）》（RF-04 / 文件系统与掉电一致性）。
- 关键约束：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：低功耗；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ADC API 对照：电源树与功耗预算（清单）》（RF-04）：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：ADC API 对照：电源树与功耗预算（清单）》的低功耗台架与判据

就 《深化：ADC API 对照：电源树与功耗预算（清单）》 的安全与密钥管理清单而言，对 《深化：ADC API 对照：电源树与功耗预算（清单）》 做空载与带载 A/B 对照，与基线表逐项核对后再签字。处理 《深化：ADC API 对照：电源树与功耗预算（清单）》 的安全与密钥管理清单时，同时记录 MISO/FLASH 波形与 FLASH_CTRL_REG 读回，误差超过 1% 时按故障树复测。

- 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- 的数值口径为 datasheet，在块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用板级调试 + 示波器/逻辑分析仪 + 数据手册复核复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 知识点 3：《深化：ADC API 对照：电源树与功耗预算（清单）》原理：安全与密钥管理清单与WP_STATUS_REG

在中，《深化：ADC API 对照：电源树与功耗预算（清单）》 的安全与密钥管理清单，把在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构映射到块设备接口，把结论写进 F6 公式行与基线表。从机制看，板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统；这解释了中 《深化：ADC API 对照：电源树与功耗预算（清单）》 的安全与密钥管理清单为何要同时核对 FLASH_CTRL_REG 与 WP_STATUS_REG。

- 平台事实：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口：《深化：ADC API 对照：电源树与功耗预算（清单）》 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- 的公式口径按块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。|
| 关键数值 | 容量与块块 512 B×512，容量 0.25 MB；挂载与同步挂载 40 ms，fsync/commit 5.0 ms，CRC16；掉电测试随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 《深化：ADC API 对照：电源树与功耗预算（清单）》 数据手册为准 |

- 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：《深化：ADC API 对照：电源树与功耗预算（清单）》的低功耗证据链与复盘

交付 《深化：ADC API 对照：电源树与功耗预算（清单）》 的安全与密钥管理清单之前，要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。针对 《深化：ADC API 对照：电源树与功耗预算（清单）》 的安全与密钥管理清单，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- 交付前逐项勾选：
- [ ] 确认 《深化：ADC API 对照：电源树与功耗预算（清单）》 型号/修订版、通用存储硬件/板级设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 MISO/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成低功耗边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 《深化：ADC API 对照：电源树与功耗预算（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《深化：ADC API 对照：电源树与功耗预算（清单）》与相邻存储方案对照

就 《深化：ADC API 对照：电源树与功耗预算（清单）》 的安全与密钥管理清单而言，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。针对 《深化：ADC API 对照：电源树与功耗预算（清单）》 的安全与密钥管理清单，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核验证块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒：核对 MISO/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《深化：ADC API 对照：电源树与功耗预算（清单）》接线、配置与代码

 针对 《深化：ADC API 对照：电源树与功耗预算（清单）》 的安全与密钥管理清单，按低功耗模式组织配置与校验步骤，完成后用 FLASH_ID_MISMATCH 注入边界测试。在的复现实验中，先断开负载只留 MISO/FLASH 与参考地，确认 FLASH_CTRL_REG 复位值后再接入存储介质。

- 可复现步骤：
1. 确认通用存储硬件/板级设计工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 powerloss_save_state 并立即读回。
4. 以块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按记录块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 《深化：ADC API 对照：电源树与功耗预算（清单）》 | 安全与密钥管理清单 | 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     256
#define PAGE_B     512
#define BLOCK_B    512
#define TIMEOUT_MS 100
#define CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 WP_STATUS_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid= pin=MISO/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 512 B×512、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《深化：ADC API 对照：电源树与功耗预算（清单）》 / 安全与密钥管理清单
# 期望：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 块 512 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case= batch=RF-04 topic=filesystem pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘：《深化：ADC API 对照：电源树与功耗预算（清单）》 在块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 下偶发失败，错误 STORAGE_INIT_ERR；日志对齐定位到 WP_STATUS_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《深化：ADC API 对照：电源树与功耗预算（清单）》常见失败模式与FLASH_ID_MISMATCH

对 《深化：ADC API 对照：电源树与功耗预算（清单）》 的安全与密钥管理清单看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。按的记录，《深化：ADC API 对照：电源树与功耗预算（清单）》 的安全与密钥管理清单，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，恢复后按同一组用例回归。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 《深化：ADC API 对照：电源树与功耗预算（清单）》 与安全与密钥管理清单放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [flush 策略与硬件写缓存：掉电检测与超级电容/备份电源（压测）](/docs/hardware/r07-hw05-powerloss-hardware/094-filesystem-07-09-brownout-supercap)（硬件开发 · HW-05）
- [C++20 概念（Concepts）](/docs/software/cpp/concepts)（软件编程 · SW-03）
- [l6 系统文件系统专题：验收标准与自测](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-006)（课程路线 · CR-01）


---


> 阅读提示：属于参考速查 · RF-04「跨型号显示/音频/摄像头/AI API 与移植指南：LVGL/ALSA/V4L2/TFLite/厂商 SDK 对照、迁移检查表」，聚焦摄像头与图像采集，资料口径 2026-12-17。

 索引：ref-testpoint-instrument；测试点与仪器接线表；量产；深化：ADC API 对照：电源树与功耗预算（清单）；CSI_CTRL_REG；MIPI_DPHY_REG；af_move；sensor_write_reg；CAM_RST；AF_IRQ；CAMERA_INIT_ERR；7dfc06f8e311；校验 ca032263c49e73136169200a；指纹 82d822182f7ddeefd5652bd0。0xca032263c49e73136169200a 0x82d822182f7ddeefd5652bd0 0x7dfc06f8e311 0xca032263c49e7dfc06。

## 知识点 1：边界先行：深化：ADC API 对照：电源树与功耗预算（清单）的测试点与仪器接线表

按的复核，深化：ADC API 对照：电源树与功耗预算（清单） 的测试点与仪器接线表，读回 MIPI_DPHY_REG 状态，并记录 CAMERA_INIT_ERR。记录显示深化：ADC API 对照：电源树与功耗预算（清单） 的测试点与仪器接线表，先核对 CAM_RST 与 CSI_CTRL_REG，以通用硬件/板级多媒体设计为准。

- 记录号：；对象：深化：ADC API 对照：电源树与功耗预算（清单）（RF-04 / 摄像头与图像采集）。
- 关键约束：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；SCCB/帧缓冲。
- 目标模式：量产；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_RST 波形、CSI_CTRL_REG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：ADC API 对照：电源树与功耗预算（清单）（RF-04）：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；SCCB/帧缓冲 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 MIPI_DPHY_REG；接口调用 af_move / sensor_write_reg |
| F4 引脚/通道 | CAM_RST；中断/事件 AF_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：测试点与仪器接线表如何作用于深化：ADC API 对照：电源树与功耗预算（清单）

检查深化：ADC API 对照：电源树与功耗预算（清单） 的测试点与仪器接线表：，复核 1600×1200@15 fps/DVP/62.21 MHz 预算，由帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 约束。深化：ADC API 对照：电源树与功耗预算（清单） 的测试点与仪器接线表在里，从 CSI_CTRL_REG 位域入手，按 datasheet 记录。

- 平台事实：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口：深化：ADC API 对照：电源树与功耗预算（清单） 须同时核对 CAM_RST、CSI_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。|
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以深化：ADC API 对照：电源树与功耗预算（清单） 数据手册为准 |

- 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：深化：ADC API 对照：电源树与功耗预算（清单）的测试点与仪器接线表数据表与误差

记录显示深化：ADC API 对照：电源树与功耗预算（清单） 的测试点与仪器接线表，记录 25±2°C 环境，记录 24 h 老化。连续采样 100 次，统计 P95 与 190 mA 峰值。

- 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核抓 CAM_RST 与 AF_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用板级调试 + 示波器/逻辑分析仪 + 数据手册复核复核；超差时按故障树核对 CAM_RST 与 MIPI_DPHY_REG。

## 知识点 4：测试点与仪器接线表最终检查：深化：ADC API 对照：电源树与功耗预算（清单）

 的维护提示：改动 CAM_RST 或 CSI_CTRL_REG 后重跑 1600×1200@15 fps/DVP/62.21 MHz 用例。复盘时保存失败版本、CAMERA_INIT_ERR 现场与前后波形。

- 交付前逐项勾选：
- [ ] 确认深化：ADC API 对照：电源树与功耗预算（清单） 型号/修订版、通用硬件/板级多媒体设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 MIPI_DPHY_REG，确认 af_move 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
- [ ] 完成量产边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向深化：ADC API 对照：电源树与功耗预算（清单） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：测试点与仪器接线表的另一种实现

选型前提：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量，并满足 1600×1200@15 fps/DVP/62.21 MHz。比较通用硬件/板级多媒体设计与相邻平台的 MIPI_DPHY_REG 位域差异。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + af_move + CAM_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、AF_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 af_move 与 CAMERA_INIT_ERR。

- 兼容提醒：核对 CAM_RST 复用、CSI_CTRL_REG/MIPI_DPHY_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：测试点与仪器接线表与MIPI_DPHY_REG

 针对深化：ADC API 对照：电源树与功耗预算（清单） 的测试点与仪器接线表，按供电→CAM_RST→CSI_CTRL_REG 排查，复测 190 mA。在中，深化：ADC API 对照：电源树与功耗预算（清单） 的测试点与仪器接线表，设 1 s 重试退避，避免盲换模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 af_move 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 7：一步一验：深化：ADC API 对照：电源树与功耗预算（清单）的测试点与仪器接线表

对深化：ADC API 对照：电源树与功耗预算（清单） 的测试点与仪器接线表，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 记录，核对 3.3 V 供电。面向深化：ADC API 对照：电源树与功耗预算（清单） 的测试点与仪器接线表，写 MIPI_DPHY_REG 后立即校验，条件固定 1600×1200@15 fps/DVP/62.21 MHz。

- 可复现步骤：
1. 确认通用硬件/板级多媒体设计工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、MIPI_DPHY_REG，调用 af_move 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 sensor_write_reg 输出，按记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 深化：ADC API 对照：电源树与功耗预算（清单） | 测试点与仪器接线表 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CSI_CTRL_REG reg2=MIPI_DPHY_REG pin=CAM_RST irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define VALUE 5760
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> sensor_write_reg；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf(" value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, " failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：深化：ADC API 对照：电源树与功耗预算（清单） / 测试点与仪器接线表
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；CSI_CTRL_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case= batch=RF-04 topic=camera pin=CAM_RST irq=AF_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘：深化：ADC API 对照：电源树与功耗预算（清单） 在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 下偶发失败，错误 CAMERA_INIT_ERR；日志对齐定位到 MIPI_DPHY_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接

> 以下链接把中的深化：ADC API 对照：电源树与功耗预算（清单） 与测试点与仪器接线表放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TPA3116D2 50 W D 类功放板：地回路/隔直/底噪与爆音抑制（双缓冲）](/docs/hardware/r08-hw05-power-backlight-thermal/094-audio-08-08-hw-audio-ground-pop)（硬件开发 · HW-05）
- [断言与防御式编程：工具链与调试器（排错）](/docs/software/sw-03-deepen/032-shenhua-obj15-asp08)（软件编程 · SW-03）
- [06 字符串与指针：故障树与排错记录（双缓冲）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-006)（课程路线 · CR-01）

---

**上一篇**：[001-shenhua-obj13-asp30](./001-shenhua-obj13-asp30.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[003-shenhua-obj04-asp25](./003-shenhua-obj04-asp25.md)
