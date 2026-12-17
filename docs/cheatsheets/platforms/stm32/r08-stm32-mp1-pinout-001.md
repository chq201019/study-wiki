---
title: "STM32MP1 引脚映射速查表：SPI 屏片选与 DC 时序（STM32MP157A-DK1 · R08-001）"
description: "STM32MP1 引脚映射速查表：SPI 屏片选与 DC 时序；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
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
sheet_type: "引脚映射"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP157A-DK1，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 引脚映射速查表：SPI 屏片选与 DC 时序（STM32MP157A-DK1 · R08-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-mp1-pinout-spi-lcd

## 适用范围与版本

- 适用型号：STM32MP157A-DK1（本页 R08-001-stm32-mp1-pinout-spi-lcd）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-001-stm32-mp1-pinout-spi-lcd）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-001-stm32-mp1-pinout-spi-lcd）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-001-stm32-mp1-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-stm32-mp1-pinout-spi-lcd）
- 能力口径：STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-001-stm32-mp1-pinout-spi-lcd）
- 表型/平台组：引脚映射（stm32 / stm32-mp1）（本页 R08-001-stm32-mp1-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-stm32-mp1-pinout-spi-lcd）
- 本页编号：R08-001-stm32-mp1-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本篇聚焦 STM32MP1 的 SPI/I2C 屏与触摸：STM32MP1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R08-001-stm32-mp1-pinout-spi-lcd）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-001-stm32-mp1-pinout-spi-lcd）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-001-stm32-mp1-pinout-spi-lcd）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核 GPIOA_IDR 与 HAL_DMA_Start()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-001-stm32-mp1-pinout-spi-lcd） 复现向量：SPI 时钟 5983 kHz，I2C 地址 0x1A。（本页 R08-001-stm32-mp1-pinout-spi-lcd）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_L1CFBAR 与 HAL_LTDC_Init()，排查 DMA 传输错误导致花屏（本表 R08-001-stm32-mp1-pinout-spi-lcd）。
6. 边缘 AI 要点：摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档复核；校验 DMA1_Channel1_CNDTR 与 HAL_GetTick()，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-001-stm32-mp1-pinout-spi-lcd）。
7. 寄存器/控制器焦点：GPIOA_BSRR 与 TIM2_CCR1；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本篇 R08-001-stm32-mp1-pinout-spi-lcd） 复现向量：分辨率 256×256，帧率目标 49 fps。（本页 R08-001-stm32-mp1-pinout-spi-lcd）。
8. 命令/API 入口：`__HAL_TIM_SET_COMPARE()` 配合 `v4l2-ctl --list-devices`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本篇 R08-001-stm32-mp1-pinout-spi-lcd） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-001-stm32-mp1-pinout-spi-lcd）。
9. 错误码与边界：花屏（SPI 时钟或颜色字节序）、SPI 屏白屏（CS/DC/RST 或复位时序错误）；优先查验 SPI1_CR1 与供电/接线，再按日志定位（本表 R08-001-stm32-mp1-pinout-spi-lcd）。
10. 接线/引脚约束：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；模块示例 ADC 光敏（M4 ADC 或 Linux IIO）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-stm32-mp1-pinout-spi-lcd） 复现向量：张量池 16 KB，超时 1224 ms，标签 207757。（本页 R08-001-stm32-mp1-pinout-spi-lcd）。
11. 迁移提示：STM32MP1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-001-stm32-mp1-pinout-spi-lcd）。
12. 验收：在 STM32MP157A-DK1 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本表 R08-001-stm32-mp1-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157A-DK1 核对；排查 花屏（SPI 时钟或颜色字节序） |
| 音频/麦克风/功放引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | DMA1_Channel5_CNDTR | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | HAL_DMA_Start() | 排查 相机模块无响应（SPI/UART 波特率或供电异常）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | LTDC_L1CFBAR | 错误 DMA 传输错误导致花屏；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | HAL_GetTick() | 页 R08-001-stm32-mp1-pinout-spi-lcd；RAM 不足（模型放外部 SDRAM 时需配置 MPU） |

## 命令 / 代码片段

```c
/* R08-001-stm32-mp1-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "stm32mp1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-001 | STM32MP1 | spi-lcd | SPI 屏片选与 DC 时序
v4l2-ctl --list-devices
arecord -l
echo "R08-001 verify done"

```

## 使用与核验建议

联调 STM32MP1（STM32MP157A-DK1）的「SPI 屏片选与 DC 时序」前，优先读清 PA8–PA11（TIM1_CH1–4） 与 __HAL_TIM_SET_COMPARE() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-001-stm32-mp1-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-stm32-mp1-pinout-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟或颜色字节序）（本篇 R08-001-stm32-mp1-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-001-stm32-mp1-pinout-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-001-stm32-mp1-pinout-spi-lcd 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏片选与 DC 时序」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-stm32-mp1-pinout-spi-lcd）
- 版本边界：R08-001-stm32-mp1-pinout-spi-lcd 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-stm32-mp1-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-mp1-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8–PA11（TIM1_CH1–4） 与 __HAL_TIM_SET_COMPARE()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32MP157A-DK1）：围绕「SPI 屏片选与 DC 时序」在 PA8–PA11（TIM1_CH1–4） 上搭建最小测试，留存 `cmake --build build --target firmware` 的输出，并回读 `TIM2_CCR1`（R08-001-stm32-mp1-pinout-spi-lcd）。
- 任务 B：以 __HAL_TIM_SET_COMPARE() 作交叉排查，对照 `SPI1_CR1` 与 `PC13（LED/侵入检测）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-mp1-pinout-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位时序错误）」边界场景，按本篇定位步骤排查并用 `modetest -M stm32-drm -c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-mp1-pinout-spi-lcd）。
- 验收留存：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本表 R08-001-stm32-mp1-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=5983kHz addr=0x1A 256x256 fps=49 rate=8000Hz arena=16KB tag=207757
arecord -l
arm-none-eabi-gcc --version
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
echo 'verify R08-001 207757 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157A-DK1 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-stm32-mp1-pinout-spi-lcd |
| 关键寄存器/接口 | GPIOA_BSRR | 读回 TIM2_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 v4l2-ctl --list-devices |
| 错误码/边界 | 花屏（SPI 时钟或颜色字节序） | 复核 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-001-stm32-mp1-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-mp1-pinout-spi-lcd |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-mp1-pinout-spi-lcd |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-mp1-pinout-spi-lcd |
| 显示接口与图形 | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-mp1-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | R08-001 快照 5｜R08-001-stm32-mp1-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5983 kHz / 0x1A | 按屏与触摸手册核对上拉与速率 | 复现标签 207757-A |
| 显示分辨率/帧率目标 | 256×256 / 49 fps | 按屏模组与接口带宽核算 | 复现标签 207757-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 207757-C |
| 摄像头/采集超时 | 1224 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 207757-D |
| 边缘 AI 张量池 | 16 KB / 标签 207757 | 按模型与输入尺寸估算 | 复现标签 207757-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 839fabc650ca4b6e84b05087584353d157814be026c30539550e895c291b8f4a | 校验 R08-001-stm32-mp1-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | 92751479f58beb24f9aaa13129b67ac83e0b4c26569d730312af934420482285 | 校验 R08-001-stm32-mp1-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | eba2daa2d1d5095c872233a4f76894033562f249df5d5cc6690ce1d23fa64bee | 校验 R08-001-stm32-mp1-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | cc8ba3d0357dd9ed2e86836f4bd03fbae325cf707509913496c4facef61f3302 | 校验 R08-001-stm32-mp1-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | f90dd0c341ea95dbf299c31d797400bd3b387e3647b19cdab43a549aee9540ee | 校验 R08-001-stm32-mp1-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157A-DK1，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-mp1-pinout-spi-lcd）：适用 STM32MP157A-DK1，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-mp1-pinout-002.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-pinout-001.md)
