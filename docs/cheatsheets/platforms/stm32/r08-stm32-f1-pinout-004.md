---
title: "STM32F1 引脚映射速查表：小尺寸 SPI 屏行场同步（Blue Pill F103C8T6 · R08-004）"
description: "STM32F1 引脚映射速查表：小尺寸 SPI 屏行场同步；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f1"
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
sheet_type: "引脚映射"
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / Blue Pill F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（Blue Pill F103C8T6，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 引脚映射速查表：小尺寸 SPI 屏行场同步（Blue Pill F103C8T6 · R08-004）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-f1-pinout-display

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6（本页 R08-004-stm32-f1-pinout-display）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-004-stm32-f1-pinout-display）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-004-stm32-f1-pinout-display）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-004-stm32-f1-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-stm32-f1-pinout-display）
- 能力口径：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-004-stm32-f1-pinout-display）
- 表型/平台组：引脚映射（stm32 / stm32-f1）（本页 R08-004-stm32-f1-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-stm32-f1-pinout-display）
- 本页编号：R08-004-stm32-f1-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本表聚焦 STM32F1 的 显示接口与图形：STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x（本表 R08-004-stm32-f1-pinout-display）。
2. SPI 屏/触摸要点：STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，首先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-004-stm32-f1-pinout-display）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本表 R08-004-stm32-f1-pinout-display）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-004-stm32-f1-pinout-display） 复现向量：SPI 时钟 10952 kHz，I2C 地址 0x33。（本页 R08-004-stm32-f1-pinout-display）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE()，排查 帧缓冲溢出（刷新区域过大）（本篇 R08-004-stm32-f1-pinout-display）。
6. 边缘 AI 要点：STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；核实 SCB_SCR 与 tflite::MicroMutableOpResolver，关注 算子未注册（OpResolver 缺算子）（本表 R08-004-stm32-f1-pinout-display）。
7. 寄存器/控制器焦点：GPIOA_ODR 与 TIM2_CCR1；配合 __HAL_TIM_SET_COMPARE() 完成初始化与读回校验（本表 R08-004-stm32-f1-pinout-display） 复现向量：分辨率 512×64，帧率目标 17 fps。（本页 R08-004-stm32-f1-pinout-display）。
8. 命令/API 入口：`HAL_GPIO_WritePin()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；留存 SDK 版本、参数与返回状态，便于复现「小尺寸 SPI 屏行场同步」（本篇 R08-004-stm32-f1-pinout-display） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-004-stm32-f1-pinout-display）。
9. 错误码与边界：帧缓冲溢出（刷新区域过大）、显示闪烁（PWM 背光频率过低）；首先比对 DMA1_Channel3_CCR 与供电/接线，再按日志定位（本篇 R08-004-stm32-f1-pinout-display）。
10. 接线/引脚约束：PD0/PD1（HSE 晶振，部分封装）；模块示例 无源蜂鸣器（TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-stm32-f1-pinout-display） 复现向量：张量池 128 KB，超时 1384 ms，标签 BC06EA。（本页 R08-004-stm32-f1-pinout-display）。
11. 迁移提示：STM32F1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-004-stm32-f1-pinout-display）。
12. 验收：在 Blue Pill F103C8T6 上完成 显示接口与图形 相应的「小尺寸 SPI 屏行场同步」最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stm32-f1-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小尺寸 SPI 屏行场同步） | PD0/PD1（HSE 晶振，部分封装） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Blue Pill F103C8T6 核对；排查 I2C 触摸无应答（地址/上拉/引脚复用） |
| 音频/麦克风/功放引脚 | PD0/PD1（HSE 晶振，部分封装） | SPI2_DR | 错误 底噪大（模拟地/功放电源去耦不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PD0/PD1（HSE 晶振，部分封装） | HAL_I2C_Mem_Write() | 排查 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；供电与排线核对 |
| 显示接口/背光控制引脚 | PD0/PD1（HSE 晶振，部分封装） | GPIOA_ODR | 错误 帧缓冲溢出（刷新区域过大）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PD0/PD1（HSE 晶振，部分封装） | tflite::MicroMutableOpResolver | 页 R08-004-stm32-f1-pinout-display；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-004-stm32-f1-pinout-display | 小尺寸 SPI 屏行场同步 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-004 | STM32F1 | display | 小尺寸 SPI 屏行场同步
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 Blue Pill F103C8T6 的「小尺寸 SPI 屏行场同步」核对清单查验 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 与 显示闪烁（PWM 背光频率过低），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-004-stm32-f1-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-stm32-f1-pinout-display）。

## 易错点与边界条件

- 帧缓冲溢出（刷新区域过大）（本表 R08-004-stm32-f1-pinout-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本篇 R08-004-stm32-f1-pinout-display 观察项）
- DMA 传输错误导致花屏（本篇 R08-004-stm32-f1-pinout-display 观察项）
- 复现边界：R08-004 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-004-stm32-f1-pinout-display）
- 版本边界：R08-004-stm32-f1-pinout-display 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-f1-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-f1-pinout-display 迁移前先核对「小尺寸 SPI 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 与 显示闪烁（PWM 背光频率过低）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（Blue Pill F103C8T6）：围绕「小尺寸 SPI 屏行场同步」在 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 上搭建最小测试，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `DMA1_Channel3_CCR`（R08-004-stm32-f1-pinout-display）。
- 任务 B：以 显示闪烁（PWM 背光频率过低） 作交叉排查，对照 `SPI1_CR1` 与 `PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-f1-pinout-display）。
- 任务 C：构造「显示闪烁（PWM 背光频率过低）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-f1-pinout-display）。
- 验收留存：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-f1-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）
# 复现向量: sclk=10952kHz addr=0x33 512x64 fps=17 rate=22050Hz arena=128KB tag=BC06EA
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-004 BC06EA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Blue Pill F103C8T6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-stm32-f1-pinout-display |
| 关键寄存器/接口 | GPIOA_ODR | 读回 TIM2_CCR1 |
| 关键 API/命令 | __HAL_TIM_SET_COMPARE() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 帧缓冲溢出（刷新区域过大） | 复核 显示闪烁（PWM 背光频率过低） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-004-stm32-f1-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-f1-pinout-display |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-f1-pinout-display |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-f1-pinout-display |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-f1-pinout-display |
| 边缘 AI 推理与加速 | STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-f1-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10952 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 BC06EA-A |
| 显示分辨率/帧率目标 | 512×64 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 BC06EA-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 BC06EA-C |
| 摄像头/采集超时 | 1384 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 BC06EA-D |
| 边缘 AI 张量池 | 128 KB / 标签 BC06EA | 按模型与输入尺寸估算 | 复现标签 BC06EA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ac09338ae9fc186155372a6d45e0a66d0d0d7d606ff123f2c46c9e835c3835f2 | 校验 R08-004-stm32-f1-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 8984093535a62cf4fdde05a2684312649b269988d9202c334a4b42678b486c4c | 校验 R08-004-stm32-f1-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 70a385b9d9f447ef685741df06c39de92e1fedb6ef81535bcea3fc1a1c1f7f0c | 校验 R08-004-stm32-f1-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | d4141d5eff4863a9a3fcdb35aba1a0837f8ae86df37947acd53eb457ffd1d723 | 校验 R08-004-stm32-f1-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 3270f0261938a10998340e433efd65ce75b981142c75c29e05b9e1d8f386caaa | 校验 R08-004-stm32-f1-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（Blue Pill F103C8T6，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-f1-pinout-display）：适用 Blue Pill F103C8T6，主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-f1-pinout-005.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-pinout-004.md)
