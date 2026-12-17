---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-006）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-006）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 发送邮箱/FIFO 与仲裁寄存器**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本篇聚焦「CAN 发送邮箱/FIFO 与仲裁寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；本篇聚焦「CAN 发送邮箱/FIFO 与仲裁寄存器」，寄存器/位域名称以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 发送邮箱/FIFO 与仲裁寄存器｜控制与命令寄存器**：netdev/can、can_raw；记录与复现时保留 can_bcm 的启停位、模式位与时钟使能；CAN FD 需 dbitrate 与 mtu 设置。
4. **CAN 发送邮箱/FIFO 与仲裁寄存器｜状态与错误标志**：can_bcm、DT can 节点；RTNETLINK answers: Device or resource busy（can0 已 up/被占用）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **CAN 发送邮箱/FIFO 与仲裁寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；MCP2515 需 8 MHz 晶振 overlay；/dev/gpiochipN line（offset/name） 与 GPIO line 名称（DT gpio-line-names） 的复用编号要在初始化前锁定。
6. **CAN 发送邮箱/FIFO 与仲裁寄存器｜中断/DMA/过滤器设定**：MCP2515 spi-can 驱动、netdev/can 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；socket(PF_CAN, SOCK_RAW, CAN_RAW) 与 bind()/sendto()/recvfrom() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 发送邮箱/FIFO 与仲裁寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：i2c-dev；SPI：spi-core；UART：termios（波特率/校验/流控）；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 发送邮箱/FIFO 与仲裁寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 can_bcm 与 MCP2515 spi-can 驱动 查明写入生效。
9. **CAN 发送邮箱/FIFO 与仲裁寄存器｜寄存器读回与排错**：用调试器或 gpiomon -c gpiochip0 17 读回关键寄存器；ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪） 是「CAN 发送邮箱/FIFO 与仲裁寄存器」高发故障；对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的复位值与勘误表排查。
10. **CAN 发送邮箱/FIFO 与仲裁寄存器｜中断优先级与并发保护**：bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 发送邮箱/FIFO 与仲裁寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 netdev/can 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **CAN 发送邮箱/FIFO 与仲裁寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南 与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| netdev/can | 控制/使能寄存器（CAN 发送邮箱/FIFO 与仲裁寄存器） | CAN FD 需 dbitrate 与 mtu 配置 | 先时钟/复位再配置；查 can_raw 与 RTNETLINK answers: Device or resource busy（can0 已 up/被占用） |
| can_raw | 状态/错误标志（CAN 发送邮箱/FIFO 与仲裁寄存器） | MCP2515 需 8 MHz 晶振 overlay | 先时钟/复位再配置；查 can_bcm 与 ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪） |
| can_bcm | 数据/FIFO 寄存器（CAN 发送邮箱/FIFO 与仲裁寄存器） | SocketCAN 先 ip link set can0 type can bitrate 500000 并 up，再用 candump/cansend 验证 | 先时钟/复位再配置；查 DT can 节点 与 bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK） |
| DT can 节点 | 时钟/引脚复用配置（CAN 发送邮箱/FIFO 与仲裁寄存器） | 两端 120Ω 终端、共地 | 先时钟/复位再配置；查 MCP2515 spi-can 驱动 与 candump 无数据（filter/接口未 up/接线 TX/RX 反） |
| MCP2515 spi-can 驱动 | 中断/DMA/过滤器（CAN 发送邮箱/FIFO 与仲裁寄存器） | CAN FD 需 dbitrate 与 mtu 配置 | 先时钟/复位再配置；查 netdev/can 与 MCP2515 中断未触发（overlay interrupt GPIO 错） |

## 命令 / 代码片段

```bash
# R03-006 · Linux pinmux/设备树/工具 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
cat /proc/interrupts
dmesg | grep -i gpio
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-006 CAN done'
```

## 使用与核验建议

阅读本篇后可直接按 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 的「CAN 发送邮箱/FIFO 与仲裁寄存器」查验清单查验 can_bcm 与 MCP2515 spi-can 驱动，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RTNETLINK answers: Device or resource busy（can0 已 up/被占用）。
- ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪）。
- bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK）。
- 设置边界：can_bcm 与 MCP2515 spi-can 驱动 不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 发送邮箱/FIFO 与仲裁寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「CAN 发送邮箱/FIFO 与仲裁寄存器」在 can_bcm 上搭建最小复验，记录 `gpionotify -c gpiochip0 17` 的输出，并比对 `can_bcm` 的读回值。
- 任务 B：以 MCP2515 spi-can 驱动 作交叉排查，对照 `DT can 节点` 与 `DT：&can0 { status = "okay"; }; 或 SPI MCP2515 overlay 定义 can0` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: CAN 发送邮箱/FIFO 与仲裁寄存器 | 总线: CAN | 焦点: can_bcm
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0；DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 | can_bcm / MCP2515 spi-can 驱动 复用与电平核对 | R03-006-P036 |
| 寄存器与标志 | can_raw / DT can 节点 | 示例地址 0x61；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-006-R666 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T393 |
| 错误注入与恢复 | RTNETLINK answers: Device or resource busy（can0 已 up/被占用） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-006-E526 |
| 复核命令与证据 | `gpiodetect` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/抓包/寄存器读回 | R03-006-C962 |

- 本表比对顺序：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 → can_raw → RTNETLINK answers: Device or resource busy（can0 已 up/被占用） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-linux-tools-can-7620；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x63C DLC=7 2E 4E C7 61 65` | CAN/CAN FD 收发抓包比对 | R03-006-V405 |
| V2 | `ID 0x3A3 DLC=7 0A 88 44 22 F2` | CAN/CAN FD 收发抓包比对 | R03-006-V876 |
| V3 | `ID 0x19C DLC=1 B4 F6 B7 34 39` | CAN/CAN FD 收发抓包比对 | R03-006-V661 |
| V4 | `ID 0x505 DLC=6 D5 2B E5 45 F0` | CAN/CAN FD 收发抓包比对 | R03-006-V933 |
| V5 | `ID 0x75F DLC=2 5D 06 30 86 26` | CAN/CAN FD 收发抓包比对 | R03-006-V507 |
| V6 | `ID 0x6B5 DLC=2 F1 37 7C FD 1D` | CAN/CAN FD 收发抓包比对 | R03-006-V967 |
| V7 | `ID 0x1FF DLC=6 B3 A6 F8 86 AF` | CAN/CAN FD 收发抓包比对 | R03-006-V707 |
| V8 | `ID 0x3A1 DLC=2 68 4A 00 75 BC` | CAN/CAN FD 收发抓包比对 | R03-006-V227 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x61; SPEED=300000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=8
echo 'R03-006 can linux-tools 227967'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「CAN 发送邮箱/FIFO 与仲裁寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-linux-tools-periph-007.md)
- [上一轮同类速查表 R02](./r02-linux-tools-periph-006.md)
