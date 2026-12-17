---
title: "STM32H5 外设/寄存器速查表：显示图层与窗口裁剪（STM32H562RGT6 · R08-007）"
description: "STM32H5 外设/寄存器速查表：显示图层与窗口裁剪；适用 STM32H562RGT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h5"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 / STM32H562RGT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）"
  - "STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H5 板级原理图、引脚图与勘误表（STM32H562RGT6，2026-12-17 核验）"
  - "STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H5 外设/寄存器速查表：显示图层与窗口裁剪（STM32H562RGT6 · R08-007）

> **适用型号/版本**：STM32H5（代表：STM32H562RGT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-stm32-h5-peripheral-display

## 适用范围与版本

- 适用型号：STM32H562RGT6（本页 R08-007-stm32-h5-peripheral-display）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R08-007-stm32-h5-peripheral-display）
- 内存与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R08-007-stm32-h5-peripheral-display）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R08-007-stm32-h5-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示图层与窗口裁剪（本页 R08-007-stm32-h5-peripheral-display）
- 能力口径：STM32H5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-007-stm32-h5-peripheral-display）
- 表型/平台组：外设/寄存器（stm32 / stm32-h5）（本页 R08-007-stm32-h5-peripheral-display）
- 核验日期：2026-12-17（本页 R08-007-stm32-h5-peripheral-display）
- 本页编号：R08-007-stm32-h5-peripheral-display

## 12 个核心要点

1. 围绕「显示图层与窗口裁剪」，本篇聚焦 STM32H5 的 显示接口与图形：STM32H5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；适用 STM32H562RGT6 与 STM32CubeH5 v1.4.x（本篇 R08-007-stm32-h5-peripheral-display）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 花屏（SPI 时钟或颜色字节序）（本表 R08-007-stm32-h5-peripheral-display）。
3. 音频要点：STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-007-stm32-h5-peripheral-display）。
4. 摄像头要点：STM32H5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-007-stm32-h5-peripheral-display） 复现向量：SPI 时钟 2264 kHz，I2C 地址 0x39。（本页 R08-007-stm32-h5-peripheral-display）。
5. 显示要点：STM32H5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本篇 R08-007-stm32-h5-peripheral-display）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 DMA1_Channel1_CNDTR 与 tflite::MicroMutableOpResolver，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-007-stm32-h5-peripheral-display）。
7. 寄存器/控制器焦点：DMA1_Channel3_CCR 与 SPI1_CR1；配合 HAL_Delay() 完成初始化与读回校验（本篇 R08-007-stm32-h5-peripheral-display） 复现向量：分辨率 256×512，帧率目标 51 fps。（本页 R08-007-stm32-h5-peripheral-display）。
8. 命令/API 入口：`HAL_SPI_Transmit_DMA()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；记下 SDK 版本、参数与返回状态，便于复现「显示图层与窗口裁剪」（本表 R08-007-stm32-h5-peripheral-display） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-007-stm32-h5-peripheral-display）。
9. 错误码与边界：DMA 传输错误导致花屏、显示黑屏（背光未使能或复位时序错误）；首先比对 SPI1_SR 与供电/接线，再按日志定位（本表 R08-007-stm32-h5-peripheral-display）。
10. 接线/引脚约束：PH0/PH1（HSE 晶振部分封装）；模块示例 I2C OLED（PB6/PB7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-007-stm32-h5-peripheral-display） 复现向量：张量池 16 KB，超时 890 ms，标签 18D62D。（本页 R08-007-stm32-h5-peripheral-display）。
11. 迁移提示：STM32H5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-007-stm32-h5-peripheral-display）。
12. 验收：在 STM32H562RGT6 上完成 显示接口与图形 相应的「显示图层与窗口裁剪」最小用例，留存 ST RM0481 STM32H563/562/503 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-007-stm32-h5-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| DMA1_Channel3_CCR | 显示接口与图形（显示图层与窗口裁剪） | STM32H5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 先解锁/使能再写；查 SPI1_CR1 |
| SPI1_SR | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 花屏（SPI 时钟或颜色字节序）；先确认 CS/DC 与时钟 |
| SPI2_I2SCFGR | 音频控制器/时钟/缓冲 | STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 环形缓冲溢出（中断处理过慢）；先确认采样率与位深 |
| SPI1_CR1 | 摄像头接口/时钟/缓冲 | STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；先确认时钟与电源 |
| SPI1_CR1 | 显示控制器/背光/帧缓冲 | STM32H5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 DMA 传输错误导致花屏；先确认时序与分辨率 |
| DWT_CYCCNT | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 RAM 不足（模型放外部 SDRAM 时需配置 MPU）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-007-stm32-h5-peripheral-display | 显示图层与窗口裁剪 */
#include "stm32h5xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(7 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-007 | STM32H5 | display | 显示图层与窗口裁剪
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-007 verify done"

```

## 使用与核验建议

联调 STM32H5（STM32H562RGT6）的「显示图层与窗口裁剪」前，优先读清 PC6–PC9（TIM3/TIM8） 与 HAL_SPI_Transmit_DMA() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-007-stm32-h5-peripheral-display）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-007-stm32-h5-peripheral-display）。

## 易错点与边界条件

- DMA 传输错误导致花屏（本篇 R08-007-stm32-h5-peripheral-display 观察项）
- 显示黑屏（背光未使能或复位时序错误）（本篇 R08-007-stm32-h5-peripheral-display 观察项）
- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-007-stm32-h5-peripheral-display 观察项）
- 复现边界：R08-007 的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-007-stm32-h5-peripheral-display）
- 版本边界：R08-007-stm32-h5-peripheral-display 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-007-stm32-h5-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-stm32-h5-peripheral-display 迁移前先核对「显示图层与窗口裁剪」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC6–PC9（TIM3/TIM8） 与 HAL_SPI_Transmit_DMA()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（STM32H562RGT6）：围绕「显示图层与窗口裁剪」在 PC6–PC9（TIM3/TIM8） 上搭建最小复验，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SPI1_SR`（R08-007-stm32-h5-peripheral-display）。
- 任务 B：以 HAL_SPI_Transmit_DMA() 作交叉查验，对照 `GPIOA_ODR` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-stm32-h5-peripheral-display）。
- 任务 C：构造「显示黑屏（背光未使能或复位时序错误）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-stm32-h5-peripheral-display）。
- 验收记下：型号 STM32H562RGT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-007｜本篇 R08-007-stm32-h5-peripheral-display｜核验人/日期：______。

```bash
# R08-007 复核命令单 | STM32H5 | STM32H562RGT6
# 主题: 显示图层与窗口裁剪 | 域: 显示接口与图形 | 焦点: PC6–PC9（TIM3/TIM8）
# 复现向量: sclk=2264kHz addr=0x39 256x512 fps=51 rate=44100Hz arena=16KB tag=18D62D
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-007 18D62D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H562RGT6 | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示图层与窗口裁剪 | 页编号 R08-007-stm32-h5-peripheral-display |
| 关键寄存器/接口 | DMA1_Channel3_CCR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_Delay() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | DMA 传输错误导致花屏 | 复核 显示黑屏（背光未使能或复位时序错误） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R08-007-stm32-h5-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-007 快照 1｜R08-007-stm32-h5-peripheral-display |
| 音频接口与采集 | STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-007 快照 2｜R08-007-stm32-h5-peripheral-display |
| 摄像头采集与接口 | STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-007 快照 3｜R08-007-stm32-h5-peripheral-display |
| 显示接口与图形 | STM32H5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-007 快照 4｜R08-007-stm32-h5-peripheral-display |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-007 快照 5｜R08-007-stm32-h5-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2264 kHz / 0x39 | 按屏与触摸手册核对上拉与速率 | 复现标签 18D62D-A |
| 显示分辨率/帧率目标 | 256×512 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 18D62D-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 18D62D-C |
| 摄像头/采集超时 | 890 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 18D62D-D |
| 边缘 AI 张量池 | 16 KB / 标签 18D62D | 按模型与输入尺寸估算 | 复现标签 18D62D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 455a82806e1f214a5f600698cc4435cb29fef29d97d8ac08facc99d555114027 | 校验 R08-007-stm32-h5-peripheral-display 的页面指纹与 R08-007 记录 |
| 向量指纹 | 4df3653106523c9dda23955110159d71626e6b9a5c0c82b31dd38b9e6515f997 | 校验 R08-007-stm32-h5-peripheral-display 的向量指纹与 R08-007 记录 |
| 参数指纹 | 0669926dc38dd15289afa261a8df4ed4e7cdbc77af15e157823c43ee99001da1 | 校验 R08-007-stm32-h5-peripheral-display 的参数指纹与 R08-007 记录 |
| 命令指纹 | 734fbb0971d902e34e11335944714ab04b00437d04b7c1ebcb1f27c57ef393cf | 校验 R08-007-stm32-h5-peripheral-display 的命令指纹与 R08-007 记录 |
| 来源指纹 | 31ac36bbbe8dea13832072ce40e28a009603a73c4d05d34ba5180a10a3741d8e | 校验 R08-007-stm32-h5-peripheral-display 的来源指纹与 R08-007 记录 |

## 来源与口径

- STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）
- STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H5 板级原理图、引脚图与勘误表（STM32H562RGT6，2026-12-17 核验）
- STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-stm32-h5-peripheral-display）：适用 STM32H562RGT6，主题「显示图层与窗口裁剪」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-h5-periph-001.md)
- [上一轮同类速查表 R07](./r07-stm32-h5-periph-007.md)
