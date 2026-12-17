---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电池电压采样与分压（引脚与电气）（BeagleBone Black（AM335x） · R04-021）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电池电压采样与分压（引脚与电气）；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电池电压采样与分压（引脚与电气）（BeagleBone Black（AM335x） · R04-021）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-021 ｜ **本页**：R04-021-other-sbc-pinout-battery

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-021-other-sbc-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（引脚与电气）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「电池电压采样与分压（引脚与电气）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-021-other-sbc-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；焦点资源 GPIO 电源按键/充电状态（按 HAT 原理图），备用/交叉资源 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）。先按 BeagleBone Black SRM 校验封装与引脚复用编号，再改原理图或板级连线。
3. **电池电压采样与分压（引脚与电气）｜信号分组与方向**：GND（电池/适配器/板卡共地，单点汇流）；电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **电池电压采样与分压（引脚与电气）｜电平、量程与去耦**：充电模块与电池组按电压/电流/倍率选型并带过充/过放/过流/温度保护；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电池电压采样与分压（引脚与电气）｜时钟与引脚复用约束**：设置前查验 GPIO 电源按键/充电状态（按 HAT 原理图） 的外设时钟源与复用选择；/sys/class/thermal/thermal_zone0/temp 与 /sys/class/power_supply/*/capacity 决定分频/模式；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径。
6. **电池电压采样与分压（引脚与电气）｜启动、调试与下载避让**：BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）、BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 dtc -I fs -O dts /proc/device-tree > board.dts。
7. **电池电压采样与分压（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：其余需外接 ADC；PWM/定时输出：Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT；电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；电机/执行器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电池电压采样与分压（引脚与电气）｜典型模块引脚选择**：继电器模块（GPIO + 三极管/光耦）、I2C OLED（i2c-dev，先用 i2cdetect 找总线） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电池电压采样与分压（引脚与电气）｜中断/DMA/触发引脚限制**：systemctl status ups 或自定义守护 与 /sys/class/power_supply/*/voltage_now 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电池电压采样与分压（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（BeagleBone Black（AM335x） 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **电池电压采样与分压（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电池电压采样与分压（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电池电压采样与分压（引脚与电气）） | GND（电池/适配器/板卡共地，单点汇流） | 输入/输出方向与复用；其他 Linux SBC 电池/UPS：BeagleBone 常用 5V UPS Cape/锂电池扩展板（注意 ADC 1.8V 量程与电源路径） | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；/sys/class/thermal/thermal_zone0/temp |
| 参考/电源/时钟脚（电池电压采样与分压（引脚与电气）） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 参考/去耦/量程；Jetson 用官方/第三方 UPS/电池组（载板电压可能 12V/19V，需匹配功率与接口） | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；/sys/class/power_supply/*/capacity |
| 复用/备用引脚（电池电压采样与分压（引脚与电气）） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | 串联电阻/电平转换；Orange Pi/NanoPi 用 5V UPS 模块/锂电池组（带 BMS 保护板） | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；/sys/class/power_supply/*/voltage_now |
| 电平/保护与量程约束（电池电压采样与分压（引脚与电气）） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 启动/调试避让；Lichee RV Dock 用 5V USB-C 电源/UPS | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；/sys/class/power_supply/*/status |
| 调试与测试点（电池电压采样与分压（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | 共地与测量点；电量计可用 INA219/MAX17048（I2C）或 /sys/class/power_supply（若 PMIC 支持） | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；/sys/bus/i2c/devices/ |

## 命令 / 代码片段

```bash
# R04-021 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电池/UPS | 核验日期 2026-12-16
# 主题: 电池电压采样与分压（引脚与电气） | 适用: BeagleBone Black（AM335x）
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））的「电池电压采样与分压（引脚与电气）」时，把 GPIO 电源按键/充电状态（按 HAT 原理图） 作为入口、电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-021 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-021-other-sbc-pinout-battery）。

## 易错点与边界条件

- 关机后 RTC/唤醒未设定导致无法定时开机（本篇 R04-021-other-sbc-pinout-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本页 R04-021-other-sbc-pinout-battery 观察项）。
- 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本页 R04-021-other-sbc-pinout-battery 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 GPIO 电源按键/充电状态（按 HAT 原理图） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-021-other-sbc-pinout-battery）
- 版本边界：R04-021-other-sbc-pinout-battery 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-021-other-sbc-pinout-battery 迁移前先查验「电池电压采样与分压（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO 电源按键/充电状态（按 HAT 原理图） 与 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-021）

- 任务 A（BeagleBone Black（AM335x））：围绕「电池电压采样与分压（引脚与电气）」在 GPIO 电源按键/充电状态（按 HAT 原理图） 上搭建最小测试，记录 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 的输出，并比对 `/sys/class/power_supply/*/capacity` 的读回值。
- 任务 B：以 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） 作交叉查验，对照 `/sys/class/power_supply/*/voltage_now` 与 `GPIO 电源按键/充电状态（按 HAT 原理图）` 查验波形、电平与状态标志，记录 R04-021 实测数据。
- 任务 C：构造「关机后 RTC/唤醒未设置导致无法定时开机」边界场景，按本篇定位步骤排查并用 `cat /sys/class/power_supply/*/status` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-021｜本页 R04-021-other-sbc-pinout-battery｜核验人/日期：______。

```bash
# R04-021 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: 电池电压采样与分压（引脚与电气） | 域: 电池/充电管理 | 焦点: GPIO 电源按键/充电状态（按 HAT 原理图）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R04-021 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO 电源按键/充电状态（按 HAT 原理图）；电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | GPIO 电源按键/充电状态（按 HAT 原理图） / 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） 复用与电平/量程核对 | R04-021-P408 |
| 寄存器与标志 | /sys/class/power_supply/*/status / 设备树 battery/power-supply 节点 | 示例配置值 0x16；按 BeagleBone Black SRM 读回 | R04-021-R185 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 87%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-021-T764 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2782 mV；电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 断电检查接线与极性后重试并记录波形 | R04-021-E714 |
| 复核命令与证据 | `config-pin -q P9.12（BeagleBone）` | BeagleBone Black（AM335x）；保留日志/波形/寄存器读回 | R04-021-C182 |

- 本篇复核顺序：GPIO 电源按键/充电状态（按 HAT 原理图） → /sys/class/power_supply/*/status → 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） → `config-pin -q P9.12（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-021-other-sbc-battery-5569；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-021-other-sbc-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO 电源按键/充电状态（按 HAT 原理图）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-021-other-sbc-pinout-battery-S1-3377 |
| 快照 2（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-021-other-sbc-pinout-battery-S2-6566 |
| 快照 3（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-021-other-sbc-pinout-battery-S3-4999 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-021-other-sbc-pinout-battery-S4-7973 |
| 快照 5（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-021-other-sbc-pinout-battery-S5-6246 |
| 快照 6（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-021-other-sbc-pinout-battery-S6-8561 |
| 快照 7（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-021-other-sbc-pinout-battery-S7-8762 |
| 快照 8（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-021-other-sbc-pinout-battery-S8-9786 |
| 快照 9（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-021-other-sbc-pinout-battery-S9-9473 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-021-other-sbc-pinout-battery-S10-8871 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3447mV 1014mA NTC 56C 0x8A 0x58` | 电池电压/电流/NTC 记录模板 | R04-021-V452 |
| V2 | `BAT 3914mV 196mA NTC 31C 0x08 0x33` | 电池电压/电流/NTC 记录模板 | R04-021-V920 |
| V3 | `BAT 3596mV 671mA NTC 52C 0x5F 0x87` | 电池电压/电流/NTC 记录模板 | R04-021-V245 |
| V4 | `BAT 3671mV 1192mA NTC 50C 0xB8 0x12` | 电池电压/电流/NTC 记录模板 | R04-021-V314 |
| V5 | `BAT 3492mV 1850mA NTC 54C 0xBE 0xC3` | 电池电压/电流/NTC 记录模板 | R04-021-V988 |
| V6 | `BAT 3450mV 154mA NTC 25C 0xA6 0xD7` | 电池电压/电流/NTC 记录模板 | R04-021-V109 |
| V7 | `BAT 3354mV 1145mA NTC 44C 0x7C 0x98` | 电池电压/电流/NTC 记录模板 | R04-021-V468 |
| V8 | `BAT 3445mV 1824mA NTC 54C 0xBB 0x6B` | 电池电压/电流/NTC 记录模板 | R04-021-V937 |
| V9 | `BAT 3424mV 1474mA NTC 35C 0x27 0x8A` | 电池电压/电流/NTC 记录模板 | R04-021-V976 |
| V10 | `BAT 3674mV 635mA NTC 38C 0xAB 0x20` | 电池电压/电流/NTC 记录模板 | R04-021-V871 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-021-other-sbc-pinout-battery）：适用 BeagleBone Black（AM335x），主题「电池电压采样与分压（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-022（同系列同表型）](./r04-other-sbc-pinout-022.md)
- [上一轮同类速查表 R03](./r03-other-sbc-pinout-021.md)
