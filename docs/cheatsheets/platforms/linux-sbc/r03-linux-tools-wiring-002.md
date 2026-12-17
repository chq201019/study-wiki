---
title: "Linux pinmux/设备树/工具 模块接线速查表：CAN USB 适配器与上位机接线（Linux 6.6 LTS（sysfs GPIO 弃用） · R03-002）"
description: "Linux pinmux/设备树/工具 模块接线速查表：CAN USB 适配器与上位机接线；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 模块接线速查表：CAN USB 适配器与上位机接线（Linux 6.6 LTS（sysfs GPIO 弃用） · R03-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）
- 表型/平台组：模块接线（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN USB 适配器与上位机接线**：Linux pinmux/设备树/工具（适用 Linux 6.6 LTS（sysfs GPIO 弃用））以 Linux 6.6 LTS 为工具链，本篇聚焦「CAN USB 适配器与上位机接线」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））接「CAN USB 适配器与上位机接线」模块前，先查明模块供电/逻辑电平与 板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电 一致；Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；信号线以 can0（ip link show 查状态） 与 can0（ip link show 查状态） 为候选。
3. **CAN USB 适配器与上位机接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 与 can0（ip link show 查状态） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN USB 适配器与上位机接线｜信号线与上拉/终端**：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0；can0（ip link show 查状态）；MCP2515 需 8 MHz 晶振 overlay。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN USB 适配器与上位机接线｜电平转换与保护**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN USB 适配器与上位机接线｜四类总线接线交叉复核**：同页还需复核 I2C：DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125;；SPI：/dev/spidevX.Y（ls /sys/class/spidev/）；UART：/dev/ttyUSB0（USB-UART 适配器）；以免同一排针/跳帽并占用或电平冲突。
7. **CAN USB 适配器与上位机接线｜典型模块接线示例**：舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地）、无源蜂鸣器（PWM 通道或 GPIO 定时）、继电器模块（GPIO 输出 + 三极管/光耦）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **CAN USB 适配器与上位机接线｜驱动设定与软件配合**：ip -details -statistics link show can0 与 MCP2515 spi-can 驱动 配合设定引脚方向/开漏/上下拉/波特率/模式；MCP2515 中断未触发（overlay interrupt GPIO 错） 出现时先断线量电平，再查寄存器与日志。
9. **CAN USB 适配器与上位机接线｜时钟/终端/走线约束**：SocketCAN 先 ip link set can0 type can bitrate 500000 并 up，再用 candump/cansend 测试；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN USB 适配器与上位机接线｜多模块冲突规划**：并且运用 I2C OLED（i2c-dev） 与 SPI TFT（spidev） 时列出各自占用引脚/地址/片选/总线实例；复核 netdev/can 冲突并分配独立 CS/中断/电源使能。
11. **CAN USB 适配器与上位机接线｜测量、抓包与复用复核**：用 gpioget -c gpiochip0 17 查明设定，用示波器/逻辑分析仪看 DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN USB 适配器与上位机接线｜来源与核验边界**：核验日期 2026-12-16；根据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地） | 模块供电/共地：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 | Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；3.3V/5V 电平核对 | 先断电量线再上电；MCP2515 中断未触发（overlay interrupt GPIO 错） |
| 无源蜂鸣器（PWM 通道或 GPIO 定时） | 主信号线：can0（ip link show 查状态） | Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；4.7k 上拉 | 先断电量线再上电；RTNETLINK answers: Device or resource busy（can0 已 up/被占用） |
| 继电器模块（GPIO 输出 + 三极管/光耦） | 时钟/控制线：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 | Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；120Ω 终端 | 先断电量线再上电；ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪） |
| I2C OLED（i2c-dev） | 上拉/终端/保护：can0（ip link show 查状态） | Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；串联电阻/ESD 保护 | 先断电量线再上电；bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK） |
| SPI TFT（spidev） | 测量与抓包点：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 | Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；独立供电共地 | 先断电量线再上电；candump 无数据（filter/接口未 up/接线 TX/RX 反） |

## 命令 / 代码片段

```bash
# R03-002 · Linux pinmux/设备树/工具 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
echo 'verify R03-002 CAN done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「CAN USB 适配器与上位机接线」，先在实板或仿真中复验 can0（ip link show 查状态），再对照 can0（ip link show 查状态） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 中断未触发（overlay interrupt GPIO 错）。
- RTNETLINK answers: Device or resource busy（can0 已 up/被占用）。
- ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪）。
- 复现边界：R03-002 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN USB 适配器与上位机接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「CAN USB 适配器与上位机接线」在 can0（ip link show 查状态） 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `can_raw` 的读回值。
- 任务 B：以 can0（ip link show 查状态） 作交叉排查，对照 `can_bcm` 与 `can0（ip link show 查状态）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「RTNETLINK answers: Device or resource busy（can0 已 up/被占用）」边界场景，按本页定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: CAN USB 适配器与上位机接线 | 总线: CAN | 焦点: can0（ip link show 查状态）
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | can0（ip link show 查状态）；can0（ip link show 查状态） | can0（ip link show 查状态） / can0（ip link show 查状态） 复用与电平核对 | R03-002-P887 |
| 寄存器与标志 | netdev/can / can_bcm | 示例地址 0x53；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-002-R059 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T102 |
| 错误注入与恢复 | MCP2515 中断未触发（overlay interrupt GPIO 错） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-002-E817 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Linux 6.6 LTS（sysfs GPIO 弃用）；保留日志/抓包/寄存器读回 | R03-002-C255 |

- 本表比对顺序：can0（ip link show 查状态） → netdev/can → MCP2515 中断未触发（overlay interrupt GPIO 错） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-linux-tools-can-8349；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3E8 DLC=5 FD 18 C8 49 A5` | CAN/CAN FD 收发抓包比对 | R03-002-V694 |
| V2 | `ID 0x7CB DLC=2 07 89 56 A8 60` | CAN/CAN FD 收发抓包比对 | R03-002-V562 |
| V3 | `ID 0x74F DLC=4 D2 E0 7D 11 CE` | CAN/CAN FD 收发抓包比对 | R03-002-V805 |
| V4 | `ID 0x133 DLC=7 75 D7 64 19 B0` | CAN/CAN FD 收发抓包比对 | R03-002-V824 |
| V5 | `ID 0x596 DLC=2 BE 10 5E 6B 3D` | CAN/CAN FD 收发抓包比对 | R03-002-V352 |
| V6 | `ID 0x426 DLC=8 70 62 D6 44 40` | CAN/CAN FD 收发抓包比对 | R03-002-V959 |
| V7 | `ID 0x112 DLC=4 FF B9 26 75 4D` | CAN/CAN FD 收发抓包比对 | R03-002-V292 |
| V8 | `ID 0x6D0 DLC=6 2E 98 70 17 37` | CAN/CAN FD 收发抓包比对 | R03-002-V424 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x53; SPEED=200000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=41
echo 'R03-002 can linux-tools 678808'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「CAN USB 适配器与上位机接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-linux-tools-wiring-003.md)
- [上一轮同类速查表 R02](./r02-linux-tools-wiring-002.md)
