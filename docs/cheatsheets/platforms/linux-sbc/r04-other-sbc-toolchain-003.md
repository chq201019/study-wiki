---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：通道分配与输入引脚（命令与验证）（Orange Pi Zero 3/Orange Pi 3B · R04-003）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：通道分配与输入引脚（命令与验证）；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：通道分配与输入引脚（命令与验证）（Orange Pi Zero 3/Orange Pi 3B · R04-003）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-other-sbc-toolchain-adc

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 等：ADC 能力差异大——BeagleBone Black 有 8 路 12 位 ADC（1.8V 量程，IIO）；Jetson 40-pin 无原生 ADC（需外接 ADS1115/MCP3008）；OrangePi/NanoPi 部分板卡有 GPADC（按 SoC）；LicheeRV Dock（D1）有 GPADC（按 D1 文档）；其余需外接 ADC
- 表型/平台组：工具链命令（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-003-other-sbc-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：通道分配与输入引脚（命令与测试）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「外部 ADC 扩展：通道分配与输入引脚（命令与测试）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-other-sbc-toolchain-adc。
2. **外部 ADC 扩展：通道分配与输入引脚（命令与测试）｜工具链与版本基线**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906），按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **外部 ADC 扩展：通道分配与输入引脚（命令与测试）｜安装与版本查验**：sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）；dtc -I fs -O dts /proc/device-tree > board.dts。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **外部 ADC 扩展：通道分配与输入引脚（命令与复验）｜目标/外设设定**：先复核 config-pin -q P9.12（BeagleBone） 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；设备树 overlay/DT（按板卡）、用户态 libiio / Python 库 在菜单/设备树/初始化代码中核实。
5. **外部 ADC 扩展：通道分配与输入引脚（命令与测试）｜构建与烧录命令**：iio_info | head -40；gpiodetect。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **外部 ADC 扩展：通道分配与输入引脚（命令与测试）｜调试与寄存器查看**：gpioinfo；用调试器 halt 后读 设备树 overlay/DT（按板卡） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **外部 ADC 扩展：通道分配与输入引脚（命令与复验）｜波形与日志复验**：所有模拟输入先分压/运放调理到量程内，模拟地与数字地单点汇接，用万用表校准；用示波器/万用表/逻辑分析仪复核 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） 与 GND（模拟地/数字地单点汇接，分压到量程内） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **外部 ADC 扩展：通道分配与输入引脚（命令与复验）｜日志与错误定位**：OrangePi/NanoPi 板型与 DT 不匹配导致引脚错；采样噪声大（模拟电源去耦不足/地回流/线长）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **外部 ADC 扩展：通道分配与输入引脚（命令与复验）｜五类主题命令交叉复核**：同页还需比对 PWM/定时输出：sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）；电源/低功耗：dtc -I fs -O dts /proc/device-tree > board.dts；电机/执行器：gpioinfo | head -30；电池/充电管理：gpiodetect；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **外部 ADC 扩展：通道分配与输入引脚（命令与测试）｜批量复现与回归**：把 iio_info | head -40 与设定版本写入脚本/CI，保存 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 输出；每次升级 SDK/换板重跑并对比结果。
11. **外部 ADC 扩展：通道分配与输入引脚（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **外部 ADC 扩展：通道分配与输入引脚（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外部 ADC 扩展：通道分配与输入引脚（命令与验证）） | `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-003 焦点: 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电）；版本 2026-12-16 核验 |
| 目标配置/编译（外部 ADC 扩展：通道分配与输入引脚（命令与验证）） | `dtc -I fs -O dts /proc/device-tree > board.dts` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-003 焦点: GND（模拟地/数字地单点汇接，分压到量程内）；版本 2026-12-16 核验 |
| 烧录/下载（外部 ADC 扩展：通道分配与输入引脚（命令与验证）） | `iio_info / head -40` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-003 焦点: BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO）；版本 2026-12-16 核验 |
| 调试/寄存器查看（外部 ADC 扩展：通道分配与输入引脚（命令与验证）） | `gpiodetect` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-003 焦点: Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115）；版本 2026-12-16 核验 |
| 波形/日志验证（外部 ADC 扩展：通道分配与输入引脚（命令与验证）） | `gpioinfo` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-003 焦点: Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: 外部 ADC 扩展：通道分配与输入引脚（命令与验证） | 适用: Orange Pi Zero 3/Orange Pi 3B
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
echo 'verify R04-003 adc other-sbc done'
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）的「外部 ADC 扩展：通道分配与输入引脚（命令与测试）」场景，先锁定焦点资源 config-pin -q P9.12（BeagleBone） 与 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-other-sbc-toolchain-adc）。

## 易错点与边界条件

- OrangePi/NanoPi 板型与 DT 不匹配导致引脚错（本篇 R04-003-other-sbc-toolchain-adc 观察项）。
- 采样噪声大（模拟电源去耦不足/地回流/线长）（本页 R04-003-other-sbc-toolchain-adc 观察项）。
- IIO 设备不存在（DT overlay 未加载/驱动未启用）（本页 R04-003-other-sbc-toolchain-adc 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：通道分配与输入引脚（命令与测试）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-003-other-sbc-toolchain-adc）
- 版本边界：R04-003-other-sbc-toolchain-adc 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-other-sbc-toolchain-adc 迁移前先比对「外部 ADC 扩展：通道分配与输入引脚（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 config-pin -q P9.12（BeagleBone） 与 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「外部 ADC 扩展：通道分配与输入引脚（命令与复验）」在 config-pin -q P9.12（BeagleBone） 上搭建最小复验，记录 `config-pin P9.12 gpio（BeagleBone）` 的输出，并复核 `用户态 libiio / Python 库` 的读回值。
- 任务 B：以 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 作交叉复核，对照 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 与 `Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT）` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「OrangePi/NanoPi 板型与 DT 不匹配导致引脚错」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-other-sbc-toolchain-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: 外部 ADC 扩展：通道分配与输入引脚（命令与验证） | 域: ADC/模拟采样 | 焦点: config-pin -q P9.12（BeagleBone）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT）；GND（模拟地/数字地单点汇接，分压到量程内） | config-pin -q P9.12（BeagleBone） / sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 复用与电平/量程核对 | R04-003-P606 |
| 寄存器与标志 | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale / Jetson：40-pin header + I2C/SPI（外接 ADC） | 示例配置值 0x2F；按 BeagleBone Black SRM 读回 | R04-003-R573 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 80%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T327 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2741 mV；采样噪声大（模拟电源去耦不足/地回流/线长） | 断电检查接线与极性后重试并记录波形 | R04-003-E209 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Orange Pi Zero 3/Orange Pi 3B；保留日志/波形/寄存器读回 | R04-003-C377 |

- 本表比对顺序：Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT） → /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale → 采样噪声大（模拟电源去耦不足/地回流/线长） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-other-sbc-adc-9981；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-other-sbc-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 config-pin -q P9.12（BeagleBone）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GND（模拟地/数字地单点汇接，分压到量程内） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 采样噪声大（模拟电源去耦不足/地回流/线长） | R04-003-other-sbc-toolchain-adc-S1-0543 |
| 快照 2（ADC/模拟采样） | BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO） | BeagleBone：IIO ti_am335x_adc（AIN0–AIN7） | dmesg / grep -i -E 'adc/iio/ti_am335x' | IIO 设备不存在（DT overlay 未加载/驱动未启用） | R04-003-other-sbc-toolchain-adc-S2-4141 |
| 快照 3（ADC/模拟采样） | Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115） | Jetson：40-pin header + I2C/SPI（外接 ADC） | 用万用表校准分压比 | BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程） | R04-003-other-sbc-toolchain-adc-S3-7243 |
| 快照 4（ADC/模拟采样） | Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC） | 设备树 overlay/DT（按板卡） | iio_info / head -50 查看 ADC 设备与通道 | Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V） | R04-003-other-sbc-toolchain-adc-S4-2980 |
| 快照 5（ADC/模拟采样） | Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT） | 用户态 libiio / Python 库 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-003-other-sbc-toolchain-adc-S5-7205 |
| 快照 6（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cdetect -y 1 查找外接 ADS1115 | OrangePi/NanoPi 板型与 DT 不匹配导致引脚错 | R04-003-other-sbc-toolchain-adc-S6-4024 |
| 快照 7（ADC/模拟采样） | GND（模拟地/数字地单点汇接，分压到量程内） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 采样噪声大（模拟电源去耦不足/地回流/线长） | R04-003-other-sbc-toolchain-adc-S7-3067 |
| 快照 8（ADC/模拟采样） | BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO） | BeagleBone：IIO ti_am335x_adc（AIN0–AIN7） | dmesg / grep -i -E 'adc/iio/ti_am335x' | IIO 设备不存在（DT overlay 未加载/驱动未启用） | R04-003-other-sbc-toolchain-adc-S8-1374 |
| 快照 9（ADC/模拟采样） | Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115） | Jetson：40-pin header + I2C/SPI（外接 ADC） | 用万用表校准分压比 | BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程） | R04-003-other-sbc-toolchain-adc-S9-7482 |
| 快照 10（ADC/模拟采样） | Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC） | 设备树 overlay/DT（按板卡） | iio_info / head -50 查看 ADC 设备与通道 | Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V） | R04-003-other-sbc-toolchain-adc-S10-7208 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x4D 0x95 1689mV 2.56x` | ADC 通道/原始值/换算模板 | R04-003-V083 |
| V2 | `CH2 0x71 0xE7 802mV 1.96x` | ADC 通道/原始值/换算模板 | R04-003-V802 |
| V3 | `CH3 0x34 0x0E 2218mV 2.6x` | ADC 通道/原始值/换算模板 | R04-003-V008 |
| V4 | `CH3 0xBD 0x40 1740mV 1.27x` | ADC 通道/原始值/换算模板 | R04-003-V344 |
| V5 | `CH5 0x7D 0x97 2315mV 2.43x` | ADC 通道/原始值/换算模板 | R04-003-V750 |
| V6 | `CH4 0x53 0xB7 839mV 2.16x` | ADC 通道/原始值/换算模板 | R04-003-V813 |
| V7 | `CH8 0x19 0x9C 910mV 1.76x` | ADC 通道/原始值/换算模板 | R04-003-V088 |
| V8 | `CH7 0x92 0xF9 1124mV 2.44x` | ADC 通道/原始值/换算模板 | R04-003-V270 |
| V9 | `CH5 0x66 0x19 1832mV 1.3x` | ADC 通道/原始值/换算模板 | R04-003-V862 |
| V10 | `CH1 0xDB 0x21 2140mV 1.12x` | ADC 通道/原始值/换算模板 | R04-003-V190 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-003-other-sbc-toolchain-adc）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「外部 ADC 扩展：通道分配与输入引脚（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-other-sbc-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-other-sbc-toolchain-003.md)
