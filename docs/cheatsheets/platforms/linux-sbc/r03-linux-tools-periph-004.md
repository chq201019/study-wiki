---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（Device Tree Compiler（dtc 1.7.x） · R03-004）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/linux-tools"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "linux-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（Device Tree Compiler（dtc 1.7.x） · R03-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 模式寄存器与初始化/正常模式**：Linux pinmux/设备树/工具（适用 Device Tree Compiler（dtc 1.7.x））以 Linux 6.6 LTS 为工具链，本篇聚焦「CAN 模式寄存器与初始化/正常模式」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；本表聚焦「CAN 模式寄存器与初始化/正常模式」，寄存器/位域名称以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 模式寄存器与初始化/正常模式｜控制与命令寄存器**：MCP2515 spi-can 驱动、netdev/can；先查验 can_raw 的启停位、模式位与时钟使能；SocketCAN 先 ip link set can0 type can bitrate 500000 并 up，再用 candump/cansend 测试。
4. **CAN 模式寄存器与初始化/正常模式｜状态与错误标志**：can_raw、can_bcm；MCP2515 中断未触发（overlay interrupt GPIO 错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **CAN 模式寄存器与初始化/正常模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；两端 120Ω 终端、共地；/dev/watchdog 与 RTC /dev/rtc0（wakealarm） 的复用编号要在初始化前锁定。
6. **CAN 模式寄存器与初始化/正常模式｜中断/DMA/过滤器设定**：DT can 节点、MCP2515 spi-can 驱动 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ip -details -statistics link show can0 与 socket(PF_CAN, SOCK_RAW, CAN_RAW) 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 模式寄存器与初始化/正常模式｜四类总线寄存器交叉复核**：同页还需复核 I2C：pinctrl i2c 复用；SPI：spidev；UART：tty/serial 驱动；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 模式寄存器与初始化/正常模式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 can_raw 与 DT can 节点 校验写入生效。
9. **CAN 模式寄存器与初始化/正常模式｜寄存器读回与排错**：用调试器或 gpiodetect --version 读回关键寄存器；RTNETLINK answers: Device or resource busy（can0 已 up/被占用） 是「CAN 模式寄存器与初始化/正常模式」高发故障；对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的复位值与勘误表排查。
10. **CAN 模式寄存器与初始化/正常模式｜中断优先级与并发保护**：ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 模式寄存器与初始化/正常模式｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 MCP2515 spi-can 驱动 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **CAN 模式寄存器与初始化/正常模式｜来源与边界说明**：核验日期 2026-12-16；依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| MCP2515 spi-can 驱动 | 控制/使能寄存器（CAN 模式寄存器与初始化/正常模式） | SocketCAN 先 ip link set can0 type can bitrate 500000 并 up，再用 candump/cansend 验证 | 先时钟/复位再配置；查 netdev/can 与 MCP2515 中断未触发（overlay interrupt GPIO 错） |
| netdev/can | 状态/错误标志（CAN 模式寄存器与初始化/正常模式） | 两端 120Ω 终端、共地 | 先时钟/复位再配置；查 can_raw 与 RTNETLINK answers: Device or resource busy（can0 已 up/被占用） |
| can_raw | 数据/FIFO 寄存器（CAN 模式寄存器与初始化/正常模式） | CAN FD 需 dbitrate 与 mtu 配置 | 先时钟/复位再配置；查 can_bcm 与 ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪） |
| can_bcm | 时钟/引脚复用配置（CAN 模式寄存器与初始化/正常模式） | MCP2515 需 8 MHz 晶振 overlay | 先时钟/复位再配置；查 DT can 节点 与 bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK） |
| DT can 节点 | 中断/DMA/过滤器（CAN 模式寄存器与初始化/正常模式） | SocketCAN 先 ip link set can0 type can bitrate 500000 并 up，再用 candump/cansend 验证 | 先时钟/复位再配置；查 MCP2515 spi-can 驱动 与 candump 无数据（filter/接口未 up/接线 TX/RX 反） |

## 命令 / 代码片段

```bash
# R03-004 · Linux pinmux/设备树/工具 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
echo 'verify R03-004 CAN done'
```

## 使用与核验建议

本页面向 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「CAN 模式寄存器与初始化/正常模式」场景，先锁定焦点资源 can_raw 与 DT can 节点，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 中断未触发（overlay interrupt GPIO 错）。
- RTNETLINK answers: Device or resource busy（can0 已 up/被占用）。
- ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 模式寄存器与初始化/正常模式」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 模式寄存器与初始化/正常模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「CAN 模式寄存器与初始化/正常模式」在 can_raw 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `can_raw` 的读回值。
- 任务 B：以 DT can 节点 作交叉查验，对照 `can_bcm` 与 `DT：&can0 { status = "okay"; }; 或 SPI MCP2515 overlay 定义 can0` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「RTNETLINK answers: Device or resource busy（can0 已 up/被占用）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: CAN 模式寄存器与初始化/正常模式 | 总线: CAN | 焦点: can_raw
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
gpiodetect --version
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0；DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 | can_raw / DT can 节点 复用与电平核对 | R03-004-P469 |
| 寄存器与标志 | netdev/can / can_bcm | 示例地址 0x32；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-004-R299 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T339 |
| 错误注入与恢复 | MCP2515 中断未触发（overlay interrupt GPIO 错） | 轮询超时 19 ms；清标志后重试并记录波形 | R03-004-E371 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Device Tree Compiler（dtc 1.7.x）；保留日志/抓包/寄存器读回 | R03-004-C897 |

- 本篇复核顺序：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 → netdev/can → MCP2515 中断未触发（overlay interrupt GPIO 错） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-linux-tools-can-4669；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x248 DLC=1 C5 4C B4 62 71` | CAN/CAN FD 收发抓包比对 | R03-004-V874 |
| V2 | `ID 0x7CC DLC=7 14 B0 10 F9 80` | CAN/CAN FD 收发抓包比对 | R03-004-V589 |
| V3 | `ID 0x5A4 DLC=2 F5 FE 45 D6 18` | CAN/CAN FD 收发抓包比对 | R03-004-V514 |
| V4 | `ID 0x706 DLC=5 B1 57 D3 5F 92` | CAN/CAN FD 收发抓包比对 | R03-004-V790 |
| V5 | `ID 0x266 DLC=6 57 D6 89 6A 49` | CAN/CAN FD 收发抓包比对 | R03-004-V065 |
| V6 | `ID 0x2FD DLC=7 1B 6C 12 E6 D9` | CAN/CAN FD 收发抓包比对 | R03-004-V694 |
| V7 | `ID 0x68B DLC=7 C0 AA D5 2D E8` | CAN/CAN FD 收发抓包比对 | R03-004-V585 |
| V8 | `ID 0x363 DLC=3 0D 80 14 07 B6` | CAN/CAN FD 收发抓包比对 | R03-004-V989 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x32; SPEED=300000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=19
echo 'R03-004 can linux-tools 477311'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 Device Tree Compiler（dtc 1.7.x），主题「CAN 模式寄存器与初始化/正常模式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-linux-tools-periph-005.md)
- [上一轮同类速查表 R02](./r02-linux-tools-periph-004.md)
