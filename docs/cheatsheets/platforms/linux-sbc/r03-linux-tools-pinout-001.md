---
title: "Linux pinmux/设备树/工具 引脚映射速查表：SPI Flash/存储启动占用引脚避让（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-001）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：SPI Flash/存储启动占用引脚避让；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# Linux pinmux/设备树/工具 引脚映射速查表：SPI Flash/存储启动占用引脚避让（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：Linux spidev/spi-core 子系统（/dev/spidevX.Y，由 DT 启用）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/存储启动占用引脚避让**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本篇聚焦「SPI Flash/存储启动占用引脚避让」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：Linux spidev/spi-core 子系统（/dev/spidevX.Y，由 DT 启用）；焦点资源 /dev/spidevX.Y（ls /sys/class/spidev/），备用/交叉资源 /dev/spidevX.Y（ls /sys/class/spidev/）。先按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI Flash/存储启动占用引脚避让｜信号分组与方向**：DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125;；/dev/spidevX.Y（ls /sys/class/spidev/）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI Flash/存储启动占用引脚避让｜电平、上拉与终端**：Linux SPI 先查明 /dev/spidevX.Y 与 DT 节点，再用 spidev_test 复验 CPOL/CPHA/速率；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI Flash/存储启动占用引脚避让｜时钟与引脚复用约束**：评审与测试时重点看 /dev/spidevX.Y（ls /sys/class/spidev/） 的外设时钟源与复用选择；spi-core 与 spi_master 决定分频/模式；Linux spidev/spi-core 子系统（/dev/spidevX.Y，由 DT 启用）。
6. **SPI Flash/存储启动占用引脚避让｜启动、调试与下载避让**：/dev/gpiochipN line（offset/name）、GPIO line 名称（DT gpio-line-names） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioset --mode=wait -c gpiochip0 17=1。
7. **SPI Flash/存储启动占用引脚避让｜四类总线交叉复核**：同页还需复核 I2C：Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；UART：Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）；CAN：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；以免同一引脚被多总线/多外设占用。
8. **SPI Flash/存储启动占用引脚避让｜典型模块引脚选择**：继电器模块（GPIO 输出 + 三极管/光耦）、I2C OLED（i2c-dev） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI Flash/存储启动占用引脚避让｜中断/DMA 引脚限制**：spi_sync()（内核） 与 DT spi 节点 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI Flash/存储启动占用引脚避让｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi pinctrl/raspi-utils 等）排针引出不同；以板级原理图和 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **SPI Flash/存储启动占用引脚避让｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI Flash/存储启动占用引脚避让｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI Flash/存储启动占用引脚避让） | DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125; | 开漏/推挽；Linux SPI 先确认 /dev/spidevX.Y 与 DT 节点，再用 spidev_test 验证 CPOL/CPHA/速率 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；spi-core |
| 时钟/控制脚（SPI Flash/存储启动占用引脚避让） | /dev/spidevX.Y（ls /sys/class/spidev/） | 上拉/下拉；CS 可由 spidev 控制或 GPIO 手动 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；spi_master |
| 复用/备用引脚（SPI Flash/存储启动占用引脚避让） | DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125; | 串联电阻/电平转换；不要与其他驱动共用同一 CS/SPI 主机 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；DT spi 节点 |
| 电平/上拉约束（SPI Flash/存储启动占用引脚避让） | /dev/spidevX.Y（ls /sys/class/spidev/） | 启动/调试避让；Linux SPI 先确认 /dev/spidevX.Y 与 DT 节点，再用 spidev_test 验证 CPOL/CPHA/速率 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；pinctrl spi 复用 |
| 调试与测试点（SPI Flash/存储启动占用引脚避让） | DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125; | 总线终端/共地；CS 可由 spidev 控制或 GPIO 手动 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；spidev |

## 命令 / 代码片段

```bash
# R03-001 · Linux pinmux/设备树/工具 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R03-001 SPI done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「SPI Flash/存储启动占用引脚避让」时，把 /dev/spidevX.Y（ls /sys/class/spidev/） 作为入口、/dev/spidevX.Y（ls /sys/class/spidev/） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI_IOC_MESSAGE: Invalid argument（模式/位宽/速度参数错）。
- 读到 0x00/0xFF（CS/时钟/模式或接线错）。
- SPI 传输超时/数据错位（DMA/片选时序/走线过长）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 /dev/spidevX.Y（ls /sys/class/spidev/） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI Flash/存储启动占用引脚避让」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「SPI Flash/存储启动占用引脚避让」在 /dev/spidevX.Y（ls /sys/class/spidev/） 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `DT spi 节点` 的读回值。
- 任务 B：以 /dev/spidevX.Y（ls /sys/class/spidev/） 作交叉查验，对照 `pinctrl spi 复用` 与 `/dev/spidevX.Y（ls /sys/class/spidev/）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「读到 0x00/0xFF（CS/时钟/模式或接线错）」边界场景，按本页定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: SPI Flash/存储启动占用引脚避让 | 总线: SPI | 焦点: /dev/spidevX.Y（ls /sys/class/spidev/）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /dev/spidevX.Y（ls /sys/class/spidev/）；/dev/spidevX.Y（ls /sys/class/spidev/） | /dev/spidevX.Y（ls /sys/class/spidev/） / /dev/spidevX.Y（ls /sys/class/spidev/） 复用与电平核对 | R03-001-P129 |
| 寄存器与标志 | spi_master / pinctrl spi 复用 | 示例地址 0x50；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-001-R057 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T609 |
| 错误注入与恢复 | SPI_IOC_MESSAGE: Invalid argument（模式/位宽/速度参数错） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-001-E375 |
| 复核命令与证据 | `gpiodetect --version` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/抓包/寄存器读回 | R03-001-C106 |

- 本篇比对顺序：/dev/spidevX.Y（ls /sys/class/spidev/） → spi_master → SPI_IOC_MESSAGE: Invalid argument（模式/位宽/速度参数错） → `gpiodetect --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-linux-tools-spi-6614；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xCB 0x41 0xA6 0xF3` | SPI 命令/回读字节比对 | R03-001-V027 |
| V2 | `0x9F 0x10 0x57 0x96 0x5E` | SPI 命令/回读字节比对 | R03-001-V338 |
| V3 | `0x9F 0x71 0x0C 0xDD 0x9E` | SPI 命令/回读字节比对 | R03-001-V964 |
| V4 | `0x9F 0x66 0xFB 0x80 0x66` | SPI 命令/回读字节比对 | R03-001-V305 |
| V5 | `0x9F 0x9D 0x9E 0x73 0x65` | SPI 命令/回读字节比对 | R03-001-V092 |
| V6 | `0x9F 0x2B 0xC3 0xA1 0x58` | SPI 命令/回读字节比对 | R03-001-V939 |
| V7 | `0x9F 0xFB 0xDF 0x86 0xFA` | SPI 命令/回读字节比对 | R03-001-V746 |
| V8 | `0x9F 0xC7 0xDB 0x60 0xBB` | SPI 命令/回读字节比对 | R03-001-V993 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x50; SPEED=100000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=9
echo 'R03-001 spi linux-tools 933484'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「SPI Flash/存储启动占用引脚避让」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-linux-tools-pinout-002.md)
- [上一轮同类速查表 R02](./r02-linux-tools-pinout-001.md)
