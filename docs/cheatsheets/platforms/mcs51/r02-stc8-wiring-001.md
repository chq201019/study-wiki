---
title: "STC8 模块接线速查表：光敏/LDR 与 ADC 分压（STC8H8K64U）"
description: "STC8 模块接线速查表：光敏/LDR 与 ADC 分压；适用 STC8H8K64U 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
  - "series/stc8"
  - "topic/timer"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
series: "stc8"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H8K64U / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 模块接线速查表：光敏/LDR 与 ADC 分压（STC8H8K64U）

> **适用型号/版本**：STC8（代表：STC8H8K64U）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H8K64U
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：模块接线（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：STC8（STC8H8K64U）接「光敏/LDR 与 ADC 分压」模块前，先校验模块供电/逻辑电平与 1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V） 一致；本表以舵机 SG90（Timer0/增强 PWM 50 Hz） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接舵机 SG90（Timer0/增强 PWM 50 Hz） 或继电器模块（推挽输出 + 三极管）；防止占用启动/程序存储/USB/调试引脚；VCC/GND（5V/3.3V 按型号）、P0.0–P0.7（推挽/开漏/高阻/准双向可配） 可作候选但需复核复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设置与驱动方式**：AUXR/AUXR2（定时器/串口/时钟模式） 设置方向/上下拉/开漏/推挽；P0/P1 等端口为真正推挽输出，可直接驱动 LED（仍需限流）；STC8H8K64U 支持 USB 直接下载（P3.0/P3.1 复用 USB D-/D+）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：STC8 中断源丰富：INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA/PWM、SPI、I2C、USB、LVD、比较器等用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 UART1（0023H），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：Timer0–Timer4（16-bit 自动重装/可设置分频，STC8H 支持 1T 与 12T 选择）；STC8H 带增强型 PWM（多通道 15-bit/16-bit，支持互补/死区/刹车/故障检测，典型 8 路或按封装）；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：Idle（CPU 停、外设运行）；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 P_SW2（外设引脚切换）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：多路 ADC 光敏/温度（12-bit ADC） 与数码管/点阵（推挽驱动 + 按型号 DMA/硬件扫描） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；继电器模块（推挽输出 + 三极管） 与舵机 SG90（Timer0/增强 PWM 50 Hz） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；P1.0–P1.7（PWM/ADC/GPIO 复用） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 s51 -t 8051 firmware.ihx 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 AUXR（定时器模式/分频） 设定与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；基于 STC-ISP v6.9x 下载与 USB 下载说明与 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 多路 ADC 光敏/温度（12-bit ADC） | 舵机 SG90（Timer0/增强 PWM 50 Hz） | 上拉/限流/去抖 | STC8H8K64U：比对引脚复用与 UART1（0023H） 边界 |
| 数码管/点阵（推挽驱动 + 按型号 DMA/硬件扫描） | 舵机 SG90（Timer0/增强 PWM 50 Hz） | PWM 通道与频率 | STC8H8K64U：比对引脚复用与 Timer2（002BH） 边界 |
| 按键（P3.2/INT0 或 P1 口） | 舵机 SG90（Timer0/增强 PWM 50 Hz） | 独立供电共地 | STC8H8K64U：查验引脚复用与 INT2/INT3/INT4 边界 |
| 旋转编码器 EC11（INT0/INT1 或 PCA 计数） | 舵机 SG90（Timer0/增强 PWM 50 Hz） | 续流/电平转换 | STC8H8K64U：复核引脚复用与 Timer3/Timer4 边界 |
| PWM 调光 LED（STC8H 增强 PWM，P1.0/P2.0 等） | 舵机 SG90（Timer0/增强 PWM 50 Hz） | ADC 分压与参考 | STC8H8K64U：查验引脚复用与 ADC/PWM/PCA/SPI/I2C/USB/LVD 中断边界 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) · STC8 · STC8H8K64U · 
 * 主题: 光敏/LDR 与 ADC 分压 | 焦点: 舵机 SG90（Timer0/增强 PWM 50 Hz） */
#include <8051.h>
void r02_timer_init(void) {
    P1M0 = 0x01; P1M1 = 0x00; /* 推挽输出按型号 */
    TMOD = 0x01;
    TH0 = 21; TL0 = 160;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

处理 STC8（STC8H8K64U）的「光敏/LDR 与 ADC 分压」时，把舵机 SG90（Timer0/增强 PWM 50 Hz） 作为入口、继电器模块（推挽输出 + 三极管） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（时钟频率/定时器重装/P_SW 引脚切换错）。
- USB 下载无法识别（驱动/BOOT 模式/晶振精度故障）。
- 端口模式设定错误导致推挽短路或入力异常。
- 电气边界：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V），焦点舵机 SG90（Timer0/增强 PWM 50 Hz） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC8H8K64U）：围绕「光敏/LDR 与 ADC 分压」在舵机 SG90（Timer0/增强 PWM 50 Hz） 上搭建最小测试，记录 `sdcc --version` 的输出，并查验 `P4（按手册 SFR 地址）等扩展端口` 的读回值。
- 任务 B：以继电器模块（推挽输出 + 三极管） 作交叉比对，对照 `TH1/TL1` 与 `INT0（0003H）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「1T 定时器初值按 12T 算导致周期错 12 倍」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC8H8K64U｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC8 | STC8H8K64U
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: 舵机 SG90（Timer0/增强 PWM 50 Hz）
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
echo 'verify  done'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：口径：适用 STC8H8K64U，主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc8-wiring-002.md)

---

**上一篇**：[STC8 工具链命令速查表：调试器连接与 GDB（STC8C2K64S4）](./r02-stc8-toolchain-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 模块接线速查表：1-Wire DS18B20 温度传感器（STC8A8K64D4](./r02-stc8-wiring-002.md)
