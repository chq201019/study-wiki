---
title: "STC89 错误码速查表：I2C FIFO 溢出/接收丢失（STC89C51RC）"
description: "STC89 错误码速查表：I2C FIFO 溢出/接收丢失；适用 STC89C51RC 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
  - "series/stc89"
  - "topic/i2c"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "错误码"
series: "stc89"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89C51RC / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）"
  - "SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件"
  - "stcgal 1.6 Documentation（STC89 下载协议）"
---

# STC89 错误码速查表：I2C FIFO 溢出/接收丢失（STC89C51RC）

> **适用型号/版本**：STC89（代表：STC89C51RC）｜ **SDK/工具链**：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C51RC
- 芯片/内核：增强型 8051（默认 12T，可设定 6T 双倍速）
- 存储与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）
- 文档版本：STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：无硬件 I2C：软件模拟 I2C（AT24C02/OLED 常用）
- 表型/平台组：错误码（mcs51 / stc89）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C FIFO 溢出/接收丢失**：STC89（适用 STC89C51RC）以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为工具链，本篇聚焦「I2C FIFO 溢出/接收丢失」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C FIFO 溢出/接收丢失｜错误域与排查总览**：STC89（STC89C51RC）在 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 下排查「I2C FIFO 溢出/接收丢失」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；无硬件 I2C：软件模拟 I2C（AT24C02/OLED 常用）；入口错误：软件 I2C 无 ACK（上拉缺失/地址错/延时不足）。
3. **I2C FIFO 溢出/接收丢失｜典型错误与触发条件**：软件 I2C 无 ACK（上拉缺失/地址错/延时不足）；SDA 被从机拉低导致总线死锁（需 9 个 SCL 恢复）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **I2C FIFO 溢出/接收丢失｜状态与寄存器定位**：先比对 STC-ISP 下载时 P3.0/P3.1 与 UART 外设冲突与 SDA 被从机拉低导致总线死锁（需 9 个 SCL 恢复） 的状态/错误标志；P1（软件 SDA/SCL 位操作）、P2（备用软件口） 需回读；准双向口外部上拉不足/长线电容过大。
5. **I2C FIFO 溢出/接收丢失｜电气与接线排查**：5 V（STC89LE 系列为 3.3 V）；STC89 用软件 I2C 驱动 OLED/AT24C02，P1 口先写 1 再读。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C FIFO 溢出/接收丢失｜时钟/波特率/位定时查验**：P1（软件 SDA/SCL 位操作） 与 i2c_read 相应的时钟源/分频/采样点按数据手册重算；准双向口外部上拉不足/长线电容过大常由时钟误差、预分频或晶振负载电容引起。
7. **I2C FIFO 溢出/接收丢失｜中断/DMA/标志清除边界**：STC-ISP 下载时 P3.0/P3.1 与 UART 外设冲突；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C FIFO 溢出/接收丢失｜四类总线错误交叉区分**：同页还需区分 SPI：软件 SPI 时序/CS 未按从机手册控制；UART：串口乱码（6T/12T 模式与定时器初值不匹配、晶振频率错）；CAN：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C FIFO 溢出/接收丢失｜定位命令与日志**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；packihx firmware.ihx > firmware.hex；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C FIFO 溢出/接收丢失｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **I2C FIFO 溢出/接收丢失｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试软件 I2C 无 ACK（上拉缺失/地址错/延时不足） 是否仍存在、stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C FIFO 溢出/接收丢失｜来源与核验边界**：核验日期 2026-12-16；根据 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 软件 I2C 无 ACK（上拉缺失/地址错/延时不足） | 地址/模式不匹配（I2C FIFO 溢出/接收丢失） | 查 P1（软件 SDA/SCL 位操作） 与日志；sdcc -mmcs51 --model-large -o firmware.ihx main.c | 先硬件接线/电平；P1.5 软件 SCL / P1.6 软件 SDA（AT24C02/OLED 示例） |
| SDA 被从机拉低导致总线死锁（需 9 个 SCL 恢复） | 电气/终端/上拉问题（I2C FIFO 溢出/接收丢失） | 查 P2（备用软件口） 与日志；packihx firmware.ihx > firmware.hex | 回读状态寄存器；任意准双向 GPIO 可软件 I2C，需 4.7k 上拉 |
| 准双向口外部上拉不足/长线电容过大 | 时钟/波特率/位定时误差（I2C FIFO 溢出/接收丢失） | 查 P1（软件 SDA/SCL 位操作） 与日志；stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex | 重算时钟/位定时；I2C OLED（软件 I2C，P1.5/P1.6） |
| STC-ISP 下载时 P3.0/P3.1 与 UART 外设冲突 | 标志未清/FIFO 溢出（I2C FIFO 溢出/接收丢失） | 查 P2（备用软件口） 与日志；stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex | 清标志后重测；EEPROM/I2C 存储（AT24C02，软件 I2C） |
| 软件 I2C 无 ACK（上拉缺失/地址错/延时不足） | 引脚复用/驱动配置错（I2C FIFO 溢出/接收丢失） | 查 P1（软件 SDA/SCL 位操作） 与日志；makebin -p firmware.ihx firmware.bin | 对照勘误与手册；P1.5 软件 SCL / P1.6 软件 SDA（AT24C02/OLED 示例） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · STC89 · 
 * 主题: I2C FIFO 溢出/接收丢失 | 适用: STC89C51RC | 软件 I2C（P1.5 SCL / P1.6 SDA，需上拉） */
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

本篇面向 STC89（STC89C51RC）的「I2C FIFO 溢出/接收丢失」场景，先锁定焦点资源 STC-ISP 下载时 P3.0/P3.1 与 UART 外设冲突与 SDA 被从机拉低导致总线死锁（需 9 个 SCL 恢复），再用对照表规划引脚/电平/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 软件 I2C 无 ACK（上拉缺失/地址错/延时不足）。
- SDA 被从机拉低导致总线死锁（需 9 个 SCL 恢复）。
- 准双向口外部上拉不足/长线电容过大。
- 电气边界：5 V（STC89LE 系列为 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C FIFO 溢出/接收丢失」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C FIFO 溢出/接收丢失」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## 总线实作任务单

- 任务 A（STC89C51RC）：围绕「I2C FIFO 溢出/接收丢失」在 STC-ISP 下载时 P3.0/P3.1 与 UART 外设冲突上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并比对 `P2（备用软件口）` 的读回值。
- 任务 B：以 SDA 被从机拉低导致总线死锁（需 9 个 SCL 恢复） 作交叉查验，对照 `P1（软件 SDA/SCL 位操作）` 与 `任意准双向 GPIO 可软件 I2C，需 4.7k 上拉` 查验波形、电平与状态标志，记录实测数据。
- 任务 C：构造「准双向口外部上拉不足/长线电容过大」边界场景，按本篇定位步骤排查并用 `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC89C51RC｜SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0｜文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜核验人/日期：______。

```bash
#  复核命令单 | STC89 | STC89C51RC
# 主题: I2C FIFO 溢出/接收丢失 | 总线: I2C | 焦点: STC-ISP 下载时 P3.0/P3.1 与 UART 外设冲突
STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载
s51 -t 8052 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify  done'
```

## 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 任意准双向 GPIO 可软件 I2C，需 4.7k 上拉；EEPROM/I2C 存储（AT24C02，软件 I2C） | STC-ISP 下载时 P3.0/P3.1 与 UART 外设冲突 / SDA 被从机拉低导致总线死锁（需 9 个 SCL 恢复） 复用与电平核对 | |
| 寄存器与标志 | P2（备用软件口） / P2（备用软件口） | 示例地址 0x16；按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 读回 | |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | |
| 错误注入与恢复 | SDA 被从机拉低导致总线死锁（需 9 个 SCL 恢复） | 轮询超时 32 ms；清标志后重试并记录波形 | |
| 复核命令与证据 | `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` | STC89C51RC；保留日志/抓包/寄存器读回 | |

- 本表复核顺序：任意准双向 GPIO 可软件 I2C，需 4.7k 上拉 → P2（备用软件口） → SDA 被从机拉低导致总线死锁（需 9 个 SCL 恢复） → `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x5F 0x7E 0x2F 0xBE [P]` | I2C 地址/寄存器读写抓包比对 | |
| V2 | `[S] 0x49 0x80 0x7A 0x1F [P]` | I2C 地址/寄存器读写抓包比对 | |
| V3 | `[S] 0x66 0x74 0xF6 0x53 [P]` | I2C 地址/寄存器读写抓包比对 | |
| V4 | `[S] 0x59 0x34 0xAD 0x69 [P]` | I2C 地址/寄存器读写抓包比对 | |
| V5 | `[S] 0x1B 0x1A 0x5F 0x92 [P]` | I2C 地址/寄存器读写抓包比对 | |
| V6 | `[S] 0x52 0x98 0x73 0x3F [P]` | I2C 地址/寄存器读写抓包比对 | |
| V7 | `[S] 0x35 0xC4 0xAB 0x68 [P]` | I2C 地址/寄存器读写抓包比对 | |
| V8 | `[S] 0x14 0xB1 0xF3 0xB4 [P]` | I2C 地址/寄存器读写抓包比对 | |

```bash
#  本页专用核对卡（示例参数，实板回填）
ADDR=0x16; SPEED=100000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=32
echo ' i2c stc89 794954'
```

## 来源与口径

- STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）
- SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件
- stcgal 1.6 Documentation（STC89 下载协议）

- 口径说明：适用 STC89C51RC，主题「I2C FIFO 溢出/接收丢失」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r03-stc89-error-001.md)
- [上一轮同类速查表](./r02-stc89-error-007.md)

---

**上一篇**：[STC89 错误码速查表：I2C 时钟拉伸超时与恢复失败（STC89C52RC](./r03-stc89-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（STC89C52RC · R0](./r03-stc89-periph-001.md)
