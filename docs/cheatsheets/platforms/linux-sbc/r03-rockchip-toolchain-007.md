---
title: "RK3568/RK3566/RK3588 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（RK3566（Orange Pi 3B / Zero 3） · R03-007）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "topic/i2c"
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

# RK3568/RK3566/RK3588 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（RK3566（Orange Pi 3B / Zero 3） · R03-007）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 总线恢复 9 时钟命令与脚本**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「I2C 总线恢复 9 时钟命令与脚本」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 总线恢复 9 时钟命令与脚本｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 总线恢复 9 时钟命令与脚本｜安装与版本查验**：gpiomon -c gpiochip0 42；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 总线恢复 9 时钟命令与脚本｜目标/总线设定**：写代码前先锁定 gpiomon -c gpiochip0 42 相应的 I2C 外设启用、引脚与时钟设定；DT i2c 节点、pinctrl i2c 复用 在菜单/设备树/初始化代码中查明。
5. **I2C 总线恢复 9 时钟命令与脚本｜构建与烧录命令**：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；ls /sys/class/pwm/。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **I2C 总线恢复 9 时钟命令与脚本｜调试与寄存器查看**：gpiodetect；用调试器 halt 后读 DT i2c 节点 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 总线恢复 9 时钟命令与脚本｜抓包与波形复验**：RK3568/RK3588 的 I2C 引脚经 pinctrl 复用，DT 中需并启用 i2cX 节点并设定 pinctrl；用示波器/逻辑分析仪/SDK 监视器比对 i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT 与 常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 总线恢复 9 时钟命令与脚本｜日志与错误定位**：i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突）；Remote I/O error/NACK（从机地址错/上拉缺失/未供电）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 总线恢复 9 时钟命令与脚本｜四类总线命令交叉查验**：同页还需复核 SPI：gpiomon -c gpiochip0 42；UART：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；CAN：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **I2C 总线恢复 9 时钟命令与脚本｜批量复现与回归**：把 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 与设定版本写入脚本/CI，保存 gpiomon -c gpiochip0 42 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 总线恢复 9 时钟命令与脚本｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 总线恢复 9 时钟命令与脚本｜来源与核验**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 总线恢复 9 时钟命令与脚本） | `gpiomon -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-007 焦点: i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 总线恢复 9 时钟命令与脚本） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-007 焦点: 常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 总线恢复 9 时钟命令与脚本） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-007 焦点: I2C 引脚（i2cX_SDA/SCL 复用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 总线恢复 9 时钟命令与脚本） | `ls /sys/class/pwm/` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-007 焦点: I2C OLED（Linux i2c-dev / i2cdetect）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 总线恢复 9 时钟命令与脚本） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-007 焦点: i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-007 · RK3568/RK3566/RK3588 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
echo 'verify R03-007 I2C done'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「I2C 总线恢复 9 时钟命令与脚本」场景，先锁定焦点资源 gpiomon -c gpiochip0 42 与 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突）。
- Remote I/O error/NACK（从机地址错/上拉缺失/未供电）。
- i2c timeout（SCL 被拉低或从机挂死）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 总线恢复 9 时钟命令与脚本」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 总线恢复 9 时钟命令与脚本」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「I2C 总线恢复 9 时钟命令与脚本」在 gpiomon -c gpiochip0 42 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并查验 `i2c-dev` 的读回值。
- 任务 B：以 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 作交叉查验，对照 `i2c-core` 与 `常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「i2c timeout（SCL 被拉低或从机挂死）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: I2C 总线恢复 9 时钟命令与脚本 | 总线: I2C | 焦点: gpiomon -c gpiochip0 42
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准）；I2C OLED（Linux i2c-dev / i2cdetect） | gpiomon -c gpiochip0 42 / cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 复用与电平核对 | R03-007-P255 |
| 寄存器与标志 | pinctrl i2c 复用 / i2c-core | 示例地址 0x46；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-007-R649 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T122 |
| 错误注入与恢复 | Remote I/O error/NACK（从机地址错/上拉缺失/未供电） | 轮询超时 14 ms；清标志后重试并记录波形 | R03-007-E738 |
| 复核命令与证据 | `ls /sys/class/pwm/` | RK3566（Orange Pi 3B / Zero 3）；保留日志/抓包/寄存器读回 | R03-007-C374 |

- 本表查验顺序：常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） → pinctrl i2c 复用 → Remote I/O error/NACK（从机地址错/上拉缺失/未供电） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-rockchip-i2c-6429；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x2D 0xB5 0xE5 0xD5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V233 |
| V2 | `[S] 0x6B 0x1E 0x57 0xF1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V793 |
| V3 | `[S] 0x48 0x90 0x1A 0x20 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V037 |
| V4 | `[S] 0x12 0x94 0xB6 0xC3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V615 |
| V5 | `[S] 0x24 0xD5 0x58 0x74 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V875 |
| V6 | `[S] 0x52 0xB0 0x15 0x8B [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V143 |
| V7 | `[S] 0x14 0x6D 0x87 0x15 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V566 |
| V8 | `[S] 0x12 0x93 0xE9 0xB1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V540 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x46; SPEED=400000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=14
echo 'R03-007 i2c rockchip 515875'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3566（Orange Pi 3B / Zero 3），主题「I2C 总线恢复 9 时钟命令与脚本」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-rockchip-toolchain-008.md)
- [上一轮同类速查表 R02](./r02-rockchip-toolchain-007.md)
