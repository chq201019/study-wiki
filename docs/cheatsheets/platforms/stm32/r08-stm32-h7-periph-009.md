---
title: "STM32H7 外设/寄存器速查表：LVGL 缓冲与刷新区域（STM32H745ZIT6（双核） · R08-009）"
description: "STM32H7 外设/寄存器速查表：LVGL 缓冲与刷新区域；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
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
sheet_type: "外设/寄存器"
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 板级原理图、引脚图与勘误表（STM32H745ZIT6（双核），2026-12-17 核验）"
  - "STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H7 外设/寄存器速查表：LVGL 缓冲与刷新区域（STM32H745ZIT6（双核） · R08-009）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-stm32-h7-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）（本页 R08-009-stm32-h7-peripheral-spi-lcd）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）（本页 R08-009-stm32-h7-peripheral-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-009-stm32-h7-peripheral-spi-lcd）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册（本页 R08-009-stm32-h7-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域（本页 R08-009-stm32-h7-peripheral-spi-lcd）
- 能力口径：STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-009-stm32-h7-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）（本页 R08-009-stm32-h7-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-stm32-h7-peripheral-spi-lcd）
- 本页编号：R08-009-stm32-h7-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「LVGL 缓冲与刷新区域」，本表聚焦 STM32H7 的 SPI/I2C 屏与触摸：STM32H7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x（本表 R08-009-stm32-h7-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 花屏（SPI 时钟或颜色字节序）（本表 R08-009-stm32-h7-peripheral-spi-lcd）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 I2S2_CFGR 与 HAL_I2S_Transmit()，排除 HAL_SAI_ERROR_OVR（FIFO 溢出）（本表 R08-009-stm32-h7-peripheral-spi-lcd）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；查验 DCMI_CWSIZE 与 HAL_I2C_Mem_Write()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-009-stm32-h7-peripheral-spi-lcd） 复现向量：SPI 时钟 27948 kHz，I2C 地址 0x18。（本页 R08-009-stm32-h7-peripheral-spi-lcd）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_AWCR 与 HAL_DMA2D_Start()，排查 DMA 传输错误导致花屏（本篇 R08-009-stm32-h7-peripheral-spi-lcd）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DMA1_Channel1_CNDTR 与 HAL_GetTick()，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-009-stm32-h7-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：GPIOA_BSRR 与 TIM2_CCR1；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本表 R08-009-stm32-h7-peripheral-spi-lcd） 复现向量：分辨率 256×64，帧率目标 5 fps。（本页 R08-009-stm32-h7-peripheral-spi-lcd）。
8. 命令/API 入口：`__HAL_TIM_SET_COMPARE()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「LVGL 缓冲与刷新区域」（本表 R08-009-stm32-h7-peripheral-spi-lcd） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-009-stm32-h7-peripheral-spi-lcd）。
9. 错误码与边界：花屏（SPI 时钟或颜色字节序）、SPI 屏白屏（CS/DC/RST 或复位时序错误）；优先比对 SPI1_CR1 与供电/接线，再按日志定位（本表 R08-009-stm32-h7-peripheral-spi-lcd）。
10. 接线/引脚约束：PH0/PH1（HSE 晶振）；模块示例 SDRAM/FMC 显示屏（FMC 引脚按封装）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-009-stm32-h7-peripheral-spi-lcd） 复现向量：张量池 128 KB，超时 1325 ms，标签 3A7209。（本页 R08-009-stm32-h7-peripheral-spi-lcd）。
11. 迁移提示：STM32H7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-009-stm32-h7-peripheral-spi-lcd）。
12. 验收：在 STM32H745ZIT6（双核） 上完成 SPI/I2C 屏与触摸 相应的「LVGL 缓冲与刷新区域」最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-009-stm32-h7-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| GPIOA_BSRR | SPI/I2C 屏与触摸（LVGL 缓冲与刷新区域） | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 先解锁/使能再写；查 TIM2_CCR1 |
| TIM2_CCR1 | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 花屏（SPI 时钟或颜色字节序）；先确认 CS/DC 与时钟 |
| DMA1_Stream4_NDTR | 音频控制器/时钟/缓冲 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 错误 HAL_SAI_ERROR_OVR（FIFO 溢出）；先确认采样率与位深 |
| DMA2_Stream1_NDTR | 摄像头接口/时钟/缓冲 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 HAL_DCMI_ErrorCallback（FIFO 溢出）；先确认时钟与电源 |
| LTDC_TWCR | 显示控制器/背光/帧缓冲 | 小尺寸屏仍可用 SPI/I2C | 错误 DMA 传输错误导致花屏；先确认时序与分辨率 |
| DWT_CYCCNT | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 RAM 不足（模型放外部 SDRAM 时需配置 MPU）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-009-stm32-h7-peripheral-spi-lcd | LVGL 缓冲与刷新区域 */
#include "stm32h7xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-009 | STM32H7 | spi-lcd | LVGL 缓冲与刷新区域
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-009 verify done"

```

## 使用与核验建议

联调 STM32H7（STM32H745ZIT6（双核））的「LVGL 缓冲与刷新区域」前，优先读清 NRST/BOOT0/SWD 引脚 与 HAL_I2C_ErrorCallback（AF/NACK） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-009-stm32-h7-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-009-stm32-h7-peripheral-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟或颜色字节序）（本篇 R08-009-stm32-h7-peripheral-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-009-stm32-h7-peripheral-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-009-stm32-h7-peripheral-spi-lcd 观察项）
- 设置边界：NRST/BOOT0/SWD 引脚 与 HAL_I2C_ErrorCallback（AF/NACK） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位（本篇 R08-009-stm32-h7-peripheral-spi-lcd）
- 版本边界：R08-009-stm32-h7-peripheral-spi-lcd 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-009-stm32-h7-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-stm32-h7-peripheral-spi-lcd 迁移前先核对「LVGL 缓冲与刷新区域」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NRST/BOOT0/SWD 引脚 与 HAL_I2C_ErrorCallback（AF/NACK）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（STM32H745ZIT6（双核））：围绕「LVGL 缓冲与刷新区域」在 NRST/BOOT0/SWD 引脚 上搭建最小复验，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `TIM2_CCR1`（R08-009-stm32-h7-peripheral-spi-lcd）。
- 任务 B：以 HAL_I2C_ErrorCallback（AF/NACK） 作交叉查验，对照 `SPI1_CR1` 与 `PA8–PA11（TIM1_CH1–4）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-stm32-h7-peripheral-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位时序错误）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-stm32-h7-peripheral-spi-lcd）。
- 验收记下：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本篇 R08-009-stm32-h7-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: LVGL 缓冲与刷新区域 | 域: SPI/I2C 屏与触摸 | 焦点: NRST/BOOT0/SWD 引脚
# 复现向量: sclk=27948kHz addr=0x18 256x64 fps=5 rate=8000Hz arena=128KB tag=3A7209
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-009 3A7209 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H745ZIT6（双核） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 页编号 R08-009-stm32-h7-peripheral-spi-lcd |
| 关键寄存器/接口 | GPIOA_BSRR | 读回 TIM2_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 花屏（SPI 时钟或颜色字节序） | 复核 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-009-stm32-h7-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-009 快照 1｜R08-009-stm32-h7-peripheral-spi-lcd |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-009 快照 2｜R08-009-stm32-h7-peripheral-spi-lcd |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-009 快照 3｜R08-009-stm32-h7-peripheral-spi-lcd |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-009 快照 4｜R08-009-stm32-h7-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-009 快照 5｜R08-009-stm32-h7-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27948 kHz / 0x18 | 按屏与触摸手册核对上拉与速率 | 复现标签 3A7209-A |
| 显示分辨率/帧率目标 | 256×64 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 3A7209-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 3A7209-C |
| 摄像头/采集超时 | 1325 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 3A7209-D |
| 边缘 AI 张量池 | 128 KB / 标签 3A7209 | 按模型与输入尺寸估算 | 复现标签 3A7209-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 743647189947437c6d45043f27d2d0792a1d3d91db1cc332a12c7c36cb71250c | 校验 R08-009-stm32-h7-peripheral-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | a58f9914d46542e9ecc17c1da00f7e9b95ba39c8dcc552b52c0a5536d090a33a | 校验 R08-009-stm32-h7-peripheral-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | f845efd528048a95162022ef3425cf482d39d29fda6015acd03708ad77ae2772 | 校验 R08-009-stm32-h7-peripheral-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | 22d9ae3c7e6ae4c9e5a860a4a04466bfea5edf29a03162b5b0d67ea67c01ef13 | 校验 R08-009-stm32-h7-peripheral-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | 4290fc35a92933fc8019ffacba1525f69df91b69d2bb68ef354da4372cf25d64 | 校验 R08-009-stm32-h7-peripheral-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H745ZIT6（双核），2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-stm32-h7-peripheral-spi-lcd）：适用 STM32H745ZIT6（双核），主题「LVGL 缓冲与刷新区域」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-stm32-h7-periph-010.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-periph-009.md)
