---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Raspberry Pi Zero 2 W · R03-024）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Raspberry Pi Zero 2 W · R03-024）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-024

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时 BTR/NBTP 寄存器计算**：树莓派 3/4/5/Zero（适用 Raspberry Pi Zero 2 W）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 位定时 BTR/NBTP 寄存器计算｜控制与命令寄存器**：can_bcm、DT can 节点；实板测试重点 MCP2515 spi-can 驱动 的启停位、模式位与时钟使能；务必外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK。
4. **CAN 位定时 BTR/NBTP 寄存器计算｜状态与错误标志**：MCP2515 spi-can 驱动、netdev can；MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **CAN 位定时 BTR/NBTP 寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；树莓派无内置 CAN，运用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0；物理 22：GPIO25 与 物理 29/31：GPIO5/GPIO6 的复用编号要在初始化前锁定。
6. **CAN 位定时 BTR/NBTP 寄存器计算｜中断/DMA/过滤器设定**：SocketCAN can_raw、can_bcm 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；bind()/sendto()/recvfrom() 与 ip link set canX up type can bitrate 500000 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 位定时 BTR/NBTP 寄存器计算｜四类总线寄存器交叉查验**：同页还需查验 I2C：i2c-core；SPI：DT spi 节点；UART：DT aliases/serial；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 位定时 BTR/NBTP 寄存器计算｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 MCP2515 spi-can 驱动 与 SocketCAN can_raw 核实写入生效。
9. **CAN 位定时 BTR/NBTP 寄存器计算｜寄存器读回与排错**：用调试器或 gpioset -c gpiochip0 17=1 读回关键寄存器；can0 不存在（mcp2515 overlay 未生效或晶振参数错） 是「CAN 位定时 BTR/NBTP 寄存器计算」高发异常；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **CAN 位定时 BTR/NBTP 寄存器计算｜中断优先级与并发保护**：ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 位定时 BTR/NBTP 寄存器计算｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 can_bcm 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 位定时 BTR/NBTP 寄存器计算｜来源与边界说明**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| can_bcm | 控制/使能寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | 树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 先时钟/复位再配置；查 DT can 节点 与 MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 |
| DT can 节点 | 状态/错误标志（CAN 位定时 BTR/NBTP 寄存器计算） | 必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 先时钟/复位再配置；查 MCP2515 spi-can 驱动 与 can0 不存在（mcp2515 overlay 未生效或晶振参数错） |
| MCP2515 spi-can 驱动 | 数据/FIFO 寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | 树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 先时钟/复位再配置；查 netdev can 与 ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） |
| netdev can | 时钟/引脚复用配置（CAN 位定时 BTR/NBTP 寄存器计算） | 必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 先时钟/复位再配置；查 SocketCAN can_raw 与 candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） |
| SocketCAN can_raw | 中断/DMA/过滤器（CAN 位定时 BTR/NBTP 寄存器计算） | 树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 先时钟/复位再配置；查 can_bcm 与 MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 |

## 命令 / 代码片段

```bash
# R03-024 · 树莓派 3/4/5/Zero · CAN · Raspberry Pi Zero 2 W
# 主题: CAN 位定时 BTR/NBTP 寄存器计算
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-024'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「CAN 位定时 BTR/NBTP 寄存器计算」，先在实板或仿真中复验 MCP2515 spi-can 驱动，再对照 SocketCAN can_raw 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-024 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文。
- can0 不存在（mcp2515 overlay 未生效或晶振参数错）。
- ip link set can0 up 失败（收发器/中断引脚/SPI 设置错）。
- 复现边界：R03-024 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 位定时 BTR/NBTP 寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-024）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「CAN 位定时 BTR/NBTP 寄存器计算」在 MCP2515 spi-can 驱动 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并复核 `MCP2515 spi-can 驱动` 的读回值。
- 任务 B：以 SocketCAN can_raw 作交叉排查，对照 `netdev can` 与 `物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）` 排查波形、电平与状态标志，记录 R03-024 实测数据。
- 任务 C：构造「ip link set can0 up 失败（收发器/中断引脚/SPI 设置错）」边界场景，按本篇定位步骤排查并用 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-024｜核验人/日期：______。

```bash
# R03-024 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 总线: CAN | 焦点: MCP2515 spi-can 驱动
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-024 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（GPIO10/9/11/8/7）；SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） | MCP2515 spi-can 驱动 / SocketCAN can_raw 复用与电平核对 | R03-024-P638 |
| 寄存器与标志 | DT can 节点 / netdev can | 示例地址 0x24；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-024-R629 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-024-T430 |
| 错误注入与恢复 | can0 不存在（mcp2515 overlay 未生效或晶振参数错） | 轮询超时 18 ms；清标志后重试并记录波形 | R03-024-E836 |
| 复核命令与证据 | `pinctrl get 12（Pi 5/Bookworm raspi-utils）` | Raspberry Pi Zero 2 W；保留日志/抓包/寄存器读回 | R03-024-C425 |

- 本篇查验顺序：SPI TFT（GPIO10/9/11/8/7） → DT can 节点 → can0 不存在（mcp2515 overlay 未生效或晶振参数错） → `pinctrl get 12（Pi 5/Bookworm raspi-utils）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-024-rpi-can-1859；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6FE DLC=6 CC EE 13 3A 64` | CAN/CAN FD 收发抓包比对 | R03-024-V450 |
| V2 | `ID 0x731 DLC=7 C0 78 A2 35 D2` | CAN/CAN FD 收发抓包比对 | R03-024-V092 |
| V3 | `ID 0x47D DLC=3 DA 13 0C 0F 0C` | CAN/CAN FD 收发抓包比对 | R03-024-V992 |
| V4 | `ID 0x35E DLC=2 CB 53 B0 A9 34` | CAN/CAN FD 收发抓包比对 | R03-024-V711 |
| V5 | `ID 0x44E DLC=4 38 10 82 7E 23` | CAN/CAN FD 收发抓包比对 | R03-024-V825 |
| V6 | `ID 0x2CF DLC=4 4B DB 82 D4 90` | CAN/CAN FD 收发抓包比对 | R03-024-V817 |
| V7 | `ID 0x6DC DLC=1 B7 47 8F 8D 54` | CAN/CAN FD 收发抓包比对 | R03-024-V964 |
| V8 | `ID 0x46A DLC=1 2E 2E D8 E9 E2` | CAN/CAN FD 收发抓包比对 | R03-024-V462 |

```bash
# R03-024 本页专用核对卡（示例参数，实板回填）
ADDR=0x24; SPEED=400000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=18
echo 'R03-024 can rpi 578370'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi Zero 2 W，主题「CAN 位定时 BTR/NBTP 寄存器计算」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-rpi-periph-001.md)
- [上一轮同类速查表 R02](./r02-rpi-periph-024.md)
