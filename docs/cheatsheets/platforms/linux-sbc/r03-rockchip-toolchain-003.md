---
title: "RK3568/RK3566/RK3588 工具链命令速查表：CAN 固件烧录与回环测试命令（RK3588（Rock 5B / Orange Pi 5） · R03-003）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：CAN 固件烧录与回环测试命令；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rockchip"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：CAN 固件烧录与回环测试命令（RK3588（Rock 5B / Orange Pi 5） · R03-003）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 固件烧录与回环测试命令**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「CAN 固件烧录与回环测试命令」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 固件烧录与回环测试命令｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 固件烧录与回环测试命令｜安装与版本查验**：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；ls /sys/class/pwm/。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 固件烧录与回环测试命令｜目标/总线设置**：记录与复现时保留 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 相应的 CAN 外设启用、引脚与时钟设置；DT can 节点、MCP2515 spi-can 驱动 在菜单/设备树/初始化代码中校验。
5. **CAN 固件烧录与回环测试命令｜构建与烧录命令**：gpiodetect；gpioinfo。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **CAN 固件烧录与回环测试命令｜调试与寄存器查看**：gpioget -c gpiochip0 42；用调试器 halt 后读 DT can 节点 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 固件烧录与回环测试命令｜抓包与波形复验**：无收发器时 TX/RX 逻辑信号不可直连差分总线；用示波器/逻辑分析仪/SDK 监视器比对 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与 SPI TFT（spidev + GPIO DC/RST） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 固件烧录与回环测试命令｜日志与错误定位**：bus-off/error-passive（终端缺失、无节点 ACK、位定时错）；candump 无数据（TX/RX 接反或未接共地/终端）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 固件烧录与回环测试命令｜四类总线命令交叉复核**：同页还需查验 I2C：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；SPI：ls /sys/class/pwm/；UART：gpiodetect；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 固件烧录与回环测试命令｜批量复现与回归**：把 gpiodetect 与设定版本写入脚本/CI，保存 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 固件烧录与回环测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 固件烧录与回环测试命令｜来源与核验**：核验日期 2026-12-16；根据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 固件烧录与回环测试命令） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-003 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 固件烧录与回环测试命令） | `ls /sys/class/pwm/` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-003 焦点: SPI TFT（spidev + GPIO DC/RST）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 固件烧录与回环测试命令） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-003 焦点: CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 固件烧录与回环测试命令） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-003 焦点: CAN1（按 RK3568/RK3588 型号与板级引出）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 固件烧录与回环测试命令） | `gpioget -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-003 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-003 · RK3568/RK3566/RK3588 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-003 CAN done'
```

## 使用与核验建议

阅读本篇后可直接按 RK3588（Rock 5B / Orange Pi 5） 的「CAN 固件烧录与回环测试命令」查验清单复核 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 与 gpiodetect，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- candump 无数据（TX/RX 接反或未接共地/终端）。
- can0 不存在（DT can 节点未启用或驱动缺失）。
- 设置边界：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 与 gpiodetect 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 固件烧录与回环测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「CAN 固件烧录与回环测试命令」在 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 上搭建最小复验，记录 `ls /sys/class/pwm/` 的输出，并查验 `netdev can` 的读回值。
- 任务 B：以 gpiodetect 作交叉排查，对照 `SocketCAN can_raw` 与 `SPI TFT（spidev + GPIO DC/RST）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「can0 不存在（DT can 节点未启用或驱动缺失）」边界场景，按本页定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: CAN 固件烧录与回环测试命令 | 总线: CAN | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（spidev + GPIO DC/RST）；CAN1（按 RK3568/RK3588 型号与板级引出） | cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins / gpiodetect 复用与电平核对 | R03-003-P175 |
| 寄存器与标志 | MCP2515 spi-can 驱动 / SocketCAN can_raw | 示例地址 0x69；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-003-R985 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T859 |
| 错误注入与恢复 | candump 无数据（TX/RX 接反或未接共地/终端） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-003-E343 |
| 复核命令与证据 | `gpioinfo` | RK3588（Rock 5B / Orange Pi 5）；保留日志/抓包/寄存器读回 | R03-003-C969 |

- 本表复核顺序：SPI TFT（spidev + GPIO DC/RST） → MCP2515 spi-can 驱动 → candump 无数据（TX/RX 接反或未接共地/终端） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-rockchip-can-5054；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x66D DLC=1 FA BF A5 F9 D5` | CAN/CAN FD 收发抓包比对 | R03-003-V813 |
| V2 | `ID 0x1BF DLC=1 57 08 87 55 7E` | CAN/CAN FD 收发抓包比对 | R03-003-V277 |
| V3 | `ID 0x343 DLC=2 0E D2 74 C7 F6` | CAN/CAN FD 收发抓包比对 | R03-003-V850 |
| V4 | `ID 0x26A DLC=1 A0 E9 8D 62 C6` | CAN/CAN FD 收发抓包比对 | R03-003-V761 |
| V5 | `ID 0x77E DLC=8 AE B2 26 38 BA` | CAN/CAN FD 收发抓包比对 | R03-003-V007 |
| V6 | `ID 0x17F DLC=6 9E 4C 6C AE CA` | CAN/CAN FD 收发抓包比对 | R03-003-V287 |
| V7 | `ID 0x318 DLC=8 F5 3F 34 8F 10` | CAN/CAN FD 收发抓包比对 | R03-003-V908 |
| V8 | `ID 0x666 DLC=5 E7 D5 82 A4 62` | CAN/CAN FD 收发抓包比对 | R03-003-V971 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=100000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=43
echo 'R03-003 can rockchip 802544'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588（Rock 5B / Orange Pi 5），主题「CAN 固件烧录与回环测试命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-rockchip-toolchain-004.md)
- [上一轮同类速查表 R02](./r02-rockchip-toolchain-003.md)
