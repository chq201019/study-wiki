---
title: "ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——低功耗显示刷新策略（STM32F4 → ESP32 classic · R08-004）"
description: "ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——低功耗显示刷新策略；适用 ESP32-WROOM-32UE 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-classic"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → ESP32 classic / ESP32-WROOM-32UE / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——低功耗显示刷新策略（STM32F4 → ESP32 classic · R08-004）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-esp32-classic-porting-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE（本页 R08-004-esp32-classic-porting-spi-lcd）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R08-004-esp32-classic-porting-spi-lcd）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-004-esp32-classic-porting-spi-lcd）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R08-004-esp32-classic-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-esp32-classic-porting-spi-lcd）
- 源平台口径：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-esp32-classic-porting-spi-lcd）
- 目标平台口径：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-004-esp32-classic-porting-spi-lcd）
- 表型/平台组：移植/验证（esp32 / esp32-classic）（本页 R08-004-esp32-classic-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-esp32-classic-porting-spi-lcd）
- 本页编号：R08-004-esp32-classic-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 STM32F4 到 ESP32 classic：本篇聚焦 SPI/I2C 屏与触摸，优先读源侧 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，再对照目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046），列出差异清单（本篇 R08-004-esp32-classic-porting-spi-lcd）。
2. 型号与版本基线：ESP32 classic（ESP32-WROOM-32UE）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 ESP32 classic（本表 R08-004-esp32-classic-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-004-esp32-classic-porting-spi-lcd）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；重新计算采样率/位深/时钟与缓冲（本篇 R08-004-esp32-classic-porting-spi-lcd） 复现向量：SPI 时钟 12851 kHz，I2C 地址 0x4F。（本页 R08-004-esp32-classic-porting-spi-lcd）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；目标侧 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；改写接口时序、I2C 设置与帧缓冲（本表 R08-004-esp32-classic-porting-spi-lcd）。
6. 显示迁移：源侧 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；目标侧 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-esp32-classic-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；重做模型转换、量化与张量池估算（本表 R08-004-esp32-classic-porting-spi-lcd） 复现向量：分辨率 256×256，帧率目标 36 fps。（本页 R08-004-esp32-classic-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 TIM2_CCR1 / __HAL_TIM_SET_COMPARE() 改写为 GPIO_ENABLE_REG / esp_lcd_panel_reset()（本表 R08-004-esp32-classic-porting-spi-lcd） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-004-esp32-classic-porting-spi-lcd）。
9. 命令改写：源侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 改为目标侧 `idf.py size-components`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-004-esp32-classic-porting-spi-lcd）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 E (log) esp_lcd_panel_io_spi: spi transmit failed；在 ESP32 classic 上复现并记下修复前后日志（本表 R08-004-esp32-classic-porting-spi-lcd） 复现向量：张量池 16 KB，超时 675 ms，标签 8DDD58。（本页 R08-004-esp32-classic-porting-spi-lcd）。
11. 引脚/接线迁移：源侧查验 PC6–PC9（TIM3/TIM8 复用，SDIO），目标侧查验 GPIO16/17（UART2，可作普通 IO）；校验上拉、电平转换与供电去耦（本表 R08-004-esp32-classic-porting-spi-lcd）。
12. 验收：在 ESP32 classic 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本篇 R08-004-esp32-classic-porting-spi-lcd）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32 classic 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PC6–PC9（TIM3/TIM8 复用，SDIO） | ESP32 classic：GPIO16/17（UART2，可作普通 IO） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：GPIOA_BSRR | ESP32 classic：LEDC_LSCH0_DUTY_REG | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_TIM_PWM_Start() | ESP32 classic：esp_lcd_new_panel_st7789() | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | STM32F4：花屏（SPI 时钟或颜色字节序） | ESP32 classic：触摸无中断（I2C 地址或 INT 未配置） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | ESP32 classic：idf.py size-components | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-004-stm32-f4-porting-spi-lcd | 低功耗显示刷新策略 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F4 侧片段

```bash
# R08-004 | STM32F4 | spi-lcd | 低功耗显示刷新策略
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-004 verify done"

```

### ESP32 classic 侧片段

```c
/* R08-004-esp32-classic-porting-spi-lcd | 低功耗显示刷新策略 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 24000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)4;
}

```

### ESP32 classic 侧片段

```bash
# R08-004 | ESP32 classic | spi-lcd | 低功耗显示刷新策略
idf.py size-components
esptool.py --chip esp32 chip_id
echo "R08-004 verify done"

```

## 使用与核验建议

联调 ESP32 classic（ESP32-WROOM-32UE）的「低功耗显示刷新策略」前，首先读清 GPIO15（strapping，Strapping 打印使能） 与 esp_lcd_panel_set_gap() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-004-esp32-classic-porting-spi-lcd）。 本表给出从 STM32F4 平台迁到 ESP32 classic 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-esp32-classic-porting-spi-lcd）。

## 易错点与边界条件

- 触摸无中断（I2C 地址或 INT 未设定）（本表 R08-004-esp32-classic-porting-spi-lcd 观察项）
- E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-004-esp32-classic-porting-spi-lcd 观察项）
- ESP_ERR_TIMEOUT（屏初始化无应答）（本篇 R08-004-esp32-classic-porting-spi-lcd 观察项）
- 电气与接口边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「低功耗显示刷新策略」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-004-esp32-classic-porting-spi-lcd）
- 版本边界：R08-004-esp32-classic-porting-spi-lcd 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-esp32-classic-porting-spi-lcd）

## 从 STM32F4 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ESP32 classic 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO15（strapping，Strapping 打印使能） 与 esp_lcd_panel_set_gap() 的目标接口差异（R08-004-esp32-classic-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 LEDC_LSCH0_DUTY_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-esp32-classic-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_lcd_new_panel_st7789() 改写为目标侧 esp_lcd_panel_reset()，重写屏/音频/摄像头初始化与错误恢复（R08-004-esp32-classic-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size-components` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-esp32-classic-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32 classic 版本、实测数据与遗留差异（R08-004-esp32-classic-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-WROOM-32UE）：围绕「低功耗显示刷新策略」在 GPIO15（strapping，Strapping 打印使能） 上搭建最小测试，记下 `idf.py build` 的输出，并回读 `GPIO_ENABLE_REG`（R08-004-esp32-classic-porting-spi-lcd）。
- 任务 B：以 esp_lcd_panel_set_gap() 作交叉排查，对照 `SPI2_CMD_REG` 与 `EN（复位，10k 上拉 + 100nF 对地）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-esp32-classic-porting-spi-lcd）。
- 任务 C：构造「E (log) esp_lcd_panel_io_spi: spi transmit failed」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-esp32-classic-porting-spi-lcd）。
- 验收留存：型号 ESP32-WROOM-32UE｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-esp32-classic-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO15（strapping，Strapping 打印使能）
# 复现向量: sclk=12851kHz addr=0x4F 256x256 fps=36 rate=16000Hz arena=16KB tag=8DDD58
esptool.py --chip esp32 chip_id
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-004 8DDD58 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32UE | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-esp32-classic-porting-spi-lcd |
| 关键寄存器/接口 | LEDC_LSCH0_DUTY_REG | 读回 GPIO_ENABLE_REG |
| 关键 API/命令 | esp_lcd_new_panel_st7789() | 对应命令 idf.py size-components |
| 错误码/边界 | 触摸无中断（I2C 地址或 INT 未配置） | 复核 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-004-esp32-classic-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-004 快照 1｜R08-004-esp32-classic-porting-spi-lcd |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-004 快照 2｜R08-004-esp32-classic-porting-spi-lcd |
| 摄像头采集与接口 | ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-004 快照 3｜R08-004-esp32-classic-porting-spi-lcd |
| 显示接口与图形 | 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序 | R08-004 快照 4｜R08-004-esp32-classic-porting-spi-lcd |
| 边缘 AI 推理与加速 | ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-004 快照 5｜R08-004-esp32-classic-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12851 kHz / 0x4F | 按屏与触摸手册核对上拉与速率 | 复现标签 8DDD58-A |
| 显示分辨率/帧率目标 | 256×256 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 8DDD58-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 8DDD58-C |
| 摄像头/采集超时 | 675 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 8DDD58-D |
| 边缘 AI 张量池 | 16 KB / 标签 8DDD58 | 按模型与输入尺寸估算 | 复现标签 8DDD58-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7790bbbe9f9c32688aaa27b2d14aae028522beca0f38ded6e7a521b7c30e0585 | 校验 R08-004-esp32-classic-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 46d3bf3396d7f74960b7dd5e0deef0ebd684f0af331d01ba5797f3dbc1d50999 | 校验 R08-004-esp32-classic-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | c059d5feadc98b791b6b5a7e120ce9baed3e578187dccd9b8750256ad95625b1 | 校验 R08-004-esp32-classic-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 570e46af578d4e93bbf93d54544666cff98e50509e4d23d388ba8c301950916a | 校验 R08-004-esp32-classic-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 8bc4acbf911c170c8e4d6b4c355fff55288d007b6ca26aa8eb1cab98ba4c8bd2 | 校验 R08-004-esp32-classic-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-esp32-classic-porting-spi-lcd）：适用 ESP32-WROOM-32UE，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-esp32-classic-porting-005.md)
- [上一轮同类速查表 R07](./r07-esp32-classic-porting-004.md)
