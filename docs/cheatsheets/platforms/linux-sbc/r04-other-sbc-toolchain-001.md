---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（BeagleBone Black（AM335x） · R04-001）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（BeagleBone Black（AM335x） · R04-001）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-other-sbc-toolchain-battery

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：工具链命令（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-001-other-sbc-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（命令与复验）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「电源路径与 USB 电池切换（命令与复验）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-other-sbc-toolchain-battery。
2. **电源路径与 USB 电池切换（命令与测试）｜工具链与版本基线**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906），按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电源路径与 USB 电池切换（命令与复验）｜安装与版本排查**：sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）；dtc -I fs -O dts /proc/device-tree > board.dts。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电源路径与 USB 电池切换（命令与测试）｜目标/外设设定**：先复核 config-pin -q P9.12（BeagleBone） 相应的 电池/充电管理 外设启用、引脚与时钟设定；设备树 battery/power-supply 节点、/sys/class/thermal/thermal_zone0/temp 在菜单/设备树/初始化代码中核实。
5. **电源路径与 USB 电池切换（命令与复验）｜构建与烧录命令**：cat /sys/class/power_supply/*/status；gpiodetect。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **电源路径与 USB 电池切换（命令与复验）｜调试与寄存器查看**：gpioinfo；用调试器 halt 后读 设备树 battery/power-supply 节点 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电源路径与 USB 电池切换（命令与测试）｜波形与日志测试**：电量计可用 INA219/MAX17048（I2C）或 /sys/class/power_supply（若 PMIC 支持）；用示波器/万用表/逻辑分析仪查验 GPIO 电源按键/充电状态（按 HAT 原理图） 与 GND（电池/适配器/板卡共地，单点汇流） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电源路径与 USB 电池切换（命令与复验）｜日志与错误定位**：I2C 总线冲突/地址冲突导致电量计不识别；关机后 RTC/唤醒未设置导致无法定时开机；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电源路径与 USB 电池切换（命令与测试）｜五类主题命令交叉比对**：同页还需比对 ADC/模拟采样：sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）；PWM/定时输出：dtc -I fs -O dts /proc/device-tree > board.dts；电源/低功耗：cat /sys/class/thermal/thermal_zone0/temp；电机/执行器：gpiodetect；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **电源路径与 USB 电池切换（命令与测试）｜批量复现与回归**：把 cat /sys/class/power_supply/*/status 与设定版本写入脚本/CI，保存 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 输出；每次升级 SDK/换板重跑并对比结果。
11. **电源路径与 USB 电池切换（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电源路径与 USB 电池切换（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电源路径与 USB 电池切换（命令与验证）） | `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-001 焦点: GPIO 电源按键/充电状态（按 HAT 原理图）；版本 2026-12-16 核验 |
| 目标配置/编译（电源路径与 USB 电池切换（命令与验证）） | `dtc -I fs -O dts /proc/device-tree > board.dts` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-001 焦点: GND（电池/适配器/板卡共地，单点汇流）；版本 2026-12-16 核验 |
| 烧录/下载（电源路径与 USB 电池切换（命令与验证）） | `cat /sys/class/power_supply/*/status` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-001 焦点: 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电源路径与 USB 电池切换（命令与验证）） | `gpiodetect` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-001 焦点: 5V/12V 电源输入（适配器或 UPS 输出，按板卡）；版本 2026-12-16 核验 |
| 波形/日志验证（电源路径与 USB 电池切换（命令与验证）） | `gpioinfo` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-001 焦点: I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: 电源路径与 USB 电池切换（命令与验证） | 适用: BeagleBone Black（AM335x）
dmesg | grep -i gpio
cat /sys/class/power_supply/*/status
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-001 battery other-sbc done'
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））的「电源路径与 USB 电池切换（命令与测试）」场景，先锁定焦点资源 config-pin -q P9.12（BeagleBone） 与 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-other-sbc-toolchain-battery）。

## 易错点与边界条件

- I2C 总线冲突/地址冲突导致电量计不识别（本篇 R04-001-other-sbc-toolchain-battery 观察项）。
- 关机后 RTC/唤醒未设定导致无法定时开机（本页 R04-001-other-sbc-toolchain-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-001-other-sbc-toolchain-battery 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电源路径与 USB 电池切换（命令与复验）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-001-other-sbc-toolchain-battery）
- 版本边界：R04-001-other-sbc-toolchain-battery 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-other-sbc-toolchain-battery 迁移前先比对「电源路径与 USB 电池切换（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 config-pin -q P9.12（BeagleBone） 与 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（BeagleBone Black（AM335x））：围绕「电源路径与 USB 电池切换（命令与测试）」在 config-pin -q P9.12（BeagleBone） 上搭建最小测试，记录 `config-pin P9.12 gpio（BeagleBone）` 的输出，并查验 `/sys/class/thermal/thermal_zone0/temp` 的读回值。
- 任务 B：以 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 作交叉排查，对照 `/sys/class/power_supply/*/capacity` 与 `电池 B+/B-、保护板 P+/P- 与充电模块接线点` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「I2C 总线冲突/地址冲突导致电量计不识别」边界场景，按本页定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-other-sbc-toolchain-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: 电源路径与 USB 电池切换（命令与验证） | 域: 电池/充电管理 | 焦点: config-pin -q P9.12（BeagleBone）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电模块接线点；GND（电池/适配器/板卡共地，单点汇流） | config-pin -q P9.12（BeagleBone） / sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 复用与电平/量程核对 | R04-001-P473 |
| 寄存器与标志 | /sys/class/power_supply/*/voltage_now / /sys/bus/i2c/devices/ | 示例配置值 0x3E；按 BeagleBone Black SRM 读回 | R04-001-R389 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 90%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T903 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3140 mV；关机后 RTC/唤醒未配置导致无法定时开机 | 断电检查接线与极性后重试并记录波形 | R04-001-E344 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | BeagleBone Black（AM335x）；保留日志/波形/寄存器读回 | R04-001-C073 |

- 本表查验顺序：电池 B+/B-、保护板 P+/P- 与充电模块接线点 → /sys/class/power_supply/*/voltage_now → 关机后 RTC/唤醒未设置导致无法定时开机 → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-other-sbc-battery-2373；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-other-sbc-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 config-pin -q P9.12（BeagleBone）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-001-other-sbc-toolchain-battery-S1-2690 |
| 快照 2（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-001-other-sbc-toolchain-battery-S2-3536 |
| 快照 3（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-001-other-sbc-toolchain-battery-S3-2697 |
| 快照 4（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-001-other-sbc-toolchain-battery-S4-3633 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-001-other-sbc-toolchain-battery-S5-7154 |
| 快照 6（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-001-other-sbc-toolchain-battery-S6-7373 |
| 快照 7（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-001-other-sbc-toolchain-battery-S7-9365 |
| 快照 8（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-001-other-sbc-toolchain-battery-S8-4276 |
| 快照 9（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-001-other-sbc-toolchain-battery-S9-0640 |
| 快照 10（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-001-other-sbc-toolchain-battery-S10-3984 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4116mV 1919mA NTC 25C 0xB5 0x5A` | 电池电压/电流/NTC 记录模板 | R04-001-V256 |
| V2 | `BAT 3919mV 1345mA NTC 40C 0x3E 0xB5` | 电池电压/电流/NTC 记录模板 | R04-001-V048 |
| V3 | `BAT 3445mV 1080mA NTC 27C 0xD5 0xC6` | 电池电压/电流/NTC 记录模板 | R04-001-V222 |
| V4 | `BAT 3480mV 1687mA NTC 36C 0xB8 0xA9` | 电池电压/电流/NTC 记录模板 | R04-001-V187 |
| V5 | `BAT 3587mV 1756mA NTC 24C 0x3D 0x11` | 电池电压/电流/NTC 记录模板 | R04-001-V727 |
| V6 | `BAT 3456mV 444mA NTC 44C 0x51 0xC4` | 电池电压/电流/NTC 记录模板 | R04-001-V799 |
| V7 | `BAT 3444mV 1564mA NTC 29C 0x2B 0x84` | 电池电压/电流/NTC 记录模板 | R04-001-V783 |
| V8 | `BAT 3364mV 569mA NTC 42C 0xAE 0xB6` | 电池电压/电流/NTC 记录模板 | R04-001-V108 |
| V9 | `BAT 3569mV 842mA NTC 34C 0x01 0xE6` | 电池电压/电流/NTC 记录模板 | R04-001-V210 |
| V10 | `BAT 3642mV 534mA NTC 34C 0xFB 0x92` | 电池电压/电流/NTC 记录模板 | R04-001-V663 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-001-other-sbc-toolchain-battery）：适用 BeagleBone Black（AM335x），主题「电源路径与 USB 电池切换（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-other-sbc-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-other-sbc-toolchain-001.md)
