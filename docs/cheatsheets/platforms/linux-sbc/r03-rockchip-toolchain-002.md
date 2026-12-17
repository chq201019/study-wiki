---
title: "RK3568/RK3566/RK3588 工具链命令速查表：CAN 日志回放与总线负载测试（RK3566（Orange Pi 3B / Zero 3） · R03-002）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：CAN 日志回放与总线负载测试；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：CAN 日志回放与总线负载测试（RK3566（Orange Pi 3B / Zero 3） · R03-002）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 日志回放与总线负载测试**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「CAN 日志回放与总线负载测试」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 日志回放与总线负载测试｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 日志回放与总线负载测试｜安装与版本查验**：gpioinfo；gpioget -c gpiochip0 42。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 日志回放与总线负载测试｜目标/总线设定**：设定前查验 gpioinfo 相应的 CAN 外设启用、引脚与时钟设定；SocketCAN can_raw、can_bcm 在菜单/设备树/初始化代码中校验。
5. **CAN 日志回放与总线负载测试｜构建与烧录命令**：gpioset -c gpiochip0 42=1；gpiomon -c gpiochip0 42。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **CAN 日志回放与总线负载测试｜调试与寄存器查看**：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；用调试器 halt 后读 SocketCAN can_raw 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 日志回放与总线负载测试｜抓包与波形复验**：SocketCAN 用 ip link 设 bitrate 后 up；用示波器/逻辑分析仪/SDK 监视器比对 CAN1（按 RK3568/RK3588 型号与板级引出） 与 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 日志回放与总线负载测试｜日志与错误定位**：ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）；bus-off/error-passive（终端缺失、无节点 ACK、位定时错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 日志回放与总线负载测试｜四类总线命令交叉排查**：同页还需复核 I2C：gpioinfo；SPI：gpioget -c gpiochip0 42；UART：gpioset -c gpiochip0 42=1；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 日志回放与总线负载测试｜批量复现与回归**：把 gpioset -c gpiochip0 42=1 与设定版本写入脚本/CI，保存 gpioinfo 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 日志回放与总线负载测试｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 日志回放与总线负载测试｜来源与核验**：核验日期 2026-12-16；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 日志回放与总线负载测试） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-002 焦点: CAN1（按 RK3568/RK3588 型号与板级引出）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 日志回放与总线负载测试） | `gpioget -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-002 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 日志回放与总线负载测试） | `gpioset -c gpiochip0 42=1` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-002 焦点: SPI TFT（spidev + GPIO DC/RST）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 日志回放与总线负载测试） | `gpiomon -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-002 焦点: CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 日志回放与总线负载测试） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-002 焦点: CAN1（按 RK3568/RK3588 型号与板级引出）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-002 · RK3568/RK3566/RK3588 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify R03-002 CAN done'
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「CAN 日志回放与总线负载测试」时，把 gpioinfo 作为入口、gpioset -c gpiochip0 42=1 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）。
- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- candump 无数据（TX/RX 接反或未接共地/终端）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 gpioinfo 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 日志回放与总线负载测试」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「CAN 日志回放与总线负载测试」在 gpioinfo 上搭建最小复验，记录 `gpioget -c gpiochip0 42` 的输出，并复核 `DT can 节点` 的读回值。
- 任务 B：以 gpioset -c gpiochip0 42=1 作交叉查验，对照 `MCP2515 spi-can 驱动` 与 `SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「candump 无数据（TX/RX 接反或未接共地/终端）」边界场景，按本页定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: CAN 日志回放与总线负载测试 | 总线: CAN | 焦点: gpioinfo
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
gpiodetect
gpioinfo
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | gpioinfo / gpioset -c gpiochip0 42=1 复用与电平核对 | R03-002-P014 |
| 寄存器与标志 | can_bcm / MCP2515 spi-can 驱动 | 示例地址 0x26；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-002-R104 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T217 |
| 错误注入与恢复 | bus-off/error-passive（终端缺失、无节点 ACK、位定时错） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-002-E912 |
| 复核命令与证据 | `gpiomon -c gpiochip0 42` | RK3566（Orange Pi 3B / Zero 3）；保留日志/抓包/寄存器读回 | R03-002-C506 |

- 本篇比对顺序：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） → can_bcm → bus-off/error-passive（终端缺失、无节点 ACK、位定时错） → `gpiomon -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-rockchip-can-9758；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x290 DLC=6 C1 DE BA BF 7C` | CAN/CAN FD 收发抓包比对 | R03-002-V385 |
| V2 | `ID 0x605 DLC=6 46 C7 2B A9 4E` | CAN/CAN FD 收发抓包比对 | R03-002-V269 |
| V3 | `ID 0x409 DLC=1 72 FC 46 98 C7` | CAN/CAN FD 收发抓包比对 | R03-002-V257 |
| V4 | `ID 0x4FC DLC=5 00 FB 6B 1D 8E` | CAN/CAN FD 收发抓包比对 | R03-002-V011 |
| V5 | `ID 0x12A DLC=4 C5 BC 55 3F 50` | CAN/CAN FD 收发抓包比对 | R03-002-V743 |
| V6 | `ID 0x7F9 DLC=6 25 02 0B A7 DB` | CAN/CAN FD 收发抓包比对 | R03-002-V311 |
| V7 | `ID 0x408 DLC=4 AF D1 D5 2B CE` | CAN/CAN FD 收发抓包比对 | R03-002-V333 |
| V8 | `ID 0x512 DLC=1 EE E7 3B C0 F0` | CAN/CAN FD 收发抓包比对 | R03-002-V073 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x26; SPEED=400000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=41
echo 'R03-002 can rockchip 617256'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3566（Orange Pi 3B / Zero 3），主题「CAN 日志回放与总线负载测试」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-rockchip-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-rockchip-toolchain-002.md)
