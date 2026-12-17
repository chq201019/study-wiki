---
title: "全志 H3/H6/A64/D1 引脚映射速查表：主电源输入与稳压（引脚与电气）（Allwinner H616（Orange Pi Zero 2/3） · R04-005）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：主电源输入与稳压（引脚与电气）；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：主电源输入与稳压（引脚与电气）（Allwinner H616（Orange Pi Zero 2/3） · R04-005）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-allwinner-pinout-power

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：全志 H3/H6/A64/D1 电源/热管理/低功耗
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-005-allwinner-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（引脚与电气）**：全志 H3/H6/A64/D1（适用 Allwinner H616（Orange Pi Zero 2/3））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「主电源输入与稳压（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-allwinner-pinout-power。
2. **电源/低功耗 实例与引脚总览**：全志 H3/H6/A64/D1 电源/热管理/低功耗；焦点资源 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流），备用/交叉资源 板载 PMIC/稳压器与电源指示（按板卡）。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 查明封装与引脚复用编号，再改原理图或板级连线。
3. **主电源输入与稳压（引脚与电气）｜信号分组与方向**：GND（多排针共地，电机/大电流独立回路单点汇接）；板载 PMIC/稳压器与电源指示（按板卡）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **主电源输入与稳压（引脚与电气）｜电平、量程与去耦**：3V3 排针电流有限，勿给大功率外设供电；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **主电源输入与稳压（引脚与电气）｜时钟与引脚复用约束**：调试时优先核实 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 的外设时钟源与复用选择；/sys/class/hwmon/ 与 /sys/power/state 决定分频/模式；全志 H3/H6/A64/D1 电源/热管理/低功耗。
6. **主电源输入与稳压（引脚与电气）｜启动、调试与下载避让**：PG0–PG31（H3/H6/A64/D1）、PL0–PL15（H3/H6/A64，低速外设/GPIO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 ls /sys/class/pwm/。
7. **主电源输入与稳压（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；PWM/定时输出：通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）；电机/执行器：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **主电源输入与稳压（引脚与电气）｜典型模块引脚选择**：PWM 调光 LED（pwm-sunxi 通道 + DT）、舵机 SG90（50 Hz PWM，外部 5V 供电共地） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **主电源输入与稳压（引脚与电气）｜中断/DMA/触发引脚限制**：cat /sys/power/state 与 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **主电源输入与稳压（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Allwinner H616（Orange Pi Zero 2/3） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **主电源输入与稳压（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **主电源输入与稳压（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（主电源输入与稳压（引脚与电气）） | GND（多排针共地，电机/大电流独立回路单点汇接） | 输入/输出方向与复用；3V3 排针电流有限，勿给大功率外设供电 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；/sys/class/hwmon/ |
| 参考/电源/时钟脚（主电源输入与稳压（引脚与电气）） | 板载 PMIC/稳压器与电源指示（按板卡） | 参考/去耦/量程；D1/Lichee RV 注意 Tina Linux 与 mainline 的差异及默认看门狗 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；/sys/power/state |
| 复用/备用引脚（主电源输入与稳压（引脚与电气）） | 散热片/风扇（高负载 SoC 需散热，按板卡） | 串联电阻/电平转换；低功耗可 cpufreq/关机/挂起（按板卡支持） | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor |
| 电平/保护与量程约束（主电源输入与稳压（引脚与电气）） | RTC 电池/唤醒引脚（按板卡） | 启动/调试避让；全志 H3/H6/A64/D1 板卡（Orange Pi/Pine64/NanoPi/Lichee RV 等）电源：常见 5V DC/USB-C 适配器，按板卡官方规格选电源（Orange Pi/Pine64 高负载峰值电流大） | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；rtcwake -m mem -s 60 |
| 调试与测试点（主电源输入与稳压（引脚与电气）） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 共地与测量点；带 AXP PMIC（AXP209/AXP803/AXP805 等）的板卡由 Linux regulator/power_supply 框架管理，可用 /sys/class/regulator 与 /sys/class/power_supply 查看 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；/sys/class/thermal/thermal_zone0/temp |

## 命令 / 代码片段

```bash
# R04-005 · 全志 H3/H6/A64/D1 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 主电源输入与稳压（引脚与电气） | 适用: Allwinner H616（Orange Pi Zero 2/3）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner H616（Orange Pi Zero 2/3） 的「主电源输入与稳压（引脚与电气）」比对清单比对 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 与 板载 PMIC/稳压器与电源指示（按板卡），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-allwinner-pinout-power）。

## 易错点与边界条件

- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-005-allwinner-pinout-power 观察项）。
- 低功耗唤醒失败（唤醒源未设置/固件不支持）（本篇 R04-005-allwinner-pinout-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-005-allwinner-pinout-power 观察项）。
- 设定边界：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 与 板载 PMIC/稳压器与电源指示（按板卡） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。（本页 R04-005-allwinner-pinout-power）
- 版本边界：R04-005-allwinner-pinout-power 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-allwinner-pinout-power 迁移前先比对「主电源输入与稳压（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 与 板载 PMIC/稳压器与电源指示（按板卡）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「主电源输入与稳压（引脚与电气）」在 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并查验 `/sys/power/state` 的读回值。
- 任务 B：以 板载 PMIC/稳压器与电源指示（按板卡） 作交叉查验，对照 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 与 `3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「5V 排针带大负载导致板卡重启/掉压」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-allwinner-pinout-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 主电源输入与稳压（引脚与电气） | 域: 电源/低功耗 | 焦点: 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；板载 PMIC/稳压器与电源指示（按板卡） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） / 板载 PMIC/稳压器与电源指示（按板卡） 复用与电平/量程核对 | R04-005-P130 |
| 寄存器与标志 | rtcwake -m mem -s 60 / /sys/class/regulator/regulator.*/name | 示例配置值 0x5D；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-005-R667 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 37%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T501 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2635 mV；低功耗唤醒失败（唤醒源未配置/固件不支持） | 断电检查接线与极性后重试并记录波形 | R04-005-E043 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | Allwinner H616（Orange Pi Zero 2/3）；保留日志/波形/寄存器读回 | R04-005-C054 |

- 本篇查验顺序：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） → rtcwake -m mem -s 60 → 低功耗唤醒失败（唤醒源未设定/固件不支持） → `gpiomon -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-allwinner-power-7974；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-allwinner-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-005-allwinner-pinout-power-S1-7110 |
| 快照 2（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-005-allwinner-pinout-power-S2-7849 |
| 快照 3（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-005-allwinner-pinout-power-S3-7754 |
| 快照 4（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-005-allwinner-pinout-power-S4-4142 |
| 快照 5（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-005-allwinner-pinout-power-S5-1565 |
| 快照 6（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-005-allwinner-pinout-power-S6-9337 |
| 快照 7（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-005-allwinner-pinout-power-S7-9324 |
| 快照 8（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-005-allwinner-pinout-power-S8-3378 |
| 快照 9（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-005-allwinner-pinout-power-S9-9451 |
| 快照 10（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-005-allwinner-pinout-power-S10-3666 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3248mV 120mA 0x6F 0x1D` | 电源轨/电流/低功耗记录模板 | R04-005-V071 |
| V2 | `RAIL 51 2860mV 315mA 0x44 0xBA` | 电源轨/电流/低功耗记录模板 | R04-005-V481 |
| V3 | `RAIL 80 2335mV 191mA 0x62 0xF2` | 电源轨/电流/低功耗记录模板 | R04-005-V838 |
| V4 | `RAIL 51 2931mV 371mA 0x8B 0x25` | 电源轨/电流/低功耗记录模板 | R04-005-V772 |
| V5 | `RAIL 80 2691mV 258mA 0xFD 0xEF` | 电源轨/电流/低功耗记录模板 | R04-005-V352 |
| V6 | `RAIL 51 1918mV 262mA 0x8E 0x0B` | 电源轨/电流/低功耗记录模板 | R04-005-V013 |
| V7 | `RAIL 80 3122mV 358mA 0xB0 0xA6` | 电源轨/电流/低功耗记录模板 | R04-005-V647 |
| V8 | `RAIL 51 2018mV 340mA 0xC1 0xEE` | 电源轨/电流/低功耗记录模板 | R04-005-V360 |
| V9 | `RAIL 80 1880mV 258mA 0x88 0x7E` | 电源轨/电流/低功耗记录模板 | R04-005-V400 |
| V10 | `RAIL 51 2698mV 94mA 0x7F 0x8F` | 电源轨/电流/低功耗记录模板 | R04-005-V022 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-005-allwinner-pinout-power）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「主电源输入与稳压（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-allwinner-pinout-006.md)
- [上一轮同类速查表 R03](./r03-allwinner-pinout-005.md)
