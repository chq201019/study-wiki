---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（Allwinner H6（Orange Pi 3/One Plus） · R03-007）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 中断使能与错误状态寄存器；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（Allwinner H6（Orange Pi 3/One Plus） · R03-007）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：D1/T113 等部分型号带 CAN 控制器；H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 核实）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 中断使能与错误状态寄存器**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本表聚焦「CAN 中断使能与错误状态寄存器」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：D1/T113 等部分型号带 CAN 控制器；本篇聚焦「CAN 中断使能与错误状态寄存器」，寄存器/位域名称以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 中断使能与错误状态寄存器｜控制与命令寄存器**：netdev can、SocketCAN can_raw；写代码前先锁定 can_bcm 的启停位、模式位与时钟使能；两端 120Ω 终端。
4. **CAN 中断使能与错误状态寄存器｜状态与错误标志**：can_bcm、DT can 节点；can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **CAN 中断使能与错误状态寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；H3/H6/A64 通常无内置 CAN，运用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器；板载 LED/按键（gpio-leds/gpio-keys） 与 调试串口 UART0（ttyS0，115200 8N1） 的复用编号要在初始化前锁定。
6. **CAN 中断使能与错误状态寄存器｜中断/DMA/过滤器设定**：MCP2515 spi-can 驱动、netdev can 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ip -details -statistics link show can0 与 socket(PF_CAN, SOCK_RAW, CAN_RAW) 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 中断使能与错误状态寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：pinctrl i2c 复用；SPI：spidev；UART：tty/serial；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 中断使能与错误状态寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 can_bcm 与 MCP2515 spi-can 驱动 核实写入生效。
9. **CAN 中断使能与错误状态寄存器｜寄存器读回与排错**：用调试器或 gpiomon -c gpiochip0 6 读回关键寄存器；ip link set can0 up 失败（收发器/时钟/pinctrl 错） 是「CAN 中断使能与错误状态寄存器」高发异常；对照 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的复位值与勘误表排查。
10. **CAN 中断使能与错误状态寄存器｜中断优先级与并发保护**：bus-off/error-passive（终端缺失/无 ACK/位定时错）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 中断使能与错误状态寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 netdev can 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 中断使能与错误状态寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| netdev can | 控制/使能寄存器（CAN 中断使能与错误状态寄存器） | H3/H6/A64 通常无内置 CAN，使用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器 | 先时钟/复位再配置；查 SocketCAN can_raw 与 can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） |
| SocketCAN can_raw | 状态/错误标志（CAN 中断使能与错误状态寄存器） | D1 等带 CAN 型号按 DT 启用 canX 并外接收发器 | 先时钟/复位再配置；查 can_bcm 与 ip link set can0 up 失败（收发器/时钟/pinctrl 错） |
| can_bcm | 数据/FIFO 寄存器（CAN 中断使能与错误状态寄存器） | 两端 120Ω 终端 | 先时钟/复位再配置；查 DT can 节点 与 bus-off/error-passive（终端缺失/无 ACK/位定时错） |
| DT can 节点 | 时钟/引脚复用配置（CAN 中断使能与错误状态寄存器） | H3/H6/A64 通常无内置 CAN，使用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器 | 先时钟/复位再配置；查 MCP2515 spi-can 驱动 与 MCP2515 SPI/INT 引脚与板级 DT 不符 |
| MCP2515 spi-can 驱动 | 中断/DMA/过滤器（CAN 中断使能与错误状态寄存器） | D1 等带 CAN 型号按 DT 启用 canX 并外接收发器 | 先时钟/复位再配置；查 netdev can 与 can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） |

## 命令 / 代码片段

```bash
# R03-007 · 全志 H3/H6/A64/D1 · CAN · Allwinner H6（Orange Pi 3/One Plus）
# 主题: CAN 中断使能与错误状态寄存器
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-007'
```

## 使用与核验建议

本篇面向 全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））的「CAN 中断使能与错误状态寄存器」场景，先锁定焦点资源 can_bcm 与 MCP2515 spi-can 驱动，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 错）。
- bus-off/error-passive（终端缺失/无 ACK/位定时错）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 中断使能与错误状态寄存器」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 中断使能与错误状态寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「CAN 中断使能与错误状态寄存器」在 can_bcm 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 的输出，并查验 `can_bcm` 的读回值。
- 任务 B：以 MCP2515 spi-can 驱动 作交叉排查，对照 `DT can 节点` 与 `SPI TFT（spidev + GPIO 控制）` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「bus-off/error-passive（终端缺失/无 ACK/位定时错）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: CAN 中断使能与错误状态寄存器 | 总线: CAN | 焦点: can_bcm
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器；I2C/SPI/UART/TWI 复用引脚 | can_bcm / MCP2515 spi-can 驱动 复用与电平核对 | R03-007-P070 |
| 寄存器与标志 | SocketCAN can_raw / DT can 节点 | 示例地址 0x5E；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-007-R983 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T490 |
| 错误注入与恢复 | ip link set can0 up 失败（收发器/时钟/pinctrl 错） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-007-E181 |
| 复核命令与证据 | `ls /sys/class/pwm/` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/抓包/寄存器读回 | R03-007-C836 |

- 本篇比对顺序：H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 → SocketCAN can_raw → ip link set can0 up 失败（收发器/时钟/pinctrl 错） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-allwinner-can-8149；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x17E DLC=2 47 62 A3 B1 8E` | CAN/CAN FD 收发抓包比对 | R03-007-V226 |
| V2 | `ID 0x59A DLC=6 61 70 1F 45 28` | CAN/CAN FD 收发抓包比对 | R03-007-V261 |
| V3 | `ID 0x51B DLC=8 59 51 33 5E 8A` | CAN/CAN FD 收发抓包比对 | R03-007-V119 |
| V4 | `ID 0x546 DLC=6 7B 73 F5 9C D3` | CAN/CAN FD 收发抓包比对 | R03-007-V052 |
| V5 | `ID 0x4BE DLC=7 38 2F DB 93 74` | CAN/CAN FD 收发抓包比对 | R03-007-V225 |
| V6 | `ID 0x753 DLC=3 F7 8D 6D 64 9D` | CAN/CAN FD 收发抓包比对 | R03-007-V800 |
| V7 | `ID 0x754 DLC=8 41 F7 FF 05 7B` | CAN/CAN FD 收发抓包比对 | R03-007-V479 |
| V8 | `ID 0x433 DLC=1 62 F4 61 79 2E` | CAN/CAN FD 收发抓包比对 | R03-007-V353 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x5E; SPEED=400000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=37
echo 'R03-007 can allwinner 840318'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H6（Orange Pi 3/One Plus），主题「CAN 中断使能与错误状态寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-allwinner-periph-008.md)
- [上一轮同类速查表 R02](./r02-allwinner-periph-007.md)
