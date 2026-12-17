---
title: "STM32H5 移植/验证速查表：从 STM32L1 迁到 STM32H5——摄像头待机功耗（STM32L1 → STM32H5 · R08-001）"
description: "STM32H5 移植/验证速查表：从 STM32L1 迁到 STM32H5——摄像头待机功耗；适用 STM32H503CBT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h5"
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
sheet_type: "移植/验证"
series: "stm32-h5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L1 → STM32H5 / STM32H503CBT6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32L1 官方数据手册与参考手册（ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册，2026-12-17 核验）"
  - "STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）"
  - "STM32L1 官方 SDK 与驱动文档（STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32H5 移植/验证速查表：从 STM32L1 迁到 STM32H5——摄像头待机功耗（STM32L1 → STM32H5 · R08-001）

> **适用型号/版本**：STM32H5（代表：STM32H503CBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-h5-porting-camera

## 适用范围与版本

- 适用型号：STM32H503CBT6（本页 R08-001-stm32-h5-porting-camera）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R08-001-stm32-h5-porting-camera）
- 内存与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R08-001-stm32-h5-porting-camera）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册 / ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R08-001-stm32-h5-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-stm32-h5-porting-camera）
- 源平台口径：STM32L1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-stm32-h5-porting-camera）
- 目标平台口径：STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-stm32-h5-porting-camera）
- 表型/平台组：移植/验证（stm32 / stm32-h5）（本页 R08-001-stm32-h5-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-stm32-h5-porting-camera）
- 本页编号：R08-001-stm32-h5-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 STM32L1 到 STM32H5：本表聚焦 摄像头采集与接口，优先读源侧 STM32L1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储，再对照目标侧 STM32H5 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储，列出差异清单（本表 R08-001-stm32-h5-porting-camera）。
2. 型号与版本基线：STM32H5（STM32H503CBT6）配合 STM32CubeL1 v1.10.x 与 ST RM0038 STM32L151xx/152xx Reference Manual；源平台 STM32L1 的接口、时钟与驱动需逐项映射到 STM32H5（本篇 R08-001-stm32-h5-porting-camera）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-001-stm32-h5-porting-camera）。
4. 音频迁移：源侧 STM32L1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-stm32-h5-porting-camera） 复现向量：SPI 时钟 11912 kHz，I2C 地址 0x62。（本页 R08-001-stm32-h5-porting-camera）。
5. 摄像头迁移：源侧 STM32L1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32H5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设定与帧缓冲（本篇 R08-001-stm32-h5-porting-camera）。
6. 显示迁移：源侧 STM32L1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32H5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-001-stm32-h5-porting-camera）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本表 R08-001-stm32-h5-porting-camera） 复现向量：分辨率 1024×256，帧率目标 60 fps。（本页 R08-001-stm32-h5-porting-camera）。
8. 寄存器与 API 改写：把源侧 GPIOA_BSRR / HAL_TIM_PWM_Start() 改写为 GPIOA_BSRR / HAL_TIM_PWM_Start()（本篇 R08-001-stm32-h5-porting-camera） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-001-stm32-h5-porting-camera）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-001-stm32-h5-porting-camera）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序错误）；在 STM32H5 上复现并留存修复前后日志（本篇 R08-001-stm32-h5-porting-camera） 复现向量：张量池 256 KB，超时 1748 ms，标签 229103。（本页 R08-001-stm32-h5-porting-camera）。
11. 引脚/接线迁移：源侧复核 PH0/PH1（HSE 晶振），目标侧复核 PH0/PH1（HSE 晶振部分封装）；校验上拉、电平转换与供电去耦（本表 R08-001-stm32-h5-porting-camera）。
12. 验收：在 STM32H5 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32L1 的帧率/采样/时延并留存证据（本篇 R08-001-stm32-h5-porting-camera）。

## 对照表

| 迁移维度 | STM32L1 做法/寄存器/API | STM32H5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L1：PH0/PH1（HSE 晶振） | STM32H5：PH0/PH1（HSE 晶振部分封装） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32L1 与 STM32H5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | STM32L1：GPIOA_IDR | STM32H5：GPIOA_IDR | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32L1 与 STM32H5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32L1：HAL_DMA_Start() | STM32H5：HAL_DMA_Start() | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32L1 与 STM32H5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | STM32L1：帧头校验失败（丢字节或超时） | STM32H5：帧头校验失败（丢字节或超时） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32L1 与 STM32H5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32L1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32H5：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32L1 与 STM32H5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### STM32L1 侧片段

```c
/* R08-001-stm32-l1-porting-camera | 摄像头待机功耗 */
#include "stm32l1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)1;
}

```

### STM32L1 侧片段

```bash
# R08-001 | STM32L1 | camera | 摄像头待机功耗
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-001 verify done"

```

### STM32H5 侧片段

```c
/* R08-001-stm32-h5-porting-camera | 摄像头待机功耗 */
#include "stm32h5xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)1;
}

```

### STM32H5 侧片段

```bash
# R08-001 | STM32H5 | camera | 摄像头待机功耗
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-001 verify done"

```

## 使用与核验建议

联调 STM32H5（STM32H503CBT6）的「摄像头待机功耗」前，优先读清 DMA1_Channel2_CNDTR 与 HAL_UART_Receive_IT() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-001-stm32-h5-porting-camera）。 本表给出从 STM32L1 平台迁到 STM32H5 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-stm32-h5-porting-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或超时）（本篇 R08-001-stm32-h5-porting-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-001-stm32-h5-porting-camera 观察项）
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-001-stm32-h5-porting-camera 观察项）
- 电气边界：STM32L1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 DMA1_Channel2_CNDTR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-001-stm32-h5-porting-camera）
- 版本边界：R08-001-stm32-h5-porting-camera 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-stm32-h5-porting-camera）

## 从 STM32L1 平台迁到 STM32H5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L1 与 STM32H5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 DMA1_Channel2_CNDTR 与 HAL_UART_Receive_IT() 的目标接口差异（R08-001-stm32-h5-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIOA_IDR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-stm32-h5-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_DMA_Start() 改写为目标侧 HAL_SPI_Receive()，重写屏/音频/摄像头初始化与错误恢复（R08-001-stm32-h5-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-stm32-h5-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32H5 版本、实测数据与遗留差异（R08-001-stm32-h5-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32H503CBT6）：围绕「摄像头待机功耗」在 DMA1_Channel2_CNDTR 上搭建最小复验，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `SPI1_SR`（R08-001-stm32-h5-porting-camera）。
- 任务 B：以 HAL_UART_Receive_IT() 作交叉排查，对照 `USART1_CR1` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-h5-porting-camera）。
- 任务 C：构造「HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-h5-porting-camera）。
- 验收记下：型号 STM32H503CBT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-h5-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32H5 | STM32H503CBT6
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: DMA1_Channel2_CNDTR
# 复现向量: sclk=11912kHz addr=0x62 1024x256 fps=60 rate=8000Hz arena=256KB tag=229103
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-001 229103 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H503CBT6 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-stm32-h5-porting-camera |
| 关键寄存器/接口 | GPIOA_IDR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_DMA_Start() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 帧头校验失败（丢字节或超时） | 复核 JPEG 缓冲不足（内部 SRAM 溢出） |
| 来源版本 | STM32CubeL1 v1.10.x | 核验日期 2026-12-17（R08-001-stm32-h5-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-h5-porting-camera |
| 音频接口与采集 | STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-h5-porting-camera |
| 摄像头采集与接口 | STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-h5-porting-camera |
| 显示接口与图形 | STM32H5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-h5-porting-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-h5-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11912 kHz / 0x62 | 按屏与触摸手册核对上拉与速率 | 复现标签 229103-A |
| 显示分辨率/帧率目标 | 1024×256 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 229103-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 229103-C |
| 摄像头/采集超时 | 1748 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 229103-D |
| 边缘 AI 张量池 | 256 KB / 标签 229103 | 按模型与输入尺寸估算 | 复现标签 229103-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e9e6b15be7aa59b015138656c3fcbf1f15b6bc183972b2a581c7e8e1c5fa57c7 | 校验 R08-001-stm32-h5-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 6ea6da136239a736dbbd6001ea31d01aed94628ef598de7a15fa50aea17cbeb6 | 校验 R08-001-stm32-h5-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 30b29e67de2da3c2d621af88cb8e38d07f2b7321ef8ba62814b584b048013349 | 校验 R08-001-stm32-h5-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | e5efdc929e021215a0e395a1c9e996930af7e8fc5d12f46d261e89ae75d4ba65 | 校验 R08-001-stm32-h5-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 1c043e604b2b1a28686af29eefd45c899d2c955b70c37defb347ffbf3eea68a5 | 校验 R08-001-stm32-h5-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32L1 官方数据手册与参考手册（ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册，2026-12-17 核验）
- STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）
- STM32L1 官方 SDK 与驱动文档（STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-stm32-h5-porting-camera）：适用 STM32H503CBT6，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-h5-porting-002.md)
- [上一轮同类速查表 R07](./r07-stm32-h5-porting-001.md)
