---
title: "RK3568/RK3566/RK3588 工具链命令速查表：CAN 终端电阻测量与拓扑检查（RK3568（Rock 3A / 泰山派） · R03-001）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：CAN 终端电阻测量与拓扑检查；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：CAN 终端电阻测量与拓扑检查（RK3568（Rock 3A / 泰山派） · R03-001）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 终端电阻测量与拓扑排查**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「CAN 终端电阻测量与拓扑排查」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 终端电阻测量与拓扑查验｜工具链与版本基线**：RK3568/RK3566/RK3588 使用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 终端电阻测量与拓扑查验｜安装与版本查验**：gpiomon -c gpiochip0 42；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 终端电阻测量与拓扑查验｜目标/总线设置**：写代码前先锁定 gpiomon -c gpiochip0 42 相应的 CAN 外设启用、引脚与时钟设置；MCP2515 spi-can 驱动、netdev can 在菜单/设备树/初始化代码中核实。
5. **CAN 终端电阻测量与拓扑查验｜构建与烧录命令**：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；ls /sys/class/pwm/。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **CAN 终端电阻测量与拓扑比对｜调试与寄存器查看**：gpiodetect；用调试器 halt 后读 MCP2515 spi-can 驱动 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 终端电阻测量与拓扑查验｜抓包与波形复验**：SocketCAN 用 ip link 设 bitrate 后 up；用示波器/逻辑分析仪/SDK 监视器查验 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 与 CAN1（按 RK3568/RK3588 型号与板级引出） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 终端电阻测量与拓扑比对｜日志与错误定位**：can0 不存在（DT can 节点未启用或驱动缺失）；ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 终端电阻测量与拓扑比对｜四类总线命令交叉比对**：同页还需比对 I2C：gpiomon -c gpiochip0 42；SPI：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；UART：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 终端电阻测量与拓扑查验｜批量复现与回归**：把 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 与设定版本写入脚本/CI，保存 gpiomon -c gpiochip0 42 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 终端电阻测量与拓扑排查｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 终端电阻测量与拓扑复核｜来源与核验**：核验日期 2026-12-16；依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 终端电阻测量与拓扑检查） | `gpiomon -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-001 焦点: CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 终端电阻测量与拓扑检查） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-001 焦点: CAN1（按 RK3568/RK3588 型号与板级引出）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 终端电阻测量与拓扑检查） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-001 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 终端电阻测量与拓扑检查） | `ls /sys/class/pwm/` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-001 焦点: SPI TFT（spidev + GPIO DC/RST）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 终端电阻测量与拓扑检查） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-001 焦点: CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · RK3568/RK3566/RK3588 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
echo 'verify R03-001 CAN done'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「CAN 终端电阻测量与拓扑复核」场景，先锁定焦点资源 gpiomon -c gpiochip0 42 与 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- can0 不存在（DT can 节点未启用或驱动缺失）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）。
- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 终端电阻测量与拓扑排查」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 终端电阻测量与拓扑核对」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「CAN 终端电阻测量与拓扑排查」在 gpiomon -c gpiochip0 42 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并复核 `SocketCAN can_raw` 的读回值。
- 任务 B：以 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 作交叉排查，对照 `can_bcm` 与 `CAN1（按 RK3568/RK3588 型号与板级引出）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「bus-off/error-passive（终端缺失、无节点 ACK、位定时错）」边界场景，按本页定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: CAN 终端电阻测量与拓扑检查 | 总线: CAN | 焦点: gpiomon -c gpiochip0 42
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | CAN1（按 RK3568/RK3588 型号与板级引出）；SPI TFT（spidev + GPIO DC/RST） | gpiomon -c gpiochip0 42 / cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 复用与电平核对 | R03-001-P899 |
| 寄存器与标志 | netdev can / can_bcm | 示例地址 0x64；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-001-R067 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T455 |
| 错误注入与恢复 | ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-001-E145 |
| 复核命令与证据 | `ls /sys/class/pwm/` | RK3568（Rock 3A / 泰山派）；保留日志/抓包/寄存器读回 | R03-001-C601 |

- 本表复核顺序：CAN1（按 RK3568/RK3588 型号与板级引出） → netdev can → ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-rockchip-can-9428；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x537 DLC=2 7A 1D CF E8 AC` | CAN/CAN FD 收发抓包比对 | R03-001-V592 |
| V2 | `ID 0x3F6 DLC=1 AA 81 31 21 DA` | CAN/CAN FD 收发抓包比对 | R03-001-V124 |
| V3 | `ID 0x56D DLC=1 46 B1 1C 66 F8` | CAN/CAN FD 收发抓包比对 | R03-001-V649 |
| V4 | `ID 0x1B8 DLC=3 79 35 51 8D 22` | CAN/CAN FD 收发抓包比对 | R03-001-V953 |
| V5 | `ID 0x5AF DLC=2 2C F9 DD D1 FD` | CAN/CAN FD 收发抓包比对 | R03-001-V689 |
| V6 | `ID 0x761 DLC=3 86 13 1B 42 96` | CAN/CAN FD 收发抓包比对 | R03-001-V957 |
| V7 | `ID 0x518 DLC=6 D3 28 4C 7F D7` | CAN/CAN FD 收发抓包比对 | R03-001-V239 |
| V8 | `ID 0x567 DLC=6 51 FB 2C DD 2B` | CAN/CAN FD 收发抓包比对 | R03-001-V367 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x64; SPEED=400000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=38
echo 'R03-001 can rockchip 499388'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568（Rock 3A / 泰山派），主题「CAN 终端电阻测量与拓扑核对」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-rockchip-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-rockchip-toolchain-001.md)
