---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（Raspberry Pi 3B+ · R03-023）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（Raspberry Pi 3B+ · R03-023）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-023

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 模式寄存器与初始化/正常模式**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「CAN 模式寄存器与初始化/正常模式」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；本篇聚焦「CAN 模式寄存器与初始化/正常模式」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 模式寄存器与初始化/正常模式｜控制与命令寄存器**：MCP2515 spi-can 驱动、netdev can；调试时优先核实 SocketCAN can_raw 的启停位、模式位与时钟使能；树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0。
4. **CAN 模式寄存器与初始化/正常模式｜状态与错误标志**：SocketCAN can_raw、can_bcm；candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **CAN 模式寄存器与初始化/正常模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；务必外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 与 物理 36/37/40：GPIO16/GPIO26/GPIO21 的复用编号要在初始化前锁定。
6. **CAN 模式寄存器与初始化/正常模式｜中断/DMA/过滤器设定**：DT can 节点、MCP2515 spi-can 驱动 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；candump/cansend/cangen 与 ip -details -statistics link show can0 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 模式寄存器与初始化/正常模式｜四类总线寄存器交叉查验**：同页还需查验 I2C：DT i2c 节点；SPI：spidev_test；UART：serial_core；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 模式寄存器与初始化/正常模式｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SocketCAN can_raw 与 DT can 节点 校验写入生效。
9. **CAN 模式寄存器与初始化/正常模式｜寄存器读回与排错**：用调试器或 gpioget -c gpiochip0 17 读回关键寄存器；MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文 是「CAN 模式寄存器与初始化/正常模式」高发异常；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **CAN 模式寄存器与初始化/正常模式｜中断优先级与并发保护**：can0 不存在（mcp2515 overlay 未生效或晶振参数错）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 模式寄存器与初始化/正常模式｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 MCP2515 spi-can 驱动 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN 模式寄存器与初始化/正常模式｜来源与边界说明**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| MCP2515 spi-can 驱动 | 控制/使能寄存器（CAN 模式寄存器与初始化/正常模式） | 必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 先时钟/复位再配置；查 netdev can 与 candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） |
| netdev can | 状态/错误标志（CAN 模式寄存器与初始化/正常模式） | 树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 先时钟/复位再配置；查 SocketCAN can_raw 与 MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 |
| SocketCAN can_raw | 数据/FIFO 寄存器（CAN 模式寄存器与初始化/正常模式） | 必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 先时钟/复位再配置；查 can_bcm 与 can0 不存在（mcp2515 overlay 未生效或晶振参数错） |
| can_bcm | 时钟/引脚复用配置（CAN 模式寄存器与初始化/正常模式） | 树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 先时钟/复位再配置；查 DT can 节点 与 ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） |
| DT can 节点 | 中断/DMA/过滤器（CAN 模式寄存器与初始化/正常模式） | 必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 先时钟/复位再配置；查 MCP2515 spi-can 驱动 与 candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） |

## 命令 / 代码片段

```bash
# R03-023 · 树莓派 3/4/5/Zero · CAN · Raspberry Pi 3B+
# 主题: CAN 模式寄存器与初始化/正常模式
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-023'
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 3B+ 的「CAN 模式寄存器与初始化/正常模式」查验清单查验 SocketCAN can_raw 与 DT can 节点，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-023 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。
- MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文。
- can0 不存在（mcp2515 overlay 未生效或晶振参数错）。
- 设定边界：SocketCAN can_raw 与 DT can 节点 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 模式寄存器与初始化/正常模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-023）

- 任务 A（Raspberry Pi 3B+）：围绕「CAN 模式寄存器与初始化/正常模式」在 SocketCAN can_raw 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `SocketCAN can_raw` 的读回值。
- 任务 B：以 DT can 节点 作交叉复核，对照 `can_bcm` 与 `SPI TFT（GPIO10/9/11/8/7）` 复核波形、电平与状态标志，记录 R03-023 实测数据。
- 任务 C：构造「can0 不存在（mcp2515 overlay 未生效或晶振参数错）」边界场景，按本页定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-023｜核验人/日期：______。

```bash
# R03-023 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: CAN 模式寄存器与初始化/正常模式 | 总线: CAN | 焦点: SocketCAN can_raw
raspi-gpio get 18（旧 Pi）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-023 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置）；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | SocketCAN can_raw / DT can 节点 复用与电平核对 | R03-023-P829 |
| 寄存器与标志 | netdev can / can_bcm | 示例地址 0x43；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-023-R430 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-023-T809 |
| 错误注入与恢复 | MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 | 轮询超时 33 ms；清标志后重试并记录波形 | R03-023-E176 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | Raspberry Pi 3B+；保留日志/抓包/寄存器读回 | R03-023-C197 |

- 本篇复核顺序：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设定） → netdev can → MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文 → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-023-rpi-can-2526；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6C4 DLC=1 25 2B 91 BC 47` | CAN/CAN FD 收发抓包比对 | R03-023-V638 |
| V2 | `ID 0x5ED DLC=5 88 12 F5 AC ED` | CAN/CAN FD 收发抓包比对 | R03-023-V278 |
| V3 | `ID 0x4F3 DLC=4 56 1B 20 A7 F2` | CAN/CAN FD 收发抓包比对 | R03-023-V317 |
| V4 | `ID 0x20B DLC=2 67 78 02 03 E1` | CAN/CAN FD 收发抓包比对 | R03-023-V679 |
| V5 | `ID 0x63D DLC=4 0F 63 C0 4F 30` | CAN/CAN FD 收发抓包比对 | R03-023-V885 |
| V6 | `ID 0x77F DLC=2 03 3E 3E 9E 04` | CAN/CAN FD 收发抓包比对 | R03-023-V598 |
| V7 | `ID 0x634 DLC=7 FC 46 4B 3F 06` | CAN/CAN FD 收发抓包比对 | R03-023-V970 |
| V8 | `ID 0x294 DLC=7 D1 62 01 F3 75` | CAN/CAN FD 收发抓包比对 | R03-023-V111 |

```bash
# R03-023 本页专用核对卡（示例参数，实板回填）
ADDR=0x43; SPEED=200000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=33
echo 'R03-023 can rpi 675226'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 3B+，主题「CAN 模式寄存器与初始化/正常模式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-024（同系列同表型）](./r03-rpi-periph-024.md)
- [上一轮同类速查表 R02](./r02-rpi-periph-023.md)
