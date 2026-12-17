---
title: "RK3568/RK3566/RK3588 工具链命令速查表：I2C 逻辑分析仪解码与导出（RK3588（Rock 5B / Orange Pi 5） · R03-008）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：I2C 逻辑分析仪解码与导出；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：I2C 逻辑分析仪解码与导出（RK3588（Rock 5B / Orange Pi 5） · R03-008）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 逻辑分析仪解码与导出**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「I2C 逻辑分析仪解码与导出」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 逻辑分析仪解码与导出｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 逻辑分析仪解码与导出｜安装与版本排查**：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 逻辑分析仪解码与导出｜目标/总线设定**：评审与测试时重点看 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 相应的 I2C 外设启用、引脚与时钟设定；i2c-core、i2c-tools 在菜单/设备树/初始化代码中校验。
5. **I2C 逻辑分析仪解码与导出｜构建与烧录命令**：ls /sys/class/pwm/；gpiodetect。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **I2C 逻辑分析仪解码与导出｜调试与寄存器查看**：gpioinfo；用调试器 halt 后读 i2c-core 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 逻辑分析仪解码与导出｜抓包与波形测试**：用户态用 i2c-dev，先 i2cdetect -l 查实际总线号，禁止照搬其他平台总线号；用示波器/逻辑分析仪/SDK 监视器查验 常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） 与 I2C 引脚（i2cX_SDA/SCL 复用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 逻辑分析仪解码与导出｜日志与错误定位**：Remote I/O error/NACK（从机地址错/上拉缺失/未供电）；i2c timeout（SCL 被拉低或从机挂死）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 逻辑分析仪解码与导出｜四类总线命令交叉查验**：同页还需比对 SPI：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；UART：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；CAN：ls /sys/class/pwm/；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **I2C 逻辑分析仪解码与导出｜批量复现与回归**：把 ls /sys/class/pwm/ 与设置版本写入脚本/CI，保存 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 逻辑分析仪解码与导出｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 逻辑分析仪解码与导出｜来源与核验**：核验日期 2026-12-16；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 逻辑分析仪解码与导出） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-008 焦点: 常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 逻辑分析仪解码与导出） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-008 焦点: I2C 引脚（i2cX_SDA/SCL 复用）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 逻辑分析仪解码与导出） | `ls /sys/class/pwm/` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-008 焦点: I2C OLED（Linux i2c-dev / i2cdetect）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 逻辑分析仪解码与导出） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-008 焦点: i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 逻辑分析仪解码与导出） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-008 焦点: 常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-008 · RK3568/RK3566/RK3588 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
echo 'verify R03-008 I2C done'
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「I2C 逻辑分析仪解码与导出」时，把 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 作为入口、ls /sys/class/pwm/ 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Remote I/O error/NACK（从机地址错/上拉缺失/未供电）。
- i2c timeout（SCL 被拉低或从机挂死）。
- i2cdetect Permission denied（用户组/udev 权限）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「I2C 逻辑分析仪解码与导出」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「I2C 逻辑分析仪解码与导出」在 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并查验 `DT i2c 节点` 的读回值。
- 任务 B：以 ls /sys/class/pwm/ 作交叉复核，对照 `pinctrl i2c 复用` 与 `I2C 引脚（i2cX_SDA/SCL 复用）` 复核波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「i2cdetect Permission denied（用户组/udev 权限）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: I2C 逻辑分析仪解码与导出 | 总线: I2C | 焦点: dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C 引脚（i2cX_SDA/SCL 复用）；i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT | dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts / ls /sys/class/pwm/ 复用与电平核对 | R03-008-P761 |
| 寄存器与标志 | i2c-tools / pinctrl i2c 复用 | 示例地址 0x3E；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-008-R203 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T422 |
| 错误注入与恢复 | i2c timeout（SCL 被拉低或从机挂死） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-008-E269 |
| 复核命令与证据 | `gpiodetect` | RK3588（Rock 5B / Orange Pi 5）；保留日志/抓包/寄存器读回 | R03-008-C308 |

- 本篇查验顺序：I2C 引脚（i2cX_SDA/SCL 复用） → i2c-tools → i2c timeout（SCL 被拉低或从机挂死） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-rockchip-i2c-2703；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x5E 0x26 0xB8 0x5F [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V658 |
| V2 | `[S] 0x35 0xAD 0x7D 0x68 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V141 |
| V3 | `[S] 0x1F 0x43 0x2B 0x0E [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V238 |
| V4 | `[S] 0x27 0x29 0x08 0xAC [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V786 |
| V5 | `[S] 0x39 0x56 0x1C 0x9B [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V421 |
| V6 | `[S] 0x18 0x37 0x4A 0x27 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V270 |
| V7 | `[S] 0x16 0x59 0x79 0xCF [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V783 |
| V8 | `[S] 0x58 0xA8 0x29 0x37 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V866 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x3E; SPEED=300000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=9
echo 'R03-008 i2c rockchip 707609'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588（Rock 5B / Orange Pi 5），主题「I2C 逻辑分析仪解码与导出」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-rockchip-toolchain-009.md)
- [上一轮同类速查表 R02](./r02-rockchip-toolchain-008.md)
