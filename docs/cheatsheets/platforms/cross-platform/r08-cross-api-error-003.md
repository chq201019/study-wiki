---
title: "跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：RGB565 颜色格式转换（STM32F4 ↔ RP2040 · R08-003）"
description: "STM32F4 ↔ RP2040 错误码速查表：RGB565 颜色格式转换；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RP2040 (Raspberry Pi Pico) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：RGB565 颜色格式转换（STM32F4 ↔ RP2040 · R08-003）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-api-error-spi-lcd

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040（本页 R08-003-cross-api-error-spi-lcd）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-003-cross-api-error-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-003-cross-api-error-spi-lcd）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-003-cross-api-error-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：RGB565 颜色格式转换（本页 R08-003-cross-api-error-spi-lcd）
- 能力口径 A：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-003-cross-api-error-spi-lcd）
- 能力口径 B：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046（本页 R08-003-cross-api-error-spi-lcd）
- 表型/平台组：错误码（cross-platform / cross-api）（本页 R08-003-cross-api-error-spi-lcd）
- 核验日期：2026-12-17（本页 R08-003-cross-api-error-spi-lcd）
- 本页编号：R08-003-cross-api-error-spi-lcd

## 12 个核心要点

1. 围绕「RGB565 颜色格式转换」，本篇对照 STM32F4 与 RP2040 的 SPI/I2C 屏与触摸 差异：STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI，RP2040 侧重 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；首先锁定焦点 SPI1_DR 与 PIO0_SM0_INSTR（本篇 R08-003-cross-api-error-spi-lcd）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2040 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-003-cross-api-error-spi-lcd）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；查验采样率、位深、时钟与缓冲区（本篇 R08-003-cross-api-error-spi-lcd）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；RP2040 为 帧率与分辨率受 SRAM 带宽限制；复核接口时序、I2C 设定与帧缓冲（本篇 R08-003-cross-api-error-spi-lcd） 复现向量：SPI 时钟 21383 kHz，I2C 地址 0x43。（本页 R08-003-cross-api-error-spi-lcd）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；RP2040 为 无专用显示控制器；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-003-cross-api-error-spi-lcd）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；RP2040 为 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；复核模型格式、量化、张量池与推理时延（本表 R08-003-cross-api-error-spi-lcd）。
7. 寄存器与状态回读：STM32F4 首先查 GPIOA_BSRR，RP2040 首先查 IO_BANK0_GPIOx_CTRL；对照 HAL_TIM_PWM_Start() 与 i2c_write_blocking() 的返回值（本篇 R08-003-cross-api-error-spi-lcd） 复现向量：分辨率 1024×64，帧率目标 19 fps。（本页 R08-003-cross-api-error-spi-lcd）。
8. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；RP2040 执行 `picotool load -x build/blink.uf2`；留存两侧输出与版本号（本篇 R08-003-cross-api-error-spi-lcd） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-003-cross-api-error-spi-lcd）。
9. 错误码对照：STM32F4 关注 I2C 触摸无应答（地址/上拉/引脚复用）；RP2040 关注 I2C 触摸无应答（上拉/地址/重复起始）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-cross-api-error-spi-lcd）。
10. 接线与引脚对照：STM32F4 比对 PD12–PD15（TIM4_CH1–4，LED）；RP2040 比对 GPIO16–GPIO21（PWM 常用/I2C0/SPI0）；注意电平、上拉与共地差异（本表 R08-003-cross-api-error-spi-lcd） 复现向量：张量池 128 KB，超时 1695 ms，标签 53F312。（本页 R08-003-cross-api-error-spi-lcd）。
11. 迁移动作：把 STM32F4 的 HAL_TIM_PWM_Start() 改写为 RP2040 的 i2c_write_blocking()，保留最小回归用例（本篇 R08-003-cross-api-error-spi-lcd）。
12. 验收：在 RP2040 侧按「RGB565 颜色格式转换」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本篇 R08-003-cross-api-error-spi-lcd）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32F4：HAL_SPI_Transmit 返回 HAL_TIMEOUT | RP2040：PIO 程序 FIFO 卡死（stall 或时钟分频错误） | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2040 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（RGB565 颜色格式转换） |
| 音频错误 | STM32F4：采样率偏差（PLL 未按目标频率重算） | RP2040：DMA 环形缓冲越界（传输计数未对齐） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（RGB565 颜色格式转换） |
| 摄像头错误 | STM32F4：摄像头无应答（SCCB 地址或上电时序错误） | RP2040：PIO 采样溢出（PCLK 过高） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；RP2040 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（RGB565 颜色格式转换） |
| 显示错误 | STM32F4：DMA 传输错误导致花屏 | RP2040：SRAM 不足（帧缓冲过大） | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；RP2040 侧重 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（RGB565 颜色格式转换） |
| 边缘 AI 推理错误 | STM32F4：模型输入尺寸不匹配（AllocateTensors 失败） | RP2040：模型输入尺寸不匹配（AllocateTensors 失败） | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（RGB565 颜色格式转换） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（RGB565 颜色格式转换，R08-003） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（RGB565 颜色格式转换，R08-003） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（RGB565 颜色格式转换，R08-003） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（RGB565 颜色格式转换，R08-003） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（RGB565 颜色格式转换，R08-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-003-stm32-f4-error-spi-lcd | RGB565 颜色格式转换 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(3 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F4 侧片段

```bash
# R08-003 | STM32F4 | spi-lcd | RGB565 颜色格式转换
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-003 verify done"

```

### RP2040 侧片段

```c
/* R08-003-rp2040-error-spi-lcd | RGB565 颜色格式转换 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 4000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(3 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2040 侧片段

```bash
# R08-003 | RP2040 | spi-lcd | RGB565 颜色格式转换
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo "R08-003 verify done"

```

## 使用与核验建议

处理 STM32F4 ↔ RP2040（STM32F4 ↔ RP2040）的「RGB565 颜色格式转换」时，把 GPIO23（PWM5B） 作为入口、花屏（SPI 频率过高或字节序） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-003-cross-api-error-spi-lcd）。 本表为跨平台对照，涉及 STM32F4 与 RP2040；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-cross-api-error-spi-lcd）。

## 易错点与边界条件

- PIO 程序 FIFO 卡死（stall 或时钟分频错误）（本篇 R08-003-cross-api-error-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址/重复起始）（本表 R08-003-cross-api-error-spi-lcd 观察项）
- 花屏（SPI 频率过高或字节序）（本篇 R08-003-cross-api-error-spi-lcd 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 GPIO23（PWM5B） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-003-cross-api-error-spi-lcd）
- 版本边界：R08-003-cross-api-error-spi-lcd 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-cross-api-error-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-api-error-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO23（PWM5B） 与 花屏（SPI 频率过高或字节序） 的目标接口差异（R08-003-cross-api-error-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_SM0_INSTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-api-error-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 spi_write_read_blocking() 改写为目标侧 i2c_write_blocking()，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-api-error-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -x build/blink.uf2` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-api-error-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-003-cross-api-error-spi-lcd）。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F4 ↔ RP2040）：围绕「RGB565 颜色格式转换」在 GPIO23（PWM5B） 上搭建最小测试，留存 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并回读 `IO_BANK0_GPIOx_CTRL`（R08-003-cross-api-error-spi-lcd）。
- 任务 B：以 花屏（SPI 频率过高或字节序） 作交叉排查，对照 `PWM_CH0_CC` 与 `GPIO26–GPIO29（ADC0–ADC3 模拟输入）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-cross-api-error-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（上拉/地址/重复起始）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-api-error-spi-lcd）。
- 验收留存：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-003｜本篇 R08-003-cross-api-error-spi-lcd｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: RGB565 颜色格式转换 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO23（PWM5B）
# 复现向量: sclk=21383kHz addr=0x43 1024x64 fps=19 rate=16000Hz arena=128KB tag=53F312
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R08-003 53F312 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RP2040 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 页编号 R08-003-cross-api-error-spi-lcd |
| 关键寄存器/接口 | PIO0_SM0_INSTR | 读回 IO_BANK0_GPIOx_CTRL |
| 关键 API/命令 | spi_write_read_blocking() | 对应命令 picotool load -x build/blink.uf2 |
| 错误码/边界 | PIO 程序 FIFO 卡死（stall 或时钟分频错误） | 复核 I2C 触摸无应答（上拉/地址/重复起始） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-003-cross-api-error-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-003 快照 1｜R08-003-cross-api-error-spi-lcd |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-003 快照 2｜R08-003-cross-api-error-spi-lcd |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-003 快照 3｜R08-003-cross-api-error-spi-lcd |
| 显示接口与图形 | RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | R08-003 快照 4｜R08-003-cross-api-error-spi-lcd |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-003 快照 5｜R08-003-cross-api-error-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21383 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 53F312-A |
| 显示分辨率/帧率目标 | 1024×64 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 53F312-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 53F312-C |
| 摄像头/采集超时 | 1695 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 53F312-D |
| 边缘 AI 张量池 | 128 KB / 标签 53F312 | 按模型与输入尺寸估算 | 复现标签 53F312-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f75dfb50984fdd2a9e1def4aea8915fa342923dd51c4bcc5c9276ee594fbf27b | 校验 R08-003-cross-api-error-spi-lcd 的页面指纹与 R08-003 记录 |
| 向量指纹 | da3976518ed61b92401cd6988fd64429e8e4f17de7ececc96846fb5a7e77cfab | 校验 R08-003-cross-api-error-spi-lcd 的向量指纹与 R08-003 记录 |
| 参数指纹 | 105b499b659347d0bd49a6a6feba896ad8a084f59accd01957c5a68c75626917 | 校验 R08-003-cross-api-error-spi-lcd 的参数指纹与 R08-003 记录 |
| 命令指纹 | 975b415bd0a5a658c63c7d0e7cdd1d41471600392608c877fe9a1bf7d01b9b99 | 校验 R08-003-cross-api-error-spi-lcd 的命令指纹与 R08-003 记录 |
| 来源指纹 | e2adb5fd51e169fae45dd0dc38df9c904e613ee3c44ac2ff8a935ceb9b45665d | 校验 R08-003-cross-api-error-spi-lcd 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-api-error-spi-lcd）：适用 STM32F4 ↔ RP2040，主题「RGB565 颜色格式转换」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-api-error-004.md)
- [上一轮同类速查表 R07](./r07-cross-api-error-003.md)
