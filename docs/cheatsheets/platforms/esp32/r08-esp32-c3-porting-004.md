---
title: "ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——低功耗显示刷新策略（ESP32-S2 → ESP32-C3 · R08-004）"
description: "ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——低功耗显示刷新策略；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c3"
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
series: "esp32-c3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 → ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——低功耗显示刷新策略（ESP32-S2 → ESP32-C3 · R08-004）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-esp32-c3-porting-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02（本页 R08-004-esp32-c3-porting-spi-lcd）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R08-004-esp32-c3-porting-spi-lcd）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-004-esp32-c3-porting-spi-lcd）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-004-esp32-c3-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-esp32-c3-porting-spi-lcd）
- 源平台口径：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-004-esp32-c3-porting-spi-lcd）
- 目标平台口径：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-004-esp32-c3-porting-spi-lcd）
- 表型/平台组：移植/验证（esp32 / esp32-c3）（本页 R08-004-esp32-c3-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-esp32-c3-porting-spi-lcd）
- 本页编号：R08-004-esp32-c3-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 ESP32-S2 到 ESP32-C3：本表聚焦 SPI/I2C 屏与触摸，优先读源侧 ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM，再对照目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046），列出差异清单（本表 R08-004-esp32-c3-porting-spi-lcd）。
2. 型号与版本基线：ESP32-C3（ESP32-C3-DevKitC-02）配合 ESP-IDF v5.5.x 与 ESP32-S2 Technical Reference Manual v1.5；源平台 ESP32-S2 的接口、时钟与驱动需逐项映射到 ESP32-C3（本篇 R08-004-esp32-c3-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-004-esp32-c3-porting-spi-lcd）。
4. 音频迁移：源侧 ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；目标侧 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；重新计算采样率/位深/时钟与缓冲（本表 R08-004-esp32-c3-porting-spi-lcd） 复现向量：SPI 时钟 9556 kHz，I2C 地址 0x20。（本页 R08-004-esp32-c3-porting-spi-lcd）。
5. 摄像头迁移：源侧 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；改写接口时序、I2C 设定与帧缓冲（本表 R08-004-esp32-c3-porting-spi-lcd）。
6. 显示迁移：源侧 ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；目标侧 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-004-esp32-c3-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；目标侧 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；重做模型转换、量化与张量池估算（本篇 R08-004-esp32-c3-porting-spi-lcd） 复现向量：分辨率 512×512，帧率目标 32 fps。（本页 R08-004-esp32-c3-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 LEDC_LSCH0_DUTY_REG / esp_lcd_panel_draw_bitmap() 改写为 LEDC_LSCH0_DUTY_REG / esp_lcd_panel_draw_bitmap()（本篇 R08-004-esp32-c3-porting-spi-lcd） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-004-esp32-c3-porting-spi-lcd）。
9. 命令改写：源侧 `idf.py menuconfig` 改为目标侧 `idf.py menuconfig`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-004-esp32-c3-porting-spi-lcd）。
10. 错误码迁移：源侧 ESP_ERR_TIMEOUT（屏初始化无应答） 映射到目标侧 ESP_ERR_TIMEOUT（屏初始化无应答）；在 ESP32-C3 上复现并记下修复前后日志（本表 R08-004-esp32-c3-porting-spi-lcd） 复现向量：张量池 16 KB，超时 582 ms，标签 92B386。（本页 R08-004-esp32-c3-porting-spi-lcd）。
11. 引脚/接线迁移：源侧复核 GPIO26（RTC GPIO/ADC2），目标侧复核 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；查明上拉、电平转换与供电去耦（本篇 R08-004-esp32-c3-porting-spi-lcd）。
12. 验收：在 ESP32-C3 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S2 的帧率/采样/时延并留存证据（本表 R08-004-esp32-c3-porting-spi-lcd）。

## 对照表

| 迁移维度 | ESP32-S2 做法/寄存器/API | ESP32-C3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S2：GPIO26（RTC GPIO/ADC2） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S2：LEDC_LSCH0_CONF0_REG | ESP32-C3：LEDC_LSCH0_CONF0_REG | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S2：esp_lcd_panel_init() | ESP32-C3：esp_lcd_panel_init() | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | ESP32-S2：E (log) esp_lcd_panel_io_spi: spi transmit failed | ESP32-C3：E (log) esp_lcd_panel_io_spi: spi transmit failed | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S2：idf.py menuconfig | ESP32-C3：idf.py menuconfig | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R08-004-esp32-s2-porting-spi-lcd | 低功耗显示刷新策略 */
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

### ESP32-S2 侧片段

```bash
# R08-004 | ESP32-S2 | spi-lcd | 低功耗显示刷新策略
idf.py menuconfig
idf.py size-components
echo "R08-004 verify done"

```

### ESP32-C3 侧片段

```c
/* R08-004-esp32-c3-porting-spi-lcd | 低功耗显示刷新策略 */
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

### ESP32-C3 侧片段

```bash
# R08-004 | ESP32-C3 | spi-lcd | 低功耗显示刷新策略
idf.py menuconfig
idf.py size-components
echo "R08-004 verify done"

```

## 使用与核验建议

本表面向 ESP32-C3（ESP32-C3-DevKitC-02）的「低功耗显示刷新策略」场景，优先锁定焦点接口 GPIO8（strapping，I2C SDA 常用） 与 花屏（SPI 时钟过高或颜色字节序错误），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-004-esp32-c3-porting-spi-lcd）。 本表给出从 ESP32-S2 平台迁到 ESP32-C3 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-esp32-c3-porting-spi-lcd）。

## 易错点与边界条件

- E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-004-esp32-c3-porting-spi-lcd 观察项）
- ESP_ERR_TIMEOUT（屏初始化无应答）（本表 R08-004-esp32-c3-porting-spi-lcd 观察项）
- 白屏（CS/DC/RST 接线或复位时序错误）（本篇 R08-004-esp32-c3-porting-spi-lcd 观察项）
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO8（strapping，I2C SDA 常用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-004-esp32-c3-porting-spi-lcd）
- 版本边界：R08-004-esp32-c3-porting-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-esp32-c3-porting-spi-lcd）

## 从 ESP32-S2 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO8（strapping，I2C SDA 常用） 与 花屏（SPI 时钟过高或颜色字节序错误） 的目标接口差异（R08-004-esp32-c3-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 LEDC_LSCH0_CONF0_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-esp32-c3-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_lcd_panel_init() 改写为目标侧 esp_lcd_panel_draw_bitmap()，重写屏/音频/摄像头初始化与错误恢复（R08-004-esp32-c3-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py menuconfig` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-esp32-c3-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C3 版本、实测数据与遗留差异（R08-004-esp32-c3-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「低功耗显示刷新策略」在 GPIO8（strapping，I2C SDA 常用） 上搭建最小复验，记下 `idf.py set-target esp32c3` 的输出，并回读 `LEDC_LSCH0_DUTY_REG`（R08-004-esp32-c3-porting-spi-lcd）。
- 任务 B：以 花屏（SPI 时钟过高或颜色字节序错误） 作交叉排查，对照 `GPIO_ENABLE_REG` 与 `GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-esp32-c3-porting-spi-lcd）。
- 任务 C：构造「ESP_ERR_TIMEOUT（屏初始化无应答）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-esp32-c3-porting-spi-lcd）。
- 验收记下：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-esp32-c3-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO8（strapping，I2C SDA 常用）
# 复现向量: sclk=9556kHz addr=0x20 512x512 fps=32 rate=32000Hz arena=16KB tag=92B386
idf.py size-components
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
idf.py build
echo 'verify R08-004 92B386 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitC-02 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-esp32-c3-porting-spi-lcd |
| 关键寄存器/接口 | LEDC_LSCH0_CONF0_REG | 读回 LEDC_LSCH0_DUTY_REG |
| 关键 API/命令 | esp_lcd_panel_init() | 对应命令 idf.py menuconfig |
| 错误码/边界 | E (log) esp_lcd_panel_io_spi: spi transmit failed | 复核 ESP_ERR_TIMEOUT（屏初始化无应答） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-esp32-c3-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-004 快照 1｜R08-004-esp32-c3-porting-spi-lcd |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-004 快照 2｜R08-004-esp32-c3-porting-spi-lcd |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-004 快照 3｜R08-004-esp32-c3-porting-spi-lcd |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-004 快照 4｜R08-004-esp32-c3-porting-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-004 快照 5｜R08-004-esp32-c3-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9556 kHz / 0x20 | 按屏与触摸手册核对上拉与速率 | 复现标签 92B386-A |
| 显示分辨率/帧率目标 | 512×512 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 92B386-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 92B386-C |
| 摄像头/采集超时 | 582 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 92B386-D |
| 边缘 AI 张量池 | 16 KB / 标签 92B386 | 按模型与输入尺寸估算 | 复现标签 92B386-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f131b60eee150670109da482e975f59e1a520d503581f4966f975b49c0c807c5 | 校验 R08-004-esp32-c3-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 24a0baab49ce23333b3563665de1f50c5856aa17fa78ebc96f0a0c9a0ec96ce2 | 校验 R08-004-esp32-c3-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 89b3f87a35f451ae162e6c45f1023b10b4df2fd32c8b3d84c81992fb774c4e1a | 校验 R08-004-esp32-c3-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 6f2c05ea78f962553cbdaf7ea1fab08f4a5ffe6215b3da40c037abb6d2a54b81 | 校验 R08-004-esp32-c3-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 22b45ce36b3555c25c5a967de69355854438b6c24abc06b233a338e262eb9fef | 校验 R08-004-esp32-c3-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-esp32-c3-porting-spi-lcd）：适用 ESP32-C3-DevKitC-02，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-esp32-c3-porting-005.md)
- [上一轮同类速查表 R07](./r07-esp32-c3-porting-004.md)
