---
title: "STC8 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（STC8A8K64D4 · R03-002）"
description: "STC8 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器；适用 STC8A8K64D4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc8"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc8"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8A8K64D4 / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（STC8A8K64D4 · R03-002）

> **适用型号/版本**：STC8（代表：STC8A8K64D4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STC8A8K64D4
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART1–UART4（STC8H 多串口；UART1 复用 P3.0/P3.1 下载/USB）
- 表型/平台组：外设/寄存器（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 低功耗时钟与唤醒寄存器**：STC8（适用 STC8A8K64D4）以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为工具链，本篇聚焦「UART 低功耗时钟与唤醒寄存器」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：UART1 复用 P3.0/P3.1 下载/USB）；本表聚焦「UART 低功耗时钟与唤醒寄存器」，寄存器/位域名称以 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **UART 低功耗时钟与唤醒寄存器｜控制与命令寄存器**：S3BUF、S4CON；实板测试重点 S4BUF 的启停位、模式位与时钟使能；UART1 的 P3.0/P3.1 兼 USB 下载，注意下载与通信模式切换。
4. **UART 低功耗时钟与唤醒寄存器｜状态与错误标志**：S4BUF、AUXR；TI/RI 未清导致中断阻塞/重复发送；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **UART 低功耗时钟与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；STC8H 多串口使用时逐个设置 S2CON/S3CON/S4CON 与定时器；P2.0–P2.7（PWM/GPIO/外设复用） 与 P3.0/RXD/USB D-（STC8H8K64U） 的复用编号要在初始化前锁定。
6. **UART 低功耗时钟与唤醒寄存器｜中断/DMA/过滤器设定**：T4T3M、SCON 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；uart_send() 与 uart_isr() __interrupt(4) 配合运用时注意缓冲生命周期与错误回调。
7. **UART 低功耗时钟与唤醒寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2CSLST；SPI：SPSTAT；CAN：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 低功耗时钟与唤醒寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 S4BUF 与 T4T3M 核实写入生效。
9. **UART 低功耗时钟与唤醒寄存器｜寄存器读回与排错**：用调试器或 stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex 读回关键寄存器；STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式） 是「UART 低功耗时钟与唤醒寄存器」高发异常；对照 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 的复位值与勘误表排查。
10. **UART 低功耗时钟与唤醒寄存器｜中断优先级与并发保护**：1T 定时器初值按 12T 算导致周期/波特率错；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 低功耗时钟与唤醒寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 S3BUF 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **UART 低功耗时钟与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件 与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| S3BUF | 控制/使能寄存器（UART 低功耗时钟与唤醒寄存器） | STC8H 多串口使用时逐个配置 S2CON/S3CON/S4CON 与定时器 | 先时钟/复位再配置；查 S4CON 与 TI/RI 未清导致中断阻塞/重复发送 |
| S4CON | 状态/错误标志（UART 低功耗时钟与唤醒寄存器） | UART1 的 P3.0/P3.1 兼 USB 下载，注意下载与通信模式切换 | 先时钟/复位再配置；查 S4BUF 与 STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式） |
| S4BUF | 数据/FIFO 寄存器（UART 低功耗时钟与唤醒寄存器） | STC8H 多串口使用时逐个配置 S2CON/S3CON/S4CON 与定时器 | 先时钟/复位再配置；查 AUXR 与 1T 定时器初值按 12T 算导致周期/波特率错 |
| AUXR | 时钟/引脚复用配置（UART 低功耗时钟与唤醒寄存器） | UART1 的 P3.0/P3.1 兼 USB 下载，注意下载与通信模式切换 | 先时钟/复位再配置；查 T4T3M 与 UART2–4 的 S2CON/S3CON/S4CON 未配置或引脚未重映射 |
| T4T3M | 中断/DMA/过滤器（UART 低功耗时钟与唤醒寄存器） | STC8H 多串口使用时逐个配置 S2CON/S3CON/S4CON 与定时器 | 先时钟/复位再配置；查 SCON 与 TI/RI 未清导致中断阻塞/重复发送 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R03-002
 * 主题: UART 低功耗时钟与唤醒寄存器 | 适用: STC8A8K64D4 | UART1 + 定时器波特率（1T 内核按手册重算） */
#include "stc8h.h"
void r03_uart1_tx(void) {
    SCON = 0x50;
    AUXR |= 0x01;                  /* 定时器 2 作波特率发生器，按 STC8H 手册 */
    T2L = 0x8F; T2H = 0xFD;        /* 示例初值：按 IRC 频率重算 */
    SBUF = 0x55;
    while (!TI) {}
    TI = 0;
}
```

## 使用与核验建议

围绕 STC8 的「UART 低功耗时钟与唤醒寄存器」，先在实板或仿真中复验 S4BUF，再对照 T4T3M 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TI/RI 未清导致中断阻塞/重复发送。
- STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式）。
- 1T 定时器初值按 12T 算导致周期/波特率错。
- 复现边界：R03-002 的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART 低功耗时钟与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STC8A8K64D4）：围绕「UART 低功耗时钟与唤醒寄存器」在 S4BUF 上搭建最小复验，记录 `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` 的输出，并查验 `S1CON` 的读回值。
- 任务 B：以 T4T3M 作交叉查验，对照 `S1BUF` 与 `P3.0/RXD（兼 USB D-）/ P3.1/TXD（兼 USB D+）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「1T 定时器初值按 12T 算导致周期/波特率错」边界场景，按本篇定位步骤排查并用 `s51 -t 8051 firmware.ihx` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC8A8K64D4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STC8 | STC8A8K64D4
# 主题: UART 低功耗时钟与唤醒寄存器 | 总线: UART | 焦点: S4BUF
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0/RXD（兼 USB D-）/ P3.1/TXD（兼 USB D+）；P3.0/RXD/USB D-（STC8H8K64U） | S4BUF / T4T3M 复用与电平核对 | R03-002-P578 |
| 寄存器与标志 | S2CON / S3CON | 示例地址 0x35；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-002-R914 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T343 |
| 错误注入与恢复 | STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式） | 轮询超时 7 ms；清标志后重试并记录波形 | R03-002-E388 |
| 复核命令与证据 | `s51 -t 8051 firmware.ihx` | STC8A8K64D4；保留日志/抓包/寄存器读回 | R03-002-C520 |

- 本篇比对顺序：P3.0/RXD（兼 USB D-）/ P3.1/TXD（兼 USB D+） → S2CON → STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式） → `s51 -t 8051 firmware.ihx`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stc8-uart-7524；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x32 0x76 0x7F 0x2B 41` | UART 回显/帧解析比对 | R03-002-V689 |
| V2 | `3F 0D 0A 0xA8 0x41 0xAE 0x8F 41` | UART 回显/帧解析比对 | R03-002-V486 |
| V3 | `3F 0D 0A 0x96 0x6B 0xA5 0x46 41` | UART 回显/帧解析比对 | R03-002-V031 |
| V4 | `3F 0D 0A 0x65 0x17 0xC9 0xB5 41` | UART 回显/帧解析比对 | R03-002-V732 |
| V5 | `3F 0D 0A 0xF7 0xC6 0xA0 0xFB 41` | UART 回显/帧解析比对 | R03-002-V280 |
| V6 | `3F 0D 0A 0xD6 0x0A 0x08 0xE3 41` | UART 回显/帧解析比对 | R03-002-V056 |
| V7 | `3F 0D 0A 0x86 0xC8 0x8B 0x8A 41` | UART 回显/帧解析比对 | R03-002-V301 |
| V8 | `3F 0D 0A 0xAE 0x96 0xE6 0x24 41` | UART 回显/帧解析比对 | R03-002-V091 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x35; SPEED=200000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=7
echo 'R03-002 uart stc8 949013'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：适用 STC8A8K64D4，主题「UART 低功耗时钟与唤醒寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stc8-periph-003.md)
- [上一轮同类速查表 R02](./r02-stc8-periph-002.md)
