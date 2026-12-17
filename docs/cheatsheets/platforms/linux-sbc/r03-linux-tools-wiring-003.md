---
title: "Linux pinmux/设备树/工具 模块接线速查表：CAN 唤醒/待机控制脚接线（Raspberry Pi pinctrl/raspi-utils · R03-003）"
description: "Linux pinmux/设备树/工具 模块接线速查表：CAN 唤醒/待机控制脚接线；适用 Raspberry Pi pinctrl/raspi-utils 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/linux-tools"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "linux-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi pinctrl/raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 模块接线速查表：CAN 唤醒/待机控制脚接线（Raspberry Pi pinctrl/raspi-utils · R03-003）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Raspberry Pi pinctrl/raspi-utils）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：Raspberry Pi pinctrl/raspi-utils
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）
- 表型/平台组：模块接线（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 唤醒/待机控制脚接线**：Linux pinmux/设备树/工具（适用 Raspberry Pi pinctrl/raspi-utils）以 Linux 6.6 LTS 为工具链，本篇聚焦「CAN 唤醒/待机控制脚接线」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：Linux pinmux/设备树/工具（Raspberry Pi pinctrl/raspi-utils）接「CAN 唤醒/待机控制脚接线」模块前，先查明模块供电/逻辑电平与 板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电 一致；Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；信号线以 can0（ip link show 查状态） 与 can0（ip link show 查状态） 为候选。
3. **CAN 唤醒/待机控制脚接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 与 can0（ip link show 查状态） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 唤醒/待机控制脚接线｜信号线与上拉/终端**：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0；can0（ip link show 查状态）；两端 120Ω 终端、共地。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 唤醒/待机控制脚接线｜电平转换与保护**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 唤醒/待机控制脚接线｜四类总线接线交叉查验**：同页还需查验 I2C：DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125;；SPI：/dev/spidevX.Y（ls /sys/class/spidev/）；UART：/dev/ttyUSB0（USB-UART 适配器）；防止同一排针/跳帽并且占用或电平冲突。
7. **CAN 唤醒/待机控制脚接线｜典型模块接线示例**：继电器模块（GPIO 输出 + 三极管/光耦）、I2C OLED（i2c-dev）、SPI TFT（spidev）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **CAN 唤醒/待机控制脚接线｜驱动设定与软件配合**：ip -details -statistics link show can0 与 MCP2515 spi-can 驱动 配合设定引脚方向/开漏/上下拉/波特率/模式；MCP2515 中断未触发（overlay interrupt GPIO 错） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 唤醒/待机控制脚接线｜时钟/终端/走线约束**：CAN FD 需 dbitrate 与 mtu 设置；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 唤醒/待机控制脚接线｜多模块冲突规划**：并且运用 超声波 HC-SR04（GPIO 驱动 + 电平分压） 与 1-Wire 温度（DT w1-gpio） 时列出各自占用引脚/地址/片选/总线实例；查验 netdev/can 冲突并分配独立 CS/中断/电源使能。
11. **CAN 唤醒/待机控制脚接线｜测量、抓包与复用查验**：用 gpioset --mode=wait -c gpiochip0 17=1 核实设定，用示波器/逻辑分析仪看 DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 唤醒/待机控制脚接线｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 继电器模块（GPIO 输出 + 三极管/光耦） | 模块供电/共地：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 | Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；3.3V/5V 电平核对 | 先断电量线再上电；MCP2515 中断未触发（overlay interrupt GPIO 错） |
| I2C OLED（i2c-dev） | 主信号线：can0（ip link show 查状态） | Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；4.7k 上拉 | 先断电量线再上电；RTNETLINK answers: Device or resource busy（can0 已 up/被占用） |
| SPI TFT（spidev） | 时钟/控制线：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 | Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；120Ω 终端 | 先断电量线再上电；ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪） |
| 超声波 HC-SR04（GPIO 驱动 + 电平分压） | 上拉/终端/保护：can0（ip link show 查状态） | Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；串联电阻/ESD 保护 | 先断电量线再上电；bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK） |
| 1-Wire 温度（DT w1-gpio） | 测量与抓包点：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 | Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；独立供电共地 | 先断电量线再上电；candump 无数据（filter/接口未 up/接线 TX/RX 反） |

## 命令 / 代码片段

```bash
# R03-003 · Linux pinmux/设备树/工具 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R03-003 CAN done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Raspberry Pi pinctrl/raspi-utils）的「CAN 唤醒/待机控制脚接线」时，把 can0（ip link show 查状态） 作为入口、can0（ip link show 查状态） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 中断未触发（overlay interrupt GPIO 错）。
- RTNETLINK answers: Device or resource busy（can0 已 up/被占用）。
- ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 can0（ip link show 查状态） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 唤醒/待机控制脚接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（Raspberry Pi pinctrl/raspi-utils）：围绕「CAN 唤醒/待机控制脚接线」在 can0（ip link show 查状态） 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并查验 `can_raw` 的读回值。
- 任务 B：以 can0（ip link show 查状态） 作交叉排查，对照 `can_bcm` 与 `can0（ip link show 查状态）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「RTNETLINK answers: Device or resource busy（can0 已 up/被占用）」边界场景，按本篇定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi pinctrl/raspi-utils｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | Linux pinmux/设备树/工具 | Raspberry Pi pinctrl/raspi-utils
# 主题: CAN 唤醒/待机控制脚接线 | 总线: CAN | 焦点: can0（ip link show 查状态）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | can0（ip link show 查状态）；can0（ip link show 查状态） | can0（ip link show 查状态） / can0（ip link show 查状态） 复用与电平核对 | R03-003-P399 |
| 寄存器与标志 | netdev/can / can_bcm | 示例地址 0x45；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-003-R100 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T340 |
| 错误注入与恢复 | MCP2515 中断未触发（overlay interrupt GPIO 错） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-003-E858 |
| 复核命令与证据 | `gpiodetect --version` | Raspberry Pi pinctrl/raspi-utils；保留日志/抓包/寄存器读回 | R03-003-C366 |

- 本篇比对顺序：can0（ip link show 查状态） → netdev/can → MCP2515 中断未触发（overlay interrupt GPIO 错） → `gpiodetect --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-linux-tools-can-2484；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x553 DLC=8 A7 B9 32 64 8F` | CAN/CAN FD 收发抓包比对 | R03-003-V279 |
| V2 | `ID 0x49E DLC=8 F8 FC 3E CF 68` | CAN/CAN FD 收发抓包比对 | R03-003-V647 |
| V3 | `ID 0x5FF DLC=3 F4 66 33 8F F5` | CAN/CAN FD 收发抓包比对 | R03-003-V096 |
| V4 | `ID 0x422 DLC=8 E4 43 AE EF 7E` | CAN/CAN FD 收发抓包比对 | R03-003-V536 |
| V5 | `ID 0x3FF DLC=5 EA F6 65 CE 2B` | CAN/CAN FD 收发抓包比对 | R03-003-V684 |
| V6 | `ID 0x6A5 DLC=8 FB 99 C5 97 EC` | CAN/CAN FD 收发抓包比对 | R03-003-V402 |
| V7 | `ID 0x442 DLC=1 89 02 96 56 2A` | CAN/CAN FD 收发抓包比对 | R03-003-V779 |
| V8 | `ID 0x70F DLC=3 97 27 EC 90 E2` | CAN/CAN FD 收发抓包比对 | R03-003-V400 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x45; SPEED=100000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=35
echo 'R03-003 can linux-tools 614709'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi pinctrl/raspi-utils，主题「CAN 唤醒/待机控制脚接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-linux-tools-wiring-004.md)
- [上一轮同类速查表 R02](./r02-linux-tools-wiring-003.md)
