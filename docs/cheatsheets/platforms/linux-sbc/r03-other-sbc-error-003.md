---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C FIFO 溢出/接收丢失（Orange Pi Zero 3/Orange Pi 3B · R03-003）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C FIFO 溢出/接收丢失；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "other-sbc"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C FIFO 溢出/接收丢失（Orange Pi Zero 3/Orange Pi 3B · R03-003）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：按板卡：BeagleBone I2C1/I2C2；Jetson I2C0–I2C8；Orange Pi/NanoPi/LicheeRV 按 SoC/DT（均通过 i2c-dev）
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C FIFO 溢出/接收丢失**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「I2C FIFO 溢出/接收丢失」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C FIFO 溢出/接收丢失｜错误域与排查总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）在 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 下排查「I2C FIFO 溢出/接收丢失」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；Orange Pi/NanoPi/LicheeRV 按 SoC/DT（均通过 i2c-dev）；入口错误：i2cdetect Permission denied（i2c 组权限）。
3. **I2C FIFO 溢出/接收丢失｜典型错误与触发条件**：i2cdetect Permission denied（i2c 组权限）；Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **I2C FIFO 溢出/接收丢失｜状态与寄存器定位**：调试时优先核实 Remote I/O error/NACK（地址/上拉/供电错） 与 Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚 的状态/错误标志；i2c-tools、DT i2c 节点 需回读；i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突）。
5. **I2C FIFO 溢出/接收丢失｜电气与接线排查**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；Jetson 用 jetson-io.py，BeagleBone 用 config-pin/SRM，勿套用其他平台引脚编号。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C FIFO 溢出/接收丢失｜时钟/波特率/位定时查验**：pinctrl i2c 复用 与 i2cdetect/i2cget/i2cset/i2ctransfer 相应的时钟源/分频/采样点按数据手册重算；i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C FIFO 溢出/接收丢失｜中断/DMA/标志清除边界**：Remote I/O error/NACK（地址/上拉/供电错）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C FIFO 溢出/接收丢失｜四类总线错误交叉区分**：同页还需区分 SPI：SPI 引脚被其他外设占用（pinmux 冲突）；UART：Permission denied（tty/dialout 组权限）；CAN：can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C FIFO 溢出/接收丢失｜定位命令与日志**：gpioget -c gpiochip0 17；gpioset -c gpiochip0 17=1；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C FIFO 溢出/接收丢失｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **I2C FIFO 溢出/接收丢失｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 i2cdetect Permission denied（i2c 组权限） 是否仍存在、config-pin -q P9.12（BeagleBone） 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C FIFO 溢出/接收丢失｜来源与核验边界**：核验日期 2026-12-16；根据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| i2cdetect Permission denied（i2c 组权限） | 地址/模式不匹配（I2C FIFO 溢出/接收丢失） | 查 i2c-tools 与日志；gpioget -c gpiochip0 17 | 先硬件接线/电平；Jetson 40-pin I2C（GPIO 对应引脚按载板 pinmux） |
| Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚 | 电气/终端/上拉问题（I2C FIFO 溢出/接收丢失） | 查 DT i2c 节点 与日志；gpioset -c gpiochip0 17=1 | 回读状态寄存器；OrangePi/NanoPi/LicheeRV 40-pin I2C（按板级原理图与 DT） |
| i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） | 时钟/波特率/位定时误差（I2C FIFO 溢出/接收丢失） | 查 pinctrl i2c 复用 与日志；gpiomon -c gpiochip0 17 | 重算时钟/位定时；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） |
| Remote I/O error/NACK（地址/上拉/供电错） | 标志未清/FIFO 溢出（I2C FIFO 溢出/接收丢失） | 查 i2c-dev 与日志；config-pin -q P9.12（BeagleBone） | 清标志后重测；Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） |
| i2cdetect Permission denied（i2c 组权限） | 引脚复用/驱动配置错（I2C FIFO 溢出/接收丢失） | 查 i2c-core 与日志；config-pin P9.12 gpio（BeagleBone） | 对照勘误与手册；I2C/SPI 排针复用引脚 |

## 命令 / 代码片段

```bash
# R03-003 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · I2C · Orange Pi Zero 3/Orange Pi 3B
# 主题: I2C FIFO 溢出/接收丢失
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-003'
```

## 使用与核验建议

阅读本页后可直接按 Orange Pi Zero 3/Orange Pi 3B 的「I2C FIFO 溢出/接收丢失」排查清单比对 Remote I/O error/NACK（地址/上拉/供电错） 与 Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚，以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- i2cdetect Permission denied（i2c 组权限）。
- Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚。
- i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突）。
- 设定边界：Remote I/O error/NACK（地址/上拉/供电错） 与 Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「I2C FIFO 溢出/接收丢失」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「I2C FIFO 溢出/接收丢失」在 Remote I/O error/NACK（地址/上拉/供电错） 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并比对 `pinctrl i2c 复用` 的读回值。
- 任务 B：以 Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚 作交叉查验，对照 `i2c-dev` 与 `I2C OLED（i2c-dev，先用 i2cdetect 找总线）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突）」边界场景，按本页定位步骤排查并用 `config-pin -q P9.12（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: I2C FIFO 溢出/接收丢失 | 总线: I2C | 焦点: Remote I/O error/NACK（地址/上拉/供电错）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；I2C OLED（i2c-dev，先用 i2cdetect 找总线） | Remote I/O error/NACK（地址/上拉/供电错） / Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚 复用与电平核对 | R03-003-P522 |
| 寄存器与标志 | DT i2c 节点 / i2c-dev | 示例地址 0x21；按 BeagleBone Black SRM 读回 | R03-003-R048 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T378 |
| 错误注入与恢复 | Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚 | 轮询超时 36 ms；清标志后重试并记录波形 | R03-003-E702 |
| 复核命令与证据 | `config-pin -q P9.12（BeagleBone）` | Orange Pi Zero 3/Orange Pi 3B；保留日志/抓包/寄存器读回 | R03-003-C762 |

- 本篇比对顺序：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） → DT i2c 节点 → Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚 → `config-pin -q P9.12（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-other-sbc-i2c-5692；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x54 0x85 0x1F 0x82 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V345 |
| V2 | `[S] 0x5F 0x86 0xE2 0x45 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V151 |
| V3 | `[S] 0x68 0xF8 0x03 0x0A [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V696 |
| V4 | `[S] 0x2E 0x27 0x1E 0x8F [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V725 |
| V5 | `[S] 0x64 0x9B 0x4F 0xF7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V265 |
| V6 | `[S] 0x54 0xDA 0xF0 0x05 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V242 |
| V7 | `[S] 0x68 0x68 0xD2 0x27 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V701 |
| V8 | `[S] 0x1C 0x8B 0xFD 0xF2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V224 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x21; SPEED=100000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=36
echo 'R03-003 i2c other-sbc 720655'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 Orange Pi Zero 3/Orange Pi 3B，主题「I2C FIFO 溢出/接收丢失」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-other-sbc-error-004.md)
- [上一轮同类速查表 R02](./r02-other-sbc-error-003.md)
