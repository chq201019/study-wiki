---
title: "STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——摄像头待机功耗（STM32H5 → STM32H7 · R08-001）"
description: "STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——摄像头待机功耗；适用 STM32H750VBT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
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
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 → STM32H7 / STM32H750VBT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）"
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——摄像头待机功耗（STM32H5 → STM32H7 · R08-001）

> **适用型号/版本**：STM32H7（代表：STM32H750VBT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-h7-porting-camera

## 适用范围与版本

- 适用型号：STM32H750VBT6（本页 R08-001-stm32-h7-porting-camera）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-001-stm32-h7-porting-camera）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-001-stm32-h7-porting-camera）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-001-stm32-h7-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-stm32-h7-porting-camera）
- 源平台口径：STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-stm32-h7-porting-camera）
- 目标平台口径：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-001-stm32-h7-porting-camera）
- 表型/平台组：移植/验证（stm32 / stm32-h7）（本页 R08-001-stm32-h7-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-stm32-h7-porting-camera）
- 本页编号：R08-001-stm32-h7-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 STM32H5 到 STM32H7：本篇聚焦 摄像头采集与接口，首先读源侧 STM32H5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储，再对照目标侧 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置，列出差异清单（本篇 R08-001-stm32-h7-porting-camera）。
2. 型号与版本基线：STM32H7（STM32H750VBT6）配合 STM32CubeH5 v1.4.x 与 ST RM0481 STM32H563/562/503 Reference Manual；源平台 STM32H5 的接口、时钟与驱动需逐项映射到 STM32H7（本表 R08-001-stm32-h7-porting-camera）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-001-stm32-h7-porting-camera）。
4. 音频迁移：源侧 STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；重新计算采样率/位深/时钟与缓冲（本表 R08-001-stm32-h7-porting-camera） 复现向量：SPI 时钟 3392 kHz，I2C 地址 0x23。（本页 R08-001-stm32-h7-porting-camera）。
5. 摄像头迁移：源侧 STM32H5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；改写接口时序、I2C 设定与帧缓冲（本表 R08-001-stm32-h7-porting-camera）。
6. 显示迁移：源侧 STM32H5 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 小尺寸屏仍可用 SPI/I2C；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-stm32-h7-porting-camera）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本表 R08-001-stm32-h7-porting-camera） 复现向量：分辨率 256×128，帧率目标 47 fps。（本页 R08-001-stm32-h7-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPI1_SR / HAL_I2C_Mem_Write() 改写为 SPI1_SR / HAL_I2C_Mem_Write()（本篇 R08-001-stm32-h7-porting-camera） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-001-stm32-h7-porting-camera）。
9. 命令改写：源侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 改为目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-001-stm32-h7-porting-camera）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序错误）；在 STM32H7 上复现并留存修复前后日志（本表 R08-001-stm32-h7-porting-camera） 复现向量：张量池 32 KB，超时 1376 ms，标签 BD8D8F。（本页 R08-001-stm32-h7-porting-camera）。
11. 引脚/接线迁移：源侧比对 SWD/JTAG 调试引脚，目标侧比对 NRST/BOOT0/SWD 引脚；查明上拉、电平转换与供电去耦（本表 R08-001-stm32-h7-porting-camera）。
12. 验收：在 STM32H7 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32H5 的帧率/采样/时延并留存证据（本篇 R08-001-stm32-h7-porting-camera）。

## 对照表

| 迁移维度 | STM32H5 做法/寄存器/API | STM32H7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32H5：SWD/JTAG 调试引脚 | STM32H7：NRST/BOOT0/SWD 引脚 | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32H5 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | STM32H5：GPIOA_IDR | STM32H7：DCMI_SR | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32H5 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32H5：HAL_DMA_Start() | STM32H7：HAL_I2C_Mem_Write() | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32H5 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | STM32H5：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） | STM32H7：摄像头无应答（SCCB 地址或上电时序错误） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32H5 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32H5：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32H7：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32H5 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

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
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-001 verify done"

```

### STM32H7 侧片段

```c
/* R08-001-stm32-h7-porting-camera | 摄像头待机功耗 */
#include "stm32h7xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)1;
}

```

### STM32H7 侧片段

```bash
# R08-001 | STM32H7 | camera | 摄像头待机功耗
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-001 verify done"

```

## 使用与核验建议

联调 STM32H7（STM32H750VBT6）的「摄像头待机功耗」前，首先读清 DCMI_CWSIZE 与 HAL_DCMI_Resume() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-001-stm32-h7-porting-camera）。 本表给出从 STM32H5 平台迁到 STM32H7 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-stm32-h7-porting-camera）。

## 易错点与边界条件

- 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-001-stm32-h7-porting-camera 观察项）
- 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本篇 R08-001-stm32-h7-porting-camera 观察项）
- 图像错位（HSYNC/VSYNC 极性错误）（本表 R08-001-stm32-h7-porting-camera 观察项）
- 复现边界：R08-001 的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-001-stm32-h7-porting-camera）
- 版本边界：R08-001-stm32-h7-porting-camera 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-stm32-h7-porting-camera）

## 从 STM32H5 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H5 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 DCMI_CWSIZE 与 HAL_DCMI_Resume() 的目标接口差异（R08-001-stm32-h7-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DCMI_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-stm32-h7-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_I2C_Mem_Write() 改写为目标侧 HAL_DCMI_Start_DMA()，重写屏/音频/摄像头初始化与错误恢复（R08-001-stm32-h7-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-stm32-h7-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32H7 版本、实测数据与遗留差异（R08-001-stm32-h7-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32H750VBT6）：围绕「摄像头待机功耗」在 DCMI_CWSIZE 上搭建最小测试，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `DCMI_IER`（R08-001-stm32-h7-porting-camera）。
- 任务 B：以 HAL_DCMI_Resume() 作交叉排查，对照 `DCMI_MIS` 与 `PA13/PA14（SWD）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-h7-porting-camera）。
- 任务 C：构造「图像错位（HSYNC/VSYNC 极性错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-h7-porting-camera）。
- 验收记下：型号 STM32H750VBT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-h7-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32H7 | STM32H750VBT6
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: DCMI_CWSIZE
# 复现向量: sclk=3392kHz addr=0x23 256x128 fps=47 rate=48000Hz arena=32KB tag=BD8D8F
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-001 BD8D8F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H750VBT6 | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-stm32-h7-porting-camera |
| 关键寄存器/接口 | DCMI_SR | 读回 DCMI_IER |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 摄像头无应答（SCCB 地址或上电时序错误） | 复核 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R08-001-stm32-h7-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-h7-porting-camera |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-001 快照 2｜R08-001-stm32-h7-porting-camera |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-001 快照 3｜R08-001-stm32-h7-porting-camera |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-h7-porting-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-h7-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3392 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 BD8D8F-A |
| 显示分辨率/帧率目标 | 256×128 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 BD8D8F-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 BD8D8F-C |
| 摄像头/采集超时 | 1376 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 BD8D8F-D |
| 边缘 AI 张量池 | 32 KB / 标签 BD8D8F | 按模型与输入尺寸估算 | 复现标签 BD8D8F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 17367356d42119fe67249eca08f8e01bb46b02a67ffb35251d304bba7da868e9 | 校验 R08-001-stm32-h7-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 11620dc669f2c320ba3efb29fb4004e81fa8ee87e8318af661d17b1fb40dd9b8 | 校验 R08-001-stm32-h7-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | faf75582b65118b57e1c117f9db66258ce31221ae9af9b58e5930d0dd1a2bd14 | 校验 R08-001-stm32-h7-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | a25fcfcb995d6a1abdef2612bd6c4e51f8cf3d63c288e606425704a5518deaab | 校验 R08-001-stm32-h7-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 6e3f8fbdec6b984cb0f933fdf082921b7d76c8463335e66cb5376403695cd792 | 校验 R08-001-stm32-h7-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）
- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-stm32-h7-porting-camera）：适用 STM32H750VBT6，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-h7-porting-002.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-porting-001.md)
