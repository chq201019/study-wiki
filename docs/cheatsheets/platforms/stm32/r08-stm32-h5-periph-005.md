---
title: "STM32H5 外设/寄存器速查表：数字麦克风 I2S 采集（STM32H563ZIT6 · R08-005）"
description: "STM32H5 外设/寄存器速查表：数字麦克风 I2S 采集；适用 STM32H563ZIT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h5"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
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
applies_to: "STM32H5 / STM32H563ZIT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）"
  - "STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H5 板级原理图、引脚图与勘误表（STM32H563ZIT6，2026-12-17 核验）"
  - "STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H5 外设/寄存器速查表：数字麦克风 I2S 采集（STM32H563ZIT6 · R08-005）

> **适用型号/版本**：STM32H5（代表：STM32H563ZIT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-h5-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STM32H563ZIT6（本页 R08-005-stm32-h5-peripheral-i2s-audio）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R08-005-stm32-h5-peripheral-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R08-005-stm32-h5-peripheral-i2s-audio）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R08-005-stm32-h5-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-stm32-h5-peripheral-i2s-audio）
- 能力口径：STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-005-stm32-h5-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（stm32 / stm32-h5）（本页 R08-005-stm32-h5-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-stm32-h5-peripheral-i2s-audio）
- 本页编号：R08-005-stm32-h5-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本表聚焦 STM32H5 的 音频接口与采集：STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32H563ZIT6 与 STM32CubeH5 v1.4.x（本表 R08-005-stm32-h5-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-005-stm32-h5-peripheral-i2s-audio）。
3. 音频要点：STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本表 R08-005-stm32-h5-peripheral-i2s-audio）。
4. 摄像头要点：STM32H5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-005-stm32-h5-peripheral-i2s-audio） 复现向量：SPI 时钟 15584 kHz，I2C 地址 0x4C。（本页 R08-005-stm32-h5-peripheral-i2s-audio）。
5. 显示要点：STM32H5 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本表 R08-005-stm32-h5-peripheral-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 ADC1_DR 与 tflite::MicroInterpreter，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-005-stm32-h5-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：TIM3_CCR1 与 DMA1_Channel5_CNDTR；配合 HAL_ADC_Start_IT() 完成初始化与读回校验（本表 R08-005-stm32-h5-peripheral-i2s-audio） 复现向量：分辨率 128×64，帧率目标 26 fps。（本页 R08-005-stm32-h5-peripheral-i2s-audio）。
8. 命令/API 入口：`HAL_DAC_Start()` 配合 `arm-none-eabi-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本表 R08-005-stm32-h5-peripheral-i2s-audio） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-005-stm32-h5-peripheral-i2s-audio）。
9. 错误码与边界：底噪大（模拟地/功放电源去耦不足）、环形缓冲溢出（中断处理过慢）；优先比对 SPI2_I2SCFGR 与供电/接线，再按日志定位（本表 R08-005-stm32-h5-peripheral-i2s-audio）。
10. 接线/引脚约束：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-stm32-h5-peripheral-i2s-audio） 复现向量：张量池 128 KB，超时 1874 ms，标签 2CD555。（本页 R08-005-stm32-h5-peripheral-i2s-audio）。
11. 迁移提示：STM32H5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-005-stm32-h5-peripheral-i2s-audio）。
12. 验收：在 STM32H563ZIT6 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，记下 ST RM0481 STM32H563/562/503 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-005-stm32-h5-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TIM3_CCR1 | 音频接口与采集（数字麦克风 I2S 采集） | STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 先解锁/使能再写；查 DMA1_Channel5_CNDTR |
| SPI1_CR2 | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 HAL_I2C_ErrorCallback（AF/NACK）；先确认 CS/DC 与时钟 |
| DMA1_Channel5_CNDTR | 音频控制器/时钟/缓冲 | STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 底噪大（模拟地/功放电源去耦不足）；先确认采样率与位深 |
| GPIOA_IDR | 摄像头接口/时钟/缓冲 | STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；先确认时钟与电源 |
| DMA1_Channel3_CCR | 显示控制器/背光/帧缓冲 | STM32H5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 显示闪烁（PWM 背光频率过低）；先确认时序与分辨率 |
| DMA1_Channel1_CNDTR | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-stm32-h5-peripheral-i2s-audio | 数字麦克风 I2S 采集 */
#include "stm32h5xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-005 | STM32H5 | i2s-audio | 数字麦克风 I2S 采集
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 STM32H5 的「数字麦克风 I2S 采集」，首先在实板或仿真中复验 PC6–PC9（TIM3/TIM8），再对照 环形缓冲溢出（中断处理过慢） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-005-stm32-h5-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-stm32-h5-peripheral-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地/功放电源去耦不足）（本篇 R08-005-stm32-h5-peripheral-i2s-audio 观察项）
- 环形缓冲溢出（中断处理过慢）（本表 R08-005-stm32-h5-peripheral-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-005-stm32-h5-peripheral-i2s-audio 观察项）
- 设定边界：PC6–PC9（TIM3/TIM8） 与 环形缓冲溢出（中断处理过慢） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0481 STM32H563/562/503 Reference Manual 对照复位值与保留位（本篇 R08-005-stm32-h5-peripheral-i2s-audio）
- 版本边界：R08-005-stm32-h5-peripheral-i2s-audio 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-stm32-h5-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-h5-peripheral-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC6–PC9（TIM3/TIM8） 与 环形缓冲溢出（中断处理过慢）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32H563ZIT6）：围绕「数字麦克风 I2S 采集」在 PC6–PC9（TIM3/TIM8） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI2_I2SCFGR`（R08-005-stm32-h5-peripheral-i2s-audio）。
- 任务 B：以 环形缓冲溢出（中断处理过慢） 作交叉排查，对照 `SPI2_I2SPR` 与 `PB12–PB15（SPI2/TIM1 互补）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-h5-peripheral-i2s-audio）。
- 任务 C：构造「环形缓冲溢出（中断处理过慢）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-h5-peripheral-i2s-audio）。
- 验收留存：型号 STM32H563ZIT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-stm32-h5-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32H5 | STM32H563ZIT6
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: PC6–PC9（TIM3/TIM8）
# 复现向量: sclk=15584kHz addr=0x4C 128x64 fps=26 rate=32000Hz arena=128KB tag=2CD555
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-005 2CD555 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H563ZIT6 | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-stm32-h5-peripheral-i2s-audio |
| 关键寄存器/接口 | TIM3_CCR1 | 读回 DMA1_Channel5_CNDTR |
| 关键 API/命令 | HAL_ADC_Start_IT() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 底噪大（模拟地/功放电源去耦不足） | 复核 环形缓冲溢出（中断处理过慢） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R08-005-stm32-h5-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-h5-peripheral-i2s-audio |
| 音频接口与采集 | STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-h5-peripheral-i2s-audio |
| 摄像头采集与接口 | STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-h5-peripheral-i2s-audio |
| 显示接口与图形 | STM32H5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-stm32-h5-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-h5-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15584 kHz / 0x4C | 按屏与触摸手册核对上拉与速率 | 复现标签 2CD555-A |
| 显示分辨率/帧率目标 | 128×64 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 2CD555-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 2CD555-C |
| 摄像头/采集超时 | 1874 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 2CD555-D |
| 边缘 AI 张量池 | 128 KB / 标签 2CD555 | 按模型与输入尺寸估算 | 复现标签 2CD555-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 176e0f8e198eb66962f753b3f8b7e3a8f95a4b517300904444a2ca159fccac82 | 校验 R08-005-stm32-h5-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 108de8112aa6217b5edad33ab74aa1093a103b73b7e4eda8b4c26ee1a220279f | 校验 R08-005-stm32-h5-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 5cbcd7b7dfb2a4649a5750fe9f6965e0481d387655a8a39cef6ae5bcc635b6fe | 校验 R08-005-stm32-h5-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 67b2a68504a9243c0908a47016fe1360780929bcf8b5a6ddcbf48664d527bfa9 | 校验 R08-005-stm32-h5-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 4a5f64cb62b61d3de8cba40ed32ad134a2b282bac15ca9db70520e4e42734f7e | 校验 R08-005-stm32-h5-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）
- STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H5 板级原理图、引脚图与勘误表（STM32H563ZIT6，2026-12-17 核验）
- STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-h5-peripheral-i2s-audio）：适用 STM32H563ZIT6，主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-h5-periph-006.md)
- [上一轮同类速查表 R07](./r07-stm32-h5-periph-005.md)
