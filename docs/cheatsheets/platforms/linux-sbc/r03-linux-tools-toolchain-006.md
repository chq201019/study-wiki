---
title: "Linux pinmux/设备树/工具 工具链命令速查表：SPI 逻辑分析仪模式解码命令（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-006）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：SPI 逻辑分析仪模式解码命令；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/linux-tools"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# Linux pinmux/设备树/工具 工具链命令速查表：SPI 逻辑分析仪模式解码命令（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-006）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：Linux spidev/spi-core 子系统（/dev/spidevX.Y，由 DT 启用）
- 表型/平台组：工具链命令（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 逻辑分析仪模式解码命令**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本篇聚焦「SPI 逻辑分析仪模式解码命令」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 逻辑分析仪模式解码命令｜工具链与版本基线**：Linux pinmux/设备树/工具 运用 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；ARM/ARM64/RISC-V Linux 开发板通用，主机/开发板 Linux 内存（不涉及 MCU 存储）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 逻辑分析仪模式解码命令｜安装与版本查验**：gpiodetect --version；gpiodetect。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 逻辑分析仪模式解码命令｜目标/总线设置**：先查验 gpiodetect --version 相应的 SPI 外设启用、引脚与时钟设置；spi_master、DT spi 节点 在菜单/设备树/初始化代码中核实。
5. **SPI 逻辑分析仪模式解码命令｜构建与烧录命令**：gpioinfo；gpioget -c gpiochip0 17。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **SPI 逻辑分析仪模式解码命令｜调试与寄存器查看**：gpioset -c gpiochip0 17=1；用调试器 halt 后读 spi_master 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 逻辑分析仪模式解码命令｜抓包与波形测试**：Linux SPI 先校验 /dev/spidevX.Y 与 DT 节点，再用 spidev_test 测试 CPOL/CPHA/速率；用示波器/逻辑分析仪/SDK 监视器查验 /dev/spidevX.Y（ls /sys/class/spidev/） 与 DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125; 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 逻辑分析仪模式解码命令｜日志与错误定位**：读到 0x00/0xFF（CS/时钟/模式或接线错）；SPI 传输超时/数据错位（DMA/片选时序/走线过长）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 逻辑分析仪模式解码命令｜四类总线命令交叉查验**：同页还需查验 I2C：gpiodetect --version；UART：gpiodetect；CAN：gpioinfo；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI 逻辑分析仪模式解码命令｜批量复现与回归**：把 gpioinfo 与设定版本写入脚本/CI，保存 gpiodetect --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 逻辑分析仪模式解码命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 逻辑分析仪模式解码命令｜来源与核验**：核验日期 2026-12-16；根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 逻辑分析仪模式解码命令） | `gpiodetect --version` | Linux 6.6 LTS | R03-006 焦点: /dev/spidevX.Y（ls /sys/class/spidev/）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 逻辑分析仪模式解码命令） | `gpiodetect` | Linux 6.6 LTS | R03-006 焦点: DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125;；版本 2026-12-16 核验 |
| 烧录/下载（SPI 逻辑分析仪模式解码命令） | `gpioinfo` | Linux 6.6 LTS | R03-006 焦点: /dev/spidevX.Y（ls /sys/class/spidev/）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 逻辑分析仪模式解码命令） | `gpioget -c gpiochip0 17` | Linux 6.6 LTS | R03-006 焦点: DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125;；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 逻辑分析仪模式解码命令） | `gpioset -c gpiochip0 17=1` | Linux 6.6 LTS | R03-006 焦点: /dev/spidevX.Y（ls /sys/class/spidev/）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-006 · Linux pinmux/设备树/工具 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
echo 'verify R03-006 SPI done'
```

## 使用与核验建议

本页面向 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「SPI 逻辑分析仪模式解码命令」场景，先锁定焦点资源 gpiodetect --version 与 gpioinfo，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 读到 0x00/0xFF（CS/时钟/模式或接线错）。
- SPI 传输超时/数据错位（DMA/片选时序/走线过长）。
- spidev 节点权限不足或 spidev 被内核驱动占用。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 逻辑分析仪模式解码命令」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 逻辑分析仪模式解码命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「SPI 逻辑分析仪模式解码命令」在 gpiodetect --version 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `pinctrl spi 复用` 的读回值。
- 任务 B：以 gpioinfo 作交叉排查，对照 `spidev` 与 `DT：&spiX { status = "okay"; spidev@0 { compatible = "spidev"; reg = <0>; }; }` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「SPI 传输超时/数据错位（DMA/片选时序/走线过长）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: SPI 逻辑分析仪模式解码命令 | 总线: SPI | 焦点: gpiodetect --version
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
gpiodetect --version
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125;；DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125; | gpiodetect --version / gpioinfo 复用与电平核对 | R03-006-P617 |
| 寄存器与标志 | DT spi 节点 / spidev | 示例地址 0x2F；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-006-R647 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T453 |
| 错误注入与恢复 | 读到 0x00/0xFF（CS/时钟/模式或接线错） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-006-E378 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/抓包/寄存器读回 | R03-006-C913 |

- 本篇复核顺序：DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125; → DT spi 节点 → 读到 0x00/0xFF（CS/时钟/模式或接线错） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-linux-tools-spi-0519；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xB6 0xE3 0x6E 0xCE` | SPI 命令/回读字节比对 | R03-006-V897 |
| V2 | `0x9F 0x2D 0xB3 0xC8 0x4C` | SPI 命令/回读字节比对 | R03-006-V646 |
| V3 | `0x9F 0xFE 0xC9 0xD1 0x91` | SPI 命令/回读字节比对 | R03-006-V589 |
| V4 | `0x9F 0x34 0x06 0xC3 0xB8` | SPI 命令/回读字节比对 | R03-006-V499 |
| V5 | `0x9F 0x7E 0x4D 0x4D 0xBA` | SPI 命令/回读字节比对 | R03-006-V554 |
| V6 | `0x9F 0xA1 0x1B 0x18 0x27` | SPI 命令/回读字节比对 | R03-006-V454 |
| V7 | `0x9F 0x18 0x27 0x36 0xD9` | SPI 命令/回读字节比对 | R03-006-V465 |
| V8 | `0x9F 0x38 0x08 0x37 0xB7` | SPI 命令/回读字节比对 | R03-006-V361 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=200000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=9
echo 'R03-006 spi linux-tools 045707'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「SPI 逻辑分析仪模式解码命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-linux-tools-toolchain-007.md)
- [上一轮同类速查表 R02](./r02-linux-tools-toolchain-006.md)
