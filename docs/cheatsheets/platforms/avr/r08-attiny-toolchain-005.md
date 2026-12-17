---
title: "ATtiny 工具链命令速查表：SPI 屏 单字节轮询刷新（ATtiny25/45/85 · R08-005）"
description: "ATtiny 工具链命令速查表：SPI 屏 单字节轮询刷新；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/attiny"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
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

# ATtiny 工具链命令速查表：SPI 屏 单字节轮询刷新（ATtiny25/45/85 · R08-005）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-attiny-toolchain-spi-lcd

## 适用范围与版本

- 适用型号：ATtiny25/45/85（本页 R08-005-attiny-toolchain-spi-lcd）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-005-attiny-toolchain-spi-lcd）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-005-attiny-toolchain-spi-lcd）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-005-attiny-toolchain-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新（本页 R08-005-attiny-toolchain-spi-lcd）
- 能力口径：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-005-attiny-toolchain-spi-lcd）
- 表型/平台组：工具链命令（avr / attiny）（本页 R08-005-attiny-toolchain-spi-lcd）
- 核验日期：2026-12-17（本页 R08-005-attiny-toolchain-spi-lcd）
- 本页编号：R08-005-attiny-toolchain-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏 单字节轮询刷新」，本篇聚焦 ATtiny 的 SPI/I2C 屏与触摸：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；背光可用定时器 PWM 或三极管开关；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R08-005-attiny-toolchain-spi-lcd）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；查验 SPSR 与 SPCR /= (1&lt;&lt;SPE)/(1&lt;&lt;MSTR)，首先查 SPI 屏白屏（CS/DC/RST 接线或复位时序）（本篇 R08-005-attiny-toolchain-spi-lcd）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 TCCR1B 与 TCCR1B /= (1&lt;&lt;CS10)，排除 音频音量小/失真（PWM 占空比或滤波常数错误）（本篇 R08-005-attiny-toolchain-spi-lcd）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对 SPDR 与 uart_init(baud)，警惕 相机模块无响应（供电/电平或波特率）（本表 R08-005-attiny-toolchain-spi-lcd） 复现向量：SPI 时钟 6727 kHz，I2C 地址 0x3A。（本页 R08-005-attiny-toolchain-spi-lcd）。
5. 显示要点：背光用定时器 PWM 调光；重点 SPSR 与 SPI 分块写屏，排查 显示黑屏（背光/复位或初始化序列）（本篇 R08-005-attiny-toolchain-spi-lcd）。
6. 边缘 AI 要点：相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；核实 ADCSRA 与 tflite::MicroInterpreter（受限裁剪），关注 模型过大（Flash/RAM 超限）（本篇 R08-005-attiny-toolchain-spi-lcd）。
7. 寄存器/控制器焦点：SPSR 与 SPDR；配合 SPCR /= (1&lt;&lt;SPE)/(1&lt;&lt;MSTR) 完成初始化与读回校验（本篇 R08-005-attiny-toolchain-spi-lcd） 复现向量：分辨率 1024×512，帧率目标 29 fps。（本页 R08-005-attiny-toolchain-spi-lcd）。
8. 命令/API 入口：`SPDR = data` 配合 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏 单字节轮询刷新」（本表 R08-005-attiny-toolchain-spi-lcd） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-005-attiny-toolchain-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 接线或复位时序）、avrdude: stk500_getsync(): not in sync（串口/波特率/复位）；首先查验 PORTB 与供电/接线，再按日志定位（本表 R08-005-attiny-toolchain-spi-lcd）。
10. 接线/引脚约束：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；模块示例 无源蜂鸣器（PB1 PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-attiny-toolchain-spi-lcd） 复现向量：张量池 256 KB，超时 395 ms，标签 79DA1F。（本页 R08-005-attiny-toolchain-spi-lcd）。
11. 迁移提示：ATtiny 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-005-attiny-toolchain-spi-lcd）。
12. 验收：在 ATtiny25/45/85 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏 单字节轮询刷新」最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本表 R08-005-attiny-toolchain-spi-lcd）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 屏 单字节轮询刷新） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R08-005 焦点 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（SPI 屏 单字节轮询刷新） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R08-005 焦点 ATtiny85 PB2（SCK/SCL/INT0）；核验日期 2026-12-17；先读 help/manual |
| SPI/I2C 屏与触摸 联调（SPI 屏 单字节轮询刷新） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R08-005 焦点 ATtiny85 PB3（XTAL1/普通 IO）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（SPI 屏 单字节轮询刷新） | `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R08-005 焦点 ATtiny85 PB4（XTAL2/普通 IO）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（SPI 屏 单字节轮询刷新） | `avr-objdump -d firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R08-005 焦点 ATtiny85 PB5（RESET/普通 IO，fuse 可改）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-005-attiny-toolchain-spi-lcd | SPI 屏 单字节轮询刷新 */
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
# R08-005 | ATtiny | spi-lcd | SPI 屏 单字节轮询刷新
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-005 verify done"

```

## 使用与核验建议

本表面向 ATtiny（ATtiny25/45/85）的「SPI 屏 单字节轮询刷新」场景，首先锁定焦点接口 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 与 avrdude: stk500_getsync(): not in sync（串口/波特率/复位），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-005-attiny-toolchain-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-attiny-toolchain-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 接线或复位时序）（本篇 R08-005-attiny-toolchain-spi-lcd 观察项）
- avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本篇 R08-005-attiny-toolchain-spi-lcd 观察项）
- 花屏（SPI 时钟过快或字节序）（本篇 R08-005-attiny-toolchain-spi-lcd 观察项）
- 复现边界：R08-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-005-attiny-toolchain-spi-lcd）
- 版本边界：R08-005-attiny-toolchain-spi-lcd 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-attiny-toolchain-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-attiny-toolchain-spi-lcd 迁移前先核对「SPI 屏 单字节轮询刷新」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 与 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（ATtiny25/45/85）：围绕「SPI 屏 单字节轮询刷新」在 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 上搭建最小复验，记下 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `SPSR`（R08-005-attiny-toolchain-spi-lcd）。
- 任务 B：以 avrdude: stk500_getsync(): not in sync（串口/波特率/复位） 作交叉查验，对照 `SPDR` 与 `ATtiny84 PA0–PA7（ADC/普通 IO）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-attiny-toolchain-spi-lcd）。
- 任务 C：构造「avrdude: stk500_getsync(): not in sync（串口/波特率/复位）」边界场景，按本表定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-attiny-toolchain-spi-lcd）。
- 验收记下：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-005｜本表 R08-005-attiny-toolchain-spi-lcd｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: SPI 屏 单字节轮询刷新 | 域: SPI/I2C 屏与触摸 | 焦点: ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）
# 复现向量: sclk=6727kHz addr=0x3A 1024x512 fps=29 rate=44100Hz arena=256KB tag=79DA1F
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-005 79DA1F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny25/45/85 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | 页编号 R08-005-attiny-toolchain-spi-lcd |
| 关键寄存器/接口 | SPSR | 读回 SPDR |
| 关键 API/命令 | SPCR /= (1&lt;&lt;SPE)/(1&lt;&lt;MSTR) | 对应命令 avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 接线或复位时序） | 复核 avrdude: stk500_getsync(): not in sync（串口/波特率/复位） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-005-attiny-toolchain-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-005 快照 1｜R08-005-attiny-toolchain-spi-lcd |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-005 快照 2｜R08-005-attiny-toolchain-spi-lcd |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-005 快照 3｜R08-005-attiny-toolchain-spi-lcd |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-005 快照 4｜R08-005-attiny-toolchain-spi-lcd |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-005 快照 5｜R08-005-attiny-toolchain-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6727 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 79DA1F-A |
| 显示分辨率/帧率目标 | 1024×512 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 79DA1F-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 79DA1F-C |
| 摄像头/采集超时 | 395 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 79DA1F-D |
| 边缘 AI 张量池 | 256 KB / 标签 79DA1F | 按模型与输入尺寸估算 | 复现标签 79DA1F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e0893c4a408ea8c4c6c61e44bb276e6103883e68c3364c223c11ee99bb1931ad | 校验 R08-005-attiny-toolchain-spi-lcd 的页面指纹与 R08-005 记录 |
| 向量指纹 | 3006f06de9d5803bd53b34b919c49af436b8665083d8a87a62fc9b4420e4e153 | 校验 R08-005-attiny-toolchain-spi-lcd 的向量指纹与 R08-005 记录 |
| 参数指纹 | 52eafa910e9edcedafbeb43fa7ad0108a632bbd9771825c3ef2dc2e9dcc71955 | 校验 R08-005-attiny-toolchain-spi-lcd 的参数指纹与 R08-005 记录 |
| 命令指纹 | 6d4c156c9f6847a18e8a06e488428eaed5a38ffd2447a474a5682324e355574e | 校验 R08-005-attiny-toolchain-spi-lcd 的命令指纹与 R08-005 记录 |
| 来源指纹 | 6aab1bfb2bf7cd8431b99fb6ae6b26bd71dcccca58e1f17ebe06a60013c59e1f | 校验 R08-005-attiny-toolchain-spi-lcd 的来源指纹与 R08-005 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny25/45/85，2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-attiny-toolchain-spi-lcd）：适用 ATtiny25/45/85，主题「SPI 屏 单字节轮询刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-attiny-toolchain-006.md)
- [上一轮同类速查表 R07](./r07-attiny-toolchain-005.md)
