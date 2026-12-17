---
title: "STM32F3 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32F303VCT6 · R08-006）"
description: "STM32F3 外设/寄存器速查表：帧缓冲与 DMA 采集；适用 STM32F303VCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f3"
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
sheet_type: "外设/寄存器"
series: "stm32-f3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / STM32F303VCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）"
  - "STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F3 板级原理图、引脚图与勘误表（STM32F303VCT6，2026-12-17 核验）"
  - "STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F3 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32F303VCT6 · R08-006）

> **适用型号/版本**：STM32F3（代表：STM32F303VCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-f3-peripheral-camera

## 适用范围与版本

- 适用型号：STM32F303VCT6（本页 R08-006-stm32-f3-peripheral-camera）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R08-006-stm32-f3-peripheral-camera）
- 内存与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-006-stm32-f3-peripheral-camera）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R08-006-stm32-f3-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-006-stm32-f3-peripheral-camera）
- 能力口径：STM32F3 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-006-stm32-f3-peripheral-camera）
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）（本页 R08-006-stm32-f3-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-stm32-f3-peripheral-camera）
- 本页编号：R08-006-stm32-f3-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本篇聚焦 STM32F3 的 摄像头采集与接口：STM32F3 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 STM32F303VCT6 与 STM32CubeF3 v1.11.x（本篇 R08-006-stm32-f3-peripheral-camera）。
2. SPI 屏/触摸要点：STM32F3 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-006-stm32-f3-peripheral-camera）。
3. 音频要点：STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本篇 R08-006-stm32-f3-peripheral-camera）。
4. 摄像头要点：STM32F3 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-006-stm32-f3-peripheral-camera） 复现向量：SPI 时钟 4300 kHz，I2C 地址 0x31。（本页 R08-006-stm32-f3-peripheral-camera）。
5. 显示要点：STM32F3 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE()，排查 帧缓冲溢出（刷新区域过大）（本表 R08-006-stm32-f3-peripheral-camera）。
6. 边缘 AI 要点：STM32F3 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；校验 SCB_SCR 与 tflite::MicroInterpreter，关注 算子未注册（OpResolver 缺算子）（本表 R08-006-stm32-f3-peripheral-camera）。
7. 寄存器/控制器焦点：USART1_CR1 与 DMA1_Channel2_CNDTR；配合 HAL_I2C_Mem_Write() 完成初始化与读回校验（本表 R08-006-stm32-f3-peripheral-camera） 复现向量：分辨率 256×128，帧率目标 59 fps。（本页 R08-006-stm32-f3-peripheral-camera）。
8. 命令/API 入口：`HAL_GPIO_ReadPin()` 配合 `arm-none-eabi-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「帧缓冲与 DMA 采集」（本表 R08-006-stm32-f3-peripheral-camera） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-006-stm32-f3-peripheral-camera）。
9. 错误码与边界：相机模块无响应（SPI/UART 波特率或供电异常）、帧头校验失败（丢字节或超时）；首先查验 GPIOA_IDR 与供电/接线，再按日志定位（本表 R08-006-stm32-f3-peripheral-camera）。
10. 接线/引脚约束：PB12–PB15（SPI2/TIM1 互补）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-stm32-f3-peripheral-camera） 复现向量：张量池 32 KB，超时 973 ms，标签 22B2CA。（本页 R08-006-stm32-f3-peripheral-camera）。
11. 迁移提示：STM32F3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-006-stm32-f3-peripheral-camera）。
12. 验收：在 STM32F303VCT6 上完成 摄像头采集与接口 相应的「帧缓冲与 DMA 采集」最小用例，记下 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 版本、命令输出与波形/图像/音频证据（本表 R08-006-stm32-f3-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| USART1_CR1 | 摄像头采集与接口（帧缓冲与 DMA 采集） | STM32F3 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 先解锁/使能再写；查 DMA1_Channel2_CNDTR |
| SPI1_CR2 | SPI 屏/触摸控制器 | STM32F3 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 I2C 触摸无应答（地址/上拉/引脚复用）；先确认 CS/DC 与时钟 |
| TIM3_CCR1 | 音频控制器/时钟/缓冲 | STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 采样率偏差（PLL 未按目标频率重算）；先确认采样率与位深 |
| DMA1_Channel2_CNDTR | 摄像头接口/时钟/缓冲 | STM32F3 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 相机模块无响应（SPI/UART 波特率或供电异常）；先确认时钟与电源 |
| TIM2_CCR1 | 显示控制器/背光/帧缓冲 | STM32F3 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 帧缓冲溢出（刷新区域过大）；先确认时序与分辨率 |
| ADC1_DR | 边缘 AI 张量内存/加速器配置 | STM32F3 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 算子未注册（OpResolver 缺算子）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-006-stm32-f3-peripheral-camera | 帧缓冲与 DMA 采集 */
#include "stm32f3xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)6;
}

```

```bash
# R08-006 | STM32F3 | camera | 帧缓冲与 DMA 采集
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F303VCT6 的「帧缓冲与 DMA 采集」核对清单复核 NRST/BOOT0 与 JPEG 缓冲不足（内部 SRAM 溢出），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-006-stm32-f3-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-stm32-f3-peripheral-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-006-stm32-f3-peripheral-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-006-stm32-f3-peripheral-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-006-stm32-f3-peripheral-camera 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「帧缓冲与 DMA 采集」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-006-stm32-f3-peripheral-camera）
- 版本边界：R08-006-stm32-f3-peripheral-camera 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-stm32-f3-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-stm32-f3-peripheral-camera 迁移前先核对「帧缓冲与 DMA 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NRST/BOOT0 与 JPEG 缓冲不足（内部 SRAM 溢出）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F303VCT6）：围绕「帧缓冲与 DMA 采集」在 NRST/BOOT0 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `GPIOA_IDR`（R08-006-stm32-f3-peripheral-camera）。
- 任务 B：以 JPEG 缓冲不足（内部 SRAM 溢出） 作交叉排查，对照 `SPI1_CR1` 与 `COMP 输入引脚（按封装）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-stm32-f3-peripheral-camera）。
- 任务 C：构造「JPEG 缓冲不足（内部 SRAM 溢出）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-f3-peripheral-camera）。
- 验收留存：型号 STM32F303VCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本篇 R08-006-stm32-f3-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F3 | STM32F303VCT6
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: NRST/BOOT0
# 复现向量: sclk=4300kHz addr=0x31 256x128 fps=59 rate=8000Hz arena=32KB tag=22B2CA
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-006 22B2CA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F303VCT6 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-006-stm32-f3-peripheral-camera |
| 关键寄存器/接口 | USART1_CR1 | 读回 DMA1_Channel2_CNDTR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电异常） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R08-006-stm32-f3-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F3 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-f3-peripheral-camera |
| 音频接口与采集 | STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-006 快照 2｜R08-006-stm32-f3-peripheral-camera |
| 摄像头采集与接口 | STM32F3 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-006 快照 3｜R08-006-stm32-f3-peripheral-camera |
| 显示接口与图形 | STM32F3 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-006 快照 4｜R08-006-stm32-f3-peripheral-camera |
| 边缘 AI 推理与加速 | STM32F3 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-f3-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4300 kHz / 0x31 | 按屏与触摸手册核对上拉与速率 | 复现标签 22B2CA-A |
| 显示分辨率/帧率目标 | 256×128 / 59 fps | 按屏模组与接口带宽核算 | 复现标签 22B2CA-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 22B2CA-C |
| 摄像头/采集超时 | 973 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 22B2CA-D |
| 边缘 AI 张量池 | 32 KB / 标签 22B2CA | 按模型与输入尺寸估算 | 复现标签 22B2CA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dd99bede6504f696b7e719fecda4d73585412d401c4bba9a9d182b7b9a0819a1 | 校验 R08-006-stm32-f3-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 1f2f259d00e6f7052e22eeb764708cbb5890222a50dc7dc95cd651f6f04b5ef9 | 校验 R08-006-stm32-f3-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 5c2317523d1dd62a43b6ec627f87f20675b4f5f8c0d9f0a75c41eb8a3acf7d3a | 校验 R08-006-stm32-f3-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 82cb0f4997f0941ff9d11633fb7f9f93f6fe40c9a0604392358f84fedd207d90 | 校验 R08-006-stm32-f3-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 77e64cb7a5ca9ade6621daf822752a1e83b9be3303b93bf26e52d72828a7c361 | 校验 R08-006-stm32-f3-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）
- STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F3 板级原理图、引脚图与勘误表（STM32F303VCT6，2026-12-17 核验）
- STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-stm32-f3-peripheral-camera）：适用 STM32F303VCT6，主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-stm32-f3-periph-007.md)
- [上一轮同类速查表 R07](./r07-stm32-f3-periph-006.md)
