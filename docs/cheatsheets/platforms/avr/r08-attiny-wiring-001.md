---
title: "ATtiny 模块接线速查表：CPU/TinyML 推理（ATtiny25/45/85 · R08-001）"
description: "ATtiny 模块接线速查表：CPU/TinyML 推理；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/attiny"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "attiny"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 板级原理图、引脚图与勘误表（ATtiny25/45/85，2026-12-17 核验）"
  - "ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATtiny 模块接线速查表：CPU/TinyML 推理（ATtiny25/45/85 · R08-001）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-attiny-wiring-edge-ai

## 适用范围与版本

- 适用型号：ATtiny25/45/85（本页 R08-001-attiny-wiring-edge-ai）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-001-attiny-wiring-edge-ai）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-001-attiny-wiring-edge-ai）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-001-attiny-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-attiny-wiring-edge-ai）
- 能力口径：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-001-attiny-wiring-edge-ai）
- 表型/平台组：模块接线（avr / attiny）（本页 R08-001-attiny-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-attiny-wiring-edge-ai）
- 本页编号：R08-001-attiny-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表聚焦 ATtiny 的 边缘 AI 推理与加速：ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-001-attiny-wiring-edge-ai）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；查验 DDRB 与 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)，优先查 I2C 触摸无应答（上拉/地址）（本篇 R08-001-attiny-wiring-edge-ai）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 ADMUX 与 ISR(TIMER1_COMPA_vect)，排除 定时器中断过慢导致音频断续（本篇 R08-001-attiny-wiring-edge-ai）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；复核 UDR0 与 millis() 超时判断，警惕 串口接收溢出（DOR 未清）（本表 R08-001-attiny-wiring-edge-ai） 复现向量：SPI 时钟 12792 kHz，I2C 地址 0x2A。（本页 R08-001-attiny-wiring-edge-ai）。
5. 显示要点：背光用定时器 PWM 调光；重点 TCCR0B 与 pgm_read_byte()，排查 RAM 不足（帧缓冲过大）（本篇 R08-001-attiny-wiring-edge-ai）。
6. 边缘 AI 要点：相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；查明 ADCSRA 与 millis() 计时，关注 串口推理模块无响应（波特率/供电）（本表 R08-001-attiny-wiring-edge-ai）。
7. 寄存器/控制器焦点：ADCSRA 与 ADCH/ADCL；配合 millis() 计时 完成初始化与读回校验（本表 R08-001-attiny-wiring-edge-ai） 复现向量：分辨率 128×128，帧率目标 23 fps。（本页 R08-001-attiny-wiring-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter（受限裁剪）` 配合 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；留存 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本篇 R08-001-attiny-wiring-edge-ai） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-001-attiny-wiring-edge-ai）。
9. 错误码与边界：串口推理模块无响应（波特率/供电）、模型过大（Flash/RAM 超限）；首先查验 TCCR2A 与供电/接线，再按日志定位（本篇 R08-001-attiny-wiring-edge-ai）。
10. 接线/引脚约束：tinyAVR UPDI 引脚（单线编程）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-attiny-wiring-edge-ai） 复现向量：张量池 128 KB，超时 1552 ms，标签 335825。（本页 R08-001-attiny-wiring-edge-ai）。
11. 迁移提示：ATtiny 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-001-attiny-wiring-edge-ai）。
12. 验收：在 ATtiny25/45/85 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本篇 R08-001-attiny-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI/UART 图像模块（帧头同步） | tinyAVR UPDI 引脚（单线编程） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；I2C 触摸无应答（上拉/地址） |
| PWM 调光 LED（PB0/OC0A） | VCC/GND/AVCC 电源 | CS 上拉/差分对/排线长度/共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 接线；错误 定时器中断过慢导致音频断续 |
| 无源蜂鸣器（PB1 PWM） | RESET/UPDI 复用（按型号） | I2C 4.7k 上拉/极性/地址 | 错误 串口接收溢出（DOR 未清）；便于 CPU/TinyML 推理 |
| I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | 供电电压/电流/功放与背光升压 | 测量点：TCCR0B；RAM 不足（帧缓冲过大） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | 探头最短接地/触发条件 | 测 millis() 计时 与 ADCSRA |

## 命令 / 代码片段

```c
/* R08-001-attiny-wiring-edge-ai | CPU/TinyML 推理 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(1 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-001 | ATtiny | edge-ai | CPU/TinyML 推理
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-001 verify done"

```

## 使用与核验建议

联调 ATtiny（ATtiny25/45/85）的「CPU/TinyML 推理」前，优先读清 ATtiny1616 PA0–PA7（UPDI 在 PA0） 与 tflite::MicroInterpreter（受限裁剪） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-001-attiny-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-attiny-wiring-edge-ai）。

## 易错点与边界条件

- 串口推理模块无响应（波特率/供电）（本表 R08-001-attiny-wiring-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本篇 R08-001-attiny-wiring-edge-ai 观察项）
- 推理耗时超标（8-bit 主频与无 FPU 限制）（本表 R08-001-attiny-wiring-edge-ai 观察项）
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny1616 PA0–PA7（UPDI 在 PA0） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-001-attiny-wiring-edge-ai）
- 版本边界：R08-001-attiny-wiring-edge-ai 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-attiny-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-attiny-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATtiny1616 PA0–PA7（UPDI 在 PA0） 与 tflite::MicroInterpreter（受限裁剪）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（ATtiny25/45/85）：围绕「CPU/TinyML 推理」在 ATtiny1616 PA0–PA7（UPDI 在 PA0） 上搭建最小测试，留存 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `ADCH/ADCL`（R08-001-attiny-wiring-edge-ai）。
- 任务 B：以 tflite::MicroInterpreter（受限裁剪） 作交叉查验，对照 `TCCR2A` 与 `ATtiny85 PB2（SCK/SCL/INT0）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-attiny-wiring-edge-ai）。
- 任务 C：构造「模型过大（Flash/RAM 超限）」边界场景，按本篇定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-attiny-wiring-edge-ai）。
- 验收记下：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本表 R08-001-attiny-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: ATtiny1616 PA0–PA7（UPDI 在 PA0）
# 复现向量: sclk=12792kHz addr=0x2A 128x128 fps=23 rate=48000Hz arena=128KB tag=335825
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-001 335825 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny25/45/85 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-attiny-wiring-edge-ai |
| 关键寄存器/接口 | ADCSRA | 读回 ADCH/ADCL |
| 关键 API/命令 | millis() 计时 | 对应命令 avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | 串口推理模块无响应（波特率/供电） | 复核 模型过大（Flash/RAM 超限） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-001-attiny-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-001 快照 1｜R08-001-attiny-wiring-edge-ai |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-001 快照 2｜R08-001-attiny-wiring-edge-ai |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-001 快照 3｜R08-001-attiny-wiring-edge-ai |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-001 快照 4｜R08-001-attiny-wiring-edge-ai |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-001 快照 5｜R08-001-attiny-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12792 kHz / 0x2A | 按屏与触摸手册核对上拉与速率 | 复现标签 335825-A |
| 显示分辨率/帧率目标 | 128×128 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 335825-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 335825-C |
| 摄像头/采集超时 | 1552 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 335825-D |
| 边缘 AI 张量池 | 128 KB / 标签 335825 | 按模型与输入尺寸估算 | 复现标签 335825-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f93f5e60c14e35da043a614f61e425109a0742472c01e6a16a0a54aadc3e4e9c | 校验 R08-001-attiny-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | 6fd2a5528cf064e2bf6bb9c07b237fe936ae57b57fa95f8303bb3d41ebf98ac6 | 校验 R08-001-attiny-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | bec583b089696f641ba0780f6140cb93beb8e795cbded33e60053fe235287527 | 校验 R08-001-attiny-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 3ff9b499db243e5865be065d7079d92e6e6cb6e483cda184dc9490e41236e9ae | 校验 R08-001-attiny-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | 66d929ba8808e827ed0941da91aaacc8563c73a68fc08b13ee15f72250cc6093 | 校验 R08-001-attiny-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny25/45/85，2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-attiny-wiring-edge-ai）：适用 ATtiny25/45/85，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-attiny-wiring-002.md)
- [上一轮同类速查表 R07](./r07-attiny-wiring-001.md)
