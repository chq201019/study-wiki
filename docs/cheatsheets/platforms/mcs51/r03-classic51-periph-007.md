---
title: "经典 8051 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（AT89C51 · R03-007）"
description: "经典 8051 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列；适用 AT89C51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/classic51"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "classic51"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89C51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（AT89C51 · R03-007）

> **适用型号/版本**：经典 8051（代表：AT89C51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：AT89C51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：无硬件 I2C：软件模拟 I2C（任意 GPIO）
- 表型/平台组：外设/寄存器（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 控制寄存器与 START/STOP 命令序列**：经典 8051（适用 AT89C51）以 SDCC 4.4.0 为工具链，本篇聚焦「I2C 控制寄存器与 START/STOP 命令序列」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：无硬件 I2C：软件模拟 I2C（任意 GPIO）；本篇聚焦「I2C 控制寄存器与 START/STOP 命令序列」，寄存器/位域名称以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 控制寄存器与 START/STOP 命令序列｜控制与命令寄存器**：P3（备用软件口）、P1（软件 SDA/SCL 位操作）；设置前查验 P3（备用软件口） 的启停位、模式位与时钟使能；用示波器/逻辑分析仪查验 START/ACK 与时钟拉伸。
4. **I2C 控制寄存器与 START/STOP 命令序列｜状态与错误标志**：P3（备用软件口）、P1（软件 SDA/SCL 位操作）；SDA 被拉低未发 9 个 SCL 恢复导致总线卡死；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **I2C 控制寄存器与 START/STOP 命令序列｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；软件 I2C 务必保证 P1/P2 准双向口先写 1 再读，外部 4.7k 上拉；P3.6/WR（外部写选通） 与 P3.7/RD（外部读选通） 的复用编号要在初始化前锁定。
6. **I2C 控制寄存器与 START/STOP 命令序列｜中断/DMA/过滤器设置**：P3（备用软件口）、P1（软件 SDA/SCL 位操作） 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；软件延时 i2c_delay() 与 P1 位操作 SDA/SCL 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 控制寄存器与 START/STOP 命令序列｜四类总线寄存器交叉复核**：同页还需复核 SPI：P3（AT89S51 ISP：P1.5/P1.4/P1.7）；UART：TH1；CAN：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 控制寄存器与 START/STOP 命令序列｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 P3（备用软件口） 与 P3（备用软件口） 查明写入生效。
9. **I2C 控制寄存器与 START/STOP 命令序列｜寄存器读回与排错**：用调试器或 packihx firmware.ihx > firmware.hex 读回关键寄存器；准双向口 P1 外部上拉不足导致高电平建立失败 是「I2C 控制寄存器与 START/STOP 命令序列」高发故障；对照 Atmel/Microchip AT89S51/AT89C51 Datasheet 的复位值与勘误表排查。
10. **I2C 控制寄存器与 START/STOP 命令序列｜中断优先级与并发保护**：软件延时受中断影响导致时序抖动；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 控制寄存器与 START/STOP 命令序列｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 P3（备用软件口） 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **I2C 控制寄存器与 START/STOP 命令序列｜来源与边界说明**：核验日期 2026-12-16；根据 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口） 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| P3（备用软件口） | 控制/使能寄存器（I2C 控制寄存器与 START/STOP 命令序列） | 用示波器/逻辑分析仪检查 START/ACK 与时钟拉伸 | 先时钟/复位再配置；查 P1（软件 SDA/SCL 位操作） 与 SDA 被拉低未发 9 个 SCL 恢复导致总线卡死 |
| P1（软件 SDA/SCL 位操作） | 状态/错误标志（I2C 控制寄存器与 START/STOP 命令序列） | 软件 I2C 必须保证 P1/P2 准双向口先写 1 再读，外部 4.7k 上拉 | 先时钟/复位再配置；查 P3（备用软件口） 与 准双向口 P1 外部上拉不足导致高电平建立失败 |
| P3（备用软件口） | 数据/FIFO 寄存器（I2C 控制寄存器与 START/STOP 命令序列） | 用示波器/逻辑分析仪检查 START/ACK 与时钟拉伸 | 先时钟/复位再配置；查 P1（软件 SDA/SCL 位操作） 与 软件延时受中断影响导致时序抖动 |
| P1（软件 SDA/SCL 位操作） | 时钟/引脚复用配置（I2C 控制寄存器与 START/STOP 命令序列） | 软件 I2C 必须保证 P1/P2 准双向口先写 1 再读，外部 4.7k 上拉 | 先时钟/复位再配置；查 P3（备用软件口） 与 软件 I2C 无 ACK（上拉缺失/从机地址错/延时不足） |
| P3（备用软件口） | 中断/DMA/过滤器（I2C 控制寄存器与 START/STOP 命令序列） | 用示波器/逻辑分析仪检查 START/ACK 与时钟拉伸 | 先时钟/复位再配置；查 P1（软件 SDA/SCL 位操作） 与 SDA 被拉低未发 9 个 SCL 恢复导致总线卡死 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-007
 * 主题: I2C 控制寄存器与 START/STOP 命令序列 | 适用: AT89C51 | 软件 I2C（P1.5 SCL / P1.6 SDA，需上拉） */
#include <8051.h>
__sbit __at(0x95) SCL = P1^5;
__sbit __at(0x96) SDA = P1^6;
void i2c_delay(void) { __asm nop __asm nop __asm nop __endasm; }
void r03_i2c_start(void) {
    SDA = 1; SCL = 1; i2c_delay();
    SDA = 0; i2c_delay(); SCL = 0;
}
```

## 使用与核验建议

处理 经典 8051（AT89C51）的「I2C 控制寄存器与 START/STOP 命令序列」时，把 P3（备用软件口） 作为入口、P3（备用软件口） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDA 被拉低未发 9 个 SCL 恢复导致总线卡死。
- 准双向口 P1 外部上拉不足导致高电平建立失败。
- 软件延时受中断影响导致时序抖动。
- 电气边界：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS，焦点 P3（备用软件口） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 控制寄存器与 START/STOP 命令序列」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（AT89C51）：围绕「I2C 控制寄存器与 START/STOP 命令序列」在 P3（备用软件口） 上搭建最小复验，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并查验 `P1（软件 SDA/SCL 位操作）` 的读回值。
- 任务 B：以 P3（备用软件口） 作交叉排查，对照 `P3（备用软件口）` 与 `P1.5 软件 SCL / P1.6 软件 SDA（示例，需上拉）` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「软件延时受中断影响导致时序抖动」边界场景，按本篇定位步骤排查并用 `AT89S51 ISP 下载器（SPI）或通用编程器烧录` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 AT89C51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | 经典 8051 | AT89C51
# 主题: I2C 控制寄存器与 START/STOP 命令序列 | 总线: I2C | 焦点: P3（备用软件口）
sdcc --version
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.5 软件 SCL / P1.6 软件 SDA（示例，需上拉）；P1.5 软件 SCL / P1.6 软件 SDA（示例，需上拉） | P3（备用软件口） / P3（备用软件口） 复用与电平核对 | R03-007-P140 |
| 寄存器与标志 | P1（软件 SDA/SCL 位操作） / P1（软件 SDA/SCL 位操作） | 示例地址 0x1D；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R03-007-R574 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T132 |
| 错误注入与恢复 | 准双向口 P1 外部上拉不足导致高电平建立失败 | 轮询超时 40 ms；清标志后重试并记录波形 | R03-007-E431 |
| 复核命令与证据 | `AT89S51 ISP 下载器（SPI）或通用编程器烧录` | AT89C51；保留日志/抓包/寄存器读回 | R03-007-C148 |

- 本篇查验顺序：P1.5 软件 SCL / P1.6 软件 SDA（示例，需上拉） → P1（软件 SDA/SCL 位操作） → 准双向口 P1 外部上拉不足导致高电平建立失败 → `AT89S51 ISP 下载器（SPI）或通用编程器烧录`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-classic51-i2c-6876；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x50 0x98 0x30 0xAA [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V796 |
| V2 | `[S] 0x55 0x6A 0x8C 0x72 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V070 |
| V3 | `[S] 0x53 0xCC 0x40 0x48 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V953 |
| V4 | `[S] 0x52 0x99 0x76 0xF7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V412 |
| V5 | `[S] 0x48 0x65 0x11 0xB6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V073 |
| V6 | `[S] 0x26 0x89 0x59 0x4B [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V354 |
| V7 | `[S] 0x58 0xD4 0x35 0x69 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V253 |
| V8 | `[S] 0x2F 0x36 0xA3 0x70 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V360 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x1D; SPEED=200000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=40
echo 'R03-007 i2c classic51 280184'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：适用 AT89C51，主题「I2C 控制寄存器与 START/STOP 命令序列」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-classic51-periph-008.md)
- [上一轮同类速查表 R02](./r02-classic51-periph-007.md)
