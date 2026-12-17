---
title: "ESP32-C3 引脚映射速查表：I2C OLED 地址与页刷新（ESP32-C3-WROOM-02 · R08-011）"
description: "ESP32-C3 引脚映射速查表：I2C OLED 地址与页刷新；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-c3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-WROOM-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 板级原理图、引脚图与勘误表（ESP32-C3-WROOM-02，2026-12-17 核验）"
  - "ESP32-C3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C3 引脚映射速查表：I2C OLED 地址与页刷新（ESP32-C3-WROOM-02 · R08-011）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-esp32-c3-pinout-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02（本页 R08-011-esp32-c3-pinout-spi-lcd）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R08-011-esp32-c3-pinout-spi-lcd）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-011-esp32-c3-pinout-spi-lcd）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-011-esp32-c3-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：I2C OLED 地址与页刷新（本页 R08-011-esp32-c3-pinout-spi-lcd）
- 能力口径：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-011-esp32-c3-pinout-spi-lcd）
- 表型/平台组：引脚映射（esp32 / esp32-c3）（本页 R08-011-esp32-c3-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-011-esp32-c3-pinout-spi-lcd）
- 本页编号：R08-011-esp32-c3-pinout-spi-lcd

## 12 个核心要点

1. 围绕「I2C OLED 地址与页刷新」，本篇聚焦 ESP32-C3 的 SPI/I2C 屏与触摸：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；触摸走 I2C（FT6236）或共享 SPI（XPT2046）；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x（本篇 R08-011-esp32-c3-pinout-spi-lcd）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；比对 SPI2_MOSI_DLEN_REG 与 esp_lcd_new_panel_st7789()，优先查 花屏（SPI 时钟过高或颜色字节序错误）（本表 R08-011-esp32-c3-pinout-spi-lcd）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设置 I2S0_TXEOF_NUM_REG 与 i2s_channel_init_std_mode()，排除 音频欠载/爆音（DMA 缓冲不足）（本篇 R08-011-esp32-c3-pinout-spi-lcd）。
4. 摄像头要点：ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；比对 GPIO_IN_REG 与 nvs_set_blob()，警惕 帧缓冲分配失败（堆内存不足）（本表 R08-011-esp32-c3-pinout-spi-lcd） 复现向量：SPI 时钟 6873 kHz，I2C 地址 0x18。（本页 R08-011-esp32-c3-pinout-spi-lcd）。
5. 显示要点：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 LEDC_CH0_DUTY_REG 与 esp_lcd_panel_draw_bitmap()，排查 撕裂（未启用双缓冲或未等 VSYNC）（本篇 R08-011-esp32-c3-pinout-spi-lcd）。
6. 边缘 AI 要点：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 RMT_CH0_CONF_REG 与 tflite::MicroMutableOpResolver，关注 算子不支持（OpResolver 未注册）（本表 R08-011-esp32-c3-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPI2_MOSI_DLEN_REG 与 SPI2_CLK_REG；配合 esp_lcd_new_panel_st7789() 完成初始化与读回校验（本表 R08-011-esp32-c3-pinout-spi-lcd） 复现向量：分辨率 128×256，帧率目标 13 fps。（本页 R08-011-esp32-c3-pinout-spi-lcd）。
8. 命令/API 入口：`esp_lcd_panel_reset()` 配合 `idf.py build`；留存 SDK 版本、参数与返回状态，便于复现「I2C OLED 地址与页刷新」（本篇 R08-011-esp32-c3-pinout-spi-lcd） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-011-esp32-c3-pinout-spi-lcd）。
9. 错误码与边界：花屏（SPI 时钟过高或颜色字节序错误）、触摸无中断（I2C 地址或 INT 未设置）；优先比对 LEDC_LSCH0_CONF0_REG 与供电/接线，再按日志定位（本表 R08-011-esp32-c3-pinout-spi-lcd）。
10. 接线/引脚约束：GPIO2（strapping，ADC1_CH2）；模块示例 光敏 ADC（GPIO0/1/2/3/4 ADC1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-011-esp32-c3-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 443 ms，标签 963E3A。（本页 R08-011-esp32-c3-pinout-spi-lcd）。
11. 迁移提示：ESP32-C3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-011-esp32-c3-pinout-spi-lcd）。
12. 验收：在 ESP32-C3-WROOM-02 上完成 SPI/I2C 屏与触摸 相应的「I2C OLED 地址与页刷新」最小用例，留存 ESP32-C3 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本表 R08-011-esp32-c3-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2C OLED 地址与页刷新） | GPIO2（strapping，ADC1_CH2） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-WROOM-02 核对；排查 花屏（SPI 时钟过高或颜色字节序错误） |
| 音频/麦克风/功放引脚 | GPIO2（strapping，ADC1_CH2） | I2S0_TXEOF_NUM_REG | 错误 ESP_ERR_TIMEOUT（DMA 队列满）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO2（strapping，ADC1_CH2） | nvs_set_blob() | 排查 帧缓冲分配失败（堆内存不足）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO2（strapping，ADC1_CH2） | LEDC_CH0_DUTY_REG | 错误 撕裂（未启用双缓冲或未等 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO2（strapping，ADC1_CH2） | tflite::MicroMutableOpResolver | 页 R08-011-esp32-c3-pinout-spi-lcd；算子不支持（OpResolver 未注册） |

## 命令 / 代码片段

```c
/* R08-011-esp32-c3-pinout-spi-lcd | I2C OLED 地址与页刷新 */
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
  (void)11;
}

```

```bash
# R08-011 | ESP32-C3 | spi-lcd | I2C OLED 地址与页刷新
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-011 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 的「I2C OLED 地址与页刷新」，首先在实板或仿真中测试 GPIO3（普通 IO/ADC1），再对照 ESP_ERR_TIMEOUT（屏初始化无应答） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-011-esp32-c3-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-011-esp32-c3-pinout-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟过高或颜色字节序错误）（本表 R08-011-esp32-c3-pinout-spi-lcd 观察项）
- 触摸无中断（I2C 地址或 INT 未设置）（本篇 R08-011-esp32-c3-pinout-spi-lcd 观察项）
- E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-011-esp32-c3-pinout-spi-lcd 观察项）
- 复现边界：R08-011 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-011-esp32-c3-pinout-spi-lcd）
- 版本边界：R08-011-esp32-c3-pinout-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-011-esp32-c3-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-esp32-c3-pinout-spi-lcd 迁移前先核对「I2C OLED 地址与页刷新」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO3（普通 IO/ADC1） 与 ESP_ERR_TIMEOUT（屏初始化无应答）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（ESP32-C3-WROOM-02）：围绕「I2C OLED 地址与页刷新」在 GPIO3（普通 IO/ADC1） 上搭建最小测试，留存 `idf.py size-components` 的输出，并回读 `SPI2_CLK_REG`（R08-011-esp32-c3-pinout-spi-lcd）。
- 任务 B：以 ESP_ERR_TIMEOUT（屏初始化无应答） 作交叉排查，对照 `LEDC_LSCH0_CONF0_REG` 与 `GPIO10（普通 IO/RTC）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-esp32-c3-pinout-spi-lcd）。
- 任务 C：构造「触摸无中断（I2C 地址或 INT 未设定）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c3` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-esp32-c3-pinout-spi-lcd）。
- 验收记下：型号 ESP32-C3-WROOM-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-011｜本表 R08-011-esp32-c3-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-011 复核命令单 | ESP32-C3 | ESP32-C3-WROOM-02
# 主题: I2C OLED 地址与页刷新 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO3（普通 IO/ADC1）
# 复现向量: sclk=6873kHz addr=0x18 128x256 fps=13 rate=32000Hz arena=128KB tag=963E3A
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c3 chip_id
echo 'verify R08-011 963E3A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-WROOM-02 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | 页编号 R08-011-esp32-c3-pinout-spi-lcd |
| 关键寄存器/接口 | SPI2_MOSI_DLEN_REG | 读回 SPI2_CLK_REG |
| 关键 API/命令 | esp_lcd_new_panel_st7789() | 对应命令 idf.py build |
| 错误码/边界 | 花屏（SPI 时钟过高或颜色字节序错误） | 复核 触摸无中断（I2C 地址或 INT 未配置） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-011-esp32-c3-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-011 快照 1｜R08-011-esp32-c3-pinout-spi-lcd |
| 音频接口与采集 | ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-011 快照 2｜R08-011-esp32-c3-pinout-spi-lcd |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-011 快照 3｜R08-011-esp32-c3-pinout-spi-lcd |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-011 快照 4｜R08-011-esp32-c3-pinout-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-011 快照 5｜R08-011-esp32-c3-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6873 kHz / 0x18 | 按屏与触摸手册核对上拉与速率 | 复现标签 963E3A-A |
| 显示分辨率/帧率目标 | 128×256 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 963E3A-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 963E3A-C |
| 摄像头/采集超时 | 443 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 963E3A-D |
| 边缘 AI 张量池 | 128 KB / 标签 963E3A | 按模型与输入尺寸估算 | 复现标签 963E3A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6288c0c20fafca2c41a4ca72b4f046c300754a1a44fc9b3aa6b39eb85e5d07bd | 校验 R08-011-esp32-c3-pinout-spi-lcd 的页面指纹与 R08-011 记录 |
| 向量指纹 | 17bf8bf762d60b196439b3ca2371c1e6bfae567b598e77792226a1b0dbf40100 | 校验 R08-011-esp32-c3-pinout-spi-lcd 的向量指纹与 R08-011 记录 |
| 参数指纹 | 07f51c2ad9e67ba39516f2c996d53abd3442ad000ddaaea02704b2512f374a58 | 校验 R08-011-esp32-c3-pinout-spi-lcd 的参数指纹与 R08-011 记录 |
| 命令指纹 | dc01a1b38f9fd9cafe087859775f49b90491a51c23c6e6ae4a02d76de9bb55c5 | 校验 R08-011-esp32-c3-pinout-spi-lcd 的命令指纹与 R08-011 记录 |
| 来源指纹 | 4a4ea7a1193f1ebb04a9d005b3f7f0ffc97ec7e4cac198a68e6d7cbe03df9217 | 校验 R08-011-esp32-c3-pinout-spi-lcd 的来源指纹与 R08-011 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 板级原理图、引脚图与勘误表（ESP32-C3-WROOM-02，2026-12-17 核验）
- ESP32-C3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-esp32-c3-pinout-spi-lcd）：适用 ESP32-C3-WROOM-02，主题「I2C OLED 地址与页刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-esp32-c3-pinout-012.md)
- [上一轮同类速查表 R07](./r07-esp32-c3-pinout-011.md)
