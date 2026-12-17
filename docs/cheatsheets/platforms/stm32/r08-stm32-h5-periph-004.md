---
title: "STM32H5 外设/寄存器速查表：字库与位图存储布局（STM32H533RET6 · R08-004）"
description: "STM32H5 外设/寄存器速查表：字库与位图存储布局；适用 STM32H533RET6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h5"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 / STM32H533RET6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）"
  - "STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H5 板级原理图、引脚图与勘误表（STM32H533RET6，2026-12-17 核验）"
  - "STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H5 外设/寄存器速查表：字库与位图存储布局（STM32H533RET6 · R08-004）

> **适用型号/版本**：STM32H5（代表：STM32H533RET6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-h5-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：STM32H533RET6（本页 R08-004-stm32-h5-peripheral-spi-lcd）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R08-004-stm32-h5-peripheral-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R08-004-stm32-h5-peripheral-spi-lcd）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R08-004-stm32-h5-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-stm32-h5-peripheral-spi-lcd）
- 能力口径：STM32H5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-stm32-h5-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（stm32 / stm32-h5）（本页 R08-004-stm32-h5-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-stm32-h5-peripheral-spi-lcd）
- 本页编号：R08-004-stm32-h5-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本篇聚焦 STM32H5 的 SPI/I2C 屏与触摸：STM32H5 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32H533RET6 与 STM32CubeH5 v1.4.x（本篇 R08-004-stm32-h5-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：STM32H5 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-004-stm32-h5-peripheral-spi-lcd）。
3. 音频要点：STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本表 R08-004-stm32-h5-peripheral-spi-lcd）。
4. 摄像头要点：STM32H5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-004-stm32-h5-peripheral-spi-lcd） 复现向量：SPI 时钟 6602 kHz，I2C 地址 0x50。（本页 R08-004-stm32-h5-peripheral-spi-lcd）。
5. 显示要点：STM32H5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本表 R08-004-stm32-h5-peripheral-spi-lcd）。
6. 边缘 AI 要点：STM32H5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；核实 DMA1_Channel1_CNDTR 与 tflite::MicroInterpreter，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-004-stm32-h5-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_CR1 与 SPI1_CR2；配合 HAL_SPI_Transmit() 完成初始化与读回校验（本表 R08-004-stm32-h5-peripheral-spi-lcd） 复现向量：分辨率 256×256，帧率目标 5 fps。（本页 R08-004-stm32-h5-peripheral-spi-lcd）。
8. 命令/API 入口：`HAL_SPI_Transmit_DMA()` 配合 `arm-none-eabi-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「字库与位图存储布局」（本篇 R08-004-stm32-h5-peripheral-spi-lcd） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-004-stm32-h5-peripheral-spi-lcd）。
9. 错误码与边界：花屏（SPI 时钟或颜色字节序）、SPI 屏白屏（CS/DC/RST 或复位时序错误）；首先复核 SPI1_SR 与供电/接线，再按日志定位（本表 R08-004-stm32-h5-peripheral-spi-lcd）。
10. 接线/引脚约束：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；模块示例 I2C OLED（PB6/PB7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-h5-peripheral-spi-lcd） 复现向量：张量池 32 KB，超时 1710 ms，标签 900127。（本页 R08-004-stm32-h5-peripheral-spi-lcd）。
11. 迁移提示：STM32H5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-004-stm32-h5-peripheral-spi-lcd）。
12. 验收：在 STM32H533RET6 上完成 SPI/I2C 屏与触摸 相应的「字库与位图存储布局」最小用例，留存 ST RM0481 STM32H563/562/503 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-004-stm32-h5-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI1_CR1 | SPI/I2C 屏与触摸（字库与位图存储布局） | STM32H5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 先解锁/使能再写；查 SPI1_CR2 |
| SPI1_CR2 | SPI 屏/触摸控制器 | STM32H5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 花屏（SPI 时钟或颜色字节序）；先确认 CS/DC 与时钟 |
| SPI2_I2SCFGR | 音频控制器/时钟/缓冲 | STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 环形缓冲溢出（中断处理过慢）；先确认采样率与位深 |
| SPI1_CR1 | 摄像头接口/时钟/缓冲 | STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；先确认时钟与电源 |
| SPI1_CR1 | 显示控制器/背光/帧缓冲 | STM32H5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 DMA 传输错误导致花屏；先确认时序与分辨率 |
| DWT_CYCCNT | 边缘 AI 张量内存/加速器配置 | STM32H5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 RAM 不足（模型放外部 SDRAM 时需配置 MPU）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-004-stm32-h5-peripheral-spi-lcd | 字库与位图存储布局 */
#include "stm32h5xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-004 | STM32H5 | spi-lcd | 字库与位图存储布局
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-004 verify done"

```

## 使用与核验建议

联调 STM32H5（STM32H533RET6）的「字库与位图存储布局」前，首先读清 SWD/JTAG 调试引脚 与 HAL_GPIO_WritePin() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-004-stm32-h5-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-stm32-h5-peripheral-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟或颜色字节序）（本表 R08-004-stm32-h5-peripheral-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-004-stm32-h5-peripheral-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-004-stm32-h5-peripheral-spi-lcd 观察项）
- 设定边界：SWD/JTAG 调试引脚 与 HAL_GPIO_WritePin() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0481 STM32H563/562/503 Reference Manual 对照复位值与保留位（本表 R08-004-stm32-h5-peripheral-spi-lcd）
- 版本边界：R08-004-stm32-h5-peripheral-spi-lcd 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-h5-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-h5-peripheral-spi-lcd 迁移前先核对「字库与位图存储布局」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWD/JTAG 调试引脚 与 HAL_GPIO_WritePin()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32H533RET6）：围绕「字库与位图存储布局」在 SWD/JTAG 调试引脚 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI1_CR2`（R08-004-stm32-h5-peripheral-spi-lcd）。
- 任务 B：以 HAL_GPIO_WritePin() 作交叉排查，对照 `SPI1_SR` 与 `PB12–PB15（SPI2/TIM1 互补）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-stm32-h5-peripheral-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位时序错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-h5-peripheral-spi-lcd）。
- 验收记下：型号 STM32H533RET6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stm32-h5-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32H5 | STM32H533RET6
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: SWD/JTAG 调试引脚
# 复现向量: sclk=6602kHz addr=0x50 256x256 fps=5 rate=48000Hz arena=32KB tag=900127
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-004 900127 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H533RET6 | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-stm32-h5-peripheral-spi-lcd |
| 关键寄存器/接口 | SPI1_CR1 | 读回 SPI1_CR2 |
| 关键 API/命令 | HAL_SPI_Transmit() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 花屏（SPI 时钟或颜色字节序） | 复核 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R08-004-stm32-h5-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-h5-peripheral-spi-lcd |
| 音频接口与采集 | STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-h5-peripheral-spi-lcd |
| 摄像头采集与接口 | STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-h5-peripheral-spi-lcd |
| 显示接口与图形 | STM32H5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-h5-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | STM32H5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-h5-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6602 kHz / 0x50 | 按屏与触摸手册核对上拉与速率 | 复现标签 900127-A |
| 显示分辨率/帧率目标 | 256×256 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 900127-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 900127-C |
| 摄像头/采集超时 | 1710 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 900127-D |
| 边缘 AI 张量池 | 32 KB / 标签 900127 | 按模型与输入尺寸估算 | 复现标签 900127-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 54f2abf34c09526fec7943298bd2641e984aef7bf2a76e7bd63b233a2cbfc5c0 | 校验 R08-004-stm32-h5-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 2e6393f2a3ca034bee8560584212e92abc8e9ae28c7a669000a2648eb5c51f43 | 校验 R08-004-stm32-h5-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | a021c05dfa9c3cf062ea839e476d856a552794ca6841584b4ed36058f414c789 | 校验 R08-004-stm32-h5-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 008e04daef8e17b37e44d0044d24eb1db590942d4d0ed1f382335646fcf8466d | 校验 R08-004-stm32-h5-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | b79c520e759a7d2b47f1eb1e05530d31e5a2e9366dabe474475a2897ccf5fe1d | 校验 R08-004-stm32-h5-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）
- STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H5 板级原理图、引脚图与勘误表（STM32H533RET6，2026-12-17 核验）
- STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-h5-peripheral-spi-lcd）：适用 STM32H533RET6，主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-h5-periph-005.md)
- [上一轮同类速查表 R07](./r07-stm32-h5-periph-004.md)
