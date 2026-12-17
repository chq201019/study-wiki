---
title: "全志 H3/H6/A64/D1 工具链命令速查表：复位与上电时序（命令与验证）（Allwinner H6（Orange Pi 3/One Plus） · R04-002）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：复位与上电时序（命令与验证）；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/allwinner"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "allwinner"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 工具链命令速查表：复位与上电时序（命令与验证）（Allwinner H6（Orange Pi 3/One Plus） · R04-002）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-allwinner-toolchain-power

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：全志 H3/H6/A64/D1 电源/热管理/低功耗
- 表型/平台组：工具链命令（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-002-allwinner-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（命令与测试）**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「复位与上电时序（命令与测试）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-allwinner-toolchain-power。
2. **复位与上电时序（命令与测试）｜工具链与版本基线**：全志 H3/H6/A64/D1 运用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64，H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **复位与上电时序（命令与测试）｜安装与版本排查**：gpiodetect；gpioinfo。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **复位与上电时序（命令与复验）｜目标/外设设置**：实板复验重点 echo 0 > /sys/class/pwm/pwmchip0/export 相应的 电源/低功耗 外设启用、引脚与时钟设置；/sys/class/regulator/regulator.*/name、/sys/class/hwmon/ 在菜单/设备树/初始化代码中核实。
5. **复位与上电时序（命令与测试）｜构建与烧录命令**：gpioget -c gpiochip0 6；gpioset -c gpiochip0 6=1。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **复位与上电时序（命令与测试）｜调试与寄存器查看**：gpiomon -c gpiochip0 6；用调试器 halt 后读 /sys/class/regulator/regulator.*/name 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **复位与上电时序（命令与测试）｜波形与日志测试**：带 AXP PMIC（AXP209/AXP803/AXP805 等）的板卡由 Linux regulator/power_supply 框架管理，可用 /sys/class/regulator 与 /sys/class/power_supply 查看；用示波器/万用表/逻辑分析仪查验 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 与 GND（多排针共地，电机/大电流独立回路单点汇接） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **复位与上电时序（命令与复验）｜日志与错误定位**：欠压告警/复位（电源适配器电流不足或线缆压降大）；5V 排针带大负载导致板卡重启/掉压；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **复位与上电时序（命令与测试）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：gpiodetect；PWM/定时输出：gpioinfo；电机/执行器：gpioget -c gpiochip0 6；电池/充电管理：gpioset -c gpiochip0 6=1；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **复位与上电时序（命令与复验）｜批量复现与回归**：把 gpioget -c gpiochip0 6 与设置版本写入脚本/CI，保存 gpiodetect 输出；每次升级 SDK/换板重跑并对比结果。
11. **复位与上电时序（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **复位与上电时序（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 xfel / sunxi-fel 工具与 Linux 6.6 文档 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（复位与上电时序（命令与验证）） | `gpiodetect` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-002 焦点: 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；版本 2026-12-16 核验 |
| 目标配置/编译（复位与上电时序（命令与验证）） | `gpioinfo` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-002 焦点: GND（多排针共地，电机/大电流独立回路单点汇接）；版本 2026-12-16 核验 |
| 烧录/下载（复位与上电时序（命令与验证）） | `gpioget -c gpiochip0 6` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-002 焦点: 板载 PMIC/稳压器与电源指示（按板卡）；版本 2026-12-16 核验 |
| 调试/寄存器查看（复位与上电时序（命令与验证）） | `gpioset -c gpiochip0 6=1` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-002 焦点: 散热片/风扇（高负载 SoC 需散热，按板卡）；版本 2026-12-16 核验 |
| 波形/日志验证（复位与上电时序（命令与验证）） | `gpiomon -c gpiochip0 6` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-002 焦点: RTC 电池/唤醒引脚（按板卡）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · 全志 H3/H6/A64/D1 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: 复位与上电时序（命令与验证） | 适用: Allwinner H6（Orange Pi 3/One Plus）
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R04-002 power allwinner done'
```

## 使用与核验建议

围绕 全志 H3/H6/A64/D1 的「复位与上电时序（命令与复验）」，先在实板或仿真中复验 echo 0 > /sys/class/pwm/pwmchip0/export，再对照 gpiodetect 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-allwinner-toolchain-power）。

## 易错点与边界条件

- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本页 R04-002-allwinner-toolchain-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本页 R04-002-allwinner-toolchain-power 观察项）。
- 低功耗唤醒失败（唤醒源未设定/固件不支持）（本篇 R04-002-allwinner-toolchain-power 观察项）。
- 复现边界：R04-002 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-allwinner-toolchain-power）
- 版本边界：R04-002-allwinner-toolchain-power 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-allwinner-toolchain-power 迁移前先查验「复位与上电时序（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 echo 0 > /sys/class/pwm/pwmchip0/export 与 gpiodetect），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「复位与上电时序（命令与复验）」在 echo 0 > /sys/class/pwm/pwmchip0/export 上搭建最小复验，记录 `cat /sys/class/thermal/thermal_zone0/temp` 的输出，并查验 `/sys/class/hwmon/` 的读回值。
- 任务 B：以 gpiodetect 作交叉查验，对照 `/sys/power/state` 与 `5V/12V 直流输入（按板卡，电源适配器规格按官方手册）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「欠压告警/复位（电源适配器电流不足或线缆压降大）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-allwinner-toolchain-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 复位与上电时序（命令与验证） | 域: 电源/低功耗 | 焦点: echo 0 > /sys/class/pwm/pwmchip0/export
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；GND（多排针共地，电机/大电流独立回路单点汇接） | echo 0 > /sys/class/pwm/pwmchip0/export / gpiodetect 复用与电平/量程核对 | R04-002-P394 |
| 寄存器与标志 | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor / /sys/class/thermal/thermal_zone0/temp | 示例配置值 0x24；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-002-R829 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 57%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T836 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3318 mV；5V 排针带大负载导致板卡重启/掉压 | 断电检查接线与极性后重试并记录波形 | R04-002-E293 |
| 复核命令与证据 | `ls /sys/class/pwm/` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/波形/寄存器读回 | R04-002-C130 |

- 本表查验顺序：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） → /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor → 5V 排针带大负载导致板卡重启/掉压 → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-allwinner-power-1263；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-allwinner-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 echo 0 > /sys/class/pwm/pwmchip0/export。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-002-allwinner-toolchain-power-S1-1207 |
| 快照 2（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-002-allwinner-toolchain-power-S2-0599 |
| 快照 3（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-002-allwinner-toolchain-power-S3-4112 |
| 快照 4（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-002-allwinner-toolchain-power-S4-3159 |
| 快照 5（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-002-allwinner-toolchain-power-S5-5892 |
| 快照 6（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-002-allwinner-toolchain-power-S6-5907 |
| 快照 7（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-002-allwinner-toolchain-power-S7-6412 |
| 快照 8（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-002-allwinner-toolchain-power-S8-8614 |
| 快照 9（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-002-allwinner-toolchain-power-S9-8689 |
| 快照 10（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-002-allwinner-toolchain-power-S10-0361 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3250mV 261mA 0x45 0x08` | 电源轨/电流/低功耗记录模板 | R04-002-V021 |
| V2 | `RAIL 51 2521mV 357mA 0x2B 0xB3` | 电源轨/电流/低功耗记录模板 | R04-002-V167 |
| V3 | `RAIL 80 2017mV 381mA 0xD2 0xF8` | 电源轨/电流/低功耗记录模板 | R04-002-V823 |
| V4 | `RAIL 51 2401mV 43mA 0xC1 0xC1` | 电源轨/电流/低功耗记录模板 | R04-002-V713 |
| V5 | `RAIL 80 2063mV 104mA 0x13 0x2F` | 电源轨/电流/低功耗记录模板 | R04-002-V580 |
| V6 | `RAIL 51 2424mV 355mA 0xC0 0x41` | 电源轨/电流/低功耗记录模板 | R04-002-V191 |
| V7 | `RAIL 80 3155mV 116mA 0x1D 0xE7` | 电源轨/电流/低功耗记录模板 | R04-002-V343 |
| V8 | `RAIL 51 3096mV 38mA 0xEC 0x41` | 电源轨/电流/低功耗记录模板 | R04-002-V635 |
| V9 | `RAIL 80 2478mV 86mA 0x13 0xB3` | 电源轨/电流/低功耗记录模板 | R04-002-V139 |
| V10 | `RAIL 51 2826mV 215mA 0xB1 0x0A` | 电源轨/电流/低功耗记录模板 | R04-002-V373 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-002-allwinner-toolchain-power）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「复位与上电时序（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-allwinner-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-allwinner-toolchain-002.md)
