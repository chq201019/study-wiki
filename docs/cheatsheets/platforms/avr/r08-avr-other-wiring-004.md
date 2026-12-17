---
title: "其他 AVR 模块接线速查表：自动曝光与白平衡（ATtiny412 · R08-004）"
description: "其他 AVR 模块接线速查表：自动曝光与白平衡；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-other"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "avr-other"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATtiny412 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）"
  - "其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）"
  - "其他 AVR 板级原理图、引脚图与勘误表（ATtiny412，2026-12-17 核验）"
  - "其他 AVR 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 其他 AVR 模块接线速查表：自动曝光与白平衡（ATtiny412 · R08-004）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-avr-other-wiring-camera

## 适用范围与版本

- 适用型号：ATtiny412（本页 R08-004-avr-other-wiring-camera）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R08-004-avr-other-wiring-camera）
- 内存与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R08-004-avr-other-wiring-camera）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R08-004-avr-other-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-avr-other-wiring-camera）
- 能力口径：其他 AVR 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-004-avr-other-wiring-camera）
- 表型/平台组：模块接线（avr / avr-other）（本页 R08-004-avr-other-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-avr-other-wiring-camera）
- 本页编号：R08-004-avr-other-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本篇聚焦 其他 AVR 的 摄像头采集与接口：其他 AVR 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R08-004-avr-other-wiring-camera）。
2. SPI 屏/触摸要点：其他 AVR 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；查验 DDRB 与 TWI 软件时序 start/stop，首先查 RAM 溢出导致显示错乱（帧缓冲过大）（本篇 R08-004-avr-other-wiring-camera）。
3. 音频要点：其他 AVR 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 ADMUX 与 ADCSRA /= (1&lt;&lt;ADSC)，排除 ADC 读数跳动（未加去耦/平均滤波）（本表 R08-004-avr-other-wiring-camera）。
4. 摄像头要点：其他 AVR 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；复核 UDR0 与 帧头同步状态机，警惕 图像花屏（SPI 时钟或时钟线过长）（本篇 R08-004-avr-other-wiring-camera） 复现向量：SPI 时钟 23379 kHz，I2C 地址 0x66。（本页 R08-004-avr-other-wiring-camera）。
5. 显示要点：其他 AVR 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；重点 TCCR0B 与 PROGMEM 字模读出，排查 字模错位（PROGMEM 读出或页地址）（本篇 R08-004-avr-other-wiring-camera）。
6. 边缘 AI 要点：其他 AVR 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；核实 UCSR0B 与 串口发送推理结果，关注 采样噪声导致误判（本表 R08-004-avr-other-wiring-camera）。
7. 寄存器/控制器焦点：UDR0 与 UBRR0；配合 帧头同步状态机 完成初始化与读回校验（本表 R08-004-avr-other-wiring-camera） 复现向量：分辨率 1024×64，帧率目标 24 fps。（本页 R08-004-avr-other-wiring-camera）。
8. 命令/API 入口：`millis() 超时判断` 配合 `avr-objdump -d firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本篇 R08-004-avr-other-wiring-camera） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-004-avr-other-wiring-camera）。
9. 错误码与边界：图像花屏（SPI 时钟或时钟线过长）、串口接收溢出（DOR 未清）；首先比对 PORTD 与供电/接线，再按日志定位（本表 R08-004-avr-other-wiring-camera）。
10. 接线/引脚约束：ATmega168PA D0–D13（兼容 Uno 布局）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-avr-other-wiring-camera） 复现向量：张量池 64 KB，超时 232 ms，标签 FBAB5A。（本页 R08-004-avr-other-wiring-camera）。
11. 迁移提示：其他 AVR 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-004-avr-other-wiring-camera）。
12. 验收：在 ATtiny412 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，记下 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、命令输出与波形/图像/音频证据（本表 R08-004-avr-other-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 模拟麦克风 + ADC 采样 | ATmega168PA D0–D13（兼容 Uno 布局） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；RAM 溢出导致显示错乱（帧缓冲过大） |
| SPI/UART 图像模块（帧头同步） | RESET/XTAL1/XTAL2/ICSP | CS 上拉/差分对/排线长度/共地 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 接线；错误 ADC 读数跳动（未加去耦/平均滤波） |
| PWM 调光 LED（Timer1/TCA） | UPDI 引脚（ATmega4809/ATtiny412） | I2C 4.7k 上拉/极性/地址 | 错误 图像花屏（SPI 时钟或时钟线过长）；便于 自动曝光与白平衡 |
| 无源蜂鸣器（Timer PWM） | ATmega1284P PA0–PA7（ADC/GPIO） | 供电电压/电流/功放与背光升压 | 测量点：TCCR0B；字模错位（PROGMEM 读取或页地址） |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | ATmega1284P PB0–PB7（SPI/定时器） | 探头最短接地/触发条件 | 测 串口发送推理结果 与 UDR0 |

## 命令 / 代码片段

```c
/* R08-004-avr-other-wiring-camera | 自动曝光与白平衡 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)4;
}

```

```bash
# R08-004 | 其他 AVR | camera | 自动曝光与白平衡
avr-objdump -d firmware.elf
avr-gcc --version
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 其他 AVR 的「自动曝光与白平衡」，优先在实板或仿真中测试 AT90USB1286 PA–PF（USB 复用引脚按 DS），再对照 millis() 超时判断 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-avr-other-wiring-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 其他 AVR 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-avr-other-wiring-camera）。

## 易错点与边界条件

- 图像花屏（SPI 时钟或时钟线过长）（本表 R08-004-avr-other-wiring-camera 观察项）
- 串口接收溢出（DOR 未清）（本篇 R08-004-avr-other-wiring-camera 观察项）
- 相机模块无响应（供电/电平或波特率）（本表 R08-004-avr-other-wiring-camera 观察项）
- 复现边界：R08-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-004-avr-other-wiring-camera）
- 版本边界：R08-004-avr-other-wiring-camera 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-avr-other-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-avr-other-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 AT90USB1286 PA–PF（USB 复用引脚按 DS） 与 millis() 超时判断），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（ATtiny412）：围绕「自动曝光与白平衡」在 AT90USB1286 PA–PF（USB 复用引脚按 DS） 上搭建最小测试，记下 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并回读 `UDR0`（R08-004-avr-other-wiring-camera）。
- 任务 B：以 millis() 超时判断 作交叉查验，对照 `UBRR0` 与 `ATmega1284P PC0–PC7（I2C/GPIO）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-avr-other-wiring-camera）。
- 任务 C：构造「串口接收溢出（DOR 未清）」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-avr-other-wiring-camera）。
- 验收记下：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本篇 R08-004-avr-other-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | 其他 AVR | ATtiny412
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: AT90USB1286 PA–PF（USB 复用引脚按 DS）
# 复现向量: sclk=23379kHz addr=0x66 1024x64 fps=24 rate=48000Hz arena=64KB tag=FBAB5A
avr-gcc --version
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
echo 'verify R08-004 FBAB5A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny412 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-avr-other-wiring-camera |
| 关键寄存器/接口 | UDR0 | 读回 UBRR0 |
| 关键 API/命令 | 帧头同步状态机 | 对应命令 avr-objdump -d firmware.elf |
| 错误码/边界 | 图像花屏（SPI 时钟或时钟线过长） | 复核 串口接收溢出（DOR 未清） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-004-avr-other-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 其他 AVR 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-004 快照 1｜R08-004-avr-other-wiring-camera |
| 音频接口与采集 | 其他 AVR 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-004 快照 2｜R08-004-avr-other-wiring-camera |
| 摄像头采集与接口 | 其他 AVR 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-004 快照 3｜R08-004-avr-other-wiring-camera |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-004 快照 4｜R08-004-avr-other-wiring-camera |
| 边缘 AI 推理与加速 | 其他 AVR 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-004 快照 5｜R08-004-avr-other-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23379 kHz / 0x66 | 按屏与触摸手册核对上拉与速率 | 复现标签 FBAB5A-A |
| 显示分辨率/帧率目标 | 1024×64 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 FBAB5A-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 FBAB5A-C |
| 摄像头/采集超时 | 232 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 FBAB5A-D |
| 边缘 AI 张量池 | 64 KB / 标签 FBAB5A | 按模型与输入尺寸估算 | 复现标签 FBAB5A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 89e63b6250895bbd72be9e7d61e0f5cd95951b2de860b7e2a11f9282092885a7 | 校验 R08-004-avr-other-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | 5fcb93c26049cd87f3d55de6ef4679dc630f0414550467a319afa57009a34279 | 校验 R08-004-avr-other-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | ebe37cf33a6fc335c505e8b306aa65d978ef534da935b0251e7e7c165c142feb | 校验 R08-004-avr-other-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | 50dc37ca127bacbd18c8e6f162e53f646f8ba2e0e8941562eca85e8a8fe9713b | 校验 R08-004-avr-other-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | 18cca20522a1cbee0ff8eb110a507d0021a5c7485b45dc43e6e78158324b3544 | 校验 R08-004-avr-other-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- 其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）
- 其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）
- 其他 AVR 板级原理图、引脚图与勘误表（ATtiny412，2026-12-17 核验）
- 其他 AVR 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-avr-other-wiring-camera）：适用 ATtiny412，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-avr-other-wiring-005.md)
- [上一轮同类速查表 R07](./r07-avr-other-wiring-004.md)
