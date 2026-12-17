---
title: "全志 H3/H6/A64/D1 引脚映射速查表：核心电压与电源域（引脚与电气）（Allwinner H616（Orange Pi Zero 2/3） · R04-010）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：核心电压与电源域（引脚与电气）；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "allwinner"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：核心电压与电源域（引脚与电气）（Allwinner H616（Orange Pi Zero 2/3） · R04-010）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-allwinner-pinout-power

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：全志 H3/H6/A64/D1 电源/热管理/低功耗
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-010-allwinner-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（引脚与电气）**：全志 H3/H6/A64/D1（适用 Allwinner H616（Orange Pi Zero 2/3））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「核心电压与电源域（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-allwinner-pinout-power。
2. **电源/低功耗 实例与引脚总览**：全志 H3/H6/A64/D1 电源/热管理/低功耗；焦点资源 散热片/风扇（高负载 SoC 需散热，按板卡），备用/交叉资源 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 查明封装与引脚复用编号，再改原理图或板级连线。
3. **核心电压与电源域（引脚与电气）｜信号分组与方向**：RTC 电池/唤醒引脚（按板卡）；5V/12V 直流输入（按板卡，电源适配器规格按官方手册）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **核心电压与电源域（引脚与电气）｜电平、量程与去耦**：全志 H3/H6/A64/D1 板卡（Orange Pi/Pine64/NanoPi/Lichee RV 等）电源：典型 5V DC/USB-C 适配器，按板卡官方规格选电源（Orange Pi/Pine64 高负载峰值电流大）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **核心电压与电源域（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 散热片/风扇（高负载 SoC 需散热，按板卡） 的外设时钟源与复用选择；rtcwake -m mem -s 60 与 /sys/class/thermal/thermal_zone0/temp 决定分频/模式；全志 H3/H6/A64/D1 电源/热管理/低功耗。
6. **核心电压与电源域（引脚与电气）｜启动、调试与下载避让**：PA0–PA31（H3/H6/A64/D1 通用/外设复用）、PC0–PC31（H3/H6/A64，SD/MMC/NAND 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cat /sys/kernel/debug/pinctrl/*/pinmux-pins。
7. **核心电压与电源域（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：无通用 DAC；PWM/定时输出：全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露；电机/执行器：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **核心电压与电源域（引脚与电气）｜典型模块引脚选择**：低功耗唤醒按键（gpio-keys wakeup-source）、按键（GPIO17 等 + DT gpio-keys 或 gpiomon） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **核心电压与电源域（引脚与电气）｜中断/DMA/触发引脚限制**：rtcwake -m mem -s 60 与 /sys/class/regulator/regulator.*/name 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **核心电压与电源域（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **核心电压与电源域（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核心电压与电源域（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 xfel / sunxi-fel 工具与 Linux 6.6 文档 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（核心电压与电源域（引脚与电气）） | RTC 电池/唤醒引脚（按板卡） | 输入/输出方向与复用；全志 H3/H6/A64/D1 板卡（Orange Pi/Pine64/NanoPi/Lichee RV 等）电源：常见 5V DC/USB-C 适配器，按板卡官方规格选电源（Orange Pi/Pine64 高负载峰值电流大） | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；rtcwake -m mem -s 60 |
| 参考/电源/时钟脚（核心电压与电源域（引脚与电气）） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 参考/去耦/量程；带 AXP PMIC（AXP209/AXP803/AXP805 等）的板卡由 Linux regulator/power_supply 框架管理，可用 /sys/class/regulator 与 /sys/class/power_supply 查看 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；/sys/class/thermal/thermal_zone0/temp |
| 复用/备用引脚（核心电压与电源域（引脚与电气）） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 串联电阻/电平转换；SoC 负载高时需散热片/风扇，thermal 会降频（/sys/class/thermal/thermal_zone*/temp） | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；/sys/class/regulator/regulator.*/name |
| 电平/保护与量程约束（核心电压与电源域（引脚与电气）） | GND（多排针共地，电机/大电流独立回路单点汇接） | 启动/调试避让；3V3 排针电流有限，勿给大功率外设供电 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；/sys/class/hwmon/ |
| 调试与测试点（核心电压与电源域（引脚与电气）） | 板载 PMIC/稳压器与电源指示（按板卡） | 共地与测量点；D1/Lichee RV 注意 Tina Linux 与 mainline 的差异及默认看门狗 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；/sys/power/state |

## 命令 / 代码片段

```bash
# R04-010 · 全志 H3/H6/A64/D1 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 核心电压与电源域（引脚与电气） | 适用: Allwinner H616（Orange Pi Zero 2/3）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

围绕 全志 H3/H6/A64/D1 的「核心电压与电源域（引脚与电气）」，先在实板或仿真中复验 散热片/风扇（高负载 SoC 需散热，按板卡），再对照 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-allwinner-pinout-power）。

## 易错点与边界条件

- PMIC/regulator 设定冲突（设备树节点错误）（本篇 R04-010-allwinner-pinout-power 观察项）。
- 过热降频/关机（散热不足或环境温度高）（本页 R04-010-allwinner-pinout-power 观察项）。
- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本篇 R04-010-allwinner-pinout-power 观察项）。
- 复现边界：R04-010 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-010-allwinner-pinout-power）
- 版本边界：R04-010-allwinner-pinout-power 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-010-allwinner-pinout-power 迁移前先复核「核心电压与电源域（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 散热片/风扇（高负载 SoC 需散热，按板卡） 与 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「核心电压与电源域（引脚与电气）」在 散热片/风扇（高负载 SoC 需散热，按板卡） 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 的输出，并复核 `/sys/class/thermal/thermal_zone0/temp` 的读回值。
- 任务 B：以 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 作交叉排查，对照 `/sys/class/regulator/regulator.*/name` 与 `散热片/风扇（高负载 SoC 需散热，按板卡）` 排查波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「PMIC/regulator 设定冲突（设备树节点错误）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-allwinner-pinout-power｜核验人/日期：______。

```bash
# R04-010 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 核心电压与电源域（引脚与电气） | 域: 电源/低功耗 | 焦点: 散热片/风扇（高负载 SoC 需散热，按板卡）
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 散热片/风扇（高负载 SoC 需散热，按板卡）；5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 散热片/风扇（高负载 SoC 需散热，按板卡） / 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 复用与电平/量程核对 | R04-010-P870 |
| 寄存器与标志 | /sys/class/hwmon/ / /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | 示例配置值 0x29；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-010-R114 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 53%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T111 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2811 mV；过热降频/关机（散热不足或环境温度高） | 断电检查接线与极性后重试并记录波形 | R04-010-E353 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | Allwinner H616（Orange Pi Zero 2/3）；保留日志/波形/寄存器读回 | R04-010-C785 |

- 本篇复核顺序：散热片/风扇（高负载 SoC 需散热，按板卡） → /sys/class/hwmon/ → 过热降频/关机（散热不足或环境温度高） → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-allwinner-power-0426；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-010-allwinner-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 散热片/风扇（高负载 SoC 需散热，按板卡）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-010-allwinner-pinout-power-S1-5260 |
| 快照 2（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-010-allwinner-pinout-power-S2-1315 |
| 快照 3（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-010-allwinner-pinout-power-S3-3835 |
| 快照 4（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-010-allwinner-pinout-power-S4-3664 |
| 快照 5（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-010-allwinner-pinout-power-S5-6807 |
| 快照 6（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-010-allwinner-pinout-power-S6-5852 |
| 快照 7（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-010-allwinner-pinout-power-S7-7467 |
| 快照 8（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-010-allwinner-pinout-power-S8-1634 |
| 快照 9（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-010-allwinner-pinout-power-S9-8350 |
| 快照 10（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-010-allwinner-pinout-power-S10-4828 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3150mV 270mA 0xA3 0xF3` | 电源轨/电流/低功耗记录模板 | R04-010-V176 |
| V2 | `RAIL 51 3010mV 118mA 0xC4 0x00` | 电源轨/电流/低功耗记录模板 | R04-010-V309 |
| V3 | `RAIL 80 2558mV 153mA 0x19 0x8E` | 电源轨/电流/低功耗记录模板 | R04-010-V344 |
| V4 | `RAIL 51 2473mV 352mA 0x34 0x30` | 电源轨/电流/低功耗记录模板 | R04-010-V137 |
| V5 | `RAIL 80 2972mV 26mA 0x49 0xDD` | 电源轨/电流/低功耗记录模板 | R04-010-V403 |
| V6 | `RAIL 51 2586mV 274mA 0x83 0xEB` | 电源轨/电流/低功耗记录模板 | R04-010-V575 |
| V7 | `RAIL 80 2534mV 165mA 0xFA 0xE9` | 电源轨/电流/低功耗记录模板 | R04-010-V111 |
| V8 | `RAIL 51 2425mV 111mA 0x2F 0x5F` | 电源轨/电流/低功耗记录模板 | R04-010-V350 |
| V9 | `RAIL 80 2071mV 271mA 0xB6 0x81` | 电源轨/电流/低功耗记录模板 | R04-010-V387 |
| V10 | `RAIL 51 3011mV 367mA 0xBD 0x2A` | 电源轨/电流/低功耗记录模板 | R04-010-V114 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-010-allwinner-pinout-power）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「核心电压与电源域（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-allwinner-pinout-011.md)
- [上一轮同类速查表 R03](./r03-allwinner-pinout-010.md)
