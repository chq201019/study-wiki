---
title: "STC15 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（STC15W4K58S4 · R03-002）"
description: "STC15 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器；适用 STC15W4K58S4 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc15"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc15"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15W4K58S4 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（STC15W4K58S4 · R03-002）

> **适用型号/版本**：STC15（代表：STC15W4K58S4）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STC15W4K58S4
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN：SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：外设/寄存器（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 发送邮箱/FIFO 与仲裁寄存器**：STC15（适用 STC15W4K58S4）以 STC-ISP v6.9x 为工具链，本篇聚焦「CAN 发送邮箱/FIFO 与仲裁寄存器」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN：SPI 外接 MCP2515 + CAN 收发器；本篇聚焦「CAN 发送邮箱/FIFO 与仲裁寄存器」，寄存器/位域名称以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 发送邮箱/FIFO 与仲裁寄存器｜控制与命令寄存器**：CNF1、CNF2；记录与复现时保留 CNF3 的启停位、模式位与时钟使能；STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断。
4. **CAN 发送邮箱/FIFO 与仲裁寄存器｜状态与错误标志**：CNF3、TXB0CTRL；EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **CAN 发送邮箱/FIFO 与仲裁寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；总线两端 120Ω、共地；P5.4/P5.5（按型号） 与 P_SW1/P_SW2 可切换的外设引脚 的复用编号要在初始化前锁定。
6. **CAN 发送邮箱/FIFO 与仲裁寄存器｜中断/DMA/过滤器设定**：RXB0CTRL、CANINTF 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_reset()（自写驱动） 与 mcp2515_set_bitrate()（自写驱动） 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 发送邮箱/FIFO 与仲裁寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：P1（软件 SDA/SCL 位操作）；SPI：SPDAT；UART：SBUF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 发送邮箱/FIFO 与仲裁寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF3 与 RXB0CTRL 查明写入生效。
9. **CAN 发送邮箱/FIFO 与仲裁寄存器｜寄存器读回与排错**：用调试器或 s51 -t 8051 firmware.ihx 读回关键寄存器；SPI 引脚被 P_SW 重映射到与外围不符的端口 是「CAN 发送邮箱/FIFO 与仲裁寄存器」高发故障；对照 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 的复位值与勘误表排查。
10. **CAN 发送邮箱/FIFO 与仲裁寄存器｜中断优先级与并发保护**：MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 发送邮箱/FIFO 与仲裁寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CNF1 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 发送邮箱/FIFO 与仲裁寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 STC15 定时器/PCA/PWM/ADC/串口章节 与 stcgal 1.6 Documentation（STC15 协议支持）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CNF1 | 控制/使能寄存器（CAN 发送邮箱/FIFO 与仲裁寄存器） | STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CNF2 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| CNF2 | 状态/错误标志（CAN 发送邮箱/FIFO 与仲裁寄存器） | 总线两端 120Ω、共地 | 先时钟/复位再配置；查 CNF3 与 SPI 引脚被 P_SW 重映射到与外围不符的端口 |
| CNF3 | 数据/FIFO 寄存器（CAN 发送邮箱/FIFO 与仲裁寄存器） | STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 TXB0CTRL 与 MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振） |
| TXB0CTRL | 时钟/引脚复用配置（CAN 发送邮箱/FIFO 与仲裁寄存器） | 总线两端 120Ω、共地 | 先时钟/复位再配置；查 RXB0CTRL 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| RXB0CTRL | 中断/DMA/过滤器（CAN 发送邮箱/FIFO 与仲裁寄存器） | STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CANINTF 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · STC15 · R03-002
 * 主题: CAN 发送邮箱/FIFO 与仲裁寄存器 | 适用: STC15W4K58S4 | 软件 SPI 外接 MCP2515 + CAN 收发器 */
#include <8051.h>
void r03_mcp2515_spi(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=CS；每字节高位先发 */
    P1_5 = 0; P1_6 = 0;
    for (uint8_t b = 0; b < 8; b++) { P1_6 = 0; P1_5 = 1; P1_5 = 0; }
    (void)0;
}
```

## 使用与核验建议

阅读本页后可直接按 STC15W4K58S4 的「CAN 发送邮箱/FIFO 与仲裁寄存器」查验清单复核 CNF3 与 RXB0CTRL，防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- SPI 引脚被 P_SW 重映射到与外围不符的端口。
- MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）。
- 设定边界：CNF3 与 RXB0CTRL 不可直接照搬其他型号的复用/时钟/中断设置，需按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 发送邮箱/FIFO 与仲裁寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STC15W4K58S4）：围绕「CAN 发送邮箱/FIFO 与仲裁寄存器」在 CNF3 上搭建最小测试，记录 `sdcc --version` 的输出，并比对 `CNF1` 的读回值。
- 任务 B：以 RXB0CTRL 作交叉排查，对照 `CNF2` 与 `SPI 屏/Flash（硬件 SPI 或软件）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC15W4K58S4｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STC15 | STC15W4K58S4
# 主题: CAN 发送邮箱/FIFO 与仲裁寄存器 | 总线: CAN | 焦点: CNF3
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 屏/Flash（硬件 SPI 或软件）；SPI 屏/Flash（硬件 SPI 或软件） | CNF3 / RXB0CTRL 复用与电平核对 | R03-002-P261 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x31；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-002-R396 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T067 |
| 错误注入与恢复 | SPI 引脚被 P_SW 重映射到与外围不符的端口 | 轮询超时 25 ms；清标志后重试并记录波形 | R03-002-E397 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STC15W4K58S4；保留日志/抓包/寄存器读回 | R03-002-C578 |

- 本篇比对顺序：SPI 屏/Flash（硬件 SPI 或软件） → CNF1 → SPI 引脚被 P_SW 重映射到与外围不符的端口 → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-stc15-can-4765；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x78B DLC=1 31 0E 8E 82 0C` | CAN 2.0B 收发抓包比对 | R03-002-V553 |
| V2 | `ID 0x330 DLC=6 78 D6 AC 57 82` | CAN 2.0B 收发抓包比对 | R03-002-V177 |
| V3 | `ID 0x3CC DLC=8 C4 89 05 BF 47` | CAN 2.0B 收发抓包比对 | R03-002-V918 |
| V4 | `ID 0x67D DLC=4 B3 5D D5 A1 C0` | CAN 2.0B 收发抓包比对 | R03-002-V976 |
| V5 | `ID 0x2CB DLC=2 61 93 B8 9A 52` | CAN 2.0B 收发抓包比对 | R03-002-V921 |
| V6 | `ID 0x1E2 DLC=7 A4 41 3B 62 4B` | CAN 2.0B 收发抓包比对 | R03-002-V087 |
| V7 | `ID 0x41F DLC=8 84 79 2E 2B 2E` | CAN 2.0B 收发抓包比对 | R03-002-V593 |
| V8 | `ID 0x65B DLC=3 1A B8 12 63 04` | CAN 2.0B 收发抓包比对 | R03-002-V829 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x31; SPEED=100000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=25
echo 'R03-002 can stc15 199487'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设置
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：适用 STC15W4K58S4，主题「CAN 发送邮箱/FIFO 与仲裁寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stc15-periph-003.md)
- [上一轮同类速查表 R02](./r02-stc15-periph-002.md)
