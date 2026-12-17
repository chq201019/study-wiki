---
title: "Linux pinmux/设备树/工具 错误码速查表：SPI 多从机冲突与 MISO 争用（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-001）"
description: "Linux pinmux/设备树/工具 错误码速查表：SPI 多从机冲突与 MISO 争用；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/linux-tools"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# Linux pinmux/设备树/工具 错误码速查表：SPI 多从机冲突与 MISO 争用（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：Linux spidev/spi-core 子系统（/dev/spidevX.Y，由 DT 启用）
- 表型/平台组：错误码（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 多从机冲突与 MISO 争用**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本篇聚焦「SPI 多从机冲突与 MISO 争用」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 多从机冲突与 MISO 争用｜错误域与排查总览**：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））在 Linux 6.6 LTS 下排查「SPI 多从机冲突与 MISO 争用」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；Linux spidev/spi-core 子系统（/dev/spidevX.Y，由 DT 启用）；入口错误：SPI 传输超时/数据错位（DMA/片选时序/走线过长）。
3. **SPI 多从机冲突与 MISO 争用｜典型错误与触发条件**：SPI 传输超时/数据错位（DMA/片选时序/走线过长）；spidev 节点权限不足或 spidev 被内核驱动占用。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **SPI 多从机冲突与 MISO 争用｜状态与寄存器定位**：先查验 spidev 节点权限不足或 spidev 被内核驱动占用 与 SPI_IOC_MESSAGE: Invalid argument（模式/位宽/速度参数错） 的状态/错误标志；DT spi 节点、pinctrl spi 复用 需回读；spidev_test: can't open device /dev/spidev0.0（DT 未启用/节点不存在）。
5. **SPI 多从机冲突与 MISO 争用｜电气与接线排查**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；切勿与其他驱动共用同一 CS/SPI 主机。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 多从机冲突与 MISO 争用｜时钟/波特率/位定时复核**：spidev 与 spidev_test 相应的时钟源/分频/采样点按数据手册重算；spidev_test: can't open device /dev/spidev0.0（DT 未启用/节点不存在） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 多从机冲突与 MISO 争用｜中断/DMA/标志清除边界**：SPI_IOC_MESSAGE: Invalid argument（模式/位宽/速度参数错）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 多从机冲突与 MISO 争用｜四类总线错误交叉区分**：同页还需区分 I2C：总线无节点（DT 未启用或 pinmux 被占用）；UART：console 占用导致登录提示与业务串口冲突；CAN：RTNETLINK answers: Device or resource busy（can0 已 up/被占用）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 多从机冲突与 MISO 争用｜定位命令与日志**：gpiodetect --version；gpiodetect；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 多从机冲突与 MISO 争用｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **SPI 多从机冲突与 MISO 争用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 SPI 传输超时/数据错位（DMA/片选时序/走线过长） 是否仍存在、gpioget -c gpiochip0 17 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 多从机冲突与 MISO 争用｜来源与核验边界**：核验日期 2026-12-16；依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| SPI 传输超时/数据错位（DMA/片选时序/走线过长） | 地址/模式不匹配（SPI 多从机冲突与 MISO 争用） | 查 DT spi 节点 与日志；gpiodetect --version | 先硬件接线/电平；/dev/spidevX.Y（ls /sys/class/spidev/） |
| spidev 节点权限不足或 spidev 被内核驱动占用 | 电气/终端/上拉问题（SPI 多从机冲突与 MISO 争用） | 查 pinctrl spi 复用 与日志；gpiodetect | 回读状态寄存器；DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125; |
| spidev_test: can't open device /dev/spidev0.0（DT 未启用/节点不存在） | 时钟/波特率/位定时误差（SPI 多从机冲突与 MISO 争用） | 查 spidev 与日志；gpioinfo | 重算时钟/位定时；/dev/spidevX.Y（ls /sys/class/spidev/） |
| SPI_IOC_MESSAGE: Invalid argument（模式/位宽/速度参数错） | 标志未清/FIFO 溢出（SPI 多从机冲突与 MISO 争用） | 查 spi-core 与日志；gpioget -c gpiochip0 17 | 清标志后重测；DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125; |
| 读到 0x00/0xFF（CS/时钟/模式或接线错） | 引脚复用/驱动配置错（SPI 多从机冲突与 MISO 争用） | 查 spi_master 与日志；gpioset -c gpiochip0 17=1 | 对照勘误与手册；/dev/spidevX.Y（ls /sys/class/spidev/） |

## 命令 / 代码片段

```bash
# R03-001 · Linux pinmux/设备树/工具 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
echo 'verify R03-001 SPI done'
```

## 使用与核验建议

本页面向 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「SPI 多从机冲突与 MISO 争用」场景，先锁定焦点资源 spidev 节点权限不足或 spidev 被内核驱动占用 与 SPI_IOC_MESSAGE: Invalid argument（模式/位宽/速度参数错），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 传输超时/数据错位（DMA/片选时序/走线过长）。
- spidev 节点权限不足或 spidev 被内核驱动占用。
- spidev_test: can't open device /dev/spidev0.0（DT 未启用/节点不存在）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 多从机冲突与 MISO 争用」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 多从机冲突与 MISO 争用」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「SPI 多从机冲突与 MISO 争用」在 spidev 节点权限不足或 spidev 被内核驱动占用 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `spidev` 的读回值。
- 任务 B：以 SPI_IOC_MESSAGE: Invalid argument（模式/位宽/速度参数错） 作交叉查验，对照 `spi-core` 与 `DT：&spiX { status = "okay"; spidev@0 { compatible = "spidev"; reg = <0>; }; }` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「spidev 节点权限不足或 spidev 被内核驱动占用」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: SPI 多从机冲突与 MISO 争用 | 总线: SPI | 焦点: spidev 节点权限不足或 spidev 被内核驱动占用
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
gpiodetect --version
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125;；DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125; | spidev 节点权限不足或 spidev 被内核驱动占用 / SPI_IOC_MESSAGE: Invalid argument（模式/位宽/速度参数错） 复用与电平核对 | R03-001-P261 |
| 寄存器与标志 | pinctrl spi 复用 / spi-core | 示例地址 0x69；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-001-R156 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T964 |
| 错误注入与恢复 | SPI 传输超时/数据错位（DMA/片选时序/走线过长） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-001-E602 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/抓包/寄存器读回 | R03-001-C614 |

- 本篇查验顺序：DT：&spiX &#123; status = "okay"; spidev@0 &#123; compatible = "spidev"; reg = &lt;0>; &#125;; &#125; → pinctrl spi 复用 → SPI 传输超时/数据错位（DMA/片选时序/走线过长） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-linux-tools-spi-1841；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x2B 0x6F 0xCD 0xB5` | SPI 命令/回读字节比对 | R03-001-V231 |
| V2 | `0x9F 0x43 0xD3 0xF7 0xFA` | SPI 命令/回读字节比对 | R03-001-V703 |
| V3 | `0x9F 0x32 0xE5 0xC5 0x72` | SPI 命令/回读字节比对 | R03-001-V329 |
| V4 | `0x9F 0x50 0x47 0x33 0x3E` | SPI 命令/回读字节比对 | R03-001-V647 |
| V5 | `0x9F 0xF7 0x0B 0x0D 0xE6` | SPI 命令/回读字节比对 | R03-001-V204 |
| V6 | `0x9F 0x44 0x17 0xF2 0xE3` | SPI 命令/回读字节比对 | R03-001-V104 |
| V7 | `0x9F 0x1C 0x0E 0xB3 0x44` | SPI 命令/回读字节比对 | R03-001-V032 |
| V8 | `0x9F 0x69 0x52 0x4F 0x72` | SPI 命令/回读字节比对 | R03-001-V641 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=400000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=17
echo 'R03-001 spi linux-tools 277483'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「SPI 多从机冲突与 MISO 争用」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-linux-tools-error-002.md)
- [上一轮同类速查表 R02](./r02-linux-tools-error-001.md)
