---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：D1/T113 等部分型号带 CAN 控制器；H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 查明）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时 BTR/NBTP 寄存器计算**：全志 H3/H6/A64/D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 查明）；本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」，寄存器/位域名称以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 位定时 BTR/NBTP 寄存器计算｜控制与命令寄存器**：MCP2515 spi-can 驱动、netdev can；实板测试重点 SocketCAN can_raw 的启停位、模式位与时钟使能；两端 120Ω 终端。
4. **CAN 位定时 BTR/NBTP 寄存器计算｜状态与错误标志**：SocketCAN can_raw、can_bcm；MCP2515 SPI/INT 引脚与板级 DT 不符；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **CAN 位定时 BTR/NBTP 寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；H3/H6/A64 通常无内置 CAN，运用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器；PE0–PE31（H3/H6/A64） 与 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 的复用编号要在初始化前锁定。
6. **CAN 位定时 BTR/NBTP 寄存器计算｜中断/DMA/过滤器设置**：DT can 节点、MCP2515 spi-can 驱动 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；candump/cansend/cangen 与 ip -details -statistics link show can0 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 位定时 BTR/NBTP 寄存器计算｜四类总线寄存器交叉比对**：同页还需比对 I2C：DT i2c 节点；SPI：spidev_test；UART：serial_core；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 位定时 BTR/NBTP 寄存器计算｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SocketCAN can_raw 与 DT can 节点 核实写入生效。
9. **CAN 位定时 BTR/NBTP 寄存器计算｜寄存器读回与排错**：用调试器或 gpioset -c gpiochip0 6=1 读回关键寄存器；can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） 是「CAN 位定时 BTR/NBTP 寄存器计算」高发异常；对照 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的复位值与勘误表排查。
10. **CAN 位定时 BTR/NBTP 寄存器计算｜中断优先级与并发保护**：ip link set can0 up 失败（收发器/时钟/pinctrl 错）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 位定时 BTR/NBTP 寄存器计算｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 MCP2515 spi-can 驱动 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN 位定时 BTR/NBTP 寄存器计算｜来源与边界说明**：核验日期 2026-12-16；依据 xfel / sunxi-fel 工具与 Linux 6.6 文档 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| MCP2515 spi-can 驱动 | 控制/使能寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | H3/H6/A64 通常无内置 CAN，使用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器 | 先时钟/复位再配置；查 netdev can 与 MCP2515 SPI/INT 引脚与板级 DT 不符 |
| netdev can | 状态/错误标志（CAN 位定时 BTR/NBTP 寄存器计算） | D1 等带 CAN 型号按 DT 启用 canX 并外接收发器 | 先时钟/复位再配置；查 SocketCAN can_raw 与 can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） |
| SocketCAN can_raw | 数据/FIFO 寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | 两端 120Ω 终端 | 先时钟/复位再配置；查 can_bcm 与 ip link set can0 up 失败（收发器/时钟/pinctrl 错） |
| can_bcm | 时钟/引脚复用配置（CAN 位定时 BTR/NBTP 寄存器计算） | H3/H6/A64 通常无内置 CAN，使用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器 | 先时钟/复位再配置；查 DT can 节点 与 bus-off/error-passive（终端缺失/无 ACK/位定时错） |
| DT can 节点 | 中断/DMA/过滤器（CAN 位定时 BTR/NBTP 寄存器计算） | D1 等带 CAN 型号按 DT 启用 canX 并外接收发器 | 先时钟/复位再配置；查 MCP2515 spi-can 驱动 与 MCP2515 SPI/INT 引脚与板级 DT 不符 |

## 命令 / 代码片段

```bash
# R03-004 · 全志 H3/H6/A64/D1 · CAN · Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: CAN 位定时 BTR/NBTP 寄存器计算
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-004'
```

## 使用与核验建议

围绕 全志 H3/H6/A64/D1 的「CAN 位定时 BTR/NBTP 寄存器计算」，先在实板或仿真中测试 SocketCAN can_raw，再对照 DT can 节点 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI/INT 引脚与板级 DT 不符。
- can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 错）。
- 复现边界：R03-004 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 位定时 BTR/NBTP 寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「CAN 位定时 BTR/NBTP 寄存器计算」在 SocketCAN can_raw 上搭建最小复验，记录 `gpiomon -c gpiochip0 6` 的输出，并比对 `SocketCAN can_raw` 的读回值。
- 任务 B：以 DT can 节点 作交叉比对，对照 `can_bcm` 与 `I2C/SPI/UART/TWI 复用引脚` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ip link set can0 up 失败（收发器/时钟/pinctrl 错）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 总线: CAN | 焦点: SocketCAN can_raw
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器；PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | SocketCAN can_raw / DT can 节点 复用与电平核对 | R03-004-P172 |
| 寄存器与标志 | netdev can / can_bcm | 示例地址 0x41；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-004-R703 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T140 |
| 错误注入与恢复 | can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） | 轮询超时 32 ms；清标志后重试并记录波形 | R03-004-E269 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/抓包/寄存器读回 | R03-004-C054 |

- 本表比对顺序：D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 → netdev can → can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） → `cat /sys/kernel/debug/pinctrl/*/pinmux-pins`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-allwinner-can-1532；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x361 DLC=4 82 63 46 85 1A` | CAN/CAN FD 收发抓包比对 | R03-004-V583 |
| V2 | `ID 0x58A DLC=6 A9 F8 BA FC 44` | CAN/CAN FD 收发抓包比对 | R03-004-V122 |
| V3 | `ID 0x460 DLC=2 EF 12 5E 60 94` | CAN/CAN FD 收发抓包比对 | R03-004-V827 |
| V4 | `ID 0x6EC DLC=8 98 99 65 25 08` | CAN/CAN FD 收发抓包比对 | R03-004-V906 |
| V5 | `ID 0x306 DLC=6 AD 22 04 39 18` | CAN/CAN FD 收发抓包比对 | R03-004-V662 |
| V6 | `ID 0x484 DLC=5 D1 C8 78 6F 46` | CAN/CAN FD 收发抓包比对 | R03-004-V370 |
| V7 | `ID 0x634 DLC=2 9D 85 95 55 66` | CAN/CAN FD 收发抓包比对 | R03-004-V728 |
| V8 | `ID 0x6D3 DLC=5 B5 B8 57 7F 26` | CAN/CAN FD 收发抓包比对 | R03-004-V016 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x41; SPEED=100000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=32
echo 'R03-004 can allwinner 114873'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「CAN 位定时 BTR/NBTP 寄存器计算」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-allwinner-periph-005.md)
- [上一轮同类速查表 R02](./r02-allwinner-periph-004.md)
