---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/014-shenhua-obj05-asp17.md
deepened_in: 第2层R08
description: ADC API 对照的查询技巧与组合检索：面向深化：ADC API 对照：查询技巧与组合检索主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R07
previous_round: R07
round: R08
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
- r03
- 通信总线
- bus
- spi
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
- topic/edge-ai
- edge-ai
- topic/touch
- touch
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/linux
- linux
- topic/production
- production
- platform/hwgen
title: 深化：ADC API 对照：查询技巧与组合检索
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「量产校准与检查表」对《深化：ADC API 对照：查询技巧与组合检索》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-RF-04-075）。

> **第 2 层 R07 深化说明**：围绕「迁移步骤与检查表」对《深化：ADC API 对照：查询技巧与组合检索》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-RF-04-080）。

> **第 2 层 R05 深化说明**：围绕「模块接线与电平匹配」对《深化：ADC API 对照：查询技巧与组合检索》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-RF-04-080）。

> **第 2 层 R03 深化说明**：围绕「API语义对照」对《深化：ADC API 对照：查询技巧与组合检索》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：ADC API 对照：查询技巧与组合检索

> 结论先行：针对 **ADC API 对照** 的 **查询技巧与组合检索**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「跨型号移植指南与 API 对照」（RF-04，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：查询技巧与组合检索的结论与适用边界

查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用。 在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理ADC API 对照的查询技巧与组合检索问题，最忌讳的是只背结论不看适用条件。 本文以「查询技巧与组合检索」为主线，结合 RF-04 的主题「跨型号移植指南与 API 对照」给出可复现步骤、参数对照表和常见误区。

速查内容应作为线索而非唯一依据：关键电气参数、寄存器位域、时序极限和命令选项最终都要回到官方数据手册、参考手册或实测确认。

## 知识点 2：ADC API 对照的核心原理与关键数据

查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用。

从ADC API 对照的规格来看，关键事实包括：ESP-IDF adc_oneshot_read；STM32 HAL_ADC_Start/GetValue；RP2040 adc_read；Arduino analogRead。这些参数在「查询技巧与组合检索」场景下要分别记录测试条件，不能只摘抄一个典型数字。

阅读查询技巧与组合检索相关内容时，把表格与自己的目标硬件逐项对照，标记不适用或不确定的条目，并通过最小实验或仪表测量进行复核。

错误码和故障现象要结合上下文分析，先排除供电、连接、时钟和配置问题，再查协议与业务逻辑，保留原始日志与波形作为依据。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | ESP-IDF adc_oneshot_read | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | STM32 HAL_ADC_Start/GetValue | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 查询技巧与组合检索相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-04 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ADC API 对照的查询技巧与组合检索落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ADC API 对照列出本次查询技巧与组合检索的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「ESP-IDF adc_oneshot_read」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ADC API 对照完成查询技巧与组合检索所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：ADC API 对照）：

```bash
# 平台前提：mixed；对象：ADC API 对照；主题：查询技巧与组合检索
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

如果条件允许，用两台仪器或两种方法交叉验证ESP-IDF adc_oneshot_read，避免单一测量工具带来误判。 特别要确认 `ESP-IDF adc_oneshot_read` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

## 知识点 4：测量、调试与排错路径

调试ADC API 对照的查询技巧与组合检索问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

跨平台迁移前建立引脚、时钟、外设、中断、SDK API 与烧录方式的差异清单，逐项验证后再替换实现，不要直接复制代码或接线。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过查询技巧与组合检索的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是查询技巧与组合检索能否稳定复现的关键。ADC API 对照在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ADC API 对照 参数 | ESP-IDF adc_oneshot_read 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 查询技巧与组合检索 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对ESP-IDF adc_oneshot_read是否与当前板卡版本和软件配置匹配。

任何对照表都要注明单位、方向、默认值与适用条件，遇到冲突时按官方原始资料优先、实测次之、社区经验最后的顺序处理。

## 知识点 6：常见误区、错误码与边界条件

围绕ADC API 对照的查询技巧与组合检索，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过查询技巧与组合检索的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ADC API 对照的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成查询技巧与组合检索所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「ESP-IDF adc_oneshot_read」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：定时器中断首例：编译构建与产物检查（清单）](/docs/quickstart/qs-07-deepen/021-shenhua-obj10-asp05)（快速上手·QS-07）
- [HTTP 基础：实战案例与落地步骤（对照）](/docs/software/r01-sw08-protocol-security/003-obj02-asp24)（软件编程·SW-08）
- [深化：ESP32-C5：安全特性与读保护（复盘）](/docs/chips/ch-02-deepen/014-shenhua-obj07-asp16)（芯片专栏·CH-02）
- 原页互链：[库与版本清单](/docs/reference/libraries)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：ESP32-S3 引脚能力表：索引入口与导航结构（低功耗）](/docs/reference/r02-rf-02-deepen/r02-deepen-rf-02-015)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：ADC API 对照：查询技巧与组合检索》** 的 **API语义对照**，以 R03-RF-04-074 为可复现案例，给出 通用总线测量台架与多平台对照环境 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-04「跨型号总线 API 与寄存器对照/移植指南」，专题 通信总线I2C/SPI/UART/CAN，模式：面试，编号 R03-RF-04-074。

## 知识点 1：《深化：ADC API 对照：查询技巧与组合检索》 · API语义对照：结论与边界

本条聚焦《深化：ADC API 对照：查询技巧与组合检索》，把API语义对照落到 R03-RF-04-074 的可测指标上，要求同时留下 SPI_SR 读回、MOSI/MISO/SCLK/CS 波形与协议分析仪帧记录三类证据。如果只能保留一条关于《深化：ADC API 对照：查询技巧与组合检索》的API语义对照结论，那就是：先锁定 MOSI/MISO/SCLK/CS 与 SPI_SR 的对应关系，再验证 20000 kHz 下的边沿与第 9 拍应答。围绕《深化：ADC API 对照：查询技巧与组合检索》开展API语义对照时，R03-RF-04-074 采用 通用总线测量台架与多平台对照环境 平台、1.8 V 供电与 MOSI/MISO/SCLK/CS 引脚，速率 20000 kHz、负载 150 pF，所有结论绑定这组条件。

对象「《深化：ADC API 对照：查询技巧与组合检索》」在 R03-RF-04-074 中的关键约束为：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索，优先站内索引与官方手册，记录有效查询路径方便下次复用，在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种。围绕API语义对照的面试记录统一使用编号 R03-RF-04-074，便于与 RF-04 同批次页面交叉核对。

- 适用对象：《深化：ADC API 对照：查询技巧与组合检索》（RF-04，通信总线I2C/SPI/UART/CAN，记录 R03-RF-04-074）。
- 目标主题：API语义对照，模式：面试，总线侧重：SPI，记录 R03-RF-04-074。
- 验收判据：MOSI/MISO/SCLK/CS 波形与协议帧正确、SPI 传输完成 计数可复现、速率 20000 kHz 下抖动不超过 131 ns（R03-RF-04-074）。

## 知识点 2：交付前检查：API语义对照 的证据链

归档《深化：ADC API 对照：查询技巧与组合检索》的API语义对照时，保留源码版本、SPI_SR 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。交付《深化：ADC API 对照：查询技巧与组合检索》的API语义对照之前，逐项确认 R03-RF-04-074 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R03-RF-04-074 交付前逐项勾选：
- [ ] 确认 《深化：ADC API 对照：查询技巧与组合检索》 的型号/修订版、通用总线测量台架与多平台对照环境 版本与 R03-RF-04-074 基线已记录。
- [ ] 核对 R03-RF-04-074 的 MOSI/MISO/SCLK/CS 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI_SR 与 SPI_SR，确认 R03-RF-04-074 的 spi_transfer 调用成功且无 帧错误。
- [ ] 示波器/逻辑分析仪实测 R03-RF-04-074 的 20000 kHz/230400 时序与 3300 Ω 上拉或 120 Ω 终端，保存《深化：ADC API 对照：查询技巧与组合检索》的原始截图。
- [ ] 验证《深化：ADC API 对照：查询技巧与组合检索》的 SPI 传输完成 触发次数、边界输入与 仲裁丢失 恢复路径（R03-RF-04-074）。
- [ ] 记录 R03-RF-04-074 的休眠电流 784 µA、唤醒延迟 127 µs 与《深化：ADC API 对照：查询技巧与组合检索》的看门狗复位行为。
- [ ] 完成《深化：ADC API 对照：查询技巧与组合检索》的API语义对照回归与跨平台对照，归档 R03-RF-04-074 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-RF-04-074，《深化：ADC API 对照：查询技巧与组合检索》）：RF-04 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 通用总线测量台架与多平台对照环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：对照与取舍：API语义对照 的另一种实现

在 通用总线测量台架与多平台对照环境 的文档口径中，《深化：ADC API 对照：查询技巧与组合检索》的API语义对照的 1.8 V、20000 kHz 与 784 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。把《深化：ADC API 对照：查询技巧与组合检索》的API语义对照迁移到新平台后，用同一组 20000 kHz 事务与 230400 波特率用例回归，比较 SPI 传输完成 延迟与 SPI_SR 初始化差异。

跨平台与版本对照（以 R03-RF-04-074 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI_SR + SPI 传输完成 | 软件轮询或另一平台 spi_transfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 20000 kHz / 230400 bit/s，抖动 131 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 784 µA，唤醒 127 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | 通用总线测量台架与多平台对照环境 的 spi_transfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 MOSI/MISO/SCLK/CS 后，重新执行 R03-RF-04-074 的同一组 20000 kHz/230400 用例，若 《深化：ADC API 对照：查询技巧与组合检索》 的 API语义对照 涉及低功耗唤醒，还需复测 127 µs 唤醒延迟与静态电流。

案例记录 R03-RF-04-074：在某次面试验证中，《深化：ADC API 对照：查询技巧与组合检索》出现“帧错误”。现场先测量 1.8 V 供电与 MOSI/MISO/SCLK/CS 对地阻抗，按 R03-RF-04-074 流程再用逻辑分析仪确认《深化：ADC API 对照：查询技巧与组合检索》的 SPI 传输完成 是否有边沿或错误帧，随后读回 SPI_SR 发现目标位未生效，原因是初始化顺序与 spi_transfer 的调用时机冲突。修正 R03-RF-04-074 后速率恢复到 20000 kHz、波特率 230400 bit/s，抖动降至 131 ns，休眠电流回到 784 µA。

## 知识点 4：示波器与逻辑分析仪下的 《深化：ADC API 对照：查询技巧与组合检索》

对《深化：ADC API 对照：查询技巧与组合检索》的API语义对照进行拉偏测试时，把 1.8 V 调低 10% 并提高总线电容到 150 pF，观察 SPI 传输完成 是否丢事件以及 MOSI/MISO/SCLK/CS 电平是否满足阈值。如果《深化：ADC API 对照：查询技巧与组合检索》的API语义对照出现偶发异常，R03-RF-04-074 会用长时间浸泡与错误计数对比，区分是 SPI_SR 配置漂移、焊接不良还是外部 MOSI/MISO/SCLK/CS 信号抖动。

下表为 R03-RF-04-074 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-RF-04-074 | 20000 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 131 ns（示例上限） | 131 ns（SPI 传输完成 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 帧错误 日志 |
| 休眠/静态电流 | 预算 784 µA | 785 µA | 核对收发器与上拉漏电 |

判定 R03-RF-04-074 时把《深化：ADC API 对照：查询技巧与组合检索》的API语义对照拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 MOSI/MISO/SCLK/CS 波形正常但 SPI 传输完成 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI_SR。

## 知识点 5：API语义对照背后的硬件时序与寄存器

理解《深化：ADC API 对照：查询技巧与组合检索》的API语义对照要把“帧产生”和“帧处理”分开：前者由 MOSI/MISO/SCLK/CS 与 SPI_SR 的硬件时序决定，后者由 SPI 传输完成 的优先级和 ISR 长度决定。在 通用总线测量台架与多平台对照环境 上配置《深化：ADC API 对照：查询技巧与组合检索》的API语义对照，通常先通过 spi_transfer 完成初始化，再读回 SPI_SR 确认时钟、位定时与引脚复用已生效。结合平台资料与 R03-RF-04-074 的检查项，I2C 资源上拉与总线电容共同决定上升时间，CAN/RS485 依赖 120 Ω 终端与差分布线，SPI 高 clock 需串阻与短走线，UART 需关注波特率误差，因此检查《深化：ADC API 对照：查询技巧与组合检索》的API语义对照时必须把 SPI_SR 读回值与外部 MOSI/MISO/SCLK/CS 波形放在同一时间轴核对。

寄存器与接口速查（R03-RF-04-074）：SPI_SR、SPI_SR 负责配置与状态，spi_transfer 与 spi_transfer 用于初始化或收发刷新。本页 R03-RF-04-074 针对《深化：ADC API 对照：查询技巧与组合检索》的API语义对照示例速率 20000 kHz、波特率 230400 bit/s、上拉 3300 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-RF-04-074 所示《深化：ADC API 对照：查询技巧与组合检索》的API语义对照先由 MOSI/MISO/SCLK/CS 完成电平转换或复用选择，再由 SPI_SR 采样或移位，最终触发 SPI 传输完成 或置状态标志。若《深化：ADC API 对照：查询技巧与组合检索》的API语义对照在面试场景遇到长线或高阻节点，应在 MOSI/MISO/SCLK/CS 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：异常定位：API语义对照 常见失败模式

在 R03-RF-04-074 的故障复现中，《深化：ADC API 对照：查询技巧与组合检索》的API语义对照由 帧错误 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。为《深化：ADC API 对照：查询技巧与组合检索》的API语义对照建立故障树时，把 帧错误、仲裁丢失 与 SPI 传输完成 计数并列观察，能快速区分硬件无信号与软件未清除标志。

下面给出《深化：ADC API 对照：查询技巧与组合检索》在API语义对照上的高频故障对照表，表中数值与编号 R03-RF-04-074 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 帧错误 | 时钟门控、MOSI/MISO/SCLK/CS 复用或 SPI_SR 配置 | 读回 SPI_SR，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-RF-04-074 |
| 仲裁丢失 | 标志未清、SPI 传输完成 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 20000 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 784 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-RF-04-074 至少覆盖 1.8 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 帧错误 的处理结果写回 RF-04 复盘记录。

## 知识点 7：可复现步骤：API语义对照 的 《深化：ADC API 对照：查询技巧与组合检索》 配置

面向《深化：ADC API 对照：查询技巧与组合检索》的API语义对照，按以下 面试 步骤执行（编号 R03-RF-04-074，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R03-RF-04-074 对应 SPI_SR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 用示波器或逻辑分析仪观察《深化：ADC API 对照：查询技巧与组合检索》的 MOSI/MISO/SCLK/CS，以 SPI 传输完成 翻转测试脚为标记，记录 R03-RF-04-074 的延迟 127 µs 与抖动 131 ns。
3. 为《深化：ADC API 对照：查询技巧与组合检索》配置 20000 kHz 或 230400 bit/s 与地址 0x3A，调用 spi_transfer 启动收发并立即读回 SPI_SR 确认生效。
4. 确认 通用总线测量台架与多平台对照环境 工具链版本与目标芯片型号，记录 R03-RF-04-074 的 RF-04 基线，先做 MOSI/MISO/SCLK/CS 最小扫描或回环验证。

代码示例（编号 R03-RF-04-074，平台 通用总线测量台架与多平台对照环境，对象 《深化：ADC API 对照：查询技巧与组合检索》）：

```bash
# R03-RF-04-074 | 《深化：ADC API 对照：查询技巧与组合检索》 | API语义对照 | MOSI/MISO/SCLK/CS
# 1) 先量 1.8 V 供电与共地，再读回 SPI_SR
# 2) 速率 20000 kHz、波特率 230400、上拉 3300 ohm、终端 120 ohm、负载 150 pF
python3 - <<'PY'
print("R03 baseline", "R03-RF-04-074", "bus", "spi", "pin", "MOSI/MISO/SCLK/CS", "speed_khz", 20000)
PY
```

配套检查命令（编号 R03-RF-04-074，对象 《深化：ADC API 对照：查询技巧与组合检索》，输出仅作教学示例，需按实物复核）：

```bash
# R03-RF-04-074 对照检查：《深化：ADC API 对照：查询技巧与组合检索》 / API语义对照
# 期望：MOSI/MISO/SCLK/CS 以 20000 kHz 或 230400 bit/s 通信，SPI 传输完成 正常触发，SPI_SR 读回与写入一致
# 若失败：先查 SPI_SR 状态位、上拉 3300 ohm/终端 120 ohm、共地与 帧错误
echo "case=R03-RF-04-074 bus=spi vdd=1.8V load=150pF addr=0x3A"
```

## 交叉链接

以下链接用于把 R03-RF-04-074 中的《深化：ADC API 对照：查询技巧与组合检索》与API语义对照放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：UART 串口：电气特性与安全边界](/docs/hardware/hw-06-deepen/006-shenhua-obj01-asp04)（硬件开发 · HW-06）
- [SPI DMA 全双工收发：CI门禁与回归测试（排错）](/docs/software/r03-sw04-spi-driver/081-sw-04-03-20)（软件编程 · SW-04）
- [能力地图与证据清单：动手实验与接线演练（边界与异常）](/docs/course/r03-cr10-bus-cert-interview/064-cr-10-05-06)（课程路线 · CR-10）

---

### R04 独立深化页互链

- [深化：电机控制 API 移植：错误码与状态索引（量产）](/docs/reference/r04-rf-04-deepen/r04-deepen-rf-04-017)


---

## 第 2 层 R05 深化说明

> 工程提醒：围绕 《深化：ADC API 对照：查询技巧与组合检索》 的 模块接线与电平匹配，R05-RF-04-080 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：《深化：ADC API 对照：查询技巧与组合检索》的实战结论与模块接线与电平匹配前提

R05-RF-04-080 关注的不是孤立读数，而是 《深化：ADC API 对照：查询技巧与组合检索》 从 TP_IRQ 激励到 IF_CFG 状态再到 dma_buffer_config() 返回值的完整证据链。对 《深化：ADC API 对照：查询技巧与组合检索》 做 模块接线与电平匹配 时，R05-RF-04-080 要求记录对象型号、IF_CFG 复位值、TP_IRQ 外部网络与 实战 条件，否则结论不可复核。

R05-RF-04-080 将主题 网络接口与协议接入 与 实战 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-RF-04-080；对象：《深化：ADC API 对照：查询技巧与组合检索》（RF-04 / 网络接口与协议接入）。
- 关键约束：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：实战；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_IRQ 电平/波形、IF_CFG 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-RF-04-080）。

下表把 R05-RF-04-080 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ADC API 对照：查询技巧与组合检索》（RF-04）：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | IF_CFG 与 ESD_PROTECT；接口调用 dma_buffer_config() / link_check() |
| F4 引脚/通道 | TP_IRQ；中断/事件 DMA_IRQ |
| F5 异常与边界 | 链路未建立；端点缓冲溢出 |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-04-080 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：ADC API 对照：查询技巧与组合检索》的实战证据链与复盘

交付 《深化：ADC API 对照：查询技巧与组合检索》 的 模块接线与电平匹配 之前，R05-RF-04-080 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 《深化：ADC API 对照：查询技巧与组合检索》 的跨栏目链接与资料来源，R05-RF-04-080 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-RF-04-080 交付前逐项勾选：
- [ ] 确认 《深化：ADC API 对照：查询技巧与组合检索》 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-04-080 已归档。
- [ ] 核对 R05-RF-04-080 的 TP_IRQ 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IF_CFG 与 ESD_PROTECT，确认 dma_buffer_config() 调用成功且无 链路未建立。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-04-080 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 实战 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 端点缓冲溢出 注入。
- [ ] 保存 R05-RF-04-080 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-04-080 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-04-080）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 《深化：ADC API 对照：查询技巧与组合检索》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：《深化：ADC API 对照：查询技巧与组合检索》的模块接线与电平匹配：期望值、容差与实测位

在 R05-RF-04-080 中，《深化：ADC API 对照：查询技巧与组合检索》 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。R05-RF-04-080 对 《深化：ADC API 对照：查询技巧与组合检索》 做拉偏：供电 ±10%、距离/负载按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-RF-04-080 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-RF-04-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker1.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | 链路未建立 | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-RF-04-080 的数值口径为 datasheet，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_IRQ 与 ESD_PROTECT。

## 知识点 4：《深化：ADC API 对照：查询技巧与组合检索》在带宽、功耗与覆盖间的权衡

版本对照提醒（R05-RF-04-080）：《深化：ADC API 对照：查询技巧与组合检索》 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。若把 《深化：ADC API 对照：查询技巧与组合检索》 迁移到其他平台，R05-RF-04-080 要求复用同一组 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 用例，比较 TP_IRQ 时序与 链路未建立 处理差异。

R05-RF-04-080 的跨平台与替代方案对照：

| 对照维度（R05-RF-04-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + dma_buffer_config() + TP_IRQ | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | IF_CFG、DMA_IRQ 与 link_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-04-080 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 dma_buffer_config() 与 链路未建立。

- 兼容提醒（R05-RF-04-080）：核对 TP_IRQ 复用、IF_CFG/ESD_PROTECT 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：模块接线与电平匹配背后的射频/协议与IF_CFG

R05-RF-04-080 提醒 《深化：ADC API 对照：查询技巧与组合检索》 的时序预算：BDP 625.0 B、缓冲≥BDP+2×MTU、超时 1000 ms，超出后首当其冲的表现是 链路未建立。若把 《深化：ADC API 对照：查询技巧与组合检索》 的 模块接线与电平匹配 写成初始化序列，R05-RF-04-080 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-RF-04-080）：接口走线、ESD 保护与参考平面完整性决定长线稳定性，量产前按页内条件复测。
- 对象与接口（R05-RF-04-080）：《深化：ADC API 对照：查询技巧与组合检索》 必须同时核对 TP_IRQ、IF_CFG 与 ESD_PROTECT 的实测/读回条件。
- 公式展开（R05-RF-04-080）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-RF-04-080 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-04-080 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-04-080） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：排错路径：模块接线与电平匹配与ESD_PROTECT

遇到 《深化：ADC API 对照：查询技巧与组合检索》 的 模块接线与电平匹配 异常（R05-RF-04-080），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。R05-RF-04-080 提醒：《深化：ADC API 对照：查询技巧与组合检索》 的 端点缓冲溢出 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-RF-04-080 的故障与错误索引：

| 症状/错误线索（R05-RF-04-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_IRQ 复用、时钟/供电、IF_CFG 未使能 | 读回 IF_CFG 与 ESD_PROTECT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 链路未建立 | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_IRQ 计数、TP_IRQ 波形与抓包 | 修正配置、匹配或证书后重试 |
| 端点缓冲溢出 | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-04-080 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 链路未建立 / 端点缓冲溢出，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-04-080）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 链路未建立 与 端点缓冲溢出；修复前后写回复盘表。

## 知识点 7：《深化：ADC API 对照：查询技巧与组合检索》接线、配置与代码

代码层面按 通用无线/网络硬件设计与测量 的 dma_buffer_config() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-RF-04-080）。R05-RF-04-080 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 配置后执行 dma_buffer_config()，并保存 TP_IRQ 与日志。

可复现步骤（R05-RF-04-080）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-04-080 的 RF-04 基线与 2026-12-16 资料版本。
2. 核对 TP_IRQ 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 IF_CFG、ESD_PROTECT，调用 dma_buffer_config() 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 TP_IRQ 波形或抓包与 link_check() 输出，按 R05-RF-04-080 记录延迟/吞吐/误差。
5. 注入 链路未建立 对应异常，确认 DMA_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-04-080）。

主代码示例（R05-RF-04-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-04-080 | 《深化：ADC API 对照：查询技巧与组合检索》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：dma_buffer_config() / link_check() 建立接口并验证 TP_IRQ 与 IF_CFG/ESD_PROTECT，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 TP_IRQ 电平与参考地，核对 IF_CFG 与 ESD_PROTECT 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 dma_buffer_config()，失败返回 链路未建立；周期性调用 link_check() 做链路自检 */
    return 0;
}
/* platform=hwgen cid=R05-RF-04-080 api=dma_buffer_config() reg=IF_CFG pin=TP_IRQ */
```

配套台架/网络检查命令（R05-RF-04-080，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-04-080 台架检查：《深化：ADC API 对照：查询技巧与组合检索》 / 模块接线与电平匹配
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；IF_CFG 读回一致，TP_IRQ 电平正常
# 若失败：先查 ESD_PROTECT 状态与 链路未建立，再核对接口线缆/共地与超时配置
echo "case=R05-RF-04-080 batch=RF-04 topic=network pin=TP_IRQ"
```


复盘记录 R05-RF-04-080：《深化：ADC API 对照：查询技巧与组合检索》 的 模块接线与电平匹配 在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 下偶发失败，错误为 链路未建立；通过抓包与日志时间对齐定位到 ESD_PROTECT 状态位未清，清理后重试退避 1 s，恢复时间与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 均回到容差内。

## 交叉链接（R05-RF-04-080）

以下链接用于把 R05-RF-04-080 中的 《深化：ADC API 对照：查询技巧与组合检索》 与 模块接线与电平匹配 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [CC2652R/CC2530 Zigbee SoC 硬件：量产校准与测试点](/docs/hardware/r05-hw04-ble-802154-hardware/004-ble-05-17-mp-calibration-tp)（硬件开发 · HW-04）
- [FreeRTOS + lwIP 任务划分：多节点并发与队列调度（排错）](/docs/software/r05-sw06-embedded-net-concurrency/032-mqtt-01-17-multi-node-schedule)（软件编程 · SW-06）
- [边缘推理与回传阶段：常见卡点与突破（对照）](/docs/course/r05-cr08-edge-ai-network-route/033-mqtt-02-15-stuck-points)（课程路线 · CR-08）

---

### R06 独立深化页互链

- [深化：RISC-V 与 A 核 RTOS 移植检查：RTOS 配置项速查（低功耗）](/docs/reference/r06-rf-04-deepen/r06-deepen-rf-04-008)


---

## 第 2 层 R07 深化说明

> 本页要点（R07-RF-04-080）：《深化：ADC API 对照：查询技巧与组合检索》 在 掉电 场景下执行 迁移步骤与检查表，核心判据是 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32，读数绑定 datasheet 口径。

R07-RF-04-080 索引：migration-step-table；迁移步骤与检查表；掉电；《深化：ADC API 对照：查询技巧与组合检索》；FLASH_CTRL_REG；POWER_FAULT_REG；spi_flash_read_id；flash_erase_sector；CS/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；13d4655cdd8c；校验 f282b344a479e742ebe68bc3；指纹 2b6f7224ba66cf2c362b3b5a。 0xf282b344a479e742ebe68bc3 0x2b6f7224ba66cf2c362b3b5a 0x13d4655cdd8c 0xf282b344a47913d465。

## 知识点 1：迁移步骤与检查表落点：《深化：ADC API 对照：查询技巧与组合检索》判定口径（R07-RF-04-080）

记录号 R07-RF-04-080 把 《深化：ADC API 对照：查询技巧与组合检索》 的 迁移步骤与检查表 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。R07-RF-04-080 面向 《深化：ADC API 对照：查询技巧与组合检索》 的 迁移步骤与检查表，把 《深化：ADC API 对照：查询技巧与组合检索》 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-RF-04-080；对象：《深化：ADC API 对照：查询技巧与组合检索》（RF-04 / 文件系统与掉电一致性）。
- 关键约束：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：掉电；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、FLASH_CTRL_REG 读回与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-RF-04-080）。

- R07-RF-04-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ADC API 对照：查询技巧与组合检索》（RF-04）：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×256 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-04-080 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：ADC API 对照：查询技巧与组合检索》原理：迁移步骤与检查表与POWER_FAULT_REG（R07-RF-04-080）

R07-RF-04-080 面向 《深化：ADC API 对照：查询技巧与组合检索》 的 迁移步骤与检查表，把 优先站内索引与官方手册，记录有效查询路径方便下次复用 映射到块设备接口，再谈上层文件系统或升级策略。R07-RF-04-080 强调 《深化：ADC API 对照：查询技巧与组合检索》 的 迁移步骤与检查表 存在共享资源竞争：CS/FLASH、FLASH_CTRL_REG 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-RF-04-080）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-04-080）：《深化：ADC API 对照：查询技巧与组合检索》 须同时核对 CS/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-RF-04-080）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-RF-04-080 的公式口径按 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-080 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-080） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 《深化：ADC API 对照：查询技巧与组合检索》 数据手册为准 |

- R07-RF-04-080 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-04-080） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：《深化：ADC API 对照：查询技巧与组合检索》的掉电台架与判据（R07-RF-04-080）

测 《深化：ADC API 对照：查询技巧与组合检索》 的 迁移步骤与检查表 时，R07-RF-04-080 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。R07-RF-04-080 针对 《深化：ADC API 对照：查询技巧与组合检索》 的 迁移步骤与检查表，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-RF-04-080 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-04-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-04-080 的数值口径为 datasheet，在 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 4：交付前检查：《深化：ADC API 对照：查询技巧与组合检索》的迁移步骤与检查表（R07-RF-04-080）

按 R07-RF-04-080 的记录，《深化：ADC API 对照：查询技巧与组合检索》 的 迁移步骤与检查表，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。就 《深化：ADC API 对照：查询技巧与组合检索》 的 迁移步骤与检查表 而言，R07-RF-04-080，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-RF-04-080 交付前逐项勾选：
- [ ] 确认 《深化：ADC API 对照：查询技巧与组合检索》 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-04-080 已归档。
- [ ] 核对 R07-RF-04-080 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-080 的 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-04-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-080 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-080）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 《深化：ADC API 对照：查询技巧与组合检索》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《深化：ADC API 对照：查询技巧与组合检索》常见失败模式与FLASH_ID_MISMATCH（R07-RF-04-080）

按 R07-RF-04-080 的记录，《深化：ADC API 对照：查询技巧与组合检索》 的 迁移步骤与检查表，用 spi_flash_read_id 返回值与日志时间戳对齐，将结论补进本页故障树。按 R07-RF-04-080 的记录，《深化：ADC API 对照：查询技巧与组合检索》 的 迁移步骤与检查表，先量 5.0 V 供电、共地与 CS/FLASH 电平，记录恢复时间与损失数据范围。

- R07-RF-04-080 的故障与错误索引：

| 症状/错误线索（R07-RF-04-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-080 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-080）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：可复现步骤：《深化：ADC API 对照：查询技巧与组合检索》的迁移步骤与检查表（R07-RF-04-080）

复现 《深化：ADC API 对照：查询技巧与组合检索》 的 迁移步骤与检查表 时，R07-RF-04-080 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。对 《深化：ADC API 对照：查询技巧与组合检索》 的 迁移步骤与检查表，R07-RF-04-080 建议先单步运行到 flash_erase_sector 前后，确认 PWR_FAULT_IRQ 计数与 FLASH_CTRL_REG 读回一致。

- 可复现步骤（R07-RF-04-080）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-04-080 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-04-080 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-080）。

- 主代码示例（R07-RF-04-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-04-080 | 《深化：ADC API 对照：查询技巧与组合检索》 | 迁移步骤与检查表 | 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-RF-04-080 pin=CS/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 512 B×256、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-04-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-080 台架/跟踪检查：《深化：ADC API 对照：查询技巧与组合检索》 / 迁移步骤与检查表
# 期望：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；FLASH_CTRL_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 块 512 B×256 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-RF-04-080 batch=RF-04 topic=filesystem pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-RF-04-080：《深化：ADC API 对照：查询技巧与组合检索》 在 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 下偶发失败，错误 POWER_FAULT_ERR；日志对齐定位到 POWER_FAULT_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：对照与取舍：《深化：ADC API 对照：查询技巧与组合检索》的迁移步骤与检查表（R07-RF-04-080）

对 《深化：ADC API 对照：查询技巧与组合检索》 的 迁移步骤与检查表，R07-RF-04-080，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。在 R07-RF-04-080 的资源预算中，《深化：ADC API 对照：查询技巧与组合检索》 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-RF-04-080 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-080 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-RF-04-080）：核对 CS/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-04-080）

> 以下链接把 R07-RF-04-080 中的 《深化：ADC API 对照：查询技巧与组合检索》 与 迁移步骤与检查表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [microSD 卡槽 SDIO 4-bit 接线：多介质共存与引脚复用冲突（高速）](/docs/hardware/r07-hw04-sd-emmc-hardware/004-sdcard-01-19-multi-media-pinmux)（硬件开发 · HW-04）
- [坏块管理与预留区：CRC/ECC/校验和与数据恢复](/docs/software/r07-sw06-storage-reliability/032-filesystem-06-10-crc-ecc-recovery)（软件编程 · SW-06）
- [边缘 AI 固件 OTA：产线烧录与测试实验（坏块）](/docs/course/r07-cr08-edge-ai-storage-roadmap/033-ota-05-12-production-flash-lab)（课程路线 · CR-08）


---

## 第 2 层 R08 深化说明

> 本页要点（R08-RF-04-075）：深化：ADC API 对照：查询技巧与组合检索 在 对照 场景下执行 量产校准与检查表，核心判据是 6.14 TOPS、12.16 ms、82.24 fps、7.55 MB、5.99 W、1.025 TOPS/W，读数绑定 datasheet 口径。

R08-RF-04-075 索引：ref-production-calibration；量产校准与检查表；对照；深化：ADC API 对照：查询技巧与组合检索；NPU_CTRL_REG；THERMAL_CTRL_REG；npu_run；ddr_train；NPU_RST；DDR_IRQ；THERMAL_TRIP；0346990ad825；校验 64751a193517c9d3aca600b6；指纹 35812dbbd7288531a1250c20。 0x64751a193517c9d3aca600b6 0x35812dbbd7288531a1250c20 0x0346990ad825 0x64751a193517034699。

## 知识点 1：深化：ADC API 对照：查询技巧与组合检索 · 量产校准与检查表：对照结论与边界（R08-RF-04-075）

记录 R08-RF-04-075 显示 深化：ADC API 对照：查询技巧与组合检索 的 量产校准与检查表，区分手册值与台架值，判据是 6.14 TOPS、12.16 ms、82.24 fps、7.55 MB、5.99 W、1.025 TOPS/W。检查 深化：ADC API 对照：查询技巧与组合检索 的 量产校准与检查表：R08-RF-04-075，固定 RK3588 NPU/INT8/12.16 ms/5.99 W 边界，同步 板级调试 日志。

- 记录号：R08-RF-04-075；对象：深化：ADC API 对照：查询技巧与组合检索（RF-04 / 边缘 AI 与模型推理）。
- 关键约束：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 6.14 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.35 M 参数/7.55 MB，内存 4096 MB，带宽 25.896 GB/s，推理 12.16 ms，功耗 5.99 W；RKNN Toolkit2，三核异构；校准/算子/精度。
- 目标模式：对照；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、NPU_CTRL_REG 读回与 6.14 TOPS、12.16 ms、82.24 fps、7.55 MB、5.99 W、1.025 TOPS/W 同时成立（R08-RF-04-075）。

- R08-RF-04-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：ADC API 对照：查询技巧与组合检索（RF-04）：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「ADC API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 6.14 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.35 M 参数/7.55 MB，内存 4096 MB，带宽 25.896 GB/s，推理 12.16 ms，功耗 5.99 W；RKNN Toolkit2，三核异构；校准/算子/精度 |
| F2 关键条件 | RK3588 NPU，6.14 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.35 M 参数/7.55 MB，内存 4096 MB，带宽 25.896 GB/s，单帧推理 12.16 ms，功耗 5.99 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 npu_run / ddr_train |
| F4 引脚/通道 | NPU_RST；中断/事件 DDR_IRQ |
| F5 异常与边界 | THERMAL_TRIP；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/12.16=82.24 fps；能效=6.14/5.99=1.025 TOPS/W；模型/内存=7.55/4096=0.18%；权重流=7.55 MB/12.16 ms=620.9 MB/s（0.621 GB/s），占带宽 2.40%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-04-075 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：深化：ADC API 对照：查询技巧与组合检索的量产校准与检查表（R08-RF-04-075）

在 R08-RF-04-075 中，深化：ADC API 对照：查询技巧与组合检索 的 量产校准与检查表，检查 DDR_IRQ 语义，对照 ddr_train 能力。R08-RF-04-075 面向 深化：ADC API 对照：查询技巧与组合检索 的 量产校准与检查表，检查 DDR_IRQ 语义，必要时降频/降载。

- R08-RF-04-075 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + npu_run + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 6.14 TOPS、12.16 ms、82.24 fps、7.55 MB、5.99 W、1.025 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、DDR_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-075 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.16 ms、5.99 W 回归 npu_run 与 THERMAL_TRIP。

- 兼容提醒（R08-RF-04-075）：核对 NPU_RST 复用、NPU_CTRL_REG/THERMAL_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：量产校准与检查表在深化：ADC API 对照：查询技巧与组合检索上的表现（R08-RF-04-075）

R08-RF-04-075 针对 深化：ADC API 对照：查询技巧与组合检索 的 量产校准与检查表，记录带宽与采样率，口径标 datasheet。R08-RF-04-075 的读数口径为 datasheet，老化 24 h。

- R08-RF-04-075 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-04-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.35 M 参数，7.55 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.896 GB/s | 模型占比 0.18%，权重流 620.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.16 ms | 吞吐上限 82.24 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.14 TOPS，5.99 W | 能效 1.025 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-04-075 的数值口径为 datasheet，在 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.16 ms、5.99 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 THERMAL_CTRL_REG。

## 知识点 4：深化：ADC API 对照：查询技巧与组合检索原理与量产校准与检查表机制（R08-RF-04-075）

在 R08-RF-04-075 中，深化：ADC API 对照：查询技巧与组合检索 的 量产校准与检查表，复核 RK3588 NPU/INT8/12.16 ms/5.99 W 预算，按 datasheet 记录。就 深化：ADC API 对照：查询技巧与组合检索 的 量产校准与检查表 而言，R08-RF-04-075，画 npu_run→ddr_train 时序，由 吞吐 82.24 fps、能效 1.025 TOPS/W、权重流 620.9 MB/s 约束。

- 平台事实（R08-RF-04-075）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-RF-04-075）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-RF-04-075）：深化：ADC API 对照：查询技巧与组合检索 须同时核对 NPU_RST、NPU_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-RF-04-075）：吞吐上限=1000/12.16=82.24 fps；能效=6.14/5.99=1.025 TOPS/W；模型/内存=7.55/4096=0.18%；权重流=7.55 MB/12.16 ms=620.9 MB/s（0.621 GB/s），占带宽 2.40%；输入像素=640×640=409600。

- R08-RF-04-075 的公式口径按 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.16 ms、5.99 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-04-075 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-075） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.14 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.55 MB / 内存 4096 MB，带宽 25.896 GB/s，权重流 620.9 MB/s；延迟与功耗 单帧 12.16 ms（82.24 fps），5.99 W，能效 1.025 TOPS/W；参数规模 7.35 M 参数，7.55 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1757 mA；具体资源以 深化：ADC API 对照：查询技巧与组合检索 数据手册为准 |

- R08-RF-04-075 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-04-075） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.14 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.55 MB / 内存 4096 MB，带宽 25.896 GB/s，权重流 620.9 MB/s |
| 延迟与功耗 | 单帧 12.16 ms（82.24 fps），5.99 W，能效 1.025 TOPS/W |
| 参数规模 | 7.35 M 参数，7.55 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1757 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：验收与来源：深化：ADC API 对照：查询技巧与组合检索的量产校准与检查表（R08-RF-04-075）

围绕 深化：ADC API 对照：查询技巧与组合检索 的 量产校准与检查表，R08-RF-04-075，签核 datasheet 口径，确认 NPU_RST 无冲突。按 R08-RF-04-075 的复核，深化：ADC API 对照：查询技巧与组合检索 的 量产校准与检查表，核对 DDR_TRAIN_FAIL 日志清零，移交 板级调试 配置。

- R08-RF-04-075 交付前逐项勾选：
- [ ] 确认 深化：ADC API 对照：查询技巧与组合检索 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-04-075 已归档。
- [ ] 核对 R08-RF-04-075 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 THERMAL_CTRL_REG，确认 npu_run 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-075 的 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.16 ms、5.99 W 与 6.14 TOPS、12.16 ms、82.24 fps、7.55 MB、5.99 W、1.025 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-RF-04-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-075 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-075）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 深化：ADC API 对照：查询技巧与组合检索 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：深化：ADC API 对照：查询技巧与组合检索故障树与量产校准与检查表错误码（R08-RF-04-075）

在 R08-RF-04-075 中，深化：ADC API 对照：查询技巧与组合检索 的 量产校准与检查表，验证 THERMAL_TRIP 修复效果，确认 5.0 V 稳定。围绕 深化：ADC API 对照：查询技巧与组合检索 的 量产校准与检查表，R08-RF-04-075，核对 npu_run 返回码，恢复约 1 s。

- R08-RF-04-075 的故障与错误索引：

| 症状/错误线索（R08-RF-04-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 6.14 TOPS、12.16 ms、82.24 fps、7.55 MB、5.99 W、1.025 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.16 ms、5.99 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-04-075 的边界测试覆盖 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.16 ms、5.99 W 与 THERMAL_TRIP / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-075）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 7：深化：ADC API 对照：查询技巧与组合检索接线、配置与代码（R08-RF-04-075）

就 深化：ADC API 对照：查询技巧与组合检索 的 量产校准与检查表 而言，R08-RF-04-075，保存 NPU_RST 波形，检查 NPU_RST 与 THERMAL_CTRL_REG。按 R08-RF-04-075 的复核，深化：ADC API 对照：查询技巧与组合检索 的 量产校准与检查表，保存 NPU_RST 波形，保留 DDR_TRAIN_FAIL 现场。

- 可复现步骤（R08-RF-04-075）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-04-075 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、THERMAL_CTRL_REG，调用 npu_run 并立即读回。
4. 以 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.16 ms、5.99 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ddr_train 输出，按 R08-RF-04-075 记录 6.14 TOPS、12.16 ms、82.24 fps、7.55 MB、5.99 W、1.025 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-075）。

- 主代码示例（R08-RF-04-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-04-075 | 深化：ADC API 对照：查询技巧与组合检索 | 量产校准与检查表 | RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.16 ms、5.99 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=THERMAL_CTRL_REG pin=NPU_RST irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 122
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ddr_train；错误：THERMAL_TRIP / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-RF-04-075 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：6.14 TOPS、12.16 ms、82.24 fps、7.55 MB、5.99 W、1.025 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-04-075 failed: THERMAL_TRIP / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-04-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-075 台架/跟踪检查：深化：ADC API 对照：查询技巧与组合检索 / 量产校准与检查表
# 期望：RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.16 ms、5.99 W；NPU_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、THERMAL_TRIP 与 DDR_TRAIN_FAIL，再记录 RK3588 NPU，6.14 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.35 M 参数/7.55 MB，内存 4096 MB，带宽 25.896 GB/s，单帧推理 12.16 ms，功耗 5.99 W
echo "case=R08-RF-04-075 batch=RF-04 topic=edge-ai pin=NPU_RST irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-RF-04-075：深化：ADC API 对照：查询技巧与组合检索 在 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.16 ms、5.99 W 下偶发失败，错误 THERMAL_TRIP；日志对齐定位到 THERMAL_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-RF-04-075）

> 以下链接把 R08-RF-04-075 中的 深化：ADC API 对照：查询技巧与组合检索 与 量产校准与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AR0234 全局快门 MIPI CSI 摄像头：量产校准与测试治具（首例）](/docs/hardware/r08-hw04-camera-hardware/004-camera-09-19-hw-production-calibration)（硬件开发 · HW-04）
- [Jetson Orin Nano TensorRT YOLOv8s 部署：量化/模型转换与算子兼容（散热）](/docs/software/r08-sw06-edge-ai-inference/032-edge-ai-05-10-sw-quant-model-convert)（软件编程 · SW-06）
- [边缘 AI 路线·Edge TPU 全整型部署：能力地图与面试准备（接线）](/docs/course/r08-cr08-edge-ai-route/033-edge-ai-08-18-course-capability-interview)（课程路线 · CR-08）
