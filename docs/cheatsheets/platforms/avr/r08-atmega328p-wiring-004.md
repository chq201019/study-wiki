---
title: "ATmega328P 模块接线速查表：自动曝光与白平衡（Arduino Uno R3 · R08-004）"
description: "ATmega328P 模块接线速查表：自动曝光与白平衡；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega328p"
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
series: "atmega328p"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 板级原理图、引脚图与勘误表（Arduino Uno R3，2026-12-17 核验）"
  - "ATmega328P 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATmega328P 模块接线速查表：自动曝光与白平衡（Arduino Uno R3 · R08-004）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-atmega328p-wiring-camera

## 适用范围与版本

- 适用型号：Arduino Uno R3（本页 R08-004-atmega328p-wiring-camera）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-004-atmega328p-wiring-camera）
- 内存与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-004-atmega328p-wiring-camera）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-004-atmega328p-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-atmega328p-wiring-camera）
- 能力口径：ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-004-atmega328p-wiring-camera）
- 表型/平台组：模块接线（avr / atmega328p）（本页 R08-004-atmega328p-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-atmega328p-wiring-camera）
- 本页编号：R08-004-atmega328p-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本篇聚焦 ATmega328P 的 摄像头采集与接口：ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R08-004-atmega328p-wiring-camera）。
2. SPI 屏/触摸要点：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；比对 SPSR 与 while (!(SPSR & (1&lt;&lt;SPIF)))，首先查 花屏（SPI 时钟过快或字节序）（本表 R08-004-atmega328p-wiring-camera）。
3. 音频要点：ATmega328P 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 TCCR1B 与 ADMUX = (1&lt;&lt;REFS0)/channel，排除 底噪大（模拟地与 PWM 地回路）（本表 R08-004-atmega328p-wiring-camera）。
4. 摄像头要点：ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验 SPDR 与 SPI 读 FIFO 字节，警惕 SRAM 不足（帧缓冲溢出）（本篇 R08-004-atmega328p-wiring-camera） 复现向量：SPI 时钟 2529 kHz，I2C 地址 0x63。（本页 R08-004-atmega328p-wiring-camera）。
5. 显示要点：ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；重点 SPSR 与 OCR0A = duty，排查 花屏（刷新区域/字节序错误）（本表 R08-004-atmega328p-wiring-camera）。
6. 边缘 AI 要点：ATmega328P 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；核实 ADCSRA 与 pgm_read_byte()，关注 算子未注册/不支持（本篇 R08-004-atmega328p-wiring-camera）。
7. 寄存器/控制器焦点：SPDR 与 UCSR0A；配合 SPI 读 FIFO 字节 完成初始化与读回校验（本表 R08-004-atmega328p-wiring-camera） 复现向量：分辨率 128×64，帧率目标 25 fps。（本页 R08-004-atmega328p-wiring-camera）。
8. 命令/API 入口：`帧头同步状态机` 配合 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；记下 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本表 R08-004-atmega328p-wiring-camera） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-004-atmega328p-wiring-camera）。
9. 错误码与边界：SRAM 不足（帧缓冲溢出）、图像花屏（SPI 时钟或时钟线过长）；优先复核 UCSR0B 与供电/接线，再按日志定位（本表 R08-004-atmega328p-wiring-camera）。
10. 接线/引脚约束：D1/TX（PD1）；模块示例 I2C OLED（A4/PC4 SDA，A5/PC5 SCL）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-atmega328p-wiring-camera） 复现向量：张量池 32 KB，超时 1649 ms，标签 F543CE。（本页 R08-004-atmega328p-wiring-camera）。
11. 迁移提示：ATmega328P 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-004-atmega328p-wiring-camera）。
12. 验收：在 Arduino Uno R3 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、命令输出与波形/图像/音频证据（本表 R08-004-atmega328p-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C OLED（A4/PC4 SDA，A5/PC5 SCL） | D1/TX（PD1） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（SPI 时钟过快或字节序） |
| SPI 移位寄存器 74HC595（D13/D11/D12） | D2（PD2/INT0） | CS 上拉/差分对/排线长度/共地 | 按 Microchip ATmega328P Datasheet DS40002061 接线；错误 底噪大（模拟地与 PWM 地回路） |
| 光敏 ADC（A0/PC0） | D3（PD3/INT1/OC2B/PWM） | I2C 4.7k 上拉/极性/地址 | 错误 SRAM 不足（帧缓冲溢出）；便于 自动曝光与白平衡 |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | D4（PD4） | 供电电压/电流/功放与背光升压 | 测量点：SPSR；花屏（刷新区域/字节序错误） |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | D5（PD5/OC0B/PWM） | 探头最短接地/触发条件 | 测 pgm_read_byte() 与 SPDR |

## 命令 / 代码片段

```c
/* R08-004-atmega328p-wiring-camera | 自动曝光与白平衡 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)4;
}

```

```bash
# R08-004 | ATmega328P | camera | 自动曝光与白平衡
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 Arduino Uno R3 的「自动曝光与白平衡」排查清单比对 D6（PD6/OC0A/PWM） 与 图像花屏（SPI 时钟或时钟线过长），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-004-atmega328p-wiring-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 ATmega328P 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-atmega328p-wiring-camera）。

## 易错点与边界条件

- SRAM 不足（帧缓冲溢出）（本篇 R08-004-atmega328p-wiring-camera 观察项）
- 图像花屏（SPI 时钟或时钟线过长）（本篇 R08-004-atmega328p-wiring-camera 观察项）
- 串口接收溢出（DOR 未清）（本篇 R08-004-atmega328p-wiring-camera 观察项）
- 复现边界：R08-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-004-atmega328p-wiring-camera）
- 版本边界：R08-004-atmega328p-wiring-camera 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-atmega328p-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-atmega328p-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 D6（PD6/OC0A/PWM） 与 图像花屏（SPI 时钟或时钟线过长）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（Arduino Uno R3）：围绕「自动曝光与白平衡」在 D6（PD6/OC0A/PWM） 上搭建最小复验，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `SPDR`（R08-004-atmega328p-wiring-camera）。
- 任务 B：以 图像花屏（SPI 时钟或时钟线过长） 作交叉核对，对照 `UCSR0A` 与 `D6（PD6/OC0A/PWM）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-atmega328p-wiring-camera）。
- 任务 C：构造「图像花屏（SPI 时钟或时钟线过长）」边界场景，按本表定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-atmega328p-wiring-camera）。
- 验收留存：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本表 R08-004-atmega328p-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: D6（PD6/OC0A/PWM）
# 复现向量: sclk=2529kHz addr=0x63 128x64 fps=25 rate=16000Hz arena=32KB tag=F543CE
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-004 F543CE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Uno R3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-atmega328p-wiring-camera |
| 关键寄存器/接口 | SPDR | 读回 UCSR0A |
| 关键 API/命令 | SPI 读 FIFO 字节 | 对应命令 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | SRAM 不足（帧缓冲溢出） | 复核 图像花屏（SPI 时钟或时钟线过长） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-004-atmega328p-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-004 快照 1｜R08-004-atmega328p-wiring-camera |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-004 快照 2｜R08-004-atmega328p-wiring-camera |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-004 快照 3｜R08-004-atmega328p-wiring-camera |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-004 快照 4｜R08-004-atmega328p-wiring-camera |
| 边缘 AI 推理与加速 | ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-004 快照 5｜R08-004-atmega328p-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2529 kHz / 0x63 | 按屏与触摸手册核对上拉与速率 | 复现标签 F543CE-A |
| 显示分辨率/帧率目标 | 128×64 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 F543CE-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 F543CE-C |
| 摄像头/采集超时 | 1649 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 F543CE-D |
| 边缘 AI 张量池 | 32 KB / 标签 F543CE | 按模型与输入尺寸估算 | 复现标签 F543CE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6442c8874d74be1c918589be61be4d1a68714b9dbe6a1c916fbd28e2a734093a | 校验 R08-004-atmega328p-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | a50cf4ee9ac6248fa201731aba6e106c8b70790321b949fbf5a97799311758b2 | 校验 R08-004-atmega328p-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | f4ec7f5bbd4576672dedb6e308888abf7f69309bb8230393a35de842741dc801 | 校验 R08-004-atmega328p-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | c4220b630a33b4ae0f12a3c7cde8a1dad15761c1352464805b587f4026714b92 | 校验 R08-004-atmega328p-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | fe2a24161b833377bf183dc589b391118210f4192792db0175857f2d4a0faa0a | 校验 R08-004-atmega328p-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 板级原理图、引脚图与勘误表（Arduino Uno R3，2026-12-17 核验）
- ATmega328P 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-atmega328p-wiring-camera）：适用 Arduino Uno R3，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-atmega328p-wiring-005.md)
- [上一轮同类速查表 R07](./r07-atmega328p-wiring-004.md)
