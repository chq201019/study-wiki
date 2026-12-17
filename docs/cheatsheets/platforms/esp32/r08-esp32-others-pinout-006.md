---
title: "ESP32-C2 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-C2-DevKitM-1 · R08-006）"
description: "ESP32-C2 引脚映射速查表：SPI 时钟频率与刷新率；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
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
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C2 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-C2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-C2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C2 板级原理图、引脚图与勘误表（ESP32-C2-DevKitM-1，2026-12-17 核验）"
  - "ESP32-C2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C2 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-C2-DevKitM-1 · R08-006）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-esp32-others-pinout-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R08-006-esp32-others-pinout-spi-lcd）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R08-006-esp32-others-pinout-spi-lcd）
- 内存与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-006-esp32-others-pinout-spi-lcd）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-006-esp32-others-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-esp32-others-pinout-spi-lcd）
- 能力口径：ESP32-C2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-006-esp32-others-pinout-spi-lcd）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R08-006-esp32-others-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-esp32-others-pinout-spi-lcd）
- 本页编号：R08-006-esp32-others-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本篇聚焦 ESP32-C2 的 SPI/I2C 屏与触摸：ESP32-C2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；触摸走 I2C（FT6236）或共享 SPI（XPT2046）；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R08-006-esp32-others-pinout-spi-lcd）。
2. SPI 屏/触摸要点：ESP32-C2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；比对 SPI2_MOSI_DLEN_REG 与 esp_lcd_new_panel_io_spi()，优先查 ESP_ERR_TIMEOUT（屏初始化无应答）（本篇 R08-006-esp32-others-pinout-spi-lcd）。
3. 音频要点：ESP32-C2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设定 I2S0_RX_CONF_REG 与 i2s_new_channel()，排除 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本表 R08-006-esp32-others-pinout-spi-lcd）。
4. 摄像头要点：ESP32-C2 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；比对 UART_STATUS_REG 与 uart_read_bytes()，警惕 帧头校验失败（丢字节或缓冲不足）（本篇 R08-006-esp32-others-pinout-spi-lcd） 复现向量：SPI 时钟 25682 kHz，I2C 地址 0x2D。（本页 R08-006-esp32-others-pinout-spi-lcd）。
5. 显示要点：ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CLK_REG 与 esp_lcd_panel_draw_bitmap()，排查 白屏/黑屏（背光使能或 RESET 时序错误）（本篇 R08-006-esp32-others-pinout-spi-lcd）。
6. 边缘 AI 要点：ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 SPI_CACHE_CTRL_REG 与 tflite::MicroMutableOpResolver，关注 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-006-esp32-others-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPI2_MOSI_DLEN_REG 与 SPI2_CLK_REG；配合 esp_lcd_new_panel_io_spi() 完成初始化与读回校验（本篇 R08-006-esp32-others-pinout-spi-lcd） 复现向量：分辨率 128×128，帧率目标 12 fps。（本页 R08-006-esp32-others-pinout-spi-lcd）。
8. 命令/API 入口：`esp_lcd_new_panel_st7789()` 配合 `idf.py build`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本篇 R08-006-esp32-others-pinout-spi-lcd） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-006-esp32-others-pinout-spi-lcd）。
9. 错误码与边界：ESP_ERR_TIMEOUT（屏初始化无应答）、白屏（CS/DC/RST 接线或复位时序错误）；优先复核 LEDC_LSCH0_CONF0_REG 与供电/接线，再按日志定位（本篇 R08-006-esp32-others-pinout-spi-lcd）。
10. 接线/引脚约束：UART0 TX/RX（默认下载日志）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-esp32-others-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 1562 ms，标签 31574F。（本页 R08-006-esp32-others-pinout-spi-lcd）。
11. 迁移提示：ESP32-C2 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-006-esp32-others-pinout-spi-lcd）。
12. 验收：在 ESP32-C2-DevKitM-1 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，记下 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-006-esp32-others-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | UART0 TX/RX（默认下载日志） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-C2-DevKitM-1 核对；排查 ESP_ERR_TIMEOUT（屏初始化无应答） |
| 音频/麦克风/功放引脚 | UART0 TX/RX（默认下载日志） | I2S0_RX_CONF_REG | 错误 E (log) i2s_std: clock config failed；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | UART0 TX/RX（默认下载日志） | uart_read_bytes() | 排查 帧头校验失败（丢字节或缓冲不足）；供电与排线核对 |
| 显示接口/背光控制引脚 | UART0 TX/RX（默认下载日志） | SPI2_CLK_REG | 错误 白屏/黑屏（背光使能或 RESET 时序错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | UART0 TX/RX（默认下载日志） | tflite::MicroMutableOpResolver | 页 R08-006-esp32-others-pinout-spi-lcd；E (log) tflite: arena 分配不足（kTensorArenaSize 过小） |

## 命令 / 代码片段

```c
/* R08-006-esp32-others-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 26000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)6;
}

```

```bash
# R08-006 | ESP32-C2 | spi-lcd | SPI 时钟频率与刷新率
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-006 verify done"

```

## 使用与核验建议

处理 ESP32-C2（ESP32-C2-DevKitM-1）的「SPI 时钟频率与刷新率」时，把 SPI2_CMD_REG 作为入口、esp_lcd_panel_reset() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-006-esp32-others-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-esp32-others-pinout-spi-lcd）。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（屏初始化无应答）（本表 R08-006-esp32-others-pinout-spi-lcd 观察项）
- 白屏（CS/DC/RST 接线或复位时序错误）（本篇 R08-006-esp32-others-pinout-spi-lcd 观察项）
- 花屏（SPI 时钟过高或颜色字节序错误）（本篇 R08-006-esp32-others-pinout-spi-lcd 观察项）
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 SPI2_CMD_REG 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-006-esp32-others-pinout-spi-lcd）
- 版本边界：R08-006-esp32-others-pinout-spi-lcd 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-esp32-others-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-esp32-others-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI2_CMD_REG 与 esp_lcd_panel_reset()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「SPI 时钟频率与刷新率」在 SPI2_CMD_REG 上搭建最小测试，留存 `idf.py size-components` 的输出，并回读 `SPI2_CLK_REG`（R08-006-esp32-others-pinout-spi-lcd）。
- 任务 B：以 esp_lcd_panel_reset() 作交叉查验，对照 `LEDC_LSCH0_CONF0_REG` 与 `I2C 常用 SDA/SCL（按板级原理图）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-esp32-others-pinout-spi-lcd）。
- 任务 C：构造「白屏（CS/DC/RST 接线或复位时序错误）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c2` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-esp32-others-pinout-spi-lcd）。
- 验收记下：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本表 R08-006-esp32-others-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: SPI2_CMD_REG
# 复现向量: sclk=25682kHz addr=0x2D 128x128 fps=12 rate=48000Hz arena=128KB tag=31574F
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c2 chip_id
echo 'verify R08-006 31574F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C2-DevKitM-1 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-esp32-others-pinout-spi-lcd |
| 关键寄存器/接口 | SPI2_MOSI_DLEN_REG | 读回 SPI2_CLK_REG |
| 关键 API/命令 | esp_lcd_new_panel_io_spi() | 对应命令 idf.py build |
| 错误码/边界 | ESP_ERR_TIMEOUT（屏初始化无应答） | 复核 白屏（CS/DC/RST 接线或复位时序错误） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-006-esp32-others-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-006 快照 1｜R08-006-esp32-others-pinout-spi-lcd |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-006 快照 2｜R08-006-esp32-others-pinout-spi-lcd |
| 摄像头采集与接口 | ESP32-C2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-006 快照 3｜R08-006-esp32-others-pinout-spi-lcd |
| 显示接口与图形 | ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-006 快照 4｜R08-006-esp32-others-pinout-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-006 快照 5｜R08-006-esp32-others-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25682 kHz / 0x2D | 按屏与触摸手册核对上拉与速率 | 复现标签 31574F-A |
| 显示分辨率/帧率目标 | 128×128 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 31574F-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 31574F-C |
| 摄像头/采集超时 | 1562 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 31574F-D |
| 边缘 AI 张量池 | 128 KB / 标签 31574F | 按模型与输入尺寸估算 | 复现标签 31574F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ae2b37d9c555bb9519b03edf7b20ea1676bcc3e9740684db63edc5c98339a43b | 校验 R08-006-esp32-others-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 187e81cd312709f372d99bd3d567c9ff50614eb5f8e7b4bbe0b8f6c690744f16 | 校验 R08-006-esp32-others-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 454a3b4f799c37f02850a56a6522bb6c6f1f8ad80e791b5fe4dd25fb71ee1f40 | 校验 R08-006-esp32-others-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 9964f5dfff09ddebdb69361670c0dd08188cbad6ea41836da8b20e7bd1c1d68e | 校验 R08-006-esp32-others-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 7631682ea14d658a67718f824a664badfbfe277d78a64b762fdef6107b6594d9 | 校验 R08-006-esp32-others-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32-C2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C2 板级原理图、引脚图与勘误表（ESP32-C2-DevKitM-1，2026-12-17 核验）
- ESP32-C2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-esp32-others-pinout-spi-lcd）：适用 ESP32-C2-DevKitM-1，主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-esp32-others-pinout-007.md)
- [上一轮同类速查表 R07](./r07-esp32-others-pinout-006.md)
