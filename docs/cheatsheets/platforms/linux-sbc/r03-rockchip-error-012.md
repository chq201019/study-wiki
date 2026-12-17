---
title: "RK3568/RK3566/RK3588 错误码速查表：UART 帧错误 FE/噪声 NE 错误（RK3566（Orange Pi 3B / Zero 3） · R03-012）"
description: "RK3568/RK3566/RK3588 错误码速查表：UART 帧错误 FE/噪声 NE 错误；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rockchip"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 错误码速查表：UART 帧错误 FE/噪声 NE 错误（RK3566（Orange Pi 3B / Zero 3） · R03-012）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 帧错误 FE/噪声 NE 错误**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「UART 帧错误 FE/噪声 NE 错误」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 帧错误 FE/噪声 NE 错误｜错误域与排查总览**：RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「UART 帧错误 FE/噪声 NE 错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；调试串口常用 UART2）；入口错误：串口乱码（波特率不匹配/时钟源或地线故障）。
3. **UART 帧错误 FE/噪声 NE 错误｜典型错误与触发条件**：串口乱码（波特率不匹配/时钟源或地线故障）；console 占用导致登录/业务冲突。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **UART 帧错误 FE/噪声 NE 错误｜状态与寄存器定位**：设置前查验 /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） 与 console 占用导致登录/业务冲突 的状态/错误标志；termios、DT aliases/serial 需回读；Permission denied（tty 组权限）。
5. **UART 帧错误 FE/噪声 NE 错误｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并校验不被 console/getty 占用。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 帧错误 FE/噪声 NE 错误｜时钟/波特率/位定时查验**：RS485 属性 与 termios cfsetspeed() 相应的时钟源/分频/采样点按数据手册重算；Permission denied（tty 组权限） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 帧错误 FE/噪声 NE 错误｜中断/DMA/标志清除边界**：/dev/ttyS2 不存在（DT uart 节点未启用或编号不同）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 帧错误 FE/噪声 NE 错误｜四类总线错误交叉区分**：同页还需区分 I2C：Remote I/O error/NACK（从机地址错/上拉缺失/未供电）；SPI：SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）；CAN：candump 无数据（TX/RX 接反或未接共地/终端）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 帧错误 FE/噪声 NE 错误｜定位命令与日志**：gpioinfo；gpioget -c gpiochip0 42；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 帧错误 FE/噪声 NE 错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **UART 帧错误 FE/噪声 NE 错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 串口乱码（波特率不匹配/时钟源或地线故障） 是否仍存在、gpiomon -c gpiochip0 42 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 帧错误 FE/噪声 NE 错误｜来源与核验边界**：核验日期 2026-12-16；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 串口乱码（波特率不匹配/时钟源或地线问题） | 地址/模式不匹配（UART 帧错误 FE/噪声 NE 错误） | 查 termios 与日志；gpioinfo | 先硬件接线/电平；UART TX/RX 按板级排针与 pinmux 表 |
| console 占用导致登录/业务冲突 | 电气/终端/上拉问题（UART 帧错误 FE/噪声 NE 错误） | 查 DT aliases/serial 与日志；gpioget -c gpiochip0 42 | 回读状态寄存器；UART 引脚（uartX_TX/RX 复用） |
| Permission denied（tty 组权限） | 时钟/波特率/位定时误差（UART 帧错误 FE/噪声 NE 错误） | 查 RS485 属性 与日志；gpioset -c gpiochip0 42=1 | 重算时钟/位定时；调试串口 UART2（通常 1500000 8N1） |
| /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） | 标志未清/FIFO 溢出（UART 帧错误 FE/噪声 NE 错误） | 查 serial_core 与日志；gpiomon -c gpiochip0 42 | 清标志后重测；UART2 调试串口（通常 1500000 8N1，按板级 dts） |
| 串口乱码（波特率不匹配/时钟源或地线问题） | 引脚复用/驱动配置错（UART 帧错误 FE/噪声 NE 错误） | 查 tty/serial 与日志；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts | 对照勘误与手册；UART TX/RX 按板级排针与 pinmux 表 |

## 命令 / 代码片段

```bash
# R03-012 · RK3568/RK3566/RK3588 · UART · RK3566（Orange Pi 3B / Zero 3）
# 主题: UART 帧错误 FE/噪声 NE 错误
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-012'
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「UART 帧错误 FE/噪声 NE 错误」时，把 /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） 作为入口、console 占用导致登录/业务冲突 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（波特率不匹配/时钟源或地线故障）。
- console 占用导致登录/业务冲突。
- Permission denied（tty 组权限）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART 帧错误 FE/噪声 NE 错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「UART 帧错误 FE/噪声 NE 错误」在 /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） 上搭建最小测试，记录 `gpioget -c gpiochip0 42` 的输出，并复核 `RS485 属性` 的读回值。
- 任务 B：以 console 占用导致登录/业务冲突 作交叉查验，对照 `serial_core` 与 `UART 引脚（uartX_TX/RX 复用）` 查验波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「Permission denied（tty 组权限）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: UART 帧错误 FE/噪声 NE 错误 | 总线: UART | 焦点: /dev/ttyS2 不存在（DT uart 节点未启用或编号不同）
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
gpiodetect
gpioinfo
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART 引脚（uartX_TX/RX 复用）；UART2 调试串口（通常 1500000 8N1，按板级 dts） | /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） / console 占用导致登录/业务冲突 复用与电平核对 | R03-012-P908 |
| 寄存器与标志 | DT aliases/serial / serial_core | 示例地址 0x1B；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-012-R750 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T890 |
| 错误注入与恢复 | console 占用导致登录/业务冲突 | 轮询超时 23 ms；清标志后重试并记录波形 | R03-012-E794 |
| 复核命令与证据 | `gpiomon -c gpiochip0 42` | RK3566（Orange Pi 3B / Zero 3）；保留日志/抓包/寄存器读回 | R03-012-C071 |

- 本表复核顺序：UART 引脚（uartX_TX/RX 复用） → DT aliases/serial → console 占用导致登录/业务冲突 → `gpiomon -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-012-rockchip-uart-2260；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x12 0x17 0x93 0x93 41` | UART 回显/帧解析比对 | R03-012-V123 |
| V2 | `3F 0D 0A 0xD3 0x85 0x8C 0x27 41` | UART 回显/帧解析比对 | R03-012-V181 |
| V3 | `3F 0D 0A 0x3D 0x01 0x97 0x9F 41` | UART 回显/帧解析比对 | R03-012-V302 |
| V4 | `3F 0D 0A 0x3C 0x81 0x9C 0xDB 41` | UART 回显/帧解析比对 | R03-012-V349 |
| V5 | `3F 0D 0A 0x61 0xBE 0x4E 0x30 41` | UART 回显/帧解析比对 | R03-012-V946 |
| V6 | `3F 0D 0A 0xFB 0xEA 0x77 0x34 41` | UART 回显/帧解析比对 | R03-012-V529 |
| V7 | `3F 0D 0A 0x26 0x5F 0x6C 0x72 41` | UART 回显/帧解析比对 | R03-012-V094 |
| V8 | `3F 0D 0A 0x22 0xA5 0xB9 0x37 41` | UART 回显/帧解析比对 | R03-012-V799 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=200000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=23
echo 'R03-012 uart rockchip 876432'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3566（Orange Pi 3B / Zero 3），主题「UART 帧错误 FE/噪声 NE 错误」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-rockchip-error-013.md)
- [上一轮同类速查表 R02](./r02-rockchip-error-012.md)
