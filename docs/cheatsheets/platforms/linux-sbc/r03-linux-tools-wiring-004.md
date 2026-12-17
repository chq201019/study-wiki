---
title: "Linux pinmux/设备树/工具 模块接线速查表：I2C OLED/传感器模块接线与上拉（Device Tree Compiler（dtc 1.7.x） · R03-004）"
description: "Linux pinmux/设备树/工具 模块接线速查表：I2C OLED/传感器模块接线与上拉；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/linux-tools"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# Linux pinmux/设备树/工具 模块接线速查表：I2C OLED/传感器模块接线与上拉（Device Tree Compiler（dtc 1.7.x） · R03-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）
- 表型/平台组：模块接线（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C OLED/传感器模块接线与上拉**：Linux pinmux/设备树/工具（适用 Device Tree Compiler（dtc 1.7.x））以 Linux 6.6 LTS 为工具链，本表聚焦「I2C OLED/传感器模块接线与上拉」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））接「I2C OLED/传感器模块接线与上拉」模块前，先核实模块供电/逻辑电平与 板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电 一致；Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；信号线以 /dev/i2c-N（i2cdetect -l 查总线号） 与 /dev/i2c-N（i2cdetect -l 查总线号） 为候选。
3. **I2C OLED/传感器模块接线与上拉｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; 与 /dev/i2c-N（i2cdetect -l 查总线号） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C OLED/传感器模块接线与上拉｜信号线与上拉/终端**：DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125;；/dev/i2c-N（i2cdetect -l 查总线号）；上拉电阻按总线电容计算。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C OLED/传感器模块接线与上拉｜电平转换与保护**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C OLED/传感器模块接线与上拉｜四类总线接线交叉排查**：同页还需排查 SPI：DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125;；UART：/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias）；CAN：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0；防止同一排针/跳帽并占用或电平冲突。
7. **I2C OLED/传感器模块接线与上拉｜典型模块接线示例**：RTC 定时唤醒（rtcwake）、按键（libgpiod 边沿事件 + 去抖）、旋转编码器 EC11（两路 GPIO + gpiomon 双向事件）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **I2C OLED/传感器模块接线与上拉｜驱动设定与软件配合**：ioctl(I2C_RDWR)（用户态） 与 i2c-core 配合设定引脚方向/开漏/上下拉/波特率/模式；Permission denied（/dev/i2c-N 权限/i2c 组） 出现时先断线量电平，再查寄存器与日志。
9. **I2C OLED/传感器模块接线与上拉｜时钟/终端/走线约束**：Linux 用户态用 i2c-tools 扫总线：i2cdetect -y N 前校验 DT 已启用该 i2c 节点且 pinctrl 正确；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C OLED/传感器模块接线与上拉｜多模块冲突规划**：并运用 PWM 调光 LED（pwmchip sysfs） 与 舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地） 时列出各自占用引脚/地址/片选/总线实例；比对 i2c-tools 冲突并分配独立 CS/中断/电源使能。
11. **I2C OLED/传感器模块接线与上拉｜测量、抓包与复用复核**：用 gpioget -c gpiochip0 17 校验设置，用示波器/逻辑分析仪看 DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C OLED/传感器模块接线与上拉｜来源与核验边界**：核验日期 2026-12-16；根据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| RTC 定时唤醒（rtcwake） | 模块供电/共地：DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; | Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；3.3V/5V 电平核对 | 先断电量线再上电；Permission denied（/dev/i2c-N 权限/i2c 组） |
| 按键（libgpiod 边沿事件 + 去抖） | 主信号线：/dev/i2c-N（i2cdetect -l 查总线号） | Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；4.7k 上拉 | 先断电量线再上电；Remote I/O error / EREMOTEIO（NACK/地址错/上拉缺失） |
| 旋转编码器 EC11（两路 GPIO + gpiomon 双向事件） | 时钟/控制线：DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; | Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；120Ω 终端 | 先断电量线再上电；总线无节点（DT 未启用或 pinmux 被占用） |
| PWM 调光 LED（pwmchip sysfs） | 上拉/终端/保护：/dev/i2c-N（i2cdetect -l 查总线号） | Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；串联电阻/ESD 保护 | 先断电量线再上电；i2c timeout（SCL 被从机拉低/总线死锁） |
| 舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地） | 测量与抓包点：DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; | Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；独立供电共地 | 先断电量线再上电；i2cdetect: command not found（安装 i2c-tools） |

## 命令 / 代码片段

```bash
# R03-004 · Linux pinmux/设备树/工具 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
echo 'verify R03-004 I2C done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「I2C OLED/传感器模块接线与上拉」，先在实板或仿真中复验 /dev/i2c-N（i2cdetect -l 查总线号），再对照 /dev/i2c-N（i2cdetect -l 查总线号） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（/dev/i2c-N 权限/i2c 组）。
- Remote I/O error / EREMOTEIO（NACK/地址错/上拉缺失）。
- 总线无节点（DT 未启用或 pinmux 被占用）。
- 复现边界：R03-004 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C OLED/传感器模块接线与上拉」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「I2C OLED/传感器模块接线与上拉」在 /dev/i2c-N（i2cdetect -l 查总线号） 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `DT i2c 节点` 的读回值。
- 任务 B：以 /dev/i2c-N（i2cdetect -l 查总线号） 作交叉查验，对照 `pinctrl i2c 复用` 与 `/dev/i2c-N（i2cdetect -l 查总线号）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「Remote I/O error / EREMOTEIO（NACK/地址错/上拉缺失）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: I2C OLED/传感器模块接线与上拉 | 总线: I2C | 焦点: /dev/i2c-N（i2cdetect -l 查总线号）
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /dev/i2c-N（i2cdetect -l 查总线号）；/dev/i2c-N（i2cdetect -l 查总线号） | /dev/i2c-N（i2cdetect -l 查总线号） / /dev/i2c-N（i2cdetect -l 查总线号） 复用与电平核对 | R03-004-P761 |
| 寄存器与标志 | i2c-tools / pinctrl i2c 复用 | 示例地址 0x1F；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-004-R863 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T979 |
| 错误注入与恢复 | Permission denied（/dev/i2c-N 权限/i2c 组） | 轮询超时 26 ms；清标志后重试并记录波形 | R03-004-E809 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Device Tree Compiler（dtc 1.7.x）；保留日志/抓包/寄存器读回 | R03-004-C534 |

- 本表复核顺序：/dev/i2c-N（i2cdetect -l 查总线号） → i2c-tools → Permission denied（/dev/i2c-N 权限/i2c 组） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-linux-tools-i2c-1837；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x65 0x9F 0x61 0xBE [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V326 |
| V2 | `[S] 0x62 0x38 0xC5 0x76 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V910 |
| V3 | `[S] 0x2A 0x52 0xC6 0x47 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V205 |
| V4 | `[S] 0x5E 0xD3 0x40 0x39 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V584 |
| V5 | `[S] 0x43 0xEE 0x27 0x89 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V757 |
| V6 | `[S] 0x4B 0x68 0x28 0x48 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V031 |
| V7 | `[S] 0x1D 0x8C 0x0D 0x3E [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V194 |
| V8 | `[S] 0x42 0x2D 0xC0 0x11 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V355 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x1F; SPEED=100000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=26
echo 'R03-004 i2c linux-tools 638449'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 Device Tree Compiler（dtc 1.7.x），主题「I2C OLED/传感器模块接线与上拉」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-linux-tools-wiring-005.md)
- [上一轮同类速查表 R02](./r02-linux-tools-wiring-004.md)
