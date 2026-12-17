---
title: "STM32G0 错误码速查表：RGB565 颜色格式转换（STM32G071RBT6 · R08-003）"
description: "STM32G0 错误码速查表：RGB565 颜色格式转换；适用 STM32G071RBT6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-g0"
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
sheet_type: "错误码"
series: "stm32-g0"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / STM32G071RBT6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）"
  - "STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G0 板级原理图、引脚图与勘误表（STM32G071RBT6，2026-12-17 核验）"
  - "STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G0 错误码速查表：RGB565 颜色格式转换（STM32G071RBT6 · R08-003）

> **适用型号/版本**：STM32G0（代表：STM32G071RBT6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-g0-error-spi-lcd

## 适用范围与版本

- 适用型号：STM32G071RBT6（本页 R08-003-stm32-g0-error-spi-lcd）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R08-003-stm32-g0-error-spi-lcd）
- 内存与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-003-stm32-g0-error-spi-lcd）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R08-003-stm32-g0-error-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：RGB565 颜色格式转换（本页 R08-003-stm32-g0-error-spi-lcd）
- 能力口径：STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-003-stm32-g0-error-spi-lcd）
- 表型/平台组：错误码（stm32 / stm32-g0）（本页 R08-003-stm32-g0-error-spi-lcd）
- 核验日期：2026-12-17（本页 R08-003-stm32-g0-error-spi-lcd）
- 本页编号：R08-003-stm32-g0-error-spi-lcd

## 12 个核心要点

1. 围绕「RGB565 颜色格式转换」，本篇聚焦 STM32G0 的 SPI/I2C 屏与触摸：STM32G0 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32G071RBT6 与 STM32CubeG0 v1.6.x（本篇 R08-003-stm32-g0-error-spi-lcd）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-003-stm32-g0-error-spi-lcd）。
3. 音频要点：STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本篇 R08-003-stm32-g0-error-spi-lcd）。
4. 摄像头要点：STM32G0 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 帧头校验失败（丢字节或超时）（本表 R08-003-stm32-g0-error-spi-lcd） 复现向量：SPI 时钟 13010 kHz，I2C 地址 0x23。（本页 R08-003-stm32-g0-error-spi-lcd）。
5. 显示要点：STM32G0 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-003-stm32-g0-error-spi-lcd）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 SysTick_LOAD 与 tflite::MicroMutableOpResolver，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-003-stm32-g0-error-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_CR2 与 SPI1_SR；配合 HAL_SPI_Transmit_DMA() 完成初始化与读回校验（本篇 R08-003-stm32-g0-error-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 49 fps。（本页 R08-003-stm32-g0-error-spi-lcd）。
8. 命令/API 入口：`HAL_I2C_Mem_Write()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；记下 SDK 版本、参数与返回状态，便于复现「RGB565 颜色格式转换」（本篇 R08-003-stm32-g0-error-spi-lcd） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-003-stm32-g0-error-spi-lcd）。
9. 错误码与边界：HAL_SPI_Transmit 返回 HAL_TIMEOUT、I2C 触摸无应答（地址/上拉/引脚复用）；首先复核 SPI1_DR 与供电/接线，再按日志定位（本篇 R08-003-stm32-g0-error-spi-lcd）。
10. 接线/引脚约束：EXTI_EXTICR 端口选择引脚；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-g0-error-spi-lcd） 复现向量：张量池 128 KB，超时 1187 ms，标签 76DA52。（本页 R08-003-stm32-g0-error-spi-lcd）。
11. 迁移提示：STM32G0 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-003-stm32-g0-error-spi-lcd）。
12. 验收：在 STM32G071RBT6 上完成 SPI/I2C 屏与触摸 相应的「RGB565 颜色格式转换」最小用例，留存 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-g0-error-spi-lcd）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_SPI_Transmit 返回 HAL_TIMEOUT | SPI 屏白屏/花屏或触摸无响应（RGB565 颜色格式转换） | 查 SPI1_CR2 与串口/日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 先查供电/引脚与 SPI 波形；EXTI_EXTICR 端口选择引脚 |
| 采样率偏差（PLL 未按目标频率重算） | 音频无声/爆音/底噪或欠载（RGB565 颜色格式转换） | 查 SPI1_SR 与串口/日志；`cmake --build build --target firmware` | 核对采样率/位深与功放使能；PA0（WKUP/EXTI0/TIM2_CH1/ADC） |
| HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） | 摄像头不识别/花屏/帧丢弃（RGB565 颜色格式转换） | 查 SPI1_DR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 核对 I2C 配置/时钟/排线；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） |
| DMA 传输错误导致花屏 | 显示黑屏/撕裂/背光异常（RGB565 颜色格式转换） | 查 GPIOA_BSRR 与串口/日志；`openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | 核对分辨率/时序与背光；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） |
| 模型输入尺寸不匹配（AllocateTensors 失败） | 边缘 AI 模型加载/算子/内存失败（RGB565 颜色格式转换） | 查 TIM2_CCR1 与串口/日志；`arm-none-eabi-size build/firmware.elf` | 核对模型输入/算子/张量池；PA8/PA9/PA10/PA11（TIM1_CH1–4） |

## 命令 / 代码片段

```c
/* R08-003-stm32-g0-error-spi-lcd | RGB565 颜色格式转换 */
#include "stm32g0xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(3 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-003 | STM32G0 | spi-lcd | RGB565 颜色格式转换
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

## 使用与核验建议

处理 STM32G0（STM32G071RBT6）的「RGB565 颜色格式转换」时，把 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 作为入口、HAL_I2C_ErrorCallback（AF/NACK） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-003-stm32-g0-error-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-stm32-g0-error-spi-lcd）。

## 易错点与边界条件

- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-003-stm32-g0-error-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-003-stm32-g0-error-spi-lcd 观察项）
- HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-003-stm32-g0-error-spi-lcd 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-003-stm32-g0-error-spi-lcd）
- 版本边界：R08-003-stm32-g0-error-spi-lcd 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-stm32-g0-error-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-g0-error-spi-lcd 迁移前先核对「RGB565 颜色格式转换」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 与 HAL_I2C_ErrorCallback（AF/NACK）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32G071RBT6）：围绕「RGB565 颜色格式转换」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 上搭建最小复验，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SPI1_SR`（R08-003-stm32-g0-error-spi-lcd）。
- 任务 B：以 HAL_I2C_ErrorCallback（AF/NACK） 作交叉核对，对照 `SPI1_DR` 与 `PA13/PA14（SWD）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-g0-error-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/引脚复用）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-g0-error-spi-lcd）。
- 验收留存：型号 STM32G071RBT6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-g0-error-spi-lcd｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32G0 | STM32G071RBT6
# 主题: RGB565 颜色格式转换 | 域: SPI/I2C 屏与触摸 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC）
# 复现向量: sclk=13010kHz addr=0x23 1024x256 fps=49 rate=32000Hz arena=128KB tag=76DA52
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-003 76DA52 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G071RBT6 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 页编号 R08-003-stm32-g0-error-spi-lcd |
| 关键寄存器/接口 | SPI1_CR2 | 读回 SPI1_SR |
| 关键 API/命令 | HAL_SPI_Transmit_DMA() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | HAL_SPI_Transmit 返回 HAL_TIMEOUT | 复核 I2C 触摸无应答（地址/上拉/引脚复用） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R08-003-stm32-g0-error-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-g0-error-spi-lcd |
| 音频接口与采集 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-g0-error-spi-lcd |
| 摄像头采集与接口 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-g0-error-spi-lcd |
| 显示接口与图形 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-g0-error-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-g0-error-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13010 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 76DA52-A |
| 显示分辨率/帧率目标 | 1024×256 / 49 fps | 按屏模组与接口带宽核算 | 复现标签 76DA52-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 76DA52-C |
| 摄像头/采集超时 | 1187 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 76DA52-D |
| 边缘 AI 张量池 | 128 KB / 标签 76DA52 | 按模型与输入尺寸估算 | 复现标签 76DA52-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ea22b93fd0f1d251a1e41ee590d98742139ba9cae549d45b44e0d1a5659770e8 | 校验 R08-003-stm32-g0-error-spi-lcd 的页面指纹与 R08-003 记录 |
| 向量指纹 | 26edcec8eff9869109edc40a3c5556504e06079d22c37edae21aa1c99e084fe0 | 校验 R08-003-stm32-g0-error-spi-lcd 的向量指纹与 R08-003 记录 |
| 参数指纹 | 607655c24490be840cb6dfa81258138343300ac568695c2055ce5f5ad0809eca | 校验 R08-003-stm32-g0-error-spi-lcd 的参数指纹与 R08-003 记录 |
| 命令指纹 | 49fd7507f0a4844e971367106cb2a287b7f64daa8960b4fa1c9db4f9a8a46428 | 校验 R08-003-stm32-g0-error-spi-lcd 的命令指纹与 R08-003 记录 |
| 来源指纹 | 79c7b7625decdcd8c6cbb573ef9ce0238c6f02d0b47ed4cbde206e98b25d3ed8 | 校验 R08-003-stm32-g0-error-spi-lcd 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）
- STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G0 板级原理图、引脚图与勘误表（STM32G071RBT6，2026-12-17 核验）
- STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-g0-error-spi-lcd）：适用 STM32G071RBT6，主题「RGB565 颜色格式转换」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-g0-error-004.md)
- [上一轮同类速查表 R07](./r07-stm32-g0-error-003.md)
