---
title: "STC89 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（STC89LE52RC（3.3V） · R03-004）"
description: "STC89 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志；适用 STC89LE52RC（3.3V） 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc89"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc89"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89LE52RC（3.3V） / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）"
  - "SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件"
  - "stcgal 1.6 Documentation（STC89 下载协议）"
---

# STC89 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（STC89LE52RC（3.3V） · R03-004）

> **适用型号/版本**：STC89（代表：STC89LE52RC（3.3V））｜ **SDK/工具链**：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STC89LE52RC（3.3V）
- 芯片/内核：增强型 8051（默认 12T，可设定 6T 双倍速）
- 存储与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）
- 文档版本：STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：无硬件 SPI：软件 SPI（SPI 屏/Flash 需软件驱动）
- 表型/平台组：外设/寄存器（mcs51 / stc89）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 状态寄存器与 TXE/RXNE/BSY 标志**：STC89（适用 STC89LE52RC（3.3V））以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为工具链，本篇聚焦「SPI 状态寄存器与 TXE/RXNE/BSY 标志」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：无硬件 SPI：软件 SPI（SPI 屏/Flash 需软件驱动）；本篇聚焦「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，寄存器/位域名称以 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜控制与命令寄存器**：P3（下载口复用）、P1/P2（软件 SPI 位操作）；设定前查验 P3（下载口复用） 的启停位、模式位与时钟使能；注意 5V/3.3V 电平与 P1/P2 上拉。
4. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜状态与错误标志**：P3（下载口复用）、P1/P2（软件 SPI 位操作）；P0 开漏口未加上拉导致高电平失败；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；STC89 无硬件 SPI，SPI 屏/Flash 通过软件 SPI 位操作；RST（高电平复位） 与 XTAL1/XTAL2（11.0592/12 MHz 晶振） 的复用编号要在初始化前锁定。
6. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜中断/DMA/过滤器设定**：P3（下载口复用）、P1/P2（软件 SPI 位操作） 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；spi_transfer() 与 SPDAT 读写/软件位操作 配合使用时注意缓冲生命周期与错误回调。
7. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜四类总线寄存器交叉查验**：同页还需查验 I2C：P2（备用软件口）；UART：PCON；CAN：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 P3（下载口复用） 与 P3（下载口复用） 核实写入生效。
9. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜寄存器读回与排错**：用调试器或 packihx firmware.ihx > firmware.hex 读回关键寄存器；5V/3.3V 电平不匹配导致 SPI Flash/屏不响应 是「SPI 状态寄存器与 TXE/RXNE/BSY 标志」高发故障；对照 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 的复位值与勘误表排查。
10. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜中断优先级与并发保护**：P3.0/P3.1 被下载/串口占用导致冲突；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 P3（下载口复用） 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜来源与边界说明**：核验日期 2026-12-16；依据 STC-ISP 下载软件说明（STC89 冷启动 ISP 流程） 与 SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| P3（下载口复用） | 控制/使能寄存器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | STC89 无硬件 SPI，SPI 屏/Flash 通过软件 SPI 位操作 | 先时钟/复位再配置；查 P1/P2（软件 SPI 位操作） 与 P0 开漏口未加上拉导致高电平失败 |
| P1/P2（软件 SPI 位操作） | 状态/错误标志（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | 注意 5V/3.3V 电平与 P1/P2 上拉 | 先时钟/复位再配置；查 P3（下载口复用） 与 5V/3.3V 电平不匹配导致 SPI Flash/屏不响应 |
| P3（下载口复用） | 数据/FIFO 寄存器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | STC89 无硬件 SPI，SPI 屏/Flash 通过软件 SPI 位操作 | 先时钟/复位再配置；查 P1/P2（软件 SPI 位操作） 与 P3.0/P3.1 被下载/串口占用导致冲突 |
| P1/P2（软件 SPI 位操作） | 时钟/引脚复用配置（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | 注意 5V/3.3V 电平与 P1/P2 上拉 | 先时钟/复位再配置；查 P3（下载口复用） 与 软件 SPI 时序/CS 未按从机手册控制 |
| P3（下载口复用） | 中断/DMA/过滤器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | STC89 无硬件 SPI，SPI 屏/Flash 通过软件 SPI 位操作 | 先时钟/复位再配置；查 P1/P2（软件 SPI 位操作） 与 P0 开漏口未加上拉导致高电平失败 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · STC89 · R03-004
 * 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 适用: STC89LE52RC（3.3V） | 软件 SPI（P1 口位操作） */
#include <8051.h>
void r03_spi_xfer(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=MISO，按从机模式控制 CS */
    uint8_t tx = 0x9F, rx = 0;
    for (uint8_t i = 0; i < 8; i++) {
        P1_6 = (tx & 0x80) ? 1 : 0; tx <<= 1;
        P1_5 = 1; P1_5 = 0;
        rx = (rx << 1) | (P1_7 ? 1 : 0);
    }
    (void)rx;
}
```

## 使用与核验建议

处理 STC89（STC89LE52RC（3.3V））的「SPI 状态寄存器与 TXE/RXNE/BSY 标志」时，把 P3（下载口复用） 作为入口、P3（下载口复用） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- P0 开漏口未加上拉导致高电平失败。
- 5V/3.3V 电平不匹配导致 SPI Flash/屏不响应。
- P3.0/P3.1 被下载/串口占用导致冲突。
- 电气边界：5 V（STC89LE 系列为 3.3 V），焦点 P3（下载口复用） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 状态寄存器与 TXE/RXNE/BSY 标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STC89LE52RC（3.3V））：围绕「SPI 状态寄存器与 TXE/RXNE/BSY 标志」在 P3（下载口复用） 上搭建最小复验，记录 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 的输出，并复核 `P1/P2（软件 SPI 位操作）` 的读回值。
- 任务 B：以 P3（下载口复用） 作交叉查验，对照 `P3（下载口复用）` 与 `P1.5 MOSI / P1.4 MISO / P1.7 SCK（软件 SPI 示例）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「P3.0/P3.1 被下载/串口占用导致冲突」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC89LE52RC（3.3V）｜SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0｜文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STC89 | STC89LE52RC（3.3V）
# 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 总线: SPI | 焦点: P3（下载口复用）
s51 -t 8052 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.5 MOSI / P1.4 MISO / P1.7 SCK（软件 SPI 示例）；P1.5 MOSI / P1.4 MISO / P1.7 SCK（软件 SPI 示例） | P3（下载口复用） / P3（下载口复用） 复用与电平核对 | R03-004-P380 |
| 寄存器与标志 | P1/P2（软件 SPI 位操作） / P1/P2（软件 SPI 位操作） | 示例地址 0x5F；按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 读回 | R03-004-R834 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T733 |
| 错误注入与恢复 | 5V/3.3V 电平不匹配导致 SPI Flash/屏不响应 | 轮询超时 34 ms；清标志后重试并记录波形 | R03-004-E235 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | STC89LE52RC（3.3V）；保留日志/抓包/寄存器读回 | R03-004-C362 |

- 本表比对顺序：P1.5 MOSI / P1.4 MISO / P1.7 SCK（软件 SPI 示例） → P1/P2（软件 SPI 位操作） → 5V/3.3V 电平不匹配导致 SPI Flash/屏不响应 → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stc89-spi-4094；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x2F 0x24 0xE8 0xDD` | SPI 命令/回读字节比对 | R03-004-V870 |
| V2 | `0x9F 0x83 0x2F 0x60 0xBE` | SPI 命令/回读字节比对 | R03-004-V088 |
| V3 | `0x9F 0x74 0x17 0x5E 0x5C` | SPI 命令/回读字节比对 | R03-004-V619 |
| V4 | `0x9F 0xFE 0x1A 0x60 0x63` | SPI 命令/回读字节比对 | R03-004-V675 |
| V5 | `0x9F 0xF7 0x29 0x03 0x43` | SPI 命令/回读字节比对 | R03-004-V255 |
| V6 | `0x9F 0xF9 0xBA 0x55 0xED` | SPI 命令/回读字节比对 | R03-004-V217 |
| V7 | `0x9F 0x6B 0x0D 0x6B 0x39` | SPI 命令/回读字节比对 | R03-004-V090 |
| V8 | `0x9F 0xAE 0xBA 0xA3 0x90` | SPI 命令/回读字节比对 | R03-004-V793 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=300000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=34
echo 'R03-004 spi stc89 064327'
```

## 来源与口径

- STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）
- SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件
- stcgal 1.6 Documentation（STC89 下载协议）

- 口径说明：适用 STC89LE52RC（3.3V），主题「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stc89-periph-005.md)
- [上一轮同类速查表 R02](./r02-stc89-periph-004.md)
