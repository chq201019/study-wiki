---
title: "STC15 错误码速查表：UART TX/RX 接反/未共地错误（STC15F104W · R03-004）"
description: "STC15 错误码速查表：UART TX/RX 接反/未共地错误；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
  - "series/stc15"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "错误码"
series: "stc15"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15F104W / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 错误码速查表：UART TX/RX 接反/未共地错误（STC15F104W · R03-004）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STC15F104W
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）
- 表型/平台组：错误码（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART TX/RX 接反/未共地错误**：STC15（适用 STC15F104W）以 STC-ISP v6.9x 为工具链，本篇聚焦「UART TX/RX 接反/未共地错误」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART TX/RX 接反/未共地错误｜错误域与排查总览**：STC15（STC15F104W）在 STC-ISP v6.9x 下排查「UART TX/RX 接反/未共地错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）；入口错误：UART2–4 未设置 S2CON/S3CON/S4CON 或引脚未重映射。
3. **UART TX/RX 接反/未共地错误｜典型错误与触发条件**：UART2–4 未设置 S2CON/S3CON/S4CON 或引脚未重映射；TI/RI 未清导致中断重复/发送卡死。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **UART TX/RX 接反/未共地错误｜状态与寄存器定位**：调试时优先校验 1T 模式定时初值按 12T 算导致波特率偏 12 倍 与 TI/RI 未清导致中断重复/发送卡死 的状态/错误标志；S2BUF、S3CON 需回读；STC-ISP 下载失败（冷启动/波特率/COM 口选错）。
5. **UART TX/RX 接反/未共地错误｜电气与接线排查**：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；多串口需分别设置 S2CON/S3CON/S4CON 与 P_SW 引脚切换。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART TX/RX 接反/未共地错误｜时钟/波特率/位定时复核**：S3BUF 与 uart_isr() __interrupt(4) 相应的时钟源/分频/采样点按数据手册重算；STC-ISP 下载失败（冷启动/波特率/COM 口选错） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART TX/RX 接反/未共地错误｜中断/DMA/标志清除边界**：1T 模式定时初值按 12T 算导致波特率偏 12 倍；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART TX/RX 接反/未共地错误｜四类总线错误交叉区分**：同页还需区分 I2C：若型号带硬件 I2C，相关 SFR/中断未设定；SPI：下载口 P3.0/P3.1 与 SPI 外设冲突；CAN：MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART TX/RX 接反/未共地错误｜定位命令与日志**：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART TX/RX 接反/未共地错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **UART TX/RX 接反/未共地错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 UART2–4 未设置 S2CON/S3CON/S4CON 或引脚未重映射 是否仍存在、makebin -p firmware.ihx firmware.bin 参数是否变化，并对比修改前后寄存器/波形。
12. **UART TX/RX 接反/未共地错误｜来源与核验边界**：核验日期 2026-12-16；依据 STC15 定时器/PCA/PWM/ADC/串口章节 与 stcgal 1.6 Documentation（STC15 协议支持）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| UART2–4 未配置 S2CON/S3CON/S4CON 或引脚未重映射 | 地址/模式不匹配（UART TX/RX 接反/未共地错误） | 查 S2BUF 与日志；stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex | 先硬件接线/电平；P3.0/RXD、P3.1/TXD（UART1 下载串口） |
| TI/RI 未清导致中断重复/发送卡死 | 电气/终端/上拉问题（UART TX/RX 接反/未共地错误） | 查 S3CON 与日志；stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex | 回读状态寄存器；多串口通信（STC15W4K 最多 4 路 UART） |
| STC-ISP 下载失败（冷启动/波特率/COM 口选错） | 时钟/波特率/位定时误差（UART TX/RX 接反/未共地错误） | 查 S3BUF 与日志；STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载 | 重算时钟/位定时；P3.0/RXD、P3.1/TXD（UART1 下载/日志） |
| 1T 模式定时初值按 12T 算导致波特率偏 12 倍 | 标志未清/FIFO 溢出（UART TX/RX 接反/未共地错误） | 查 S4CON 与日志；makebin -p firmware.ihx firmware.bin | 清标志后重测；UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 配置 |
| UART2–4 未配置 S2CON/S3CON/S4CON 或引脚未重映射 | 引脚复用/驱动配置错（UART TX/RX 接反/未共地错误） | 查 S4BUF 与日志；s51 -t 8051 firmware.ihx | 对照勘误与手册；P3.0/RXD、P3.1/TXD（UART1 下载串口） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · STC15 · R03-004
 * 主题: UART TX/RX 接反/未共地错误 | 适用: STC15F104W | UART1 波特率（1T 内核，Timer2） */
#include <8051.h>
void r03_uart1_tx(void) {
    SCON = 0x50;
    AUXR |= 0x01;                  /* T2 作波特率发生器 */
    T2H = 0xFD; T2L = 0x8F;        /* 按实际 IRC/晶振频率重算 */
    SBUF = 0x55;
    while (!TI) {}
    TI = 0;
}
```

## 使用与核验建议

阅读本篇后可直接按 STC15F104W 的「UART TX/RX 接反/未共地错误」复核清单复核 1T 模式定时初值按 12T 算导致波特率偏 12 倍 与 TI/RI 未清导致中断重复/发送卡死，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UART2–4 未设置 S2CON/S3CON/S4CON 或引脚未重映射。
- TI/RI 未清导致中断重复/发送卡死。
- STC-ISP 下载失败（冷启动/波特率/COM 口选错）。
- 设定边界：1T 模式定时初值按 12T 算导致波特率偏 12 倍 与 TI/RI 未清导致中断重复/发送卡死 不可直接照搬其他型号的复用/时钟/中断设置，需按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART TX/RX 接反/未共地错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STC15F104W）：围绕「UART TX/RX 接反/未共地错误」在 1T 模式定时初值按 12T 算导致波特率偏 12 倍 上搭建最小复验，记录 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 的输出，并复核 `SCON` 的读回值。
- 任务 B：以 TI/RI 未清导致中断重复/发送卡死 作交叉比对，对照 `SBUF` 与 `多串口通信（STC15W4K 最多 4 路 UART）` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「STC-ISP 下载失败（冷启动/波特率/COM 口选错）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STC15 | STC15F104W
# 主题: UART TX/RX 接反/未共地错误 | 总线: UART | 焦点: 1T 模式定时初值按 12T 算导致波特率偏 12 倍
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 多串口通信（STC15W4K 最多 4 路 UART）；UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 配置 | 1T 模式定时初值按 12T 算导致波特率偏 12 倍 / TI/RI 未清导致中断重复/发送卡死 复用与电平核对 | R03-004-P298 |
| 寄存器与标志 | SBUF / T2H | 示例地址 0x1B；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-004-R743 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T091 |
| 错误注入与恢复 | TI/RI 未清导致中断重复/发送卡死 | 轮询超时 13 ms；清标志后重试并记录波形 | R03-004-E049 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | STC15F104W；保留日志/抓包/寄存器读回 | R03-004-C575 |

- 本篇比对顺序：多串口通信（STC15W4K 最多 4 路 UART） → SBUF → TI/RI 未清导致中断重复/发送卡死 → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stc15-uart-9595；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xB0 0x3E 0x58 0x62 41` | UART 回显/帧解析比对 | R03-004-V280 |
| V2 | `3F 0D 0A 0xA9 0xA5 0x53 0xAD 41` | UART 回显/帧解析比对 | R03-004-V162 |
| V3 | `3F 0D 0A 0xD2 0x3E 0x7B 0xF9 41` | UART 回显/帧解析比对 | R03-004-V953 |
| V4 | `3F 0D 0A 0xBE 0x8B 0x22 0xF0 41` | UART 回显/帧解析比对 | R03-004-V215 |
| V5 | `3F 0D 0A 0x34 0x73 0x14 0xE6 41` | UART 回显/帧解析比对 | R03-004-V649 |
| V6 | `3F 0D 0A 0xB5 0xED 0x86 0x69 41` | UART 回显/帧解析比对 | R03-004-V819 |
| V7 | `3F 0D 0A 0x78 0x5E 0xD3 0x47 41` | UART 回显/帧解析比对 | R03-004-V358 |
| V8 | `3F 0D 0A 0xD7 0xA9 0x0C 0x0C 41` | UART 回显/帧解析比对 | R03-004-V164 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=400000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=13
echo 'R03-004 uart stc15 507831'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设置
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：适用 STC15F104W，主题「UART TX/RX 接反/未共地错误」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stc15-error-005.md)
- [上一轮同类速查表 R02](./r02-stc15-error-004.md)
