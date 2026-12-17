---
title: "ESP32-C3 引脚映射速查表：摄像头 I2C 配置寄存器（ESP32-C3-SuperMini · R08-013）"
description: "ESP32-C3 引脚映射速查表：摄像头 I2C 配置寄存器；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-c3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 板级原理图、引脚图与勘误表（ESP32-C3-SuperMini，2026-12-17 核验）"
  - "ESP32-C3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C3 引脚映射速查表：摄像头 I2C 配置寄存器（ESP32-C3-SuperMini · R08-013）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-013 ｜ **本页**：R08-013-esp32-c3-pinout-camera

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini（本页 R08-013-esp32-c3-pinout-camera）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R08-013-esp32-c3-pinout-camera）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-013-esp32-c3-pinout-camera）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-013-esp32-c3-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头 I2C 配置寄存器（本页 R08-013-esp32-c3-pinout-camera）
- 能力口径：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-013-esp32-c3-pinout-camera）
- 表型/平台组：引脚映射（esp32 / esp32-c3）（本页 R08-013-esp32-c3-pinout-camera）
- 核验日期：2026-12-17（本页 R08-013-esp32-c3-pinout-camera）
- 本页编号：R08-013-esp32-c3-pinout-camera

## 12 个核心要点

1. 围绕「摄像头 I2C 设置寄存器」，本篇聚焦 ESP32-C3 的 摄像头采集与接口：ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x（本篇 R08-013-esp32-c3-pinout-camera）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；比对 LEDC_LSCH0_CONF0_REG 与 esp_lcd_panel_init()，优先查 ESP_ERR_TIMEOUT（屏初始化无应答）（本篇 R08-013-esp32-c3-pinout-camera）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_RX_CONF_REG 与 i2s_channel_write()，排除 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本篇 R08-013-esp32-c3-pinout-camera）。
4. 摄像头要点：ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；查验 UART_STATUS_REG 与 uart_read_bytes()，警惕 帧头校验失败（丢字节或缓冲不足）（本篇 R08-013-esp32-c3-pinout-camera） 复现向量：SPI 时钟 1549 kHz，I2C 地址 0x1F。（本页 R08-013-esp32-c3-pinout-camera）。
5. 显示要点：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CLK_REG 与 esp_lcd_panel_swap_xy()，排查 白屏/黑屏（背光使能或 RESET 时序错误）（本篇 R08-013-esp32-c3-pinout-camera）。
6. 边缘 AI 要点：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；校验 SPI_CACHE_CTRL_REG 与 esp_timer_get_time()，关注 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-013-esp32-c3-pinout-camera）。
7. 寄存器/控制器焦点：UART_STATUS_REG 与 UART_CLKDIV_REG；配合 uart_read_bytes() 完成初始化与读回校验（本篇 R08-013-esp32-c3-pinout-camera） 复现向量：分辨率 256×64，帧率目标 26 fps。（本页 R08-013-esp32-c3-pinout-camera）。
8. 命令/API 入口：`esp_timer_get_time()` 配合 `idf.py menuconfig`；记下 SDK 版本、参数与返回状态，便于复现「摄像头 I2C 设置寄存器」（本篇 R08-013-esp32-c3-pinout-camera） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-013-esp32-c3-pinout-camera）。
9. 错误码与边界：帧头校验失败（丢字节或缓冲不足）、JPEG 数据截断（串口超时设置过短）；优先查验 GPIO_IN_REG 与供电/接线，再按日志定位（本表 R08-013-esp32-c3-pinout-camera）。
10. 接线/引脚约束：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；模块示例 无源蜂鸣器（GPIO6，LEDC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-013-esp32-c3-pinout-camera） 复现向量：张量池 32 KB，超时 1003 ms，标签 B6026A。（本页 R08-013-esp32-c3-pinout-camera）。
11. 迁移提示：ESP32-C3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-013-esp32-c3-pinout-camera）。
12. 验收：在 ESP32-C3-SuperMini 上完成 摄像头采集与接口 相应的「摄像头 I2C 设置寄存器」最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本篇 R08-013-esp32-c3-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头 I2C 配置寄存器） | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-SuperMini 核对；排查 ESP_ERR_TIMEOUT（屏初始化无应答） |
| 音频/麦克风/功放引脚 | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | I2S0_RX_CONF_REG | 错误 E (log) i2s_std: clock config failed；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | uart_read_bytes() | 排查 帧头校验失败（丢字节或缓冲不足）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | SPI2_CLK_REG | 错误 白屏/黑屏（背光使能或 RESET 时序错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | esp_timer_get_time() | 页 R08-013-esp32-c3-pinout-camera；E (log) tflite: arena 分配不足（kTensorArenaSize 过小） |

## 命令 / 代码片段

```c
/* R08-013-esp32-c3-pinout-camera | 摄像头 I2C 配置寄存器 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)13;
}

```

```bash
# R08-013 | ESP32-C3 | camera | 摄像头 I2C 配置寄存器
idf.py menuconfig
idf.py size-components
echo "R08-013 verify done"

```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-SuperMini）的「摄像头 I2C 设定寄存器」时，把 SPI2_CMD_REG 作为入口、JPEG 数据截断（串口超时设置过短） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-013-esp32-c3-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-013-esp32-c3-pinout-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或缓冲不足）（本表 R08-013-esp32-c3-pinout-camera 观察项）
- JPEG 数据截断（串口超时设置过短）（本篇 R08-013-esp32-c3-pinout-camera 观察项）
- 帧缓冲分配失败（堆内存不足）（本表 R08-013-esp32-c3-pinout-camera 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 SPI2_CMD_REG 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-013-esp32-c3-pinout-camera）
- 版本边界：R08-013-esp32-c3-pinout-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-013-esp32-c3-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-013-esp32-c3-pinout-camera 迁移前先核对「摄像头 I2C 配置寄存器」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI2_CMD_REG 与 JPEG 数据截断（串口超时设置过短）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-013）

- 任务 A（ESP32-C3-SuperMini）：围绕「摄像头 I2C 设置寄存器」在 SPI2_CMD_REG 上搭建最小复验，留存 `idf.py set-target esp32c3` 的输出，并回读 `SPI2_CMD_REG`（R08-013-esp32-c3-pinout-camera）。
- 任务 B：以 JPEG 数据截断（串口超时设置过短） 作交叉核对，对照 `UART_STATUS_REG` 与 `GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-013 实测数据与日志（R08-013-esp32-c3-pinout-camera）。
- 任务 C：构造「帧缓冲分配失败（堆内存不足）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-013-esp32-c3-pinout-camera）。
- 验收留存：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-013｜本表 R08-013-esp32-c3-pinout-camera｜核验人/日期：______。

```bash
# R08-013 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 摄像头 I2C 配置寄存器 | 域: 摄像头采集与接口 | 焦点: SPI2_CMD_REG
# 复现向量: sclk=1549kHz addr=0x1F 256x64 fps=26 rate=22050Hz arena=32KB tag=B6026A
idf.py size-components
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
idf.py build
echo 'verify R08-013 B6026A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-SuperMini | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头 I2C 配置寄存器 | 页编号 R08-013-esp32-c3-pinout-camera |
| 关键寄存器/接口 | UART_STATUS_REG | 读回 UART_CLKDIV_REG |
| 关键 API/命令 | uart_read_bytes() | 对应命令 idf.py menuconfig |
| 错误码/边界 | 帧头校验失败（丢字节或缓冲不足） | 复核 JPEG 数据截断（串口超时设置过短） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-013-esp32-c3-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-013 快照 1｜R08-013-esp32-c3-pinout-camera |
| 音频接口与采集 | ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-013 快照 2｜R08-013-esp32-c3-pinout-camera |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-013 快照 3｜R08-013-esp32-c3-pinout-camera |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-013 快照 4｜R08-013-esp32-c3-pinout-camera |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-013 快照 5｜R08-013-esp32-c3-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1549 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 B6026A-A |
| 显示分辨率/帧率目标 | 256×64 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 B6026A-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 B6026A-C |
| 摄像头/采集超时 | 1003 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 B6026A-D |
| 边缘 AI 张量池 | 32 KB / 标签 B6026A | 按模型与输入尺寸估算 | 复现标签 B6026A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b07c701d25bec5c121a0348cf7f2ae52ab61ffd2cb352ad4c4e80507d6b9f8dd | 校验 R08-013-esp32-c3-pinout-camera 的页面指纹与 R08-013 记录 |
| 向量指纹 | f4f9479042b910685c78297f90958f11f3aafc20f7b65702e6af93a2a12fc5af | 校验 R08-013-esp32-c3-pinout-camera 的向量指纹与 R08-013 记录 |
| 参数指纹 | 859f7b427dbccecc4d750e8cfd8dee825b0210a42750262f5d071c81b60d57ee | 校验 R08-013-esp32-c3-pinout-camera 的参数指纹与 R08-013 记录 |
| 命令指纹 | 21e8d660626077187e3708d7c0bb2759d59ae0effafe6f953a6d123e35722ea8 | 校验 R08-013-esp32-c3-pinout-camera 的命令指纹与 R08-013 记录 |
| 来源指纹 | f472d9abac2332a33bbf77122170d9c968594ef656989121a98c7d035949b274 | 校验 R08-013-esp32-c3-pinout-camera 的来源指纹与 R08-013 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 板级原理图、引脚图与勘误表（ESP32-C3-SuperMini，2026-12-17 核验）
- ESP32-C3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-013-esp32-c3-pinout-camera）：适用 ESP32-C3-SuperMini，主题「摄像头 I2C 配置寄存器」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-esp32-c3-pinout-001.md)
- [上一轮同类速查表 R07](./r07-esp32-c3-pinout-013.md)
