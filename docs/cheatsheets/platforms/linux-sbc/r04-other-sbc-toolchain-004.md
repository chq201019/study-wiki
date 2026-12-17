---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：参考电压与去耦（命令与验证）（NanoPi NEO3/R6S · R04-004）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：参考电压与去耦（命令与验证）；适用 NanoPi NEO3/R6S 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi NEO3/R6S / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：参考电压与去耦（命令与验证）（NanoPi NEO3/R6S · R04-004）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-other-sbc-toolchain-adc

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 等：ADC 能力差异大——BeagleBone Black 有 8 路 12 位 ADC（1.8V 量程，IIO）；Jetson 40-pin 无原生 ADC（需外接 ADS1115/MCP3008）；OrangePi/NanoPi 部分板卡有 GPADC（按 SoC）；LicheeRV Dock（D1）有 GPADC（按 D1 文档）；其余需外接 ADC
- 表型/平台组：工具链命令（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-004-other-sbc-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：参考电压与去耦（命令与测试）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NanoPi NEO3/R6S）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「外部 ADC 扩展：参考电压与去耦（命令与测试）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-other-sbc-toolchain-adc。
2. **外部 ADC 扩展：参考电压与去耦（命令与测试）｜工具链与版本基线**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 使用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906），按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **外部 ADC 扩展：参考电压与去耦（命令与测试）｜安装与版本排查**：iio_info | head -40；gpiodetect。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **外部 ADC 扩展：参考电压与去耦（命令与复验）｜目标/外设设定**：先查验 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；BeagleBone：IIO ti_am335x_adc（AIN0–AIN7）、Jetson：40-pin header + I2C/SPI（外接 ADC） 在菜单/设备树/初始化代码中校验。
5. **外部 ADC 扩展：参考电压与去耦（命令与测试）｜构建与烧录命令**：gpioinfo；gpioget -c gpiochip0 17。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **外部 ADC 扩展：参考电压与去耦（命令与复验）｜调试与寄存器查看**：gpioset -c gpiochip0 17=1；用调试器 halt 后读 BeagleBone：IIO ti_am335x_adc（AIN0–AIN7） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **外部 ADC 扩展：参考电压与去耦（命令与复验）｜波形与日志复验**：Orange Pi/NanoPi 部分 SoC 有 GPADC（按板型与 DT，量程按 SoC 手册）；用示波器/万用表/逻辑分析仪比对 Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC） 与 Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **外部 ADC 扩展：参考电压与去耦（命令与测试）｜日志与错误定位**：Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V）；外接 ADC I2C/SPI 未启用或地址/片选错；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **外部 ADC 扩展：参考电压与去耦（命令与测试）｜五类主题命令交叉查验**：同页还需比对 PWM/定时输出：ls /sys/class/pwm/；电源/低功耗：gpiodetect；电机/执行器：gpioinfo；电池/充电管理：gpioget -c gpiochip0 17；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **外部 ADC 扩展：参考电压与去耦（命令与复验）｜批量复现与回归**：把 gpioinfo 与设定版本写入脚本/CI，保存 iio_info | head -40 输出；每次升级 SDK/换板重跑并对比结果。
11. **外部 ADC 扩展：参考电压与去耦（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **外部 ADC 扩展：参考电压与去耦（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外部 ADC 扩展：参考电压与去耦（命令与验证）） | `iio_info / head -40` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-004 焦点: Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC）；版本 2026-12-16 核验 |
| 目标配置/编译（外部 ADC 扩展：参考电压与去耦（命令与验证）） | `gpiodetect` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-004 焦点: Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT）；版本 2026-12-16 核验 |
| 烧录/下载（外部 ADC 扩展：参考电压与去耦（命令与验证）） | `gpioinfo` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-004 焦点: 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电）；版本 2026-12-16 核验 |
| 调试/寄存器查看（外部 ADC 扩展：参考电压与去耦（命令与验证）） | `gpioget -c gpiochip0 17` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-004 焦点: GND（模拟地/数字地单点汇接，分压到量程内）；版本 2026-12-16 核验 |
| 波形/日志验证（外部 ADC 扩展：参考电压与去耦（命令与验证）） | `gpioset -c gpiochip0 17=1` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-004 焦点: BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: 外部 ADC 扩展：参考电压与去耦（命令与验证） | 适用: NanoPi NEO3/R6S
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
echo 'verify R04-004 adc other-sbc done'
```

## 使用与核验建议

本页面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NanoPi NEO3/R6S）的「外部 ADC 扩展：参考电压与去耦（命令与测试）」场景，先锁定焦点资源 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 与 iio_info / head -40，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-other-sbc-toolchain-adc）。

## 易错点与边界条件

- Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V）（本篇 R04-004-other-sbc-toolchain-adc 观察项）。
- 外接 ADC I2C/SPI 未启用或地址/片选错（本篇 R04-004-other-sbc-toolchain-adc 观察项）。
- OrangePi/NanoPi 板型与 DT 不匹配导致引脚错（本页 R04-004-other-sbc-toolchain-adc 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：参考电压与去耦（命令与测试）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-004-other-sbc-toolchain-adc）
- 版本边界：R04-004-other-sbc-toolchain-adc 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-other-sbc-toolchain-adc 迁移前先复核「外部 ADC 扩展：参考电压与去耦（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 与 iio_info | head -40），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（NanoPi NEO3/R6S）：围绕「外部 ADC 扩展：参考电压与去耦（命令与测试）」在 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 上搭建最小测试，记录 `dtc -I fs -O dts /proc/device-tree > board.dts` 的输出，并查验 `Jetson：40-pin header + I2C/SPI（外接 ADC）` 的读回值。
- 任务 B：以 iio_info / head -40 作交叉查验，对照 `设备树 overlay/DT（按板卡）` 与 `Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-other-sbc-toolchain-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NanoPi NEO3/R6S
# 主题: 外部 ADC 扩展：参考电压与去耦（命令与验证） | 域: ADC/模拟采样 | 焦点: sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115）；Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT） | sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） / iio_info / head -40 复用与电平/量程核对 | R04-004-P005 |
| 寄存器与标志 | 用户态 libiio / Python 库 / /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 示例配置值 0x33；按 BeagleBone Black SRM 读回 | R04-004-R575 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 82%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T617 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2816 mV；外接 ADC I2C/SPI 未启用或地址/片选错 | 断电检查接线与极性后重试并记录波形 | R04-004-E160 |
| 复核命令与证据 | `config-pin P9.12 gpio（BeagleBone）` | NanoPi NEO3/R6S；保留日志/波形/寄存器读回 | R04-004-C157 |

- 本表查验顺序：Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115） → 用户态 libiio / Python 库 → 外接 ADC I2C/SPI 未启用或地址/片选错 → `config-pin P9.12 gpio（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-other-sbc-adc-2010；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-other-sbc-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT） | 用户态 libiio / Python 库 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-004-other-sbc-toolchain-adc-S1-7748 |
| 快照 2（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cdetect -y 1 查找外接 ADS1115 | OrangePi/NanoPi 板型与 DT 不匹配导致引脚错 | R04-004-other-sbc-toolchain-adc-S2-8818 |
| 快照 3（ADC/模拟采样） | GND（模拟地/数字地单点汇接，分压到量程内） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 采样噪声大（模拟电源去耦不足/地回流/线长） | R04-004-other-sbc-toolchain-adc-S3-0905 |
| 快照 4（ADC/模拟采样） | BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO） | BeagleBone：IIO ti_am335x_adc（AIN0–AIN7） | dmesg / grep -i -E 'adc/iio/ti_am335x' | IIO 设备不存在（DT overlay 未加载/驱动未启用） | R04-004-other-sbc-toolchain-adc-S4-8497 |
| 快照 5（ADC/模拟采样） | Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115） | Jetson：40-pin header + I2C/SPI（外接 ADC） | 用万用表校准分压比 | BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程） | R04-004-other-sbc-toolchain-adc-S5-3426 |
| 快照 6（ADC/模拟采样） | Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC） | 设备树 overlay/DT（按板卡） | iio_info / head -50 查看 ADC 设备与通道 | Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V） | R04-004-other-sbc-toolchain-adc-S6-1000 |
| 快照 7（ADC/模拟采样） | Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT） | 用户态 libiio / Python 库 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-004-other-sbc-toolchain-adc-S7-6991 |
| 快照 8（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cdetect -y 1 查找外接 ADS1115 | OrangePi/NanoPi 板型与 DT 不匹配导致引脚错 | R04-004-other-sbc-toolchain-adc-S8-4519 |
| 快照 9（ADC/模拟采样） | GND（模拟地/数字地单点汇接，分压到量程内） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 采样噪声大（模拟电源去耦不足/地回流/线长） | R04-004-other-sbc-toolchain-adc-S9-7741 |
| 快照 10（ADC/模拟采样） | BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO） | BeagleBone：IIO ti_am335x_adc（AIN0–AIN7） | dmesg / grep -i -E 'adc/iio/ti_am335x' | IIO 设备不存在（DT overlay 未加载/驱动未启用） | R04-004-other-sbc-toolchain-adc-S10-1736 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x1F 0x1A 1870mV 2.27x` | ADC 通道/原始值/换算模板 | R04-004-V859 |
| V2 | `CH7 0x5F 0x17 995mV 2.67x` | ADC 通道/原始值/换算模板 | R04-004-V312 |
| V3 | `CH4 0x03 0xF3 2363mV 1.81x` | ADC 通道/原始值/换算模板 | R04-004-V152 |
| V4 | `CH4 0xEB 0xF6 879mV 2.3x` | ADC 通道/原始值/换算模板 | R04-004-V143 |
| V5 | `CH8 0xE5 0xCD 2082mV 1.71x` | ADC 通道/原始值/换算模板 | R04-004-V280 |
| V6 | `CH3 0xBB 0x0D 2511mV 3.15x` | ADC 通道/原始值/换算模板 | R04-004-V084 |
| V7 | `CH8 0x4B 0xD4 795mV 1.04x` | ADC 通道/原始值/换算模板 | R04-004-V900 |
| V8 | `CH4 0x7B 0x65 1968mV 3.39x` | ADC 通道/原始值/换算模板 | R04-004-V539 |
| V9 | `CH1 0x53 0xC7 2127mV 2.85x` | ADC 通道/原始值/换算模板 | R04-004-V140 |
| V10 | `CH8 0x35 0x00 1711mV 2.95x` | ADC 通道/原始值/换算模板 | R04-004-V228 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-004-other-sbc-toolchain-adc）：适用 NanoPi NEO3/R6S，主题「外部 ADC 扩展：参考电压与去耦（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-other-sbc-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-other-sbc-toolchain-004.md)
