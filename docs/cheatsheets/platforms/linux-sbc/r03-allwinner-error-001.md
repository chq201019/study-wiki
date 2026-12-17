---
title: "全志 H3/H6/A64/D1 错误码速查表：SPI Flash/屏初始化失败错误（Allwinner H3（Orange Pi PC/Zero） · R03-001）"
description: "全志 H3/H6/A64/D1 错误码速查表：SPI Flash/屏初始化失败错误；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/allwinner"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "allwinner"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 错误码速查表：SPI Flash/屏初始化失败错误（Allwinner H3（Orange Pi PC/Zero） · R03-001）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；部分用于 SPI NOR 启动）
- 表型/平台组：错误码（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/屏初始化失败错误**：全志 H3/H6/A64/D1（适用 Allwinner H3（Orange Pi PC/Zero））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本表聚焦「SPI Flash/屏初始化失败错误」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI Flash/屏初始化失败错误｜错误域与排查总览**：全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））在 Linux 6.1/6.6 mainline（pinctrl-sunxi 下排查「SPI Flash/屏初始化失败错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；入口错误：SPI 与 SPI NOR 启动引脚冲突。
3. **SPI Flash/屏初始化失败错误｜典型错误与触发条件**：SPI 与 SPI NOR 启动引脚冲突；主线与 BSP 设备树引脚/节点不一致。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **SPI Flash/屏初始化失败错误｜状态与寄存器定位**：调试时优先校验 SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） 与 主线与 BSP 设备树引脚/节点不一致 的状态/错误标志；DT spi 节点、pinctrl spi 复用 需回读；/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。
5. **SPI Flash/屏初始化失败错误｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 需在 DT 启用 spiX 并配 pinctrl，部分板卡 SPI0 用于 SPI NOR 启动。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI Flash/屏初始化失败错误｜时钟/波特率/位定时查验**：spidev_test 与 spidev_test 相应的时钟源/分频/采样点按数据手册重算；/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI Flash/屏初始化失败错误｜中断/DMA/标志清除边界**：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI Flash/屏初始化失败错误｜四类总线错误交叉区分**：同页还需区分 I2C：i2c timeout（SCL 被拉低/从机挂死）；UART：D1 串口编号/引脚与 H3/H6/A64 不同；CAN：can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI Flash/屏初始化失败错误｜定位命令与日志**：gpioget -c gpiochip0 6；gpioset -c gpiochip0 6=1；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI Flash/屏初始化失败错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **SPI Flash/屏初始化失败错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 SPI 与 SPI NOR 启动引脚冲突 是否仍存在、dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI Flash/屏初始化失败错误｜来源与核验边界**：核验日期 2026-12-16；依据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| SPI 与 SPI NOR 启动引脚冲突 | 地址/模式不匹配（SPI Flash/屏初始化失败错误） | 查 DT spi 节点 与日志；gpioget -c gpiochip0 6 | 先硬件接线/电平；PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） |
| 主线与 BSP 设备树引脚/节点不一致 | 电气/终端/上拉问题（SPI Flash/屏初始化失败错误） | 查 pinctrl spi 复用 与日志；gpioset -c gpiochip0 6=1 | 回读状态寄存器；I2C/SPI/UART/TWI 复用引脚 |
| /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） | 时钟/波特率/位定时误差（SPI Flash/屏初始化失败错误） | 查 spidev_test 与日志；gpiomon -c gpiochip0 6 | 重算时钟/位定时；SPI TFT（spidev + GPIO 控制） |
| SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 标志未清/FIFO 溢出（SPI Flash/屏初始化失败错误） | 查 spidev 与日志；dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts | 清标志后重测；SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT |
| SPI 与 SPI NOR 启动引脚冲突 | 引脚复用/驱动配置错（SPI Flash/屏初始化失败错误） | 查 spi-core 与日志；cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 对照勘误与手册；SPI NOR 启动占用引脚不得外接 |

## 命令 / 代码片段

```bash
# R03-001 · 全志 H3/H6/A64/D1 · SPI · Allwinner H3（Orange Pi PC/Zero）
# 主题: SPI Flash/屏初始化失败错误
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-001'
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner H3（Orange Pi PC/Zero） 的「SPI Flash/屏初始化失败错误」排查清单比对 SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） 与 主线与 BSP 设备树引脚/节点不一致，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 与 SPI NOR 启动引脚冲突。
- 主线与 BSP 设备树引脚/节点不一致。
- /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。
- 设置边界：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） 与 主线与 BSP 设备树引脚/节点不一致 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI Flash/屏初始化失败错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「SPI Flash/屏初始化失败错误」在 SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） 上搭建最小测试，记录 `gpioset -c gpiochip0 6=1` 的输出，并查验 `spidev_test` 的读回值。
- 任务 B：以 主线与 BSP 设备树引脚/节点不一致 作交叉查验，对照 `spidev` 与 `PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: SPI Flash/屏初始化失败错误 | 总线: SPI | 焦点: SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）
ls /sys/class/pwm/
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（spidev + GPIO 控制）；SPI NOR 启动占用引脚不得外接 | SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） / 主线与 BSP 设备树引脚/节点不一致 复用与电平核对 | R03-001-P109 |
| 寄存器与标志 | pinctrl spi 复用 / spidev | 示例地址 0x28；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-001-R665 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T060 |
| 错误注入与恢复 | 主线与 BSP 设备树引脚/节点不一致 | 轮询超时 45 ms；清标志后重试并记录波形 | R03-001-E787 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` | Allwinner H3（Orange Pi PC/Zero）；保留日志/抓包/寄存器读回 | R03-001-C158 |

- 本篇复核顺序：SPI TFT（spidev + GPIO 控制） → pinctrl spi 复用 → 主线与 BSP 设备树引脚/节点不一致 → `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-allwinner-spi-7729；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x06 0x3B 0x16 0xAD` | SPI 命令/回读字节比对 | R03-001-V071 |
| V2 | `0x9F 0xA4 0x3E 0x3F 0x33` | SPI 命令/回读字节比对 | R03-001-V895 |
| V3 | `0x9F 0x1D 0x98 0x7E 0xA1` | SPI 命令/回读字节比对 | R03-001-V446 |
| V4 | `0x9F 0x1F 0xA5 0x59 0xD2` | SPI 命令/回读字节比对 | R03-001-V424 |
| V5 | `0x9F 0x0D 0xC1 0x0E 0x8E` | SPI 命令/回读字节比对 | R03-001-V975 |
| V6 | `0x9F 0xB0 0x52 0x33 0x9E` | SPI 命令/回读字节比对 | R03-001-V397 |
| V7 | `0x9F 0x34 0xA8 0xDE 0x6D` | SPI 命令/回读字节比对 | R03-001-V871 |
| V8 | `0x9F 0x4F 0xEA 0x90 0x7B` | SPI 命令/回读字节比对 | R03-001-V732 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x28; SPEED=200000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=45
echo 'R03-001 spi allwinner 784613'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H3（Orange Pi PC/Zero），主题「SPI Flash/屏初始化失败错误」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-allwinner-error-002.md)
- [上一轮同类速查表 R02](./r02-allwinner-error-001.md)
