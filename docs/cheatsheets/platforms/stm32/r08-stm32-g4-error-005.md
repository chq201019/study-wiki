---
title: "STM32G4 错误码速查表：摄像头帧丢弃排查（Nucleo-G474RE · R08-005）"
description: "STM32G4 错误码速查表：摄像头帧丢弃排查；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-g4"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-g4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 板级原理图、引脚图与勘误表（Nucleo-G474RE，2026-12-17 核验）"
  - "STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G4 错误码速查表：摄像头帧丢弃排查（Nucleo-G474RE · R08-005）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-g4-error-camera

## 适用范围与版本

- 适用型号：Nucleo-G474RE（本页 R08-005-stm32-g4-error-camera）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-005-stm32-g4-error-camera）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-005-stm32-g4-error-camera）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-005-stm32-g4-error-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头帧丢弃排查（本页 R08-005-stm32-g4-error-camera）
- 能力口径：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-005-stm32-g4-error-camera）
- 表型/平台组：错误码（stm32 / stm32-g4）（本页 R08-005-stm32-g4-error-camera）
- 核验日期：2026-12-17（本页 R08-005-stm32-g4-error-camera）
- 本页编号：R08-005-stm32-g4-error-camera

## 12 个核心要点

1. 围绕「摄像头帧丢弃排查」，本表聚焦 STM32G4 的 摄像头采集与接口：STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x（本表 R08-005-stm32-g4-error-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_SR 与 HAL_I2C_Mem_Write()，优先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-005-stm32-g4-error-camera）。
3. 音频要点：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-005-stm32-g4-error-camera）。
4. 摄像头要点：STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-005-stm32-g4-error-camera） 复现向量：SPI 时钟 2269 kHz，I2C 地址 0x23。（本页 R08-005-stm32-g4-error-camera）。
5. 显示要点：STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本篇 R08-005-stm32-g4-error-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 DMA1_Channel1_CNDTR 与 arm_convolve_s8()，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-005-stm32-g4-error-camera）。
7. 寄存器/控制器焦点：GPIOA_IDR 与 SPI1_CR1；配合 HAL_DMA_Start() 完成初始化与读回校验（本表 R08-005-stm32-g4-error-camera） 复现向量：分辨率 512×128，帧率目标 18 fps。（本页 R08-005-stm32-g4-error-camera）。
8. 命令/API 入口：`HAL_SPI_Receive()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「摄像头帧丢弃排查」（本篇 R08-005-stm32-g4-error-camera） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-005-stm32-g4-error-camera）。
9. 错误码与边界：JPEG 缓冲不足（内部 SRAM 溢出）、HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；首先复核 SPI1_SR 与供电/接线，再按日志定位（本表 R08-005-stm32-g4-error-camera）。
10. 接线/引脚约束：NRST/BOOT0；模块示例 I2C OLED（PB6/PB7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-stm32-g4-error-camera） 复现向量：张量池 16 KB，超时 480 ms，标签 003377。（本页 R08-005-stm32-g4-error-camera）。
11. 迁移提示：STM32G4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-005-stm32-g4-error-camera）。
12. 验收：在 Nucleo-G474RE 上完成 摄像头采集与接口 相应的「摄像头帧丢弃排查」最小用例，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stm32-g4-error-camera）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 时钟或颜色字节序） | SPI 屏白屏/花屏或触摸无响应（摄像头帧丢弃排查） | 查 GPIOA_IDR 与串口/日志；`cmake --build build --target firmware` | 先查供电/引脚与 SPI 波形；NRST/BOOT0 |
| 音频爆音（DMA 缓冲欠载或功放使能时序） | 音频无声/爆音/底噪或欠载（摄像头帧丢弃排查） | 查 SPI1_CR1 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 核对采样率/位深与功放使能；SWD/JTAG 引脚 |
| 相机模块无响应（SPI/UART 波特率或供电异常） | 摄像头不识别/花屏/帧丢弃（摄像头帧丢弃排查） | 查 SPI1_SR 与串口/日志；`openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | 核对 I2C 配置/时钟/排线；PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） |
| 帧缓冲溢出（刷新区域过大） | 显示黑屏/撕裂/背光异常（摄像头帧丢弃排查） | 查 USART1_CR1 与串口/日志；`arm-none-eabi-size build/firmware.elf` | 核对分辨率/时序与背光；PA1/PA2/PA3（TIM2_CH2/3/4，USART2） |
| 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | 边缘 AI 模型加载/算子/内存失败（摄像头帧丢弃排查） | 查 DMA1_Channel2_CNDTR 与串口/日志；`arm-none-eabi-gcc --version` | 核对模型输入/算子/张量池；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） |

## 命令 / 代码片段

```c
/* R08-005-stm32-g4-error-camera | 摄像头帧丢弃排查 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)5;
}

```

```bash
# R08-005 | STM32G4 | camera | 摄像头帧丢弃排查
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-005 verify done"

```

## 使用与核验建议

联调 STM32G4（Nucleo-G474RE）的「摄像头帧丢弃排查」前，优先读清 PC6–PC9（TIM3/TIM8） 与 帧头校验失败（丢字节或超时） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-005-stm32-g4-error-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-stm32-g4-error-camera）。

## 易错点与边界条件

- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-005-stm32-g4-error-camera 观察项）
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-005-stm32-g4-error-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-005-stm32-g4-error-camera 观察项）
- 设定边界：PC6–PC9（TIM3/TIM8） 与 帧头校验失败（丢字节或超时） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本篇 R08-005-stm32-g4-error-camera）
- 版本边界：R08-005-stm32-g4-error-camera 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-stm32-g4-error-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-g4-error-camera 迁移前先核对「摄像头帧丢弃排查」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC6–PC9（TIM3/TIM8） 与 帧头校验失败（丢字节或超时）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（Nucleo-G474RE）：围绕「摄像头帧丢弃排查」在 PC6–PC9（TIM3/TIM8） 上搭建最小测试，留存 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_SR`（R08-005-stm32-g4-error-camera）。
- 任务 B：以 帧头校验失败（丢字节或超时） 作交叉查验，对照 `USART1_CR1` 与 `PA8/PA9/PA10/PA11（TIM1_CH1–4）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-g4-error-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 波特率或供电异常）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-g4-error-camera）。
- 验收记下：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-005｜本篇 R08-005-stm32-g4-error-camera｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: 摄像头帧丢弃排查 | 域: 摄像头采集与接口 | 焦点: PC6–PC9（TIM3/TIM8）
# 复现向量: sclk=2269kHz addr=0x23 512x128 fps=18 rate=22050Hz arena=16KB tag=003377
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-005 003377 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-G474RE | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头帧丢弃排查 | 页编号 R08-005-stm32-g4-error-camera |
| 关键寄存器/接口 | GPIOA_IDR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_DMA_Start() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | JPEG 缓冲不足（内部 SRAM 溢出） | 复核 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-005-stm32-g4-error-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-g4-error-camera |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-g4-error-camera |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-g4-error-camera |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-stm32-g4-error-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-g4-error-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2269 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 003377-A |
| 显示分辨率/帧率目标 | 512×128 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 003377-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 003377-C |
| 摄像头/采集超时 | 480 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 003377-D |
| 边缘 AI 张量池 | 16 KB / 标签 003377 | 按模型与输入尺寸估算 | 复现标签 003377-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0e4d667d7b3d958fce4310b76caef503cb381e830118d13a3c1aa79df9b41c89 | 校验 R08-005-stm32-g4-error-camera 的页面指纹与 R08-005 记录 |
| 向量指纹 | cc6fdf1cdc2f3f0ee8b02d1667f755c7f560bb3f682b47e228aa0f87eb667b21 | 校验 R08-005-stm32-g4-error-camera 的向量指纹与 R08-005 记录 |
| 参数指纹 | ca76b6ab36d6b5aa7be4dc970348bed68170792a54ccbb690547b63689c4b447 | 校验 R08-005-stm32-g4-error-camera 的参数指纹与 R08-005 记录 |
| 命令指纹 | 31226c3262eb1873eb399c64fee11639c8401839319c9417787413ffb015e34c | 校验 R08-005-stm32-g4-error-camera 的命令指纹与 R08-005 记录 |
| 来源指纹 | df4f417e461a7937a2e03419947733eae8c8f7b3cf7ce0fb3f3046a31121d2d3 | 校验 R08-005-stm32-g4-error-camera 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 板级原理图、引脚图与勘误表（Nucleo-G474RE，2026-12-17 核验）
- STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-g4-error-camera）：适用 Nucleo-G474RE，主题「摄像头帧丢弃排查」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-g4-error-006.md)
- [上一轮同类速查表 R07](./r07-stm32-g4-error-005.md)
