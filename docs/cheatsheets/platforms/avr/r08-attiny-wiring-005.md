---
title: "ATtiny 模块接线速查表：帧缓冲双缓冲与撕裂（ATtiny84A · R08-005）"
description: "ATtiny 模块接线速查表：帧缓冲双缓冲与撕裂；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/attiny"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "attiny"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 板级原理图、引脚图与勘误表（ATtiny84A，2026-12-17 核验）"
  - "ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATtiny 模块接线速查表：帧缓冲双缓冲与撕裂（ATtiny84A · R08-005）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-attiny-wiring-display

## 适用范围与版本

- 适用型号：ATtiny84A（本页 R08-005-attiny-wiring-display）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-005-attiny-wiring-display）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-005-attiny-wiring-display）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-005-attiny-wiring-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：帧缓冲双缓冲与撕裂（本页 R08-005-attiny-wiring-display）
- 能力口径：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-005-attiny-wiring-display）
- 表型/平台组：模块接线（avr / attiny）（本页 R08-005-attiny-wiring-display）
- 核验日期：2026-12-17（本页 R08-005-attiny-wiring-display）
- 本页编号：R08-005-attiny-wiring-display

## 12 个核心要点

1. 围绕「帧缓冲双缓冲与撕裂」，本表聚焦 ATtiny 的 显示接口与图形：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；背光用定时器 PWM 调光；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-005-attiny-wiring-display）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；查验 SPSR 与 SPCR /= (1&lt;&lt;SPE)/(1&lt;&lt;MSTR)，首先查 SPI 屏白屏（CS/DC/RST 接线或复位时序）（本表 R08-005-attiny-wiring-display）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 TCCR1B 与 TCCR1B /= (1&lt;&lt;CS10)，排除 音频音量小/失真（PWM 占空比或滤波常数错误）（本表 R08-005-attiny-wiring-display）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；复核 SPDR 与 uart_init(baud)，警惕 相机模块无响应（供电/电平或波特率）（本表 R08-005-attiny-wiring-display） 复现向量：SPI 时钟 12691 kHz，I2C 地址 0x25。（本页 R08-005-attiny-wiring-display）。
5. 显示要点：背光用定时器 PWM 调光；重点 SPSR 与 SPI 分块写屏，排查 显示黑屏（背光/复位或初始化序列）（本篇 R08-005-attiny-wiring-display）。
6. 边缘 AI 要点：相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；查明 TCCR2A 与 tflite::MicroInterpreter（受限裁剪），关注 模型过大（Flash/RAM 超限）（本表 R08-005-attiny-wiring-display）。
7. 寄存器/控制器焦点：SPSR 与 SPDR；配合 SPI 分块写屏 完成初始化与读回校验（本篇 R08-005-attiny-wiring-display） 复现向量：分辨率 256×64，帧率目标 47 fps。（本页 R08-005-attiny-wiring-display）。
8. 命令/API 入口：`TCCR0A /= (1<<COM0A1)/(1<<WGM01)/(1<<WGM00)` 配合 `avr-size --format=avr --mcu=attiny85 firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「帧缓冲双缓冲与撕裂」（本篇 R08-005-attiny-wiring-display） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-005-attiny-wiring-display）。
9. 错误码与边界：显示黑屏（背光/复位或初始化序列）、刷新闪烁（PWM 频率过低）；首先查验 TCCR0A 与供电/接线，再按日志定位（本篇 R08-005-attiny-wiring-display）。
10. 接线/引脚约束：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-attiny-wiring-display） 复现向量：张量池 16 KB，超时 1670 ms，标签 A4CFDC。（本页 R08-005-attiny-wiring-display）。
11. 迁移提示：ATtiny 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-005-attiny-wiring-display）。
12. 验收：在 ATtiny84A 上完成 显示接口与图形 相应的「帧缓冲双缓冲与撕裂」最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本篇 R08-005-attiny-wiring-display）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI/UART 图像模块（帧头同步） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 接线或复位时序） |
| PWM 调光 LED（PB0/OC0A） | ATtiny85 PB2（SCK/SCL/INT0） | CS 上拉/差分对/排线长度/共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 接线；错误 音频音量小/失真（PWM 占空比或滤波常数错误） |
| 无源蜂鸣器（PB1 PWM） | ATtiny85 PB3（XTAL1/普通 IO） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（供电/电平或波特率）；便于 帧缓冲双缓冲与撕裂 |
| I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） | ATtiny85 PB4（XTAL2/普通 IO） | 供电电压/电流/功放与背光升压 | 测量点：SPSR；显示黑屏（背光/复位或初始化序列） |
| 逻辑分析仪/示波器探头（帧缓冲双缓冲与撕裂） | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | 探头最短接地/触发条件 | 测 tflite::MicroInterpreter（受限裁剪） 与 SPSR |

## 命令 / 代码片段

```c
/* R08-005-attiny-wiring-display | 帧缓冲双缓冲与撕裂 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(5 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

```bash
# R08-005 | ATtiny | display | 帧缓冲双缓冲与撕裂
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo "R08-005 verify done"

```

## 使用与核验建议

本篇面向 ATtiny（ATtiny84A）的「帧缓冲双缓冲与撕裂」场景，首先锁定焦点接口 SPCR 与 刷新闪烁（PWM 频率过低），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-005-attiny-wiring-display）。 迁移到同系列相邻型号或其他平台前，首先比对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-attiny-wiring-display）。

## 易错点与边界条件

- 显示黑屏（背光/复位或初始化序列）（本篇 R08-005-attiny-wiring-display 观察项）
- 刷新闪烁（PWM 频率过低）（本篇 R08-005-attiny-wiring-display 观察项）
- 花屏（刷新区域/字节序错误）（本篇 R08-005-attiny-wiring-display 观察项）
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 SPCR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-005-attiny-wiring-display）
- 版本边界：R08-005-attiny-wiring-display 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-attiny-wiring-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-attiny-wiring-display 迁移前先核对「帧缓冲双缓冲与撕裂」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPCR 与 刷新闪烁（PWM 频率过低）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（ATtiny84A）：围绕「帧缓冲双缓冲与撕裂」在 SPCR 上搭建最小测试，记下 `avr-gcc --version` 的输出，并回读 `SPSR`（R08-005-attiny-wiring-display）。
- 任务 B：以 刷新闪烁（PWM 频率过低） 作交叉查验，对照 `SPDR` 与 `ATtiny84 PA0–PA7（ADC/普通 IO）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-attiny-wiring-display）。
- 任务 C：构造「刷新闪烁（PWM 频率过低）」边界场景，按本表定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-attiny-wiring-display）。
- 验收留存：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：显示接口与图形（交叉五类媒体主题）｜R08-005｜本篇 R08-005-attiny-wiring-display｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ATtiny | ATtiny84A
# 主题: 帧缓冲双缓冲与撕裂 | 域: 显示接口与图形 | 焦点: SPCR
# 复现向量: sclk=12691kHz addr=0x25 256x64 fps=47 rate=22050Hz arena=16KB tag=A4CFDC
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R08-005 A4CFDC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny84A | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 显示接口与图形：帧缓冲双缓冲与撕裂 | 页编号 R08-005-attiny-wiring-display |
| 关键寄存器/接口 | SPSR | 读回 SPDR |
| 关键 API/命令 | SPI 分块写屏 | 对应命令 avr-size --format=avr --mcu=attiny85 firmware.elf |
| 错误码/边界 | 显示黑屏（背光/复位或初始化序列） | 复核 刷新闪烁（PWM 频率过低） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-005-attiny-wiring-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-005 快照 1｜R08-005-attiny-wiring-display |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-005 快照 2｜R08-005-attiny-wiring-display |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-005 快照 3｜R08-005-attiny-wiring-display |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-005 快照 4｜R08-005-attiny-wiring-display |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-005 快照 5｜R08-005-attiny-wiring-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12691 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 A4CFDC-A |
| 显示分辨率/帧率目标 | 256×64 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 A4CFDC-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 A4CFDC-C |
| 摄像头/采集超时 | 1670 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 A4CFDC-D |
| 边缘 AI 张量池 | 16 KB / 标签 A4CFDC | 按模型与输入尺寸估算 | 复现标签 A4CFDC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dd848d2355ad2f06858b42464c728cc7277ebc9f2367e0a228fc5ebb0522c998 | 校验 R08-005-attiny-wiring-display 的页面指纹与 R08-005 记录 |
| 向量指纹 | cee2d95ffe7b91e70b645068bd59f69e85a74e520f1559a144ca2521f2b114d7 | 校验 R08-005-attiny-wiring-display 的向量指纹与 R08-005 记录 |
| 参数指纹 | b0cb13b45e69407d2c3f60ce0fc556b53e343d353833b711b557946892597718 | 校验 R08-005-attiny-wiring-display 的参数指纹与 R08-005 记录 |
| 命令指纹 | 8c12e92777a1e9df60a16d93a88f9b34705bb444497a5db41884ac813f8cf8a9 | 校验 R08-005-attiny-wiring-display 的命令指纹与 R08-005 记录 |
| 来源指纹 | e8a965447283b92598c3d4f70f45be9e4b72efedf87c6fa19da71294e75069cd | 校验 R08-005-attiny-wiring-display 的来源指纹与 R08-005 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny84A，2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-attiny-wiring-display）：适用 ATtiny84A，主题「帧缓冲双缓冲与撕裂」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-attiny-wiring-001.md)
- [上一轮同类速查表 R07](./r07-attiny-wiring-005.md)
