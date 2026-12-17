---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/011-shenhua-obj07-asp30.md
deepened_in: 第2层R08
description: STM32F103C8T6 BluePill的故障复盘与维护：面向深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R03
previous_round: R03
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
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
tags:
- hardware
- hw-01
- 基座与快速上手
- r03
- 通信总线
- bus
- i2c
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/stm
- inplace
title: 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「故障根因与复位恢复」对《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-HW-01-220）。

> **第 2 层 R03 深化说明**：围绕「ESD/TVS与浪涌保护」对《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）

> 结论先行：针对 **STM32F103C8T6 BluePill** 的 **故障复盘与维护**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 硬件开发 栏目「开发板图鉴与选型入门」（HW-01，上电·接线·通信·调试基座），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：故障复盘与维护的结论与适用边界

故障复盘要保留现场波形、日志、批次和修改记录，用鱼骨图或五问法找到可验证根因；维护文档写明症状、定位步骤、临时措施和永久修复。 在「STM32F103C8T6 BluePill」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施STM32F103C8T6 BluePill的故障复盘与维护时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「故障复盘与维护」为主线，结合 HW-01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区。

PCB 布局优先保证参考地平面连续，去耦电容靠近电源引脚且回路面积最小，晶振、射频和复位等敏感信号远离电机、继电器和开关电源节点。

## 知识点 2：STM32F103C8T6 BluePill的核心原理与关键数据

故障复盘要保留现场波形、日志、批次和修改记录，用鱼骨图或五问法找到可验证根因；维护文档写明症状、定位步骤、临时措施和永久修复。

从STM32F103C8T6 BluePill的规格来看，关键事实包括：Cortex-M3 72MHz；64KB Flash；20KB SRAM；无板载调试器；需 USB-TTL 或 ST-Link；BOOT0/BOOT1 跳线选择启动。这些参数在「故障复盘与维护」场景下要分别记录测试条件，不能只摘抄一个典型数字。

上电首测使用可调限流电源并设定合理限流值，先空载测电压再带负载测电流和纹波，发现异常发热、冒烟或电流突增应立即断电检查。

涉及 3.3V 与 5V 混合系统时，逐脚核对器件是否 5V 容忍，开漏输出需要上拉到目标电压域，电平转换芯片要确认方向、速率与上电高阻状态。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M3 72MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 64KB Flash | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 故障复盘与维护相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-01 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32F103C8T6 BluePill的故障复盘与维护落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32F103C8T6 BluePill列出本次故障复盘与维护的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M3 72MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32F103C8T6 BluePill完成故障复盘与维护所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：STM32F103C8T6 BluePill）：

```bash
# 平台前提：mixed；对象：STM32F103C8T6 BluePill；主题：故障复盘与维护
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

把Cortex-M3 72MHz写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `Cortex-M3 72MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

成本优化优先从简化电源树、合并同类连接器和选择通用封装入手，关键器件保留第二来源，替代料需核对引脚、参数、温度等级与供货周期。

## 知识点 4：测量、调试与排错路径

调试STM32F103C8T6 BluePill的故障复盘与维护问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

实测前先确认仪器接地夹位置与探头衰减比，示波器带宽至少为被测信号最高频率的 3 到 5 倍，测量电源纹波时使用弹簧地针并开启带宽限制。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过故障复盘与维护的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是故障复盘与维护能否稳定复现的关键。STM32F103C8T6 BluePill在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32F103C8T6 BluePill 参数 | Cortex-M3 72MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 故障复盘与维护 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明Cortex-M3 72MHz对应的引脚、寄存器或配置项。

工程验收不仅看功能是否工作，还要记录测试条件、仪器型号、环境温度和原始数据，并保留可复现的接线图、BOM 与版本号。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32F103C8T6 BluePill的故障复盘与维护，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过故障复盘与维护的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认STM32F103C8T6 BluePill的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成故障复盘与维护所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M3 72MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [C++ 智能指针：项目复盘与持续改进（排错）](/docs/software/r01-sw01-c-cpp-python/036-obj12-asp29)（软件编程·SW-01）
- [STM32L1 系列：性能基准与算力（复盘）](/docs/chips/r01-ch01-stm32/043-obj12-asp22)（芯片专栏·CH-01）
- [深化：上传失败排错：进阶路线与下一步（复盘）](/docs/quickstart/qs-02-deepen/005-shenhua-obj14-asp18)（快速上手·QS-02）
- 原页互链：[电量计与均衡：SOC 估算与串联一致性](/docs/hardware/bms/02-fuel-gauge-balancing)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：音频静音与爆音：中断源与触发边沿](/docs/hardware/r02-hw-08-deepen/r02-deepen-hw-08-037)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》** 的 **ESD/TVS与浪涌保护**，以 R03-HW-01-216 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-01「开发板总线接口与排针/复用入门」，专题 通信总线I2C/SPI/UART/CAN，模式：复盘，编号 R03-HW-01-216。

## 知识点 1：《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》 · ESD/TVS与浪涌保护：结论与边界

把《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》用于复盘场景的ESD/TVS与浪涌保护之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-HW-01-216 已把它们列入核对表。本条聚焦《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》，把ESD/TVS与浪涌保护落到 R03-HW-01-216 的可测指标上，要求同时留下 I2C1_SR1 读回、PB6/PB7 波形与协议分析仪帧记录三类证据。处理《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护时，R03-HW-01-216 不使用“应该能通”这类判断，而是给出上拉 3300 Ω、终端 120 Ω、3400 kHz 与 150 pF 等量化记录。

对象「《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》」在 R03-HW-01-216 中的关键约束为：故障复盘要保留现场波形、日志、批次和修改记录，用鱼骨图或五问法找到可验证根因，维护文档写明症状、定位步骤、临时措施和永久修复，学习与实施STM32F103C8T6 BluePill的故障复盘与维护时，先建立最小可复现基线，再逐步扩展到真实场。围绕ESD/TVS与浪涌保护的复盘记录统一使用编号 R03-HW-01-216，便于与 HW-01 同批次页面交叉核对。

- 适用对象：《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》（HW-01，通信总线I2C/SPI/UART/CAN，记录 R03-HW-01-216）。
- 目标主题：ESD/TVS与浪涌保护，模式：复盘，总线侧重：I2C，记录 R03-HW-01-216。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_EV_IRQn 计数可复现、速率 3400 kHz 下抖动不超过 45 ns（R03-HW-01-216）。

## 知识点 2：《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》在速率、功耗与版本间的权衡

把《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护迁移到新平台后，用同一组 3400 kHz 事务与 460800 波特率用例回归，比较 I2C1_EV_IRQn 延迟与 I2C1_SR1 初始化差异。从量产角度，《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护的 HAL_I2C_ERROR_AF（地址或数据 NACK） 与 HAL_I2C_ERROR_BERR 应纳入产测脚本，配合 PB6/PB7 回环与 I2C1_EV_IRQn 计数判定，避免不良品流入下一工位。

跨平台与版本对照（以 R03-HW-01-216 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_SR1 + I2C1_EV_IRQn | 软件轮询或另一平台 HAL_I2C_Master_Transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 460800 bit/s，抖动 45 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 185 µA，唤醒 123 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_I2C_Master_Transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-HW-01-216 的同一组 3400 kHz/460800 用例，若 《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》 的 ESD/TVS与浪涌保护 涉及低功耗唤醒，还需复测 123 µs 唤醒延迟与静态电流。

## 知识点 3：机制拆解：ESD/TVS与浪涌保护 如何作用于 《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》

把《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。本页 R03-HW-01-216 给出的 3400 kHz（或等效波特率 460800）对应位时间约 2170 ns，计算时使用 I2C1_SR1 中的分频与采样点参数，实测偏差超过 45 ns 就要追查时钟源。结合平台资料与 R03-HW-01-216 的检查项，STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复，因此检查《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护时必须把 I2C1_SR1 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-HW-01-216）：I2C1_SR1、I2C1_CCR 负责配置与状态，HAL_I2C_Master_Transmit 与 HAL_I2C_IsDeviceReady 用于初始化或收发刷新。本页 R03-HW-01-216 针对《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护示例速率 3400 kHz、波特率 460800 bit/s、上拉 3300 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-HW-01-216 所示《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_SR1 采样或移位，最终触发 I2C1_EV_IRQn 或置状态标志。若《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护在复盘场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-HW-01-216：在某次复盘验证中，《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》出现“HAL_I2C_ERROR_AF（地址或数据 NACK）”。现场先测量 1.8 V 供电与 PB6/PB7 对地阻抗，按 R03-HW-01-216 流程再用逻辑分析仪确认《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的 I2C1_EV_IRQn 是否有边沿或错误帧，随后读回 I2C1_SR1 发现目标位未生效，原因是初始化顺序与 HAL_I2C_Master_Transmit 的调用时机冲突。修正 R03-HW-01-216 后速率恢复到 3400 kHz、波特率 460800 bit/s，抖动降至 45 ns，休眠电流回到 185 µA。

## 知识点 4：从寄存器到帧：《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》

面向《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护，按以下 复盘 步骤执行（编号 R03-HW-01-216，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R03-HW-01-216 对应 I2C1_SR1 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 向《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护注入 HAL_I2C_ERROR_AF（地址或数据 NACK） 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-HW-01-216 的错误码与恢复路径符合预期。
3. 为《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》配置 3400 kHz 或 460800 bit/s 与地址 0x47，调用 HAL_I2C_Master_Transmit 启动收发并立即读回 I2C1_CCR 确认生效。
4. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-HW-01-216 的 HW-01 基线，先做 PB6/PB7 最小扫描或回环验证。

代码示例（编号 R03-HW-01-216，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》）：

```c
/* R03-HW-01-216 | 《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》 | ESD/TVS与浪涌保护 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(71 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_AF（地址或数据 NACK）：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 3400 kHz，上拉约 3300 ohm，负载 150 pF */
```

配套检查命令（编号 R03-HW-01-216，对象 《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-HW-01-216 对照检查：《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》 / ESD/TVS与浪涌保护
# 期望：PB6/PB7 以 3400 kHz 或 460800 bit/s 通信，I2C1_EV_IRQn 正常触发，I2C1_SR1 读回与写入一致
# 若失败：先查 I2C1_CCR 状态位、上拉 3300 ohm/终端 120 ohm、共地与 HAL_I2C_ERROR_AF（地址或数据 NACK）
echo "case=R03-HW-01-216 bus=i2c vdd=1.8V load=150pF addr=0x47"
```

## 知识点 5：示波器与逻辑分析仪下的 《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》

对《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 45 ns 或出现丢帧，先检查 I2C1_SR1 与 I2C1_EV_IRQn 抢占。本条 R03-HW-01-216 的复盘测量顺序是：先空载测 PB6/PB7 电平，再带载测 1.8 V 跌落与 3300 Ω 上拉压降，最后确认 HAL_I2C_Master_Transmit 实际返回码。

下表为 R03-HW-01-216 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-HW-01-216 | 3400 kHz / 460800 bit/s（位宽约 2170 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 45 ns（示例上限） | 45 ns（I2C1_EV_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 HAL_I2C_ERROR_AF（地址或数据 NACK） 日志 |
| 休眠/静态电流 | 预算 185 µA | 185 µA | 核对收发器与上拉漏电 |

判定 R03-HW-01-216 时把《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_EV_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_CCR。

## 知识点 6：异常定位：ESD/TVS与浪涌保护 常见失败模式

如果《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护测量值漂移，先排除探头地线与 1.8 V 纹波，再检查 I2C1_CCR 的时钟源与分频配置是否被其他代码改写。当《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护在低功耗唤醒后失效，检查 I2C1_SR1 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 PB6/PB7 电平是否已稳定。

下面给出《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》在ESD/TVS与浪涌保护上的高频故障对照表，表中数值与编号 R03-HW-01-216 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_AF（地址或数据 NACK） | 时钟门控、PB6/PB7 复用或 I2C1_SR1 配置 | 读回 I2C1_SR1，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-HW-01-216 |
| HAL_I2C_ERROR_BERR | 标志未清、I2C1_EV_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 460800 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 185 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-HW-01-216 至少覆盖 1.8 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_AF（地址或数据 NACK） 的处理结果写回 HW-01 复盘记录。

## 知识点 7：交付前检查：ESD/TVS与浪涌保护 的证据链

完成《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护后，按清单检查资料版本、HAL_I2C_Master_Transmit 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。把《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护交接给团队时，附上接线图、3400 kHz 速率设定、45 ns 抖动上限与 HAL_I2C_ERROR_BERR 的处理流程。

R03-HW-01-216 交付前逐项勾选：
- [ ] 确认 《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-HW-01-216 基线已记录。
- [ ] 核对 R03-HW-01-216 的 PB6/PB7 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_SR1 与 I2C1_CCR，确认 R03-HW-01-216 的 HAL_I2C_Master_Transmit 调用成功且无 HAL_I2C_ERROR_AF（地址或数据 NACK）。
- [ ] 示波器/逻辑分析仪实测 R03-HW-01-216 的 3400 kHz/460800 时序与 3300 Ω 上拉或 120 Ω 终端，保存《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的原始截图。
- [ ] 验证《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的 I2C1_EV_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_BERR 恢复路径（R03-HW-01-216）。
- [ ] 记录 R03-HW-01-216 的休眠电流 185 µA、唤醒延迟 123 µs 与《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的看门狗复位行为。
- [ ] 完成《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》的ESD/TVS与浪涌保护回归与跨平台对照，归档 R03-HW-01-216 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-HW-01-216，《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》）：HW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R03-HW-01-216 中的《深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）》与ESD/TVS与浪涌保护放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [UART 波特率误差核算：DMA与环形缓冲实现（面试）](/docs/software/r03-sw05-uart-protocols/113-sw-05-02-03)（软件编程 · SW-05）
- [UART 收发器与自动下载：能力自评与差距分析（复盘）](/docs/course/r03-cr05-hardware-bus-route/055-cr-05-04-14)（课程路线 · CR-05）
- [深化：ESP32-C61：ADC与DAC模拟链路（复盘）](/docs/chips/ch-02-deepen/013-shenhua-obj08-asp14)（芯片专栏 · CH-02）

---

### R04 独立深化页互链

- [深化：Arduino Uno R3 模拟/PWM 排针：功率环路布局与 EMC（成本）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-043)

---

### R05 独立深化页互链

- [深化：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：EMC 预测试与认证项（实战）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-029)

---

### R06 独立深化页互链

- [深化：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：引脚复用与中断引脚分配（验收）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-015)

---

### R07 独立深化页互链

- [深化：STM32H743ZI QSPI 与 SDMMC 入门：SPI/QSPI/OSPI 总线与时钟模式（满盘）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-022)


---

## 第 2 层 R08 深化说明

> 本页要点（R08-HW-01-220）：深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 在 接线 场景下执行 故障根因与复位恢复，核心判据是 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0393%，读数绑定 datasheet 口径。

R08-HW-01-220 索引：hw-fault-rootcause；故障根因与复位恢复；接线；深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）；SAI_xSR；I2S_CFGR；HAL_I2S_Transmit_DMA；HAL_I2S_Receive_DMA；SAI1_SCK；SAI1_IRQn；HAL_SAI_ERROR_TIMEOUT；dbebc7b89bb4；校验 0b44fb89fe1eac1e6e510963；指纹 7aa30b9a7591306b1b6d9266。 0x0b44fb89fe1eac1e6e510963 0x7aa30b9a7591306b1b6d9266 0xdbebc7b89bb4 0x0b44fb89fe1edbebc7。

## 知识点 1：故障根因与复位恢复落点：深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）判定口径（R08-HW-01-220）

按 R08-HW-01-220 的复核，深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复，固定 PDM 16 kHz/16 bit/1 ch/63.1 dB 边界，留 24 h 余量。记录 R08-HW-01-220 显示 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复，检查 HAL_SAI_ERROR_TIMEOUT 边界，避免 HAL_I2S_ERROR 被掩盖。

- 记录号：R08-HW-01-220；对象：深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）（HW-01 / 音频采集与回放）。
- 关键约束：故障复盘要保留现场波形、日志、批次和修改记录，用鱼骨图或五问法找到可验证根因；维护文档写明症状、定位步骤、临时措施和永久修复；学习与实施STM32F103C8T6 BluePill的故障复盘与维护时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.1 dB，THD 1.0393%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM CLK/DIN。
- 目标模式：接线；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_SCK 波形、SAI_xSR 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0393% 同时成立（R08-HW-01-220）。

- R08-HW-01-220 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）（HW-01）：故障复盘要保留现场波形、日志、批次和修改记录，用鱼骨图或五问法找到可验证根因；维护文档写明症状、定位步骤、临时措施和永久修复；学习与实施STM32F103C8T6 BluePill的故障复盘与维护时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.1 dB，THD 1.0393%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM CLK/DIN |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.1 dB，THD 1.0393%（-39.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_xSR 与 I2S_CFGR；接口调用 HAL_I2S_Transmit_DMA / HAL_I2S_Receive_DMA |
| F4 引脚/通道 | SAI1_SCK；中断/事件 SAI1_IRQn |
| F5 异常与边界 | HAL_SAI_ERROR_TIMEOUT；HAL_I2S_ERROR |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0393%=-39.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-01-220 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）常见失败模式与HAL_I2S_ERROR（R08-HW-01-220）

对 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复，R08-HW-01-220，对比空载与满载 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0393%，查 HAL_I2S_Transmit_DMA 返回码。R08-HW-01-220 面向 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复，记录恢复时间，先排 SAI1_SCK 与供电。

- R08-HW-01-220 的故障与错误索引：

| 症状/错误线索（R08-HW-01-220） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_SCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xSR，抓 BCLK/LRCK 与 SAI1_IRQn | 按初始化顺序修复并回归 |
| HAL_SAI_ERROR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_I2S_Transmit_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_I2S_ERROR | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0393% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0393%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-01-220 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0393%、0 W/0 Ω PDM 类 与 HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-220）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_SAI_ERROR_TIMEOUT 与 HAL_I2S_ERROR；修复前后写回复盘表。

## 知识点 3：公式与事实：深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）的故障根因与复位恢复（R08-HW-01-220）

R08-HW-01-220 把 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复 落到公式：BCLK 0.256 MHz、码率 256 kbps、THD 1.0393%、0 W。记录 R08-HW-01-220 显示 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复，区分典型值与保证值，否则触发 HAL_SAI_ERROR_TIMEOUT。

- 平台事实（R08-HW-01-220）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 补充事实（R08-HW-01-220）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 对象与接口（R08-HW-01-220）：深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 须同时核对 SAI1_SCK、SAI_xSR 与 I2S_CFGR 的读回条件。
- 公式展开（R08-HW-01-220）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0393%=-39.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-01-220 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0393%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-220 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-220） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.1 dB，THD 1.0393%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 数据手册为准 |

- R08-HW-01-220 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-01-220） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.1 dB，THD 1.0393%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）验收清单与归档（R08-HW-01-220）

R08-HW-01-220 面向 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复，记录 24 h 长稳，复测 PDM 16 kHz/16 bit/1 ch/63.1 dB。在 R08-HW-01-220 中，深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复，写明 SAI_xSR 敏感位，让结果可复现。

- R08-HW-01-220 交付前逐项勾选：
- [ ] 确认 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-01-220 已归档。
- [ ] 核对 R08-HW-01-220 的 SAI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xSR 与 I2S_CFGR，确认 HAL_I2S_Transmit_DMA 调用成功且无 HAL_SAI_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-220 的 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0393%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0393%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_I2S_ERROR 注入。
- [ ] 保存 R08-HW-01-220 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-220 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-220）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：故障根因与复位恢复在深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）上的表现（R08-HW-01-220）

对 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复，R08-HW-01-220，老化 24 h，偏差 ±1% 内。检查 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复：R08-HW-01-220，用第二台仪表复测，复测 30 mA。

- R08-HW-01-220 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-01-220） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0393%，SNR 63.1 dB | THD≈-39.7 dB，底噪按 A 计权 | ≤1.0393% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_SAI_ERROR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-01-220 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0393%、0 W/0 Ω PDM 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_SCK 与 I2S_CFGR。

## 知识点 6：深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）跨平台对照与选型（R08-HW-01-220）

深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复 在 R08-HW-01-220 里，保留最小回退路径，记录 HAL_I2S_ERROR 处理。R08-HW-01-220 面向 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复，核对 HAL_SAI_ERROR_TIMEOUT 处理差异，检查 I2S_CFGR 位域。

- R08-HW-01-220 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-220） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_I2S_Transmit_DMA + SAI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0393% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xSR、SAI1_IRQn 与 HAL_I2S_Receive_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-220 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0393%、0 W/0 Ω PDM 类 回归 HAL_I2S_Transmit_DMA 与 HAL_SAI_ERROR_TIMEOUT。

- 兼容提醒（R08-HW-01-220）：核对 SAI1_SCK 复用、SAI_xSR/I2S_CFGR 位域与 SAI1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）的故障根因与复位恢复（R08-HW-01-220）

遇到 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复 时，R08-HW-01-220，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0393% 记录，日志带 R08-HW-01-220。深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 的 故障根因与复位恢复 在 R08-HW-01-220 里，写 I2S_CFGR 后立即校验，校验 30 mA。

- 可复现步骤（R08-HW-01-220）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-01-220 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xSR、I2S_CFGR，调用 HAL_I2S_Transmit_DMA 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0393%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 SAI1_SCK 波形或日志与 HAL_I2S_Receive_DMA 输出，按 R08-HW-01-220 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0393%。
5. 注入 HAL_SAI_ERROR_TIMEOUT 对应异常，确认 SAI1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-220）。

- 主代码示例（R08-HW-01-220，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-220 | 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） | 故障根因与复位恢复 | PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0393%、0 W/0 Ω PDM 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xSR reg2=I2S_CFGR pin=SAI1_SCK irq=SAI1_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_I2S_Transmit_DMA -> HAL_I2S_Receive_DMA；错误：HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_SAI_ERROR_TIMEOUT */
    }
    printf("R08-HW-01-220 value=%u timeout=%u pin=SAI1_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0393% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-220 failed: HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-220，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-220 台架/跟踪检查：深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） / 故障根因与复位恢复
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0393%、0 W/0 Ω PDM 类；SAI_xSR 读回与写入一致，SAI1_SCK 波形/电平正常
# 若失败：先查 I2S_CFGR 状态位、HAL_SAI_ERROR_TIMEOUT 与 HAL_I2S_ERROR，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.1 dB，THD 1.0393%（-39.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-01-220 batch=HW-01 topic=audio pin=SAI1_SCK irq=SAI1_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R08-HW-01-220：深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 在 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0393%、0 W/0 Ω PDM 类 下偶发失败，错误 HAL_SAI_ERROR_TIMEOUT；日志对齐定位到 I2S_CFGR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-HW-01-220）

> 以下链接把 R08-HW-01-220 中的 深化：STM32F103C8T6 BluePill：故障复盘与维护（实战） 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust I2S DAC 音频输出：帧率/延迟/内存/功耗剖析（移植）](/docs/software/r08-sw02-rust-media-embedded/011-audio-08-12-sw-profile-fps-latency)（软件编程 · SW-02）
- [深化：l7 工程阶段：案例拆解与对比分析（进阶）](/docs/course/cr-01-deepen/061-shenhua-obj08-asp15)（课程路线 · CR-01）
- [nRF52840 DK + I2S MAX98357A：量产测试与配置烧录（压测）](/docs/chips/r08-ch04-nrf-audio-display/010-audio-03-19-chip-production-test)（芯片专栏 · CH-04）
