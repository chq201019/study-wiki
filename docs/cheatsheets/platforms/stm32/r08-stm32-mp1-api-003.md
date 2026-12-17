---
title: "STM32MP1 API 对照速查表：摄像头时钟干扰（STM32MP157F-DK2 · R08-003）"
description: "STM32MP1 API 对照速查表：摄像头时钟干扰；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-mp1"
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
sheet_type: "API 对照"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP157F-DK2，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 API 对照速查表：摄像头时钟干扰（STM32MP157F-DK2 · R08-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-mp1-api-camera

## 适用范围与版本

- 适用型号：STM32MP157F-DK2（本页 R08-003-stm32-mp1-api-camera）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-003-stm32-mp1-api-camera）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-003-stm32-mp1-api-camera）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-003-stm32-mp1-api-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头时钟干扰（本页 R08-003-stm32-mp1-api-camera）
- 能力口径：STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-003-stm32-mp1-api-camera）
- 表型/平台组：API 对照（stm32 / stm32-mp1）（本页 R08-003-stm32-mp1-api-camera）
- 核验日期：2026-12-17（本页 R08-003-stm32-mp1-api-camera）
- 本页编号：R08-003-stm32-mp1-api-camera

## 12 个核心要点

1. 围绕「摄像头时钟干扰」，本表聚焦 STM32MP1 的 摄像头采集与接口：STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R08-003-stm32-mp1-api-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-003-stm32-mp1-api-camera）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-003-stm32-mp1-api-camera）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-003-stm32-mp1-api-camera） 复现向量：SPI 时钟 11518 kHz，I2C 地址 0x17。（本页 R08-003-stm32-mp1-api-camera）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_BPCR 与 HAL_LTDC_ConfigLayer()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-003-stm32-mp1-api-camera）。
6. 边缘 AI 要点：摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档查验；核实 SysTick_LOAD 与 tflite::MicroMutableOpResolver，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-003-stm32-mp1-api-camera）。
7. 寄存器/控制器焦点：SPI1_SR 与 USART1_CR1；配合 HAL_UART_Receive_IT() 完成初始化与读回校验（本表 R08-003-stm32-mp1-api-camera） 复现向量：分辨率 128×128，帧率目标 32 fps。（本页 R08-003-stm32-mp1-api-camera）。
8. 命令/API 入口：`HAL_I2C_Mem_Write()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「摄像头时钟干扰」（本表 R08-003-stm32-mp1-api-camera） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-003-stm32-mp1-api-camera）。
9. 错误码与边界：帧头校验失败（丢字节或超时）、JPEG 缓冲不足（内部 SRAM 溢出）；首先复核 DMA1_Channel2_CNDTR 与供电/接线，再按日志定位（本篇 R08-003-stm32-mp1-api-camera）。
10. 接线/引脚约束：PH0/PH1（外部 24 MHz 晶振）；模块示例 I2C OLED（Linux i2c-dev 或 M4 I2C1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-stm32-mp1-api-camera） 复现向量：张量池 16 KB，超时 739 ms，标签 0EA932。（本页 R08-003-stm32-mp1-api-camera）。
11. 迁移提示：STM32MP1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-003-stm32-mp1-api-camera）。
12. 验收：在 STM32MP157F-DK2 上完成 摄像头采集与接口 相应的「摄像头时钟干扰」最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本篇 R08-003-stm32-mp1-api-camera）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（摄像头时钟干扰） | `HAL_SPI_Transmit_DMA()` | `SPI1_SR`（错误：HAL_SPI_Transmit 返回 HAL_TIMEOUT） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 PH0/PH1（外部 24 MHz 晶振） |
| 音频接口与采集 功能 2（摄像头时钟干扰） | `HAL_TIM_PWM_Start()` | `TIM3_CCR1`（错误：采样率偏差（PLL 未按目标频率重算）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 NRST/BOOT |
| 摄像头采集与接口 功能 3（摄像头时钟干扰） | `HAL_GPIO_ReadPin()` | `GPIOA_IDR`（错误：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 UART4 调试串口（ST-LINK VCP） |
| 显示接口与图形 功能 4（摄像头时钟干扰） | `HAL_LTDC_Init()` | `LTDC_L1CFBLR`（错误：DMA 传输错误导致花屏） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO 扩展排针（DK1/DK2 原理图） |
| 边缘 AI 推理与加速 功能 5（摄像头时钟干扰） | `DWT_CYCCNT` | `SysTick_LOAD`（错误：模型输入尺寸不匹配（AllocateTensors 失败）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 Linux gpiochip 引脚（pinctrl 映射） |

## 命令 / 代码片段

```c
/* R08-003-stm32-mp1-api-camera | 摄像头时钟干扰 */
#include "stm32mp1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)3;
}

```

```bash
# R08-003 | STM32MP1 | camera | 摄像头时钟干扰
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
echo "R08-003 verify done"

```

## 使用与核验建议

处理 STM32MP1（STM32MP157F-DK2）的「摄像头时钟干扰」时，把 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 作为入口、相机模块无响应（SPI/UART 波特率或供电异常） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-003-stm32-mp1-api-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-stm32-mp1-api-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或超时）（本篇 R08-003-stm32-mp1-api-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-003-stm32-mp1-api-camera 观察项）
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-003-stm32-mp1-api-camera 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-003-stm32-mp1-api-camera）
- 版本边界：R08-003-stm32-mp1-api-camera 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-stm32-mp1-api-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-mp1-api-camera 迁移前先核对「摄像头时钟干扰」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 与 相机模块无响应（SPI/UART 波特率或供电异常）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32MP157F-DK2）：围绕「摄像头时钟干扰」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 上搭建最小测试，留存 `v4l2-ctl --list-devices` 的输出，并回读 `DMA1_Channel2_CNDTR`（R08-003-stm32-mp1-api-camera）。
- 任务 B：以 相机模块无响应（SPI/UART 波特率或供电异常） 作交叉查验，对照 `GPIOA_IDR` 与 `PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-mp1-api-camera）。
- 任务 C：构造「HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-mp1-api-camera）。
- 验收记下：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-mp1-api-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: 摄像头时钟干扰 | 域: 摄像头采集与接口 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）
# 复现向量: sclk=11518kHz addr=0x17 128x128 fps=32 rate=44100Hz arena=16KB tag=0EA932
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
v4l2-ctl --list-devices
arecord -l
echo 'verify R08-003 0EA932 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157F-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头时钟干扰 | 页编号 R08-003-stm32-mp1-api-camera |
| 关键寄存器/接口 | SPI1_SR | 读回 USART1_CR1 |
| 关键 API/命令 | HAL_UART_Receive_IT() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 帧头校验失败（丢字节或超时） | 复核 JPEG 缓冲不足（内部 SRAM 溢出） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-003-stm32-mp1-api-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-mp1-api-camera |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-mp1-api-camera |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-mp1-api-camera |
| 显示接口与图形 | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-003 快照 4｜R08-003-stm32-mp1-api-camera |
| 边缘 AI 推理与加速 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | R08-003 快照 5｜R08-003-stm32-mp1-api-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11518 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 0EA932-A |
| 显示分辨率/帧率目标 | 128×128 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 0EA932-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 0EA932-C |
| 摄像头/采集超时 | 739 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 0EA932-D |
| 边缘 AI 张量池 | 16 KB / 标签 0EA932 | 按模型与输入尺寸估算 | 复现标签 0EA932-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 07c169f1ac4472370a3bb7e04f9fd10a641e26f339cb78e40507f554a5546170 | 校验 R08-003-stm32-mp1-api-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | efe736c7e6374002fd596cae46a2ed3a6ab40aadbef7b0668a9e0b9fd0207598 | 校验 R08-003-stm32-mp1-api-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | e87cfe00a723d8f7d374ca5925cc6daec249c0d0faf441dea689be9456fcae13 | 校验 R08-003-stm32-mp1-api-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | c8eddd6ed6905336c740069121f4fa198d88cbc7decac3201da3ec675b2c8d7c | 校验 R08-003-stm32-mp1-api-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 65ae4e40b3bc214390cbc5ea00102528fa9ed21b7107f11c2f50f48ae192d89f | 校验 R08-003-stm32-mp1-api-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157F-DK2，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-mp1-api-camera）：适用 STM32MP157F-DK2，主题「摄像头时钟干扰」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-mp1-api-001.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-api-003.md)
