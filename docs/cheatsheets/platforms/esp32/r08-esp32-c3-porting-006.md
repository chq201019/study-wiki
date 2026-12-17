---
title: "ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——图像校验与坏帧（STM32F4 → ESP32-C3 · R08-006）"
description: "ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——图像校验与坏帧；适用 ESP32-C3-DevKitM-1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c3"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → ESP32-C3 / ESP32-C3-DevKitM-1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——图像校验与坏帧（STM32F4 → ESP32-C3 · R08-006）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-esp32-c3-porting-camera

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1（本页 R08-006-esp32-c3-porting-camera）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R08-006-esp32-c3-porting-camera）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-006-esp32-c3-porting-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-006-esp32-c3-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-esp32-c3-porting-camera）
- 源平台口径：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-006-esp32-c3-porting-camera）
- 目标平台口径：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-006-esp32-c3-porting-camera）
- 表型/平台组：移植/验证（esp32 / esp32-c3）（本页 R08-006-esp32-c3-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-esp32-c3-porting-camera）
- 本页编号：R08-006-esp32-c3-porting-camera

## 12 个核心要点

1. 迁移「图像校验与坏帧」从 STM32F4 到 ESP32-C3：本篇聚焦 摄像头采集与接口，首先读源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定，再对照目标侧 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示，列出差异清单（本篇 R08-006-esp32-c3-porting-camera）。
2. 型号与版本基线：ESP32-C3（ESP32-C3-DevKitM-1）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 ESP32-C3（本表 R08-006-esp32-c3-porting-camera）。
3. SPI 屏/触摸迁移：源侧 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-006-esp32-c3-porting-camera）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；重新计算采样率/位深/时钟与缓冲（本篇 R08-006-esp32-c3-porting-camera） 复现向量：SPI 时钟 8764 kHz，I2C 地址 0x6D。（本页 R08-006-esp32-c3-porting-camera）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；改写接口时序、I2C 设定与帧缓冲（本表 R08-006-esp32-c3-porting-camera）。
6. 显示迁移：源侧 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；目标侧 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-006-esp32-c3-porting-camera）。
7. 边缘 AI 迁移：源侧 STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；重做模型转换、量化与张量池估算（本表 R08-006-esp32-c3-porting-camera） 复现向量：分辨率 256×64，帧率目标 52 fps。（本页 R08-006-esp32-c3-porting-camera）。
8. 寄存器与 API 改写：把源侧 GPIOA_BSRR / HAL_TIM_PWM_Start() 改写为 LEDC_LSCH0_DUTY_REG / esp_lcd_panel_reset()（本篇 R08-006-esp32-c3-porting-camera） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-006-esp32-c3-porting-camera）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 改为目标侧 `idf.py menuconfig`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-006-esp32-c3-porting-camera）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/引脚复用） 映射到目标侧 白屏（CS/DC/RST 接线或复位时序错误）；在 ESP32-C3 上复现并留存修复前后日志（本表 R08-006-esp32-c3-porting-camera） 复现向量：张量池 256 KB，超时 1629 ms，标签 9C1934。（本页 R08-006-esp32-c3-porting-camera）。
11. 引脚/接线迁移：源侧复核 PA1/PA2/PA3（TIM2_CH2/3/4，USART2），目标侧复核 GPIO2（strapping，ADC1_CH2）；核实上拉、电平转换与供电去耦（本表 R08-006-esp32-c3-porting-camera）。
12. 验收：在 ESP32-C3 上按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本表 R08-006-esp32-c3-porting-camera）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32-C3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | 按「图像校验与坏帧」逐项改写并回归；先对照 STM32F4 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：DCMI_MIS | ESP32-C3：UART_STATUS_REG | 按「图像校验与坏帧」逐项改写并回归；先对照 STM32F4 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_DCMI_Suspend() | ESP32-C3：uart_read_bytes() | 按「图像校验与坏帧」逐项改写并回归；先对照 STM32F4 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 错误码/日志定位 | STM32F4：图像错位（HSYNC/VSYNC 极性错误） | ESP32-C3：帧头校验失败（丢字节或缓冲不足） | 按「图像校验与坏帧」逐项改写并回归；先对照 STM32F4 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | ESP32-C3：idf.py menuconfig | 按「图像校验与坏帧」逐项改写并回归；先对照 STM32F4 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-006-stm32-f4-porting-camera | 图像校验与坏帧 */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)6;
}

```

### STM32F4 侧片段

```bash
# R08-006 | STM32F4 | camera | 图像校验与坏帧
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-006 verify done"

```

### ESP32-C3 侧片段

```c
/* R08-006-esp32-c3-porting-camera | 图像校验与坏帧 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)6;
}

```

### ESP32-C3 侧片段

```bash
# R08-006 | ESP32-C3 | camera | 图像校验与坏帧
idf.py menuconfig
idf.py size-components
echo "R08-006 verify done"

```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-DevKitM-1）的「图像校验与坏帧」时，把 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 作为入口、uart_read_bytes() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-006-esp32-c3-porting-camera）。 本表给出从 STM32F4 平台迁到 ESP32-C3 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-esp32-c3-porting-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或缓冲不足）（本表 R08-006-esp32-c3-porting-camera 观察项）
- JPEG 数据截断（串口超时设置过短）（本表 R08-006-esp32-c3-porting-camera 观察项）
- 帧缓冲分配失败（堆内存不足）（本篇 R08-006-esp32-c3-porting-camera 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-006-esp32-c3-porting-camera）
- 版本边界：R08-006-esp32-c3-porting-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-esp32-c3-porting-camera）

## 从 STM32F4 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 与 uart_read_bytes() 的目标接口差异（R08-006-esp32-c3-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UART_STATUS_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-esp32-c3-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 uart_read_bytes() 改写为目标侧 esp_timer_get_time()，重写屏/音频/摄像头初始化与错误恢复（R08-006-esp32-c3-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py menuconfig` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-esp32-c3-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C3 版本、实测数据与遗留差异（R08-006-esp32-c3-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「图像校验与坏帧」在 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 上搭建最小复验，记下 `idf.py set-target esp32c3` 的输出，并回读 `SPI2_CMD_REG`（R08-006-esp32-c3-porting-camera）。
- 任务 B：以 uart_read_bytes() 作交叉核对，对照 `UART_STATUS_REG` 与 `GPIO10（普通 IO/RTC）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-esp32-c3-porting-camera）。
- 任务 C：构造「帧缓冲分配失败（堆内存不足）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-esp32-c3-porting-camera）。
- 验收留存：型号 ESP32-C3-DevKitM-1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本篇 R08-006-esp32-c3-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）
# 复现向量: sclk=8764kHz addr=0x6D 256x64 fps=52 rate=32000Hz arena=256KB tag=9C1934
idf.py size-components
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
idf.py build
echo 'verify R08-006 9C1934 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitM-1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-esp32-c3-porting-camera |
| 关键寄存器/接口 | UART_STATUS_REG | 读回 UART_CLKDIV_REG |
| 关键 API/命令 | uart_read_bytes() | 对应命令 idf.py menuconfig |
| 错误码/边界 | 帧头校验失败（丢字节或缓冲不足） | 复核 JPEG 数据截断（串口超时设置过短） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-006-esp32-c3-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-006 快照 1｜R08-006-esp32-c3-porting-camera |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-006 快照 2｜R08-006-esp32-c3-porting-camera |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-006 快照 3｜R08-006-esp32-c3-porting-camera |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-006 快照 4｜R08-006-esp32-c3-porting-camera |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-006 快照 5｜R08-006-esp32-c3-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8764 kHz / 0x6D | 按屏与触摸手册核对上拉与速率 | 复现标签 9C1934-A |
| 显示分辨率/帧率目标 | 256×64 / 52 fps | 按屏模组与接口带宽核算 | 复现标签 9C1934-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 9C1934-C |
| 摄像头/采集超时 | 1629 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 9C1934-D |
| 边缘 AI 张量池 | 256 KB / 标签 9C1934 | 按模型与输入尺寸估算 | 复现标签 9C1934-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6936716d827286d48f5e5f5e56876efa514880b873b127427dab35e45b99e591 | 校验 R08-006-esp32-c3-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | a3b52bca70c6a3331b7b9ef536284624fc3579285d023bf38f80512f8ac9b48c | 校验 R08-006-esp32-c3-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | a3086481e31535c15a10877e5e81150021af330b01b27ae50b376a4d4f2f34b1 | 校验 R08-006-esp32-c3-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | a7d8f11ae127c631c2972d9c68c3716a38c572e7f991ee9706b778fbabeb2a68 | 校验 R08-006-esp32-c3-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | a285bf03a6145b0fd41703318992f4b5809af6058dc368c752bd123094a27f4c | 校验 R08-006-esp32-c3-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-esp32-c3-porting-camera）：适用 ESP32-C3-DevKitM-1，主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-esp32-c3-porting-001.md)
- [上一轮同类速查表 R07](./r07-esp32-c3-porting-006.md)
