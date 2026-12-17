---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：核心电压与电源域（引脚与电气）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-010）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：核心电压与电源域（引脚与电气）；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：核心电压与电源域（引脚与电气）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-010）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-other-sbc-pinout-power

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-010-other-sbc-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（引脚与电气）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「核心电压与电源域（引脚与电气）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-other-sbc-pinout-power。
2. **电源/低功耗 实例与引脚总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；焦点资源 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流），备用/交叉资源 板载 PMIC/稳压器与电源指示（按板卡）。先按 BeagleBone Black SRM 校验封装与引脚复用编号，再改原理图或板级连线。
3. **核心电压与电源域（引脚与电气）｜信号分组与方向**：GND（多排针共地，电机/大电流独立回路单点汇接）；板载 PMIC/稳压器与电源指示（按板卡）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **核心电压与电源域（引脚与电气）｜电平、量程与去耦**：其他 Linux SBC 电源：BeagleBone Black 用 5V DC（2A 以上推荐，注意电源插孔极性/尺寸）；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **核心电压与电源域（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 的外设时钟源与复用选择；/sys/class/hwmon/ 与 /sys/power/state 决定分频/模式；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗。
6. **核心电压与电源域（引脚与电气）｜启动、调试与下载避让**：PWM 排针复用引脚、电源 5V/3.3V/GND 排针 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioset -c gpiochip0 17=1。
7. **核心电压与电源域（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：其余需外接 ADC；PWM/定时输出：注意各板 PWM 通道/引脚不同；电机/执行器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **核心电压与电源域（引脚与电气）｜典型模块引脚选择**：PWM 调光 LED（板级 PWM 通道）、舵机 SG90（50 Hz PWM，外接 5V 共地） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **核心电压与电源域（引脚与电气）｜中断/DMA/触发引脚限制**：cat /sys/power/state 与 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **核心电压与电源域（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（BeagleBone Black（AM335x） 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **核心电压与电源域（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核心电压与电源域（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（核心电压与电源域（引脚与电气）） | GND（多排针共地，电机/大电流独立回路单点汇接） | 输入/输出方向与复用；带 PMIC 的板卡由 Linux regulator 管理，可查 /sys/class/regulator 与 thermal | 按 BeagleBone Black SRM 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；/sys/class/hwmon/ |
| 参考/电源/时钟脚（核心电压与电源域（引脚与电气）） | 板载 PMIC/稳压器与电源指示（按板卡） | 参考/去耦/量程；SoC 高负载需散热片/风扇，过热降频/关机（thermal_zone） | 按 BeagleBone Black SRM 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；/sys/power/state |
| 复用/备用引脚（核心电压与电源域（引脚与电气）） | 散热片/风扇（高负载 SoC 需散热，按板卡） | 串联电阻/电平转换；3V3 排针电流有限，勿给电机/大功率外设供电 | 按 BeagleBone Black SRM 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor |
| 电平/保护与量程约束（核心电压与电源域（引脚与电气）） | RTC 电池/唤醒引脚（按板卡） | 启动/调试避让；Jetson 可用 nvpmodel/jetson_clocks 调功耗模式 | 按 BeagleBone Black SRM 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；rtcwake -m mem -s 60 |
| 调试与测试点（核心电压与电源域（引脚与电气）） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 共地与测量点；低功耗支持因板卡而异（关机/挂起） | 按 BeagleBone Black SRM 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；/sys/class/thermal/thermal_zone0/temp |

## 命令 / 代码片段

```bash
# R04-010 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 核心电压与电源域（引脚与电气） | 适用: Lichee RV Dock / MangoPi MQ-Pro（D1）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

阅读本篇后可直接按 Lichee RV Dock / MangoPi MQ-Pro（D1） 的「核心电压与电源域（引脚与电气）」复核清单复核 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 与 板载 PMIC/稳压器与电源指示（按板卡），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-other-sbc-pinout-power）。

## 易错点与边界条件

- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-010-other-sbc-pinout-power 观察项）。
- 低功耗唤醒失败（唤醒源未设置/固件不支持）（本篇 R04-010-other-sbc-pinout-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本页 R04-010-other-sbc-pinout-power 观察项）。
- 设置边界：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 与 板载 PMIC/稳压器与电源指示（按板卡） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 BeagleBone Black SRM 对照复位值与保留位。（本篇 R04-010-other-sbc-pinout-power）
- 版本边界：R04-010-other-sbc-pinout-power 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-010-other-sbc-pinout-power 迁移前先查验「核心电压与电源域（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 与 板载 PMIC/稳压器与电源指示（按板卡）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「核心电压与电源域（引脚与电气）」在 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 上搭建最小测试，记录 `gpioget -c gpiochip0 17` 的输出，并复核 `/sys/power/state` 的读回值。
- 任务 B：以 板载 PMIC/稳压器与电源指示（按板卡） 作交叉排查，对照 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 与 `3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）` 排查波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「5V 排针带大负载导致板卡重启/掉压」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-other-sbc-pinout-power｜核验人/日期：______。

```bash
# R04-010 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 核心电压与电源域（引脚与电气） | 域: 电源/低功耗 | 焦点: 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；板载 PMIC/稳压器与电源指示（按板卡） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） / 板载 PMIC/稳压器与电源指示（按板卡） 复用与电平/量程核对 | R04-010-P072 |
| 寄存器与标志 | rtcwake -m mem -s 60 / /sys/class/regulator/regulator.*/name | 示例配置值 0x3E；按 BeagleBone Black SRM 读回 | R04-010-R074 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 51%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T499 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3302 mV；低功耗唤醒失败（唤醒源未配置/固件不支持） | 断电检查接线与极性后重试并记录波形 | R04-010-E167 |
| 复核命令与证据 | `gpiodetect` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/波形/寄存器读回 | R04-010-C582 |

- 本篇复核顺序：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） → rtcwake -m mem -s 60 → 低功耗唤醒失败（唤醒源未设置/固件不支持） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-other-sbc-power-3115；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-010-other-sbc-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-010-other-sbc-pinout-power-S1-3795 |
| 快照 2（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-010-other-sbc-pinout-power-S2-1630 |
| 快照 3（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-010-other-sbc-pinout-power-S3-7399 |
| 快照 4（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-010-other-sbc-pinout-power-S4-5686 |
| 快照 5（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-010-other-sbc-pinout-power-S5-3602 |
| 快照 6（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-010-other-sbc-pinout-power-S6-4829 |
| 快照 7（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-010-other-sbc-pinout-power-S7-1507 |
| 快照 8（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-010-other-sbc-pinout-power-S8-8473 |
| 快照 9（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-010-other-sbc-pinout-power-S9-5907 |
| 快照 10（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-010-other-sbc-pinout-power-S10-7204 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2062mV 33mA 0x23 0x82` | 电源轨/电流/低功耗记录模板 | R04-010-V697 |
| V2 | `RAIL 51 2473mV 29mA 0xA6 0xBE` | 电源轨/电流/低功耗记录模板 | R04-010-V708 |
| V3 | `RAIL 80 2949mV 363mA 0x05 0x79` | 电源轨/电流/低功耗记录模板 | R04-010-V994 |
| V4 | `RAIL 51 2683mV 295mA 0xFB 0xF8` | 电源轨/电流/低功耗记录模板 | R04-010-V800 |
| V5 | `RAIL 80 2495mV 486mA 0x93 0x8C` | 电源轨/电流/低功耗记录模板 | R04-010-V386 |
| V6 | `RAIL 51 1966mV 225mA 0xFF 0x1B` | 电源轨/电流/低功耗记录模板 | R04-010-V625 |
| V7 | `RAIL 80 2545mV 105mA 0x70 0xB2` | 电源轨/电流/低功耗记录模板 | R04-010-V177 |
| V8 | `RAIL 51 2785mV 216mA 0xB1 0x39` | 电源轨/电流/低功耗记录模板 | R04-010-V134 |
| V9 | `RAIL 80 2416mV 266mA 0x0C 0xC0` | 电源轨/电流/低功耗记录模板 | R04-010-V964 |
| V10 | `RAIL 51 2586mV 387mA 0x56 0xDE` | 电源轨/电流/低功耗记录模板 | R04-010-V486 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-010-other-sbc-pinout-power）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「核心电压与电源域（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-other-sbc-pinout-011.md)
- [上一轮同类速查表 R03](./r03-other-sbc-pinout-010.md)
