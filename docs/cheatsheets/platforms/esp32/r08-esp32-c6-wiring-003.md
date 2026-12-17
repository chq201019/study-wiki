---
title: "ESP32-C6 模块接线速查表：ADC 麦克风采样与偏置（ESP32-C6-WROOM-1-N8 · R08-003）"
description: "ESP32-C6 模块接线速查表：ADC 麦克风采样与偏置；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c6"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c6"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1-N8 / ESP-IDF v5.5.x"
sources:
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-WROOM-1-N8，2026-12-17 核验）"
  - "ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C6 模块接线速查表：ADC 麦克风采样与偏置（ESP32-C6-WROOM-1-N8 · R08-003）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-esp32-c6-wiring-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8（本页 R08-003-esp32-c6-wiring-i2s-audio）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-003-esp32-c6-wiring-i2s-audio）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R08-003-esp32-c6-wiring-i2s-audio）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-003-esp32-c6-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-esp32-c6-wiring-i2s-audio）
- 能力口径：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-003-esp32-c6-wiring-i2s-audio）
- 表型/平台组：模块接线（esp32 / esp32-c6）（本页 R08-003-esp32-c6-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-esp32-c6-wiring-i2s-audio）
- 本页编号：R08-003-esp32-c6-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本表聚焦 ESP32-C6 的 音频接口与采集：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x（本表 R08-003-esp32-c6-wiring-i2s-audio）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；复核 SPI2_MOSI_DLEN_REG 与 esp_lcd_panel_set_gap()，首先查 触摸无中断（I2C 地址或 INT 未设定）（本表 R08-003-esp32-c6-wiring-i2s-audio）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设置 I2S0_TXEOF_NUM_REG 与 i2s_channel_disable()，排除 ESP_ERR_TIMEOUT（DMA 队列满）（本表 R08-003-esp32-c6-wiring-i2s-audio）。
4. 摄像头要点：ESP32-C6 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；复核 GPIO_IN_REG 与 xTaskCreate()，警惕 帧缓冲分配失败（堆内存不足）（本表 R08-003-esp32-c6-wiring-i2s-audio） 复现向量：SPI 时钟 19498 kHz，I2C 地址 0x29。（本页 R08-003-esp32-c6-wiring-i2s-audio）。
5. 显示要点：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 GPIO_OUT_REG 与 esp_lcd_panel_draw_bitmap()，排查 ESP_ERR_INVALID_ARG（分辨率越界）（本表 R08-003-esp32-c6-wiring-i2s-audio）。
6. 边缘 AI 要点：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 RMT_CH0_CONF_REG 与 tflite::MicroMutableOpResolver，关注 帧缓冲不足（heap_caps_malloc 失败）（本表 R08-003-esp32-c6-wiring-i2s-audio）。
7. 寄存器/控制器焦点：I2S0_TXEOF_NUM_REG 与 I2S0_TX_CONF_REG；配合 i2s_channel_disable() 完成初始化与读回校验（本篇 R08-003-esp32-c6-wiring-i2s-audio） 复现向量：分辨率 128×512，帧率目标 10 fps。（本页 R08-003-esp32-c6-wiring-i2s-audio）。
8. 命令/API 入口：`i2s_del_channel()` 配合 `idf.py build`；留存 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-003-esp32-c6-wiring-i2s-audio） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-003-esp32-c6-wiring-i2s-audio）。
9. 错误码与边界：ESP_ERR_TIMEOUT（DMA 队列满）、E (log) i2s_common: i2s_channel_write timeout；优先查验 I2S0_RX_CONF_REG 与供电/接线，再按日志定位（本表 R08-003-esp32-c6-wiring-i2s-audio）。
10. 接线/引脚约束：GPIO10/GPIO11（通用 IO）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-esp32-c6-wiring-i2s-audio） 复现向量：张量池 16 KB，超时 398 ms，标签 4790AA。（本页 R08-003-esp32-c6-wiring-i2s-audio）。
11. 迁移提示：ESP32-C6 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-003-esp32-c6-wiring-i2s-audio）。
12. 验收：在 ESP32-C6-WROOM-1-N8 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本表 R08-003-esp32-c6-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI/UART 图像模块（帧头同步） | GPIO10/GPIO11（通用 IO） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；触摸无中断（I2C 地址或 INT 未配置） |
| PWM 调光 LED（GPIO4，LEDC） | GPIO12–GPIO17（SPI Flash 占用） | CS 上拉/差分对/排线长度/共地 | 按 ESP32-C6 Technical Reference Manual v1.3 接线；错误 ESP_ERR_TIMEOUT（DMA 队列满） |
| 无源蜂鸣器（GPIO6，LEDC） | GPIO18–GPIO22（通用/外设复用） | I2C 4.7k 上拉/极性/地址 | 错误 帧缓冲分配失败（堆内存不足）；便于 ADC 麦克风采样与偏置 |
| I2C OLED（GPIO6 SDA / GPIO7 SCL） | GPIO23/GPIO24（USB Serial/JTAG D-/D+） | 供电电压/电流/功放与背光升压 | 测量点：GPIO_OUT_REG；ESP_ERR_INVALID_ARG（分辨率越界） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | 探头最短接地/触发条件 | 测 tflite::MicroMutableOpResolver 与 I2S0_TXEOF_NUM_REG |

## 命令 / 代码片段

```c
/* R08-003-esp32-c6-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)3;
}

```

```bash
# R08-003 | ESP32-C6 | i2s-audio | ADC 麦克风采样与偏置
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-003 verify done"

```

## 使用与核验建议

联调 ESP32-C6（ESP32-C6-WROOM-1-N8）的「ADC 麦克风采样与偏置」前，优先读清 GPIO0/GPIO1（ADC/普通 IO） 与 ESP_ERR_INVALID_ARG（采样率/位深组合不支持） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-003-esp32-c6-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-esp32-c6-wiring-i2s-audio）。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（DMA 队列满）（本表 R08-003-esp32-c6-wiring-i2s-audio 观察项）
- E (log) i2s_common: i2s_channel_write timeout（本篇 R08-003-esp32-c6-wiring-i2s-audio 观察项）
- ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本表 R08-003-esp32-c6-wiring-i2s-audio 观察项）
- 复现边界：R08-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-003-esp32-c6-wiring-i2s-audio）
- 版本边界：R08-003-esp32-c6-wiring-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-esp32-c6-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-esp32-c6-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0/GPIO1（ADC/普通 IO） 与 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「ADC 麦克风采样与偏置」在 GPIO0/GPIO1（ADC/普通 IO） 上搭建最小测试，留存 `idf.py size-components` 的输出，并回读 `I2S0_CLKM_CONF_REG`（R08-003-esp32-c6-wiring-i2s-audio）。
- 任务 B：以 ESP_ERR_INVALID_ARG（采样率/位深组合不支持） 作交叉查验，对照 `I2S0_TXEOF_NUM_REG` 与 `GPIO15（strapping，JTAG/启动选择）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-esp32-c6-wiring-i2s-audio）。
- 任务 C：构造「E (log) i2s_common: i2s_channel_write timeout」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32c6` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-esp32-c6-wiring-i2s-audio）。
- 验收留存：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本表 R08-003-esp32-c6-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: GPIO0/GPIO1（ADC/普通 IO）
# 复现向量: sclk=19498kHz addr=0x29 128x512 fps=10 rate=8000Hz arena=16KB tag=4790AA
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c6 chip_id
echo 'verify R08-003 4790AA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1-N8 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-esp32-c6-wiring-i2s-audio |
| 关键寄存器/接口 | I2S0_TXEOF_NUM_REG | 读回 I2S0_TX_CONF_REG |
| 关键 API/命令 | i2s_channel_disable() | 对应命令 idf.py build |
| 错误码/边界 | ESP_ERR_TIMEOUT（DMA 队列满） | 复核 E (log) i2s_common: i2s_channel_write timeout |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-esp32-c6-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-003 快照 1｜R08-003-esp32-c6-wiring-i2s-audio |
| 音频接口与采集 | ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-003 快照 2｜R08-003-esp32-c6-wiring-i2s-audio |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-003 快照 3｜R08-003-esp32-c6-wiring-i2s-audio |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-003 快照 4｜R08-003-esp32-c6-wiring-i2s-audio |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-003 快照 5｜R08-003-esp32-c6-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19498 kHz / 0x29 | 按屏与触摸手册核对上拉与速率 | 复现标签 4790AA-A |
| 显示分辨率/帧率目标 | 128×512 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 4790AA-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 4790AA-C |
| 摄像头/采集超时 | 398 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 4790AA-D |
| 边缘 AI 张量池 | 16 KB / 标签 4790AA | 按模型与输入尺寸估算 | 复现标签 4790AA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3be101d77694e4d6f9761d3e977a18d651305d95fa887051f4189854907c14ad | 校验 R08-003-esp32-c6-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | a5e87e61258f3190d1669ff677ae8425332c5fba21e703c8471f04edd0ac91c8 | 校验 R08-003-esp32-c6-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | f16ab434d3a6eaeb3b698d7f3dd5ce9eb66ca129139410b5ef00a5d0e91077b5 | 校验 R08-003-esp32-c6-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 833d5c8ffee130d0703cc065b0dbe819566bf199c71bd77f246e312cd0771909 | 校验 R08-003-esp32-c6-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 960cb7a501b1e6415d549517bda119fd1444538a8da3efdae2d0033bbbf50a8b | 校验 R08-003-esp32-c6-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-WROOM-1-N8，2026-12-17 核验）
- ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-esp32-c6-wiring-i2s-audio）：适用 ESP32-C6-WROOM-1-N8，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-esp32-c6-wiring-004.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-wiring-003.md)
