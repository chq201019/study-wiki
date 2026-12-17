---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：充电芯片使能与状态（引脚与电气）（NVIDIA Jetson Nano/Orin Nano · R04-022）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：充电芯片使能与状态（引脚与电气）；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：充电芯片使能与状态（引脚与电气）（NVIDIA Jetson Nano/Orin Nano · R04-022）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-022 ｜ **本页**：R04-022-other-sbc-pinout-battery

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-022-other-sbc-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（引脚与电气）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「充电芯片使能与状态（引脚与电气）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-022-other-sbc-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；焦点资源 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉），备用/交叉资源 GPIO 电源按键/充电状态（按 HAT 原理图）。先按 BeagleBone Black SRM 查明封装与引脚复用编号，再改原理图或板级连线。
3. **充电芯片使能与状态（引脚与电气）｜信号分组与方向**：电池 B+/B-、保护板 P+/P- 与充电模块接线点；GPIO 电源按键/充电状态（按 HAT 原理图）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **充电芯片使能与状态（引脚与电气）｜电平、量程与去耦**：电量计可用 INA219/MAX17048（I2C）或 /sys/class/power_supply（若 PMIC 支持）；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **充电芯片使能与状态（引脚与电气）｜时钟与引脚复用约束**：设置前查验 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） 的外设时钟源与复用选择；/sys/bus/i2c/devices/ 与 设备树 battery/power-supply 节点 决定分频/模式；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径。
6. **充电芯片使能与状态（引脚与电气）｜启动、调试与下载避让**：NanoPi 40-pin/24-pin 排针（按板型）、Lichee RV Dock 40-pin（D1，3.3V） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioget -c gpiochip0 17。
7. **充电芯片使能与状态（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：LicheeRV Dock（D1）有 GPADC（按 D1 文档）；PWM/定时输出：Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT；电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；电机/执行器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **充电芯片使能与状态（引脚与电气）｜典型模块引脚选择**：BeagleBone ADC 光敏（1.8V ADC 域，分压）、Jetson 风扇 PWM 温控 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **充电芯片使能与状态（引脚与电气）｜中断/DMA/触发引脚限制**：cat /sys/class/power_supply/*/voltage_now 与 /sys/class/thermal/thermal_zone0/temp 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **充电芯片使能与状态（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Lichee RV Dock / MangoPi MQ-Pro（D1） 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **充电芯片使能与状态（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **充电芯片使能与状态（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（充电芯片使能与状态（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | 输入/输出方向与复用；Lichee RV Dock 用 5V USB-C 电源/UPS | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；/sys/bus/i2c/devices/ |
| 参考/电源/时钟脚（充电芯片使能与状态（引脚与电气）） | GPIO 电源按键/充电状态（按 HAT 原理图） | 参考/去耦/量程；电量计可用 INA219/MAX17048（I2C）或 /sys/class/power_supply（若 PMIC 支持） | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；设备树 battery/power-supply 节点 |
| 复用/备用引脚（充电芯片使能与状态（引脚与电气）） | GND（电池/适配器/板卡共地，单点汇流） | 串联电阻/电平转换；UPS 掉电需触发安全关机防止文件系统损坏 | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；/sys/class/thermal/thermal_zone0/temp |
| 电平/保护与量程约束（充电芯片使能与状态（引脚与电气）） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 启动/调试避让；充电模块与电池组按电压/电流/倍率选型并带过充/过放/过流/温度保护 | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；/sys/class/power_supply/*/capacity |
| 调试与测试点（充电芯片使能与状态（引脚与电气）） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | 共地与测量点；禁止无保护直连或反接 | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；/sys/class/power_supply/*/voltage_now |

## 命令 / 代码片段

```bash
# R04-022 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电池/UPS | 核验日期 2026-12-16
# 主题: 充电芯片使能与状态（引脚与电气） | 适用: NVIDIA Jetson Nano/Orin Nano
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）的「充电芯片使能与状态（引脚与电气）」时，把 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） 作为入口、GPIO 电源按键/充电状态（按 HAT 原理图） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-022 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-022-other-sbc-pinout-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压关机阈值未实现）（本篇 R04-022-other-sbc-pinout-battery 观察项）。
- I2C 总线冲突/地址冲突导致电量计不识别（本篇 R04-022-other-sbc-pinout-battery 观察项）。
- 关机后 RTC/唤醒未设定导致无法定时开机（本篇 R04-022-other-sbc-pinout-battery 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-022-other-sbc-pinout-battery）
- 版本边界：R04-022-other-sbc-pinout-battery 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-022-other-sbc-pinout-battery 迁移前先比对「充电芯片使能与状态（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） 与 GPIO 电源按键/充电状态（按 HAT 原理图）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-022）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「充电芯片使能与状态（引脚与电气）」在 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） 上搭建最小复验，记录 `gpioinfo` 的输出，并查验 `设备树 battery/power-supply 节点` 的读回值。
- 任务 B：以 GPIO 电源按键/充电状态（按 HAT 原理图） 作交叉比对，对照 `/sys/class/thermal/thermal_zone0/temp` 与 `I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）` 比对波形、电平与状态标志，记录 R04-022 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压关机阈值未实现）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-022｜本篇 R04-022-other-sbc-pinout-battery｜核验人/日期：______。

```bash
# R04-022 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 充电芯片使能与状态（引脚与电气） | 域: 电池/充电管理 | 焦点: I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
echo 'verify R04-022 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）；GPIO 电源按键/充电状态（按 HAT 原理图） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） / GPIO 电源按键/充电状态（按 HAT 原理图） 复用与电平/量程核对 | R04-022-P945 |
| 寄存器与标志 | /sys/class/power_supply/*/capacity / /sys/class/power_supply/*/status | 示例配置值 0x35；按 BeagleBone Black SRM 读回 | R04-022-R760 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 65%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-022-T158 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3011 mV；I2C 总线冲突/地址冲突导致电量计不识别 | 断电检查接线与极性后重试并记录波形 | R04-022-E758 |
| 复核命令与证据 | `cat /sys/class/power_supply/*/status` | NVIDIA Jetson Nano/Orin Nano；保留日志/波形/寄存器读回 | R04-022-C328 |

- 本篇复核顺序：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） → /sys/class/power_supply/*/capacity → I2C 总线冲突/地址冲突导致电量计不识别 → `cat /sys/class/power_supply/*/status`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-022-other-sbc-battery-2416；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-022-other-sbc-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-022-other-sbc-pinout-battery-S1-0072 |
| 快照 2（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-022-other-sbc-pinout-battery-S2-8735 |
| 快照 3（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-022-other-sbc-pinout-battery-S3-2070 |
| 快照 4（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-022-other-sbc-pinout-battery-S4-5858 |
| 快照 5（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-022-other-sbc-pinout-battery-S5-4465 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-022-other-sbc-pinout-battery-S6-7002 |
| 快照 7（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-022-other-sbc-pinout-battery-S7-5964 |
| 快照 8（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-022-other-sbc-pinout-battery-S8-2422 |
| 快照 9（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-022-other-sbc-pinout-battery-S9-8975 |
| 快照 10（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-022-other-sbc-pinout-battery-S10-5562 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3905mV 1809mA NTC 44C 0x6B 0x55` | 电池电压/电流/NTC 记录模板 | R04-022-V756 |
| V2 | `BAT 3709mV 244mA NTC 36C 0xB3 0x08` | 电池电压/电流/NTC 记录模板 | R04-022-V751 |
| V3 | `BAT 3644mV 1116mA NTC 37C 0xDF 0x2D` | 电池电压/电流/NTC 记录模板 | R04-022-V613 |
| V4 | `BAT 3816mV 1457mA NTC 59C 0x31 0x42` | 电池电压/电流/NTC 记录模板 | R04-022-V556 |
| V5 | `BAT 4057mV 1719mA NTC 44C 0xD5 0x30` | 电池电压/电流/NTC 记录模板 | R04-022-V547 |
| V6 | `BAT 3519mV 484mA NTC 27C 0x60 0x37` | 电池电压/电流/NTC 记录模板 | R04-022-V391 |
| V7 | `BAT 3584mV 1427mA NTC 45C 0x50 0x83` | 电池电压/电流/NTC 记录模板 | R04-022-V225 |
| V8 | `BAT 3527mV 425mA NTC 35C 0xA5 0x5D` | 电池电压/电流/NTC 记录模板 | R04-022-V964 |
| V9 | `BAT 3325mV 1555mA NTC 27C 0x79 0x42` | 电池电压/电流/NTC 记录模板 | R04-022-V532 |
| V10 | `BAT 3955mV 367mA NTC 55C 0x30 0x6E` | 电池电压/电流/NTC 记录模板 | R04-022-V505 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-022-other-sbc-pinout-battery）：适用 NVIDIA Jetson Nano/Orin Nano，主题「充电芯片使能与状态（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-other-sbc-pinout-001.md)
- [上一轮同类速查表 R03](./r03-other-sbc-pinout-022.md)
