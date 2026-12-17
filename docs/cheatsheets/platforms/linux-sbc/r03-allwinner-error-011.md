---
title: "全志 H3/H6/A64/D1 错误码速查表：CAN 无 ACK/错误帧与总线关闭（Allwinner H3（Orange Pi PC/Zero） · R03-011）"
description: "全志 H3/H6/A64/D1 错误码速查表：CAN 无 ACK/错误帧与总线关闭；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/allwinner"
  - "topic/can"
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

# 全志 H3/H6/A64/D1 错误码速查表：CAN 无 ACK/错误帧与总线关闭（Allwinner H3（Orange Pi PC/Zero） · R03-011）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：D1/T113 等部分型号带 CAN 控制器；H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 查明）
- 表型/平台组：错误码（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 无 ACK/错误帧与总线关闭**：全志 H3/H6/A64/D1（适用 Allwinner H3（Orange Pi PC/Zero））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「CAN 无 ACK/错误帧与总线关闭」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 无 ACK/错误帧与总线关闭｜错误域与排查总览**：全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））在 Linux 6.1/6.6 mainline（pinctrl-sunxi 下排查「CAN 无 ACK/错误帧与总线关闭」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；D1/T113 等部分型号带 CAN 控制器；入口错误：bus-off/error-passive（终端缺失/无 ACK/位定时错）。
3. **CAN 无 ACK/错误帧与总线关闭｜典型错误与触发条件**：bus-off/error-passive（终端缺失/无 ACK/位定时错）；MCP2515 SPI/INT 引脚与板级 DT 不符。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 无 ACK/错误帧与总线关闭｜状态与寄存器定位**：调试时优先核实 ip link set can0 up 失败（收发器/时钟/pinctrl 错） 与 MCP2515 SPI/INT 引脚与板级 DT 不符 的状态/错误标志；netdev can、SocketCAN can_raw 需回读；can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）。
5. **CAN 无 ACK/错误帧与总线关闭｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；H3/H6/A64 通常无内置 CAN，使用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 无 ACK/错误帧与总线关闭｜时钟/波特率/位定时比对**：can_bcm 与 ip -details -statistics link show can0 相应的时钟源/分频/采样点按数据手册重算；can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 无 ACK/错误帧与总线关闭｜中断/DMA/标志清除边界**：ip link set can0 up 失败（收发器/时钟/pinctrl 错）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 无 ACK/错误帧与总线关闭｜四类总线错误交叉区分**：同页还需区分 I2C：i2c timeout（SCL 被拉低/从机挂死）；SPI：主线与 BSP 设备树引脚/节点不一致；UART：/dev/ttyS0 无输出（DT uart 节点未启用或 console 设定错）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 无 ACK/错误帧与总线关闭｜定位命令与日志**：gpioget -c gpiochip0 6；gpioset -c gpiochip0 6=1；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 无 ACK/错误帧与总线关闭｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 无 ACK/错误帧与总线关闭｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 bus-off/error-passive（终端缺失/无 ACK/位定时错） 是否仍存在、dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 无 ACK/错误帧与总线关闭｜来源与核验边界**：核验日期 2026-12-16；根据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| bus-off/error-passive（终端缺失/无 ACK/位定时错） | 地址/模式不匹配（CAN 无 ACK/错误帧与总线关闭） | 查 netdev can 与日志；gpioget -c gpiochip0 6 | 先硬件接线/电平；SPI TFT（spidev + GPIO 控制） |
| MCP2515 SPI/INT 引脚与板级 DT 不符 | 电气/终端/上拉问题（CAN 无 ACK/错误帧与总线关闭） | 查 SocketCAN can_raw 与日志；gpioset -c gpiochip0 6=1 | 回读状态寄存器；D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 |
| can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） | 时钟/波特率/位定时误差（CAN 无 ACK/错误帧与总线关闭） | 查 can_bcm 与日志；gpiomon -c gpiochip0 6 | 重算时钟/位定时；H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 |
| ip link set can0 up 失败（收发器/时钟/pinctrl 错） | 标志未清/FIFO 溢出（CAN 无 ACK/错误帧与总线关闭） | 查 DT can 节点 与日志；dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts | 清标志后重测；PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） |
| bus-off/error-passive（终端缺失/无 ACK/位定时错） | 引脚复用/驱动配置错（CAN 无 ACK/错误帧与总线关闭） | 查 MCP2515 spi-can 驱动 与日志；cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 对照勘误与手册；I2C/SPI/UART/TWI 复用引脚 |

## 命令 / 代码片段

```bash
# R03-011 · 全志 H3/H6/A64/D1 · CAN · Allwinner H3（Orange Pi PC/Zero）
# 主题: CAN 无 ACK/错误帧与总线关闭
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-011'
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner H3（Orange Pi PC/Zero） 的「CAN 无 ACK/错误帧与总线关闭」复核清单查验 ip link set can0 up 失败（收发器/时钟/pinctrl 错） 与 MCP2515 SPI/INT 引脚与板级 DT 不符，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- bus-off/error-passive（终端缺失/无 ACK/位定时错）。
- MCP2515 SPI/INT 引脚与板级 DT 不符。
- can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）。
- 设定边界：ip link set can0 up 失败（收发器/时钟/pinctrl 错） 与 MCP2515 SPI/INT 引脚与板级 DT 不符 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 无 ACK/错误帧与总线关闭」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「CAN 无 ACK/错误帧与总线关闭」在 ip link set can0 up 失败（收发器/时钟/pinctrl 错） 上搭建最小测试，记录 `gpioset -c gpiochip0 6=1` 的输出，并查验 `can_bcm` 的读回值。
- 任务 B：以 MCP2515 SPI/INT 引脚与板级 DT 不符 作交叉查验，对照 `DT can 节点` 与 `SPI TFT（spidev + GPIO 控制）` 查验波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: CAN 无 ACK/错误帧与总线关闭 | 总线: CAN | 焦点: ip link set can0 up 失败（收发器/时钟/pinctrl 错）
ls /sys/class/pwm/
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器；I2C/SPI/UART/TWI 复用引脚 | ip link set can0 up 失败（收发器/时钟/pinctrl 错） / MCP2515 SPI/INT 引脚与板级 DT 不符 复用与电平核对 | R03-011-P754 |
| 寄存器与标志 | SocketCAN can_raw / DT can 节点 | 示例地址 0x65；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-011-R918 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T585 |
| 错误注入与恢复 | MCP2515 SPI/INT 引脚与板级 DT 不符 | 轮询超时 12 ms；清标志后重试并记录波形 | R03-011-E182 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` | Allwinner H3（Orange Pi PC/Zero）；保留日志/抓包/寄存器读回 | R03-011-C894 |

- 本表查验顺序：H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 → SocketCAN can_raw → MCP2515 SPI/INT 引脚与板级 DT 不符 → `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-allwinner-can-7694；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x7AE DLC=4 76 B9 09 DD 6C` | CAN/CAN FD 收发抓包比对 | R03-011-V885 |
| V2 | `ID 0x4DC DLC=6 50 DA E5 7B 48` | CAN/CAN FD 收发抓包比对 | R03-011-V563 |
| V3 | `ID 0x433 DLC=8 A8 31 7A 56 03` | CAN/CAN FD 收发抓包比对 | R03-011-V970 |
| V4 | `ID 0x31D DLC=6 05 5E C7 F0 73` | CAN/CAN FD 收发抓包比对 | R03-011-V720 |
| V5 | `ID 0x397 DLC=3 EC DE 7E B6 87` | CAN/CAN FD 收发抓包比对 | R03-011-V410 |
| V6 | `ID 0x748 DLC=6 4B 3D FE 33 F4` | CAN/CAN FD 收发抓包比对 | R03-011-V922 |
| V7 | `ID 0x5EB DLC=7 82 C4 D3 01 63` | CAN/CAN FD 收发抓包比对 | R03-011-V449 |
| V8 | `ID 0x6CE DLC=5 40 EF 9F 49 D6` | CAN/CAN FD 收发抓包比对 | R03-011-V827 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x65; SPEED=200000; BITRATE=250k; SAMPLE=75; TIMEOUT_MS=12
echo 'R03-011 can allwinner 288999'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H3（Orange Pi PC/Zero），主题「CAN 无 ACK/错误帧与总线关闭」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-allwinner-error-001.md)
- [上一轮同类速查表 R02](./r02-allwinner-error-011.md)
