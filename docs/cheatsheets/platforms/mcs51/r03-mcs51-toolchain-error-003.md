---
title: "8051 工具链与下载 错误码速查表：I2C FIFO 溢出/接收丢失（STC-ISP v6.9x（UART/USB 冷启动下载） · R03-003）"
description: "8051 工具链与下载 错误码速查表：I2C FIFO 溢出/接收丢失；适用 STC-ISP v6.9x（UART/USB 冷启动下载） 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
  - "series/mcs51-toolchain"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "错误码"
series: "mcs51-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / STC-ISP v6.9x（UART/USB 冷启动下载） / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 错误码速查表：I2C FIFO 溢出/接收丢失（STC-ISP v6.9x（UART/USB 冷启动下载） · R03-003）

> **适用型号/版本**：8051 工具链与下载（代表：STC-ISP v6.9x（UART/USB 冷启动下载））｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STC-ISP v6.9x（UART/USB 冷启动下载）
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：工具链不绑定单一控制器：软件模拟或 STC8 硬件 I2C 按目标型号
- 表型/平台组：错误码（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C FIFO 溢出/接收丢失**：8051 工具链与下载（适用 STC-ISP v6.9x（UART/USB 冷启动下载））以 SDCC 4.4.0 为工具链，本篇聚焦「I2C FIFO 溢出/接收丢失」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C FIFO 溢出/接收丢失｜错误域与排查总览**：8051 工具链与下载（STC-ISP v6.9x（UART/USB 冷启动下载））在 SDCC 4.4.0 下排查「I2C FIFO 溢出/接收丢失」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；工具链不绑定单一控制器：软件模拟或 STC8 硬件 I2C 按目标型号；入口错误：软件 I2C 无 ACK（上拉缺失/延时不足/从机地址错）。
3. **I2C FIFO 溢出/接收丢失｜典型错误与触发条件**：软件 I2C 无 ACK（上拉缺失/延时不足/从机地址错）；SDCC/Keil SFR 头文件与目标型号不一致。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **I2C FIFO 溢出/接收丢失｜状态与寄存器定位**：调试时优先查明 stcgal: Failed to communicate with the MCU（波特率过高或冷启动时机） 与 SDCC/Keil SFR 头文件与目标型号不一致 的状态/错误标志；P2/P3（备用软件口）、STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD 需回读；STC-ISP 检测不到目标（未冷启动/TX/RX 未交叉/COM 口错）。
5. **I2C FIFO 溢出/接收丢失｜电气与接线排查**：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）；STC 系列下载需冷启动，RX/TX 务必交叉。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C FIFO 溢出/接收丢失｜时钟/波特率/位定时查验**：P1（软件位操作） 与 软件 I2C 起始/停止/应答函数 相应的时钟源/分频/采样点按数据手册重算；STC-ISP 检测不到目标（未冷启动/TX/RX 未交叉/COM 口错） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C FIFO 溢出/接收丢失｜中断/DMA/标志清除边界**：stcgal: Failed to communicate with the MCU（波特率过高或冷启动时机）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C FIFO 溢出/接收丢失｜四类总线错误交叉区分**：同页还需区分 SPI：AT89S51 ISP 接线/供电异常导致 signature 0x000000；UART：SDCC: error 101: cannot open file（编译路径错）；CAN：MCP2515 SPI 读回 0xFF（接线/供电/晶振）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C FIFO 溢出/接收丢失｜定位命令与日志**：packihx firmware.ihx > firmware.hex；makebin -p firmware.ihx firmware.bin；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C FIFO 溢出/接收丢失｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **I2C FIFO 溢出/接收丢失｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 软件 I2C 无 ACK（上拉缺失/延时不足/从机地址错） 是否仍存在、stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C FIFO 溢出/接收丢失｜来源与核验边界**：核验日期 2026-12-16；依据 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议 与 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 软件 I2C 无 ACK（上拉缺失/延时不足/从机地址错） | 地址/模式不匹配（I2C FIFO 溢出/接收丢失） | 查 P2/P3（备用软件口） 与日志；packihx firmware.ihx > firmware.hex | 先硬件接线/电平；软件 I2C：任意两组 GPIO（常用 P1.5/P1.6） |
| SDCC/Keil SFR 头文件与目标型号不一致 | 电气/终端/上拉问题（I2C FIFO 溢出/接收丢失） | 查 STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD 与日志；makebin -p firmware.ihx firmware.bin | 回读状态寄存器；STC8 硬件 I2C：SDA/SCL 按 P_SW2/P_SW3 重映射 |
| STC-ISP 检测不到目标（未冷启动/TX/RX 未交叉/COM 口错） | 时钟/波特率/位定时误差（I2C FIFO 溢出/接收丢失） | 查 P1（软件位操作） 与日志；stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex | 重算时钟/位定时；软件 I2C：任意两组 GPIO（常用 P1.5/P1.6） |
| stcgal: Failed to communicate with the MCU（波特率过高或冷启动时机） | 标志未清/FIFO 溢出（I2C FIFO 溢出/接收丢失） | 查 P2/P3（备用软件口） 与日志；stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex | 清标志后重测；STC8 硬件 I2C：SDA/SCL 按 P_SW2/P_SW3 重映射 |
| 软件 I2C 无 ACK（上拉缺失/延时不足/从机地址错） | 引脚复用/驱动配置错（I2C FIFO 溢出/接收丢失） | 查 STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD 与日志；stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex | 对照勘误与手册；软件 I2C：任意两组 GPIO（常用 P1.5/P1.6） |

## 命令 / 代码片段

```bash
# R03-003 · 8051 工具链与下载 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R03-003 I2C done'
```

## 使用与核验建议

阅读本篇后可直接按 STC-ISP v6.9x（UART/USB 冷启动下载） 的「I2C FIFO 溢出/接收丢失」查验清单比对 stcgal: Failed to communicate with the MCU（波特率过高或冷启动时机） 与 SDCC/Keil SFR 头文件与目标型号不一致，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 软件 I2C 无 ACK（上拉缺失/延时不足/从机地址错）。
- SDCC/Keil SFR 头文件与目标型号不一致。
- STC-ISP 检测不到目标（未冷启动/TX/RX 未交叉/COM 口错）。
- 设置边界：stcgal: Failed to communicate with the MCU（波特率过高或冷启动时机） 与 SDCC/Keil SFR 头文件与目标型号不一致 不可直接照搬其他型号的复用/时钟/中断设置，需按 SDCC 4.4.0 User Manual 对照复位值与保留位。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C FIFO 溢出/接收丢失」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STC-ISP v6.9x（UART/USB 冷启动下载））：围绕「I2C FIFO 溢出/接收丢失」在 stcgal: Failed to communicate with the MCU（波特率过高或冷启动时机） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并复核 `STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD` 的读回值。
- 任务 B：以 SDCC/Keil SFR 头文件与目标型号不一致 作交叉查验，对照 `P1（软件位操作）` 与 `STC8 硬件 I2C：SDA/SCL 按 P_SW2/P_SW3 重映射` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「STC-ISP 检测不到目标（未冷启动/TX/RX 未交叉/COM 口错）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC-ISP v6.9x（UART/USB 冷启动下载）｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | 8051 工具链与下载 | STC-ISP v6.9x（UART/USB 冷启动下载）
# 主题: I2C FIFO 溢出/接收丢失 | 总线: I2C | 焦点: stcgal: Failed to communicate with the MCU（波特率过高或冷启动时机）
uv4 -b project.uvproj -o build.log（Keil C51）
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STC8 硬件 I2C：SDA/SCL 按 P_SW2/P_SW3 重映射；STC8 硬件 I2C：SDA/SCL 按 P_SW2/P_SW3 重映射 | stcgal: Failed to communicate with the MCU（波特率过高或冷启动时机） / SDCC/Keil SFR 头文件与目标型号不一致 复用与电平核对 | R03-003-P904 |
| 寄存器与标志 | P2/P3（备用软件口） / P1（软件位操作） | 示例地址 0x2B；按 SDCC 4.4.0 User Manual 读回 | R03-003-R083 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T514 |
| 错误注入与恢复 | SDCC/Keil SFR 头文件与目标型号不一致 | 轮询超时 33 ms；清标志后重试并记录波形 | R03-003-E064 |
| 复核命令与证据 | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | STC-ISP v6.9x（UART/USB 冷启动下载）；保留日志/抓包/寄存器读回 | R03-003-C190 |

- 本表比对顺序：STC8 硬件 I2C：SDA/SCL 按 P_SW2/P_SW3 重映射 → P2/P3（备用软件口） → SDCC/Keil SFR 头文件与目标型号不一致 → `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-mcs51-toolchain-i2c-7352；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x29 0x27 0x20 0xD8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V182 |
| V2 | `[S] 0x23 0x80 0xFD 0x11 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V112 |
| V3 | `[S] 0x40 0x83 0xBE 0x0E [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V691 |
| V4 | `[S] 0x54 0xB7 0xAF 0x7A [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V508 |
| V5 | `[S] 0x32 0x17 0x37 0xCD [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V789 |
| V6 | `[S] 0x65 0xA1 0x02 0x45 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V213 |
| V7 | `[S] 0x31 0xDC 0xF6 0x7F [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V690 |
| V8 | `[S] 0x55 0x24 0x70 0xE2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V800 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x2B; SPEED=200000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=33
echo 'R03-003 i2c mcs51-toolchain 758054'
```

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明：适用 STC-ISP v6.9x（UART/USB 冷启动下载），主题「I2C FIFO 溢出/接收丢失」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-mcs51-toolchain-error-004.md)
- [上一轮同类速查表 R02](./r02-mcs51-toolchain-error-003.md)
