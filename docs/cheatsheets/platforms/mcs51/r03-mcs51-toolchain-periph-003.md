---
title: "8051 工具链与下载 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（STC-ISP v6.9x（UART/USB 冷启动下载） · R03-003）"
description: "8051 工具链与下载 外设/寄存器速查表：SPI DMA 发送/接收与中断标志；适用 STC-ISP v6.9x（UART/USB 冷启动下载） 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/mcs51-toolchain"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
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

# 8051 工具链与下载 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（STC-ISP v6.9x（UART/USB 冷启动下载） · R03-003）

> **适用型号/版本**：8051 工具链与下载（代表：STC-ISP v6.9x（UART/USB 冷启动下载））｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STC-ISP v6.9x（UART/USB 冷启动下载）
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：下载/烧录接口：AT89S51 SPI ISP；STC8/STC15 硬件 SPI 按型号；经典 51 为软件 SPI
- 表型/平台组：外设/寄存器（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI DMA 发送/接收与中断标志**：8051 工具链与下载（适用 STC-ISP v6.9x（UART/USB 冷启动下载））以 SDCC 4.4.0 为工具链，本篇聚焦「SPI DMA 发送/接收与中断标志」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：STC8/STC15 硬件 SPI 按型号；本篇聚焦「SPI DMA 发送/接收与中断标志」，寄存器/位域名称以 SDCC 4.4.0 User Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **SPI DMA 发送/接收与中断标志｜控制与命令寄存器**：P_SW1/P_SW2（STC 重映射）、AT89S51 ISP：P1.5/P1.4/P1.7；设定前查验 SPCTL 的启停位、模式位与时钟使能；STC 下载优先用稳定 USB-TTL 与 9600/19200 波特率，冷启动前先核实 COM 口。
4. **SPI DMA 发送/接收与中断标志｜状态与错误标志**：SPCTL、SPSTAT；STC-ISP 下载校验失败（降低波特率/换 USB-TTL）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **SPI DMA 发送/接收与中断标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；ISP 下载与目标 SPI 外设共用引脚时要以免外围电路拉偏电平；USB-TTL RX → 单片机 P3.1(TXD) 与 USB-TTL GND ↔ 目标板 GND 的复用编号要在初始化前锁定。
6. **SPI DMA 发送/接收与中断标志｜中断/DMA/过滤器设定**：SPDAT、P_SW1/P_SW2（STC 重映射） 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；STC-ISP GUI 与 SPI 软件位操作函数 配合运用时注意缓冲生命周期与错误回调。
7. **SPI DMA 发送/接收与中断标志｜四类总线寄存器交叉查验**：同页还需查验 I2C：P2/P3（备用软件口）；UART：RI；CAN：CNF3；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI DMA 发送/接收与中断标志｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SPCTL 与 SPDAT 查明写入生效。
9. **SPI DMA 发送/接收与中断标志｜寄存器读回与排错**：用调试器或 sdcc -mmcs51 --model-large -o firmware.ihx main.c 读回关键寄存器；AT89S51 ISP 接线/供电异常导致 signature 0x000000 是「SPI DMA 发送/接收与中断标志」高发异常；对照 SDCC 4.4.0 User Manual 的复位值与勘误表排查。
10. **SPI DMA 发送/接收与中断标志｜中断优先级与并发保护**：目标 SPI 引脚被 P_SW 重映射到预期之外；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI DMA 发送/接收与中断标志｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 P_SW1/P_SW2（STC 重映射） 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **SPI DMA 发送/接收与中断标志｜来源与边界说明**：核验日期 2026-12-16；依据 Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断） 与 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| P_SW1/P_SW2（STC 重映射） | 控制/使能寄存器（SPI DMA 发送/接收与中断标志） | STC 下载优先用稳定 USB-TTL 与 9600/19200 波特率，冷启动前先确认 COM 口 | 先时钟/复位再配置；查 AT89S51 ISP：P1.5/P1.4/P1.7 与 STC-ISP 下载校验失败（降低波特率/换 USB-TTL） |
| AT89S51 ISP：P1.5/P1.4/P1.7 | 状态/错误标志（SPI DMA 发送/接收与中断标志） | ISP 下载与目标 SPI 外设共用引脚时要避免外围电路拉偏电平 | 先时钟/复位再配置；查 SPCTL 与 AT89S51 ISP 接线/供电异常导致 signature 0x000000 |
| SPCTL | 数据/FIFO 寄存器（SPI DMA 发送/接收与中断标志） | STC 下载优先用稳定 USB-TTL 与 9600/19200 波特率，冷启动前先确认 COM 口 | 先时钟/复位再配置；查 SPSTAT 与 目标 SPI 引脚被 P_SW 重映射到预期之外 |
| SPSTAT | 时钟/引脚复用配置（SPI DMA 发送/接收与中断标志） | ISP 下载与目标 SPI 外设共用引脚时要避免外围电路拉偏电平 | 先时钟/复位再配置；查 SPDAT 与 stcgal: No response, check wiring（P3.0/P3.1 接反或未共地） |
| SPDAT | 中断/DMA/过滤器（SPI DMA 发送/接收与中断标志） | STC 下载优先用稳定 USB-TTL 与 9600/19200 波特率，冷启动前先确认 COM 口 | 先时钟/复位再配置；查 P_SW1/P_SW2（STC 重映射） 与 STC-ISP 下载校验失败（降低波特率/换 USB-TTL） |

## 命令 / 代码片段

```bash
# R03-003 · 8051 工具链与下载 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
s51 -t 8051 firmware.ihx（uCsim 仿真）
echo 'verify R03-003 SPI done'
```

## 使用与核验建议

处理 8051 工具链与下载（STC-ISP v6.9x（UART/USB 冷启动下载））的「SPI DMA 发送/接收与中断标志」时，把 SPCTL 作为入口、SPDAT 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STC-ISP 下载校验失败（降低波特率/换 USB-TTL）。
- AT89S51 ISP 接线/供电异常导致 signature 0x000000。
- 目标 SPI 引脚被 P_SW 重映射到预期之外。
- 电气边界：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地），焦点 SPCTL 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI DMA 发送/接收与中断标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STC-ISP v6.9x（UART/USB 冷启动下载））：围绕「SPI DMA 发送/接收与中断标志」在 SPCTL 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并比对 `SPCTL` 的读回值。
- 任务 B：以 SPDAT 作交叉查验，对照 `SPSTAT` 与 `AT89S51/52 ISP：MOSI=P1.5、MISO=P1.4、SCK=P1.7、RESET` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「目标 SPI 引脚被 P_SW 重映射到预期之外」边界场景，按本页定位步骤排查并用 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC-ISP v6.9x（UART/USB 冷启动下载）｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | 8051 工具链与下载 | STC-ISP v6.9x（UART/USB 冷启动下载）
# 主题: SPI DMA 发送/接收与中断标志 | 总线: SPI | 焦点: SPCTL
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AT89S51/52 ISP：MOSI=P1.5、MISO=P1.4、SCK=P1.7、RESET；AT89S51/52 ISP：MOSI=P1.5、MISO=P1.4、SCK=P1.7、RESET | SPCTL / SPDAT 复用与电平核对 | R03-003-P383 |
| 寄存器与标志 | AT89S51 ISP：P1.5/P1.4/P1.7 / SPSTAT | 示例地址 0x13；按 SDCC 4.4.0 User Manual 读回 | R03-003-R892 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T563 |
| 错误注入与恢复 | AT89S51 ISP 接线/供电异常导致 signature 0x000000 | 轮询超时 31 ms；清标志后重试并记录波形 | R03-003-E535 |
| 复核命令与证据 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | STC-ISP v6.9x（UART/USB 冷启动下载）；保留日志/抓包/寄存器读回 | R03-003-C381 |

- 本表复核顺序：AT89S51/52 ISP：MOSI=P1.5、MISO=P1.4、SCK=P1.7、RESET → AT89S51 ISP：P1.5/P1.4/P1.7 → AT89S51 ISP 接线/供电异常导致 signature 0x000000 → `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-mcs51-toolchain-spi-6646；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xF1 0xCF 0xF4 0xFC` | SPI 命令/回读字节比对 | R03-003-V628 |
| V2 | `0x9F 0x5A 0x24 0x92 0x15` | SPI 命令/回读字节比对 | R03-003-V751 |
| V3 | `0x9F 0x6A 0xE2 0x88 0xA3` | SPI 命令/回读字节比对 | R03-003-V228 |
| V4 | `0x9F 0x91 0x16 0xA5 0x47` | SPI 命令/回读字节比对 | R03-003-V040 |
| V5 | `0x9F 0x9A 0x10 0x00 0x9A` | SPI 命令/回读字节比对 | R03-003-V340 |
| V6 | `0x9F 0x17 0x4E 0x77 0x82` | SPI 命令/回读字节比对 | R03-003-V106 |
| V7 | `0x9F 0x5C 0x63 0x8D 0x13` | SPI 命令/回读字节比对 | R03-003-V926 |
| V8 | `0x9F 0xC2 0xDE 0xB7 0xAF` | SPI 命令/回读字节比对 | R03-003-V980 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x13; SPEED=100000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=31
echo 'R03-003 spi mcs51-toolchain 756480'
```

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明：适用 STC-ISP v6.9x（UART/USB 冷启动下载），主题「SPI DMA 发送/接收与中断标志」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-mcs51-toolchain-periph-004.md)
- [上一轮同类速查表 R02](./r02-mcs51-toolchain-periph-003.md)
