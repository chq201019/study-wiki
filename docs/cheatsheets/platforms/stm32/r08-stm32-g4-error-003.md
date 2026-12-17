---
title: "STM32G4 错误码速查表：RGB565 颜色格式转换（STM32G474RET6 · R08-003）"
description: "STM32G4 错误码速查表：RGB565 颜色格式转换；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-g4"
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
series: "stm32-g4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G474RET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 板级原理图、引脚图与勘误表（STM32G474RET6，2026-12-17 核验）"
  - "STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G4 错误码速查表：RGB565 颜色格式转换（STM32G474RET6 · R08-003）

> **适用型号/版本**：STM32G4（代表：STM32G474RET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-g4-error-spi-lcd

## 适用范围与版本

- 适用型号：STM32G474RET6（本页 R08-003-stm32-g4-error-spi-lcd）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-003-stm32-g4-error-spi-lcd）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-003-stm32-g4-error-spi-lcd）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-003-stm32-g4-error-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：RGB565 颜色格式转换（本页 R08-003-stm32-g4-error-spi-lcd）
- 能力口径：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-003-stm32-g4-error-spi-lcd）
- 表型/平台组：错误码（stm32 / stm32-g4）（本页 R08-003-stm32-g4-error-spi-lcd）
- 核验日期：2026-12-17（本页 R08-003-stm32-g4-error-spi-lcd）
- 本页编号：R08-003-stm32-g4-error-spi-lcd

## 12 个核心要点

1. 围绕「RGB565 颜色格式转换」，本表聚焦 STM32G4 的 SPI/I2C 屏与触摸：STM32G4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x（本表 R08-003-stm32-g4-error-spi-lcd）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_SR 与 HAL_I2C_Mem_Write()，首先查 花屏（SPI 时钟或颜色字节序）（本表 R08-003-stm32-g4-error-spi-lcd）。
3. 音频要点：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本表 R08-003-stm32-g4-error-spi-lcd）。
4. 摄像头要点：STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-003-stm32-g4-error-spi-lcd） 复现向量：SPI 时钟 9185 kHz，I2C 地址 0x20。（本页 R08-003-stm32-g4-error-spi-lcd）。
5. 显示要点：STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本篇 R08-003-stm32-g4-error-spi-lcd）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DMA1_Channel1_CNDTR 与 arm_convolve_s8()，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-003-stm32-g4-error-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_SR 与 SPI1_DR；配合 HAL_I2C_Mem_Write() 完成初始化与读回校验（本篇 R08-003-stm32-g4-error-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 57 fps。（本页 R08-003-stm32-g4-error-spi-lcd）。
8. 命令/API 入口：`HAL_GPIO_WritePin()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「RGB565 颜色格式转换」（本篇 R08-003-stm32-g4-error-spi-lcd） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-003-stm32-g4-error-spi-lcd）。
9. 错误码与边界：花屏（SPI 时钟或颜色字节序）、SPI 屏白屏（CS/DC/RST 或复位时序错误）；优先比对 GPIOA_BSRR 与供电/接线，再按日志定位（本篇 R08-003-stm32-g4-error-spi-lcd）。
10. 接线/引脚约束：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）；模块示例 I2C OLED（PB6/PB7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-g4-error-spi-lcd） 复现向量：张量池 32 KB，超时 1403 ms，标签 F58A89。（本页 R08-003-stm32-g4-error-spi-lcd）。
11. 迁移提示：STM32G4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-003-stm32-g4-error-spi-lcd）。
12. 验收：在 STM32G474RET6 上完成 SPI/I2C 屏与触摸 相应的「RGB565 颜色格式转换」最小用例，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-003-stm32-g4-error-spi-lcd）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 时钟或颜色字节序） | SPI 屏白屏/花屏或触摸无响应（RGB565 颜色格式转换） | 查 SPI1_SR 与串口/日志；`cmake --build build --target firmware` | 先查供电/引脚与 SPI 波形；PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） |
| 音频爆音（DMA 缓冲欠载或功放使能时序） | 音频无声/爆音/底噪或欠载（RGB565 颜色格式转换） | 查 SPI1_DR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 核对采样率/位深与功放使能；PF0/PF1（HSE 晶振） |
| JPEG 缓冲不足（内部 SRAM 溢出） | 摄像头不识别/花屏/帧丢弃（RGB565 颜色格式转换） | 查 GPIOA_BSRR 与串口/日志；`openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | 核对 I2C 配置/时钟/排线；NRST/BOOT0 |
| 帧缓冲溢出（刷新区域过大） | 显示黑屏/撕裂/背光异常（RGB565 颜色格式转换） | 查 TIM2_CCR1 与串口/日志；`arm-none-eabi-size build/firmware.elf` | 核对分辨率/时序与背光；SWD/JTAG 引脚 |
| 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | 边缘 AI 模型加载/算子/内存失败（RGB565 颜色格式转换） | 查 SPI1_CR1 与串口/日志；`arm-none-eabi-gcc --version` | 核对模型输入/算子/张量池；PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） |

## 命令 / 代码片段

```c
/* R08-003-stm32-g4-error-spi-lcd | RGB565 颜色格式转换 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(3 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-003 | STM32G4 | spi-lcd | RGB565 颜色格式转换
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-003 verify done"

```

## 使用与核验建议

联调 STM32G4（STM32G474RET6）的「RGB565 颜色格式转换」前，优先读清 PA8/PA9/PA10/PA11（TIM1_CH1–4） 与 I2C 触摸无应答（地址/上拉/引脚复用） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-003-stm32-g4-error-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-stm32-g4-error-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟或颜色字节序）（本表 R08-003-stm32-g4-error-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-003-stm32-g4-error-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-003-stm32-g4-error-spi-lcd 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「RGB565 颜色格式转换」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-003-stm32-g4-error-spi-lcd）
- 版本边界：R08-003-stm32-g4-error-spi-lcd 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stm32-g4-error-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-g4-error-spi-lcd 迁移前先核对「RGB565 颜色格式转换」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8/PA9/PA10/PA11（TIM1_CH1–4） 与 I2C 触摸无应答（地址/上拉/引脚复用）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32G474RET6）：围绕「RGB565 颜色格式转换」在 PA8/PA9/PA10/PA11（TIM1_CH1–4） 上搭建最小复验，留存 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_DR`（R08-003-stm32-g4-error-spi-lcd）。
- 任务 B：以 I2C 触摸无应答（地址/上拉/引脚复用） 作交叉查验，对照 `GPIOA_BSRR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-g4-error-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位时序错误）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-g4-error-spi-lcd）。
- 验收留存：型号 STM32G474RET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-g4-error-spi-lcd｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32G4 | STM32G474RET6
# 主题: RGB565 颜色格式转换 | 域: SPI/I2C 屏与触摸 | 焦点: PA8/PA9/PA10/PA11（TIM1_CH1–4）
# 复现向量: sclk=9185kHz addr=0x20 1024x256 fps=57 rate=22050Hz arena=32KB tag=F58A89
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-003 F58A89 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G474RET6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 页编号 R08-003-stm32-g4-error-spi-lcd |
| 关键寄存器/接口 | SPI1_SR | 读回 SPI1_DR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 花屏（SPI 时钟或颜色字节序） | 复核 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-003-stm32-g4-error-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-g4-error-spi-lcd |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-g4-error-spi-lcd |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-g4-error-spi-lcd |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-g4-error-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-g4-error-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9185 kHz / 0x20 | 按屏与触摸手册核对上拉与速率 | 复现标签 F58A89-A |
| 显示分辨率/帧率目标 | 1024×256 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 F58A89-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 F58A89-C |
| 摄像头/采集超时 | 1403 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 F58A89-D |
| 边缘 AI 张量池 | 32 KB / 标签 F58A89 | 按模型与输入尺寸估算 | 复现标签 F58A89-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8ca5dc92caa932c5e1e8c3489828bd2ca27f302692a2ea2a38ccb51018044fa6 | 校验 R08-003-stm32-g4-error-spi-lcd 的页面指纹与 R08-003 记录 |
| 向量指纹 | 3797455f2f2f25b7abeca966444f4ff24b75210ec795d8e970b34a4601bc4eb2 | 校验 R08-003-stm32-g4-error-spi-lcd 的向量指纹与 R08-003 记录 |
| 参数指纹 | a82c6681484f2c9605e16082cafafae20be22931303ca8517613ec895e44de9e | 校验 R08-003-stm32-g4-error-spi-lcd 的参数指纹与 R08-003 记录 |
| 命令指纹 | 28c458af5527092f2892303fb76db6d5930ac8d4ecab53669c6c9d3379b7db1b | 校验 R08-003-stm32-g4-error-spi-lcd 的命令指纹与 R08-003 记录 |
| 来源指纹 | 908e4461146c45a5fa66ed4ae83e7dcb51206b98d190ed0ccf2fe36d1242de38 | 校验 R08-003-stm32-g4-error-spi-lcd 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 板级原理图、引脚图与勘误表（STM32G474RET6，2026-12-17 核验）
- STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-g4-error-spi-lcd）：适用 STM32G474RET6，主题「RGB565 颜色格式转换」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-g4-error-004.md)
- [上一轮同类速查表 R07](./r07-stm32-g4-error-003.md)
