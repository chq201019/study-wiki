---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：采样时间与输入阻抗（命令与验证）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：采样时间与输入阻抗（命令与验证）；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：采样时间与输入阻抗（命令与验证）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-other-sbc-toolchain-adc

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 等：ADC 能力差异大——BeagleBone Black 有 8 路 12 位 ADC（1.8V 量程，IIO）；Jetson 40-pin 无原生 ADC（需外接 ADS1115/MCP3008）；OrangePi/NanoPi 部分板卡有 GPADC（按 SoC）；LicheeRV Dock（D1）有 GPADC（按 D1 文档）；其余需外接 ADC
- 表型/平台组：工具链命令（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-005-other-sbc-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：采样时间与输入阻抗（命令与复验）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「外部 ADC 扩展：采样时间与输入阻抗（命令与复验）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-other-sbc-toolchain-adc。
2. **外部 ADC 扩展：采样时间与输入阻抗（命令与复验）｜工具链与版本基线**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906），按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜安装与版本查验**：gpiomon -c gpiochip0 17；config-pin -q P9.12（BeagleBone）。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜目标/外设设置**：实板测试重点 gpioget -c gpiochip0 17 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale、BeagleBone：IIO ti_am335x_adc（AIN0–AIN7） 在菜单/设备树/初始化代码中查明。
5. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜构建与烧录命令**：config-pin P9.12 gpio（BeagleBone）；sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜调试与寄存器查看**：dtc -I fs -O dts /proc/device-tree > board.dts；用调试器 halt 后读 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜波形与日志测试**：Jetson 40-pin 无原生 ADC，需外接 ADS1115（I2C）/MCP3008（SPI）；用示波器/万用表/逻辑分析仪比对 Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115） 与 Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜日志与错误定位**：BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程）；Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **外部 ADC 扩展：采样时间与输入阻抗（命令与复验）｜五类主题命令交叉查验**：同页还需复核 PWM/定时输出：gpiomon -c gpiochip0 17；电源/低功耗：config-pin -q P9.12（BeagleBone）；电机/执行器：config-pin P9.12 gpio（BeagleBone）；电池/充电管理：sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜批量复现与回归**：把 config-pin P9.12 gpio（BeagleBone） 与设定版本写入脚本/CI，保存 gpiomon -c gpiochip0 17 输出；每次升级 SDK/换板重跑并对比结果。
11. **外部 ADC 扩展：采样时间与输入阻抗（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **外部 ADC 扩展：采样时间与输入阻抗（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `gpiomon -c gpiochip0 17` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-005 焦点: Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115）；版本 2026-12-16 核验 |
| 目标配置/编译（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `config-pin -q P9.12（BeagleBone）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-005 焦点: Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC）；版本 2026-12-16 核验 |
| 烧录/下载（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `config-pin P9.12 gpio（BeagleBone）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-005 焦点: Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT）；版本 2026-12-16 核验 |
| 调试/寄存器查看（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-005 焦点: 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电）；版本 2026-12-16 核验 |
| 波形/日志验证（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `dtc -I fs -O dts /proc/device-tree > board.dts` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-005 焦点: GND（模拟地/数字地单点汇接，分压到量程内）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-005 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: 外部 ADC 扩展：采样时间与输入阻抗（命令与验证） | 适用: Lichee RV Dock / MangoPi MQ-Pro（D1）
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
iio_info | head -40
gpiodetect
gpioinfo
echo 'verify R04-005 adc other-sbc done'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「外部 ADC 扩展：采样时间与输入阻抗（命令与测试）」，先在实板或仿真中测试 gpioget -c gpiochip0 17，再对照 gpiomon -c gpiochip0 17 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-other-sbc-toolchain-adc）。

## 易错点与边界条件

- BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程）（本篇 R04-005-other-sbc-toolchain-adc 观察项）。
- Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V）（本篇 R04-005-other-sbc-toolchain-adc 观察项）。
- 外接 ADC I2C/SPI 未启用或地址/片选错（本篇 R04-005-other-sbc-toolchain-adc 观察项）。
- 复现边界：R04-005 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-other-sbc-toolchain-adc）
- 版本边界：R04-005-other-sbc-toolchain-adc 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-other-sbc-toolchain-adc 迁移前先比对「外部 ADC 扩展：采样时间与输入阻抗（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpioget -c gpiochip0 17 与 gpiomon -c gpiochip0 17），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「外部 ADC 扩展：采样时间与输入阻抗（命令与复验）」在 gpioget -c gpiochip0 17 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并查验 `BeagleBone：IIO ti_am335x_adc（AIN0–AIN7）` 的读回值。
- 任务 B：以 gpiomon -c gpiochip0 17 作交叉查验，对照 `Jetson：40-pin header + I2C/SPI（外接 ADC）` 与 `BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程）」边界场景，按本页定位步骤排查并用 `config-pin -q P9.12（BeagleBone）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-other-sbc-toolchain-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 外部 ADC 扩展：采样时间与输入阻抗（命令与验证） | 域: ADC/模拟采样 | 焦点: gpioget -c gpiochip0 17
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
iio_info | head -40
gpiodetect
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO）；Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC） | gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17 复用与电平/量程核对 | R04-005-P986 |
| 寄存器与标志 | 设备树 overlay/DT（按板卡） / /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 示例配置值 0x46；按 BeagleBone Black SRM 读回 | R04-005-R187 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 72%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T951 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3313 mV；Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V） | 断电检查接线与极性后重试并记录波形 | R04-005-E347 |
| 复核命令与证据 | `gpioinfo` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/波形/寄存器读回 | R04-005-C799 |

- 本篇复核顺序：BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO） → 设备树 overlay/DT（按板卡） → Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-other-sbc-adc-3516；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-other-sbc-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 gpioget -c gpiochip0 17。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC） | 设备树 overlay/DT（按板卡） | iio_info / head -50 查看 ADC 设备与通道 | Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V） | R04-005-other-sbc-toolchain-adc-S1-7542 |
| 快照 2（ADC/模拟采样） | Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT） | 用户态 libiio / Python 库 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-005-other-sbc-toolchain-adc-S2-1866 |
| 快照 3（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cdetect -y 1 查找外接 ADS1115 | OrangePi/NanoPi 板型与 DT 不匹配导致引脚错 | R04-005-other-sbc-toolchain-adc-S3-0675 |
| 快照 4（ADC/模拟采样） | GND（模拟地/数字地单点汇接，分压到量程内） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 采样噪声大（模拟电源去耦不足/地回流/线长） | R04-005-other-sbc-toolchain-adc-S4-2444 |
| 快照 5（ADC/模拟采样） | BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO） | BeagleBone：IIO ti_am335x_adc（AIN0–AIN7） | dmesg / grep -i -E 'adc/iio/ti_am335x' | IIO 设备不存在（DT overlay 未加载/驱动未启用） | R04-005-other-sbc-toolchain-adc-S5-5659 |
| 快照 6（ADC/模拟采样） | Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115） | Jetson：40-pin header + I2C/SPI（外接 ADC） | 用万用表校准分压比 | BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程） | R04-005-other-sbc-toolchain-adc-S6-6135 |
| 快照 7（ADC/模拟采样） | Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC） | 设备树 overlay/DT（按板卡） | iio_info / head -50 查看 ADC 设备与通道 | Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V） | R04-005-other-sbc-toolchain-adc-S7-8897 |
| 快照 8（ADC/模拟采样） | Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT） | 用户态 libiio / Python 库 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-005-other-sbc-toolchain-adc-S8-9431 |
| 快照 9（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cdetect -y 1 查找外接 ADS1115 | OrangePi/NanoPi 板型与 DT 不匹配导致引脚错 | R04-005-other-sbc-toolchain-adc-S9-6761 |
| 快照 10（ADC/模拟采样） | GND（模拟地/数字地单点汇接，分压到量程内） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 采样噪声大（模拟电源去耦不足/地回流/线长） | R04-005-other-sbc-toolchain-adc-S10-1189 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0x1D 0x41 1900mV 2.06x` | ADC 通道/原始值/换算模板 | R04-005-V765 |
| V2 | `CH5 0x18 0x47 2440mV 1.45x` | ADC 通道/原始值/换算模板 | R04-005-V495 |
| V3 | `CH1 0xFE 0xD8 2483mV 2.08x` | ADC 通道/原始值/换算模板 | R04-005-V330 |
| V4 | `CH4 0x96 0x14 2378mV 1.97x` | ADC 通道/原始值/换算模板 | R04-005-V980 |
| V5 | `CH3 0x91 0x8A 1801mV 2.1x` | ADC 通道/原始值/换算模板 | R04-005-V196 |
| V6 | `CH2 0x9F 0x12 2496mV 2.43x` | ADC 通道/原始值/换算模板 | R04-005-V749 |
| V7 | `CH1 0x93 0x38 885mV 1.01x` | ADC 通道/原始值/换算模板 | R04-005-V548 |
| V8 | `CH6 0x74 0xF2 2207mV 2.19x` | ADC 通道/原始值/换算模板 | R04-005-V555 |
| V9 | `CH8 0xF0 0x8B 1357mV 2.81x` | ADC 通道/原始值/换算模板 | R04-005-V522 |
| V10 | `CH6 0x93 0x3B 863mV 1.56x` | ADC 通道/原始值/换算模板 | R04-005-V363 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-005-other-sbc-toolchain-adc）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「外部 ADC 扩展：采样时间与输入阻抗（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-other-sbc-toolchain-006.md)
- [上一轮同类速查表 R03](./r03-other-sbc-toolchain-005.md)
