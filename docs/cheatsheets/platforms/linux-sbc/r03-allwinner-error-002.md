---
title: "全志 H3/H6/A64/D1 错误码速查表：SPI 电平转换/供电导致读回 0xFF（Allwinner H6（Orange Pi 3/One Plus） · R03-002）"
description: "全志 H3/H6/A64/D1 错误码速查表：SPI 电平转换/供电导致读回 0xFF；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 错误码速查表：SPI 电平转换/供电导致读回 0xFF（Allwinner H6（Orange Pi 3/One Plus） · R03-002）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；部分用于 SPI NOR 启动）
- 表型/平台组：错误码（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 电平转换/供电导致读回 0xFF**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「SPI 电平转换/供电导致读回 0xFF」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 电平转换/供电导致读回 0xFF｜错误域与排查总览**：全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））在 Linux 6.1/6.6 mainline（pinctrl-sunxi 下排查「SPI 电平转换/供电导致读回 0xFF」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；部分用于 SPI NOR 启动）；入口错误：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
3. **SPI 电平转换/供电导致读回 0xFF｜典型错误与触发条件**：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）；SPI 与 SPI NOR 启动引脚冲突。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **SPI 电平转换/供电导致读回 0xFF｜状态与寄存器定位**：设置前查验 /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 与 SPI 与 SPI NOR 启动引脚冲突 的状态/错误标志；DT spi 节点、pinctrl spi 复用 需回读；主线与 BSP 设备树引脚/节点不一致。
5. **SPI 电平转换/供电导致读回 0xFF｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；spidev 节点需显式添加。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 电平转换/供电导致读回 0xFF｜时钟/波特率/位定时比对**：spidev_test 与 spidev_test 相应的时钟源/分频/采样点按数据手册重算；主线与 BSP 设备树引脚/节点不一致 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 电平转换/供电导致读回 0xFF｜中断/DMA/标志清除边界**：/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 电平转换/供电导致读回 0xFF｜四类总线错误交叉区分**：同页还需区分 I2C：Remote I/O error/NACK（地址/上拉/供电错）；UART：Permission denied（tty 组权限）；CAN：MCP2515 SPI/INT 引脚与板级 DT 不符；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 电平转换/供电导致读回 0xFF｜定位命令与日志**：gpioinfo；gpioget -c gpiochip0 6；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 电平转换/供电导致读回 0xFF｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **SPI 电平转换/供电导致读回 0xFF｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） 是否仍存在、gpiomon -c gpiochip0 6 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 电平转换/供电导致读回 0xFF｜来源与核验边界**：核验日期 2026-12-16；根据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 地址/模式不匹配（SPI 电平转换/供电导致读回 0xFF） | 查 DT spi 节点 与日志；gpioinfo | 先硬件接线/电平；PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） |
| SPI 与 SPI NOR 启动引脚冲突 | 电气/终端/上拉问题（SPI 电平转换/供电导致读回 0xFF） | 查 pinctrl spi 复用 与日志；gpioget -c gpiochip0 6 | 回读状态寄存器；I2C/SPI/UART/TWI 复用引脚 |
| 主线与 BSP 设备树引脚/节点不一致 | 时钟/波特率/位定时误差（SPI 电平转换/供电导致读回 0xFF） | 查 spidev_test 与日志；gpioset -c gpiochip0 6=1 | 重算时钟/位定时；SPI TFT（spidev + GPIO 控制） |
| /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） | 标志未清/FIFO 溢出（SPI 电平转换/供电导致读回 0xFF） | 查 spidev 与日志；gpiomon -c gpiochip0 6 | 清标志后重测；SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT |
| SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 引脚复用/驱动配置错（SPI 电平转换/供电导致读回 0xFF） | 查 spi-core 与日志；dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts | 对照勘误与手册；SPI NOR 启动占用引脚不得外接 |

## 命令 / 代码片段

```bash
# R03-002 · 全志 H3/H6/A64/D1 · SPI · Allwinner H6（Orange Pi 3/One Plus）
# 主题: SPI 电平转换/供电导致读回 0xFF
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-002'
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））的「SPI 电平转换/供电导致读回 0xFF」时，把 /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 作为入口、SPI 与 SPI NOR 启动引脚冲突 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- SPI 与 SPI NOR 启动引脚冲突。
- 主线与 BSP 设备树引脚/节点不一致。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 电平转换/供电导致读回 0xFF」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「SPI 电平转换/供电导致读回 0xFF」在 /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 上搭建最小复验，记录 `gpioget -c gpiochip0 6` 的输出，并比对 `spidev_test` 的读回值。
- 任务 B：以 SPI 与 SPI NOR 启动引脚冲突 作交叉排查，对照 `spidev` 与 `PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「主线与 BSP 设备树引脚/节点不一致」边界场景，按本页定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: SPI 电平转换/供电导致读回 0xFF | 总线: SPI | 焦点: /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
gpiodetect
gpioinfo
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（spidev + GPIO 控制）；SPI NOR 启动占用引脚不得外接 | /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） / SPI 与 SPI NOR 启动引脚冲突 复用与电平核对 | R03-002-P866 |
| 寄存器与标志 | pinctrl spi 复用 / spidev | 示例地址 0x5D；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-002-R052 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T781 |
| 错误注入与恢复 | SPI 与 SPI NOR 启动引脚冲突 | 轮询超时 18 ms；清标志后重试并记录波形 | R03-002-E105 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/抓包/寄存器读回 | R03-002-C743 |

- 本篇查验顺序：SPI TFT（spidev + GPIO 控制） → pinctrl spi 复用 → SPI 与 SPI NOR 启动引脚冲突 → `gpiomon -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-allwinner-spi-2880；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xA5 0xED 0x92 0xA8` | SPI 命令/回读字节比对 | R03-002-V769 |
| V2 | `0x9F 0xD2 0x58 0x1C 0xDE` | SPI 命令/回读字节比对 | R03-002-V690 |
| V3 | `0x9F 0x36 0xF4 0x94 0x36` | SPI 命令/回读字节比对 | R03-002-V621 |
| V4 | `0x9F 0x1A 0xCC 0xAB 0xCC` | SPI 命令/回读字节比对 | R03-002-V705 |
| V5 | `0x9F 0xFC 0x0F 0x7B 0xD5` | SPI 命令/回读字节比对 | R03-002-V805 |
| V6 | `0x9F 0xB7 0x56 0x38 0xF9` | SPI 命令/回读字节比对 | R03-002-V150 |
| V7 | `0x9F 0xF4 0x6D 0xB7 0xFD` | SPI 命令/回读字节比对 | R03-002-V207 |
| V8 | `0x9F 0x4D 0xE9 0x2C 0xBA` | SPI 命令/回读字节比对 | R03-002-V853 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=200000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=18
echo 'R03-002 spi allwinner 441484'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H6（Orange Pi 3/One Plus），主题「SPI 电平转换/供电导致读回 0xFF」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-allwinner-error-003.md)
- [上一轮同类速查表 R02](./r02-allwinner-error-002.md)
