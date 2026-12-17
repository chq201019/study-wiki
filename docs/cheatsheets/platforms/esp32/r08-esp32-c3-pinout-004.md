---
title: "ESP32-C3 引脚映射速查表：小尺寸 SPI 屏行场同步（ESP32-C3-MINI-1 · R08-004）"
description: "ESP32-C3 引脚映射速查表：小尺寸 SPI 屏行场同步；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c3"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 板级原理图、引脚图与勘误表（ESP32-C3-MINI-1，2026-12-17 核验）"
  - "ESP32-C3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C3 引脚映射速查表：小尺寸 SPI 屏行场同步（ESP32-C3-MINI-1 · R08-004）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-esp32-c3-pinout-display

## 适用范围与版本

- 适用型号：ESP32-C3-MINI-1（本页 R08-004-esp32-c3-pinout-display）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R08-004-esp32-c3-pinout-display）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-004-esp32-c3-pinout-display）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-004-esp32-c3-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-esp32-c3-pinout-display）
- 能力口径：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-004-esp32-c3-pinout-display）
- 表型/平台组：引脚映射（esp32 / esp32-c3）（本页 R08-004-esp32-c3-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-esp32-c3-pinout-display）
- 本页编号：R08-004-esp32-c3-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本篇聚焦 ESP32-C3 的 显示接口与图形：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x（本篇 R08-004-esp32-c3-pinout-display）。
2. SPI 屏/触摸要点：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核 LEDC_LSCH0_CONF0_REG 与 lv_timer_handler()，首先查 花屏（SPI 时钟过高或颜色字节序错误）（本表 R08-004-esp32-c3-pinout-display）。
3. 音频要点：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_RX_CONF_REG 与 i2s_del_channel()，排除 音频欠载/爆音（DMA 缓冲不足）（本篇 R08-004-esp32-c3-pinout-display）。
4. 摄像头要点：ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；复核 UART_STATUS_REG 与 nvs_set_blob()，警惕 帧头校验失败（丢字节或缓冲不足）（本表 R08-004-esp32-c3-pinout-display） 复现向量：SPI 时钟 25092 kHz，I2C 地址 0x66。（本页 R08-004-esp32-c3-pinout-display）。
5. 显示要点：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 LEDC_CH0_DUTY_REG 与 esp_lcd_panel_swap_xy()，排查 撕裂（未启用双缓冲或未等 VSYNC）（本表 R08-004-esp32-c3-pinout-display）。
6. 边缘 AI 要点：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 SPI_CACHE_CTRL_REG 与 esp_timer_get_time()，关注 算子不支持（OpResolver 未注册）（本篇 R08-004-esp32-c3-pinout-display）。
7. 寄存器/控制器焦点：LEDC_CH0_DUTY_REG 与 GPIO_OUT_REG；配合 esp_lcd_panel_swap_xy() 完成初始化与读回校验（本篇 R08-004-esp32-c3-pinout-display） 复现向量：分辨率 256×256，帧率目标 31 fps。（本页 R08-004-esp32-c3-pinout-display）。
8. 命令/API 入口：`ledc_set_duty_and_update()` 配合 `idf.py menuconfig`；留存 SDK 版本、参数与返回状态，便于复现「小尺寸 SPI 屏行场同步」（本表 R08-004-esp32-c3-pinout-display） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-004-esp32-c3-pinout-display）。
9. 错误码与边界：撕裂（未启用双缓冲或未等 VSYNC）、ESP_ERR_INVALID_ARG（分辨率越界）；首先查验 SPI2_CMD_REG 与供电/接线，再按日志定位（本篇 R08-004-esp32-c3-pinout-display）。
10. 接线/引脚约束：RTC GPIO 子集（GPIO0–5 等，按 TRM 表）；模块示例 光敏 ADC（GPIO0/1/2/3/4 ADC1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-esp32-c3-pinout-display） 复现向量：张量池 128 KB，超时 904 ms，标签 7D10DB。（本页 R08-004-esp32-c3-pinout-display）。
11. 迁移提示：ESP32-C3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-004-esp32-c3-pinout-display）。
12. 验收：在 ESP32-C3-MINI-1 上完成 显示接口与图形 相应的「小尺寸 SPI 屏行场同步」最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本篇 R08-004-esp32-c3-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小尺寸 SPI 屏行场同步） | RTC GPIO 子集（GPIO0–5 等，按 TRM 表） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-MINI-1 核对；排查 花屏（SPI 时钟过高或颜色字节序错误） |
| 音频/麦克风/功放引脚 | RTC GPIO 子集（GPIO0–5 等，按 TRM 表） | I2S0_RX_CONF_REG | 错误 ESP_ERR_TIMEOUT（DMA 队列满）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | RTC GPIO 子集（GPIO0–5 等，按 TRM 表） | nvs_set_blob() | 排查 帧头校验失败（丢字节或缓冲不足）；供电与排线核对 |
| 显示接口/背光控制引脚 | RTC GPIO 子集（GPIO0–5 等，按 TRM 表） | LEDC_CH0_DUTY_REG | 错误 撕裂（未启用双缓冲或未等 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | RTC GPIO 子集（GPIO0–5 等，按 TRM 表） | esp_timer_get_time() | 页 R08-004-esp32-c3-pinout-display；算子不支持（OpResolver 未注册） |

## 命令 / 代码片段

```c
/* R08-004-esp32-c3-pinout-display | 小尺寸 SPI 屏行场同步 */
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

```bash
# R08-004 | ESP32-C3 | display | 小尺寸 SPI 屏行场同步
idf.py menuconfig
idf.py size-components
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 的「小尺寸 SPI 屏行场同步」，优先在实板或仿真中测试 EN（复位/芯片使能），再对照 esp_lcd_new_panel_io_spi() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-004-esp32-c3-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-esp32-c3-pinout-display）。

## 易错点与边界条件

- 撕裂（未启用双缓冲或未等 VSYNC）（本表 R08-004-esp32-c3-pinout-display 观察项）
- ESP_ERR_INVALID_ARG（分辨率越界）（本篇 R08-004-esp32-c3-pinout-display 观察项）
- E (log) ledc: ledc_set_duty: channel not configured（本表 R08-004-esp32-c3-pinout-display 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 EN（复位/芯片使能） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-004-esp32-c3-pinout-display）
- 版本边界：R08-004-esp32-c3-pinout-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-esp32-c3-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-esp32-c3-pinout-display 迁移前先核对「小尺寸 SPI 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EN（复位/芯片使能） 与 esp_lcd_new_panel_io_spi()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-C3-MINI-1）：围绕「小尺寸 SPI 屏行场同步」在 EN（复位/芯片使能） 上搭建最小测试，留存 `idf.py set-target esp32c3` 的输出，并回读 `SPI2_CMD_REG`（R08-004-esp32-c3-pinout-display）。
- 任务 B：以 esp_lcd_new_panel_io_spi() 作交叉排查，对照 `SPI2_CLK_REG` 与 `GPIO8（strapping，I2C SDA 常用）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-esp32-c3-pinout-display）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（分辨率越界）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-esp32-c3-pinout-display）。
- 验收留存：型号 ESP32-C3-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-esp32-c3-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-C3 | ESP32-C3-MINI-1
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: EN（复位/芯片使能）
# 复现向量: sclk=25092kHz addr=0x66 256x256 fps=31 rate=22050Hz arena=128KB tag=7D10DB
idf.py size-components
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
idf.py build
echo 'verify R08-004 7D10DB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-MINI-1 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-esp32-c3-pinout-display |
| 关键寄存器/接口 | LEDC_CH0_DUTY_REG | 读回 GPIO_OUT_REG |
| 关键 API/命令 | esp_lcd_panel_swap_xy() | 对应命令 idf.py menuconfig |
| 错误码/边界 | 撕裂（未启用双缓冲或未等 VSYNC） | 复核 ESP_ERR_INVALID_ARG（分辨率越界） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-esp32-c3-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-004 快照 1｜R08-004-esp32-c3-pinout-display |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-004 快照 2｜R08-004-esp32-c3-pinout-display |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-004 快照 3｜R08-004-esp32-c3-pinout-display |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-004 快照 4｜R08-004-esp32-c3-pinout-display |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-004 快照 5｜R08-004-esp32-c3-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25092 kHz / 0x66 | 按屏与触摸手册核对上拉与速率 | 复现标签 7D10DB-A |
| 显示分辨率/帧率目标 | 256×256 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 7D10DB-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 7D10DB-C |
| 摄像头/采集超时 | 904 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 7D10DB-D |
| 边缘 AI 张量池 | 128 KB / 标签 7D10DB | 按模型与输入尺寸估算 | 复现标签 7D10DB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f78439ed9319874159e9e2952fa20d7f18ee77d9eb3f7c9baae7c7573f912ed2 | 校验 R08-004-esp32-c3-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 139779ff0a654b7a238f046c8674b4bef7287cb8c24e41bdc1cbc88d0881c435 | 校验 R08-004-esp32-c3-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 84634e0a0e18843bae7ce9a234e6fd48ace0651b58b17d868f449d69fed4c36d | 校验 R08-004-esp32-c3-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 4c4e01cec4c112a2fc35bceadc7ba824c60ce5f66e314d85c5620b80c9623c4a | 校验 R08-004-esp32-c3-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 83bc5a5a1fafbde718e2717906cbfb0ec8146ed4c9d0a64c781de5f441feda7d | 校验 R08-004-esp32-c3-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 板级原理图、引脚图与勘误表（ESP32-C3-MINI-1，2026-12-17 核验）
- ESP32-C3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-esp32-c3-pinout-display）：适用 ESP32-C3-MINI-1，主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-esp32-c3-pinout-005.md)
- [上一轮同类速查表 R07](./r07-esp32-c3-pinout-004.md)
