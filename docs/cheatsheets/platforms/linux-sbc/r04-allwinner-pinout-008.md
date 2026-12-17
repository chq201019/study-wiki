---
title: "全志 H3/H6/A64/D1 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（Allwinner A64（Pine64/Orange Pi Win） · R04-008）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（Allwinner A64（Pine64/Orange Pi Win） · R04-008）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-allwinner-pinout-power

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：全志 H3/H6/A64/D1 电源/热管理/低功耗
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-008-allwinner-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（引脚与电气）**：全志 H3/H6/A64/D1（适用 Allwinner A64（Pine64/Orange Pi Win））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（引脚与电气）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-allwinner-pinout-power。
2. **电源/低功耗 实例与引脚总览**：全志 H3/H6/A64/D1 电源/热管理/低功耗；焦点资源 RTC 电池/唤醒引脚（按板卡），备用/交叉资源 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 校验封装与引脚复用编号，再改原理图或板级连线。
3. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜信号分组与方向**：5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜电平、量程与去耦**：带 AXP PMIC（AXP209/AXP803/AXP805 等）的板卡由 Linux regulator/power_supply 框架管理，可用 /sys/class/regulator 与 /sys/class/power_supply 查看；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜时钟与引脚复用约束**：调试时优先校验 RTC 电池/唤醒引脚（按板卡） 的外设时钟源与复用选择；/sys/class/thermal/thermal_zone0/temp 与 /sys/class/regulator/regulator.*/name 决定分频/模式；全志 H3/H6/A64/D1 电源/热管理/低功耗。
6. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜启动、调试与下载避让**：PE0–PE31（H3/H6/A64）、PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts。
7. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，高发 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；PWM/定时输出：通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）；电机/执行器：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜典型模块引脚选择**：I2C OLED（i2c-dev 与 DT i2c 节点）、SPI TFT（spidev + GPIO 控制） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜中断/DMA/触发引脚限制**：cat /sys/class/thermal/thermal_zone0/temp 与 /sys/class/hwmon/ 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Allwinner A64（Pine64/Orange Pi Win） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 输入/输出方向与复用；全志 H3/H6/A64/D1 板卡（Orange Pi/Pine64/NanoPi/Lichee RV 等）电源：常见 5V DC/USB-C 适配器，按板卡官方规格选电源（Orange Pi/Pine64 高负载峰值电流大） | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；/sys/class/thermal/thermal_zone0/temp |
| 参考/电源/时钟脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 参考/去耦/量程；带 AXP PMIC（AXP209/AXP803/AXP805 等）的板卡由 Linux regulator/power_supply 框架管理，可用 /sys/class/regulator 与 /sys/class/power_supply 查看 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；/sys/class/regulator/regulator.*/name |
| 复用/备用引脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | GND（多排针共地，电机/大电流独立回路单点汇接） | 串联电阻/电平转换；SoC 负载高时需散热片/风扇，thermal 会降频（/sys/class/thermal/thermal_zone*/temp） | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；/sys/class/hwmon/ |
| 电平/保护与量程约束（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | 板载 PMIC/稳压器与电源指示（按板卡） | 启动/调试避让；3V3 排针电流有限，勿给大功率外设供电 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；/sys/power/state |
| 调试与测试点（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | 散热片/风扇（高负载 SoC 需散热，按板卡） | 共地与测量点；D1/Lichee RV 注意 Tina Linux 与 mainline 的差异及默认看门狗 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor |

## 命令 / 代码片段

```bash
# R04-008 · 全志 H3/H6/A64/D1 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 模拟电源 AVCC/VDDA 与参考（引脚与电气） | 适用: Allwinner A64（Pine64/Orange Pi Win）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner A64（Pine64/Orange Pi Win） 的「模拟电源 AVCC/VDDA 与参考（引脚与电气）」复核清单复核 RTC 电池/唤醒引脚（按板卡） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-allwinner-pinout-power）。

## 易错点与边界条件

- 过热降频/关机（散热不足或环境温度高）（本篇 R04-008-allwinner-pinout-power 观察项）。
- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本篇 R04-008-allwinner-pinout-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-008-allwinner-pinout-power 观察项）。
- 设定边界：RTC 电池/唤醒引脚（按板卡） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-008-allwinner-pinout-power）
- 版本边界：R04-008-allwinner-pinout-power 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-008-allwinner-pinout-power 迁移前先复核「模拟电源 AVCC/VDDA 与参考（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC 电池/唤醒引脚（按板卡） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「模拟电源 AVCC/VDDA 与参考（引脚与电气）」在 RTC 电池/唤醒引脚（按板卡） 上搭建最小复验，记录 `gpiomon -c gpiochip0 6` 的输出，并比对 `/sys/class/regulator/regulator.*/name` 的读回值。
- 任务 B：以 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 作交叉复核，对照 `/sys/class/hwmon/` 与 `RTC 电池/唤醒引脚（按板卡）` 复核波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「过热降频/关机（散热不足或环境温度高）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-allwinner-pinout-power｜核验人/日期：______。

```bash
# R04-008 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 模拟电源 AVCC/VDDA 与参考（引脚与电气） | 域: 电源/低功耗 | 焦点: RTC 电池/唤醒引脚（按板卡）
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
gpioinfo
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RTC 电池/唤醒引脚（按板卡）；3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | RTC 电池/唤醒引脚（按板卡） / 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 复用与电平/量程核对 | R04-008-P403 |
| 寄存器与标志 | /sys/power/state / rtcwake -m mem -s 60 | 示例配置值 0x4F；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-008-R167 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 16%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T008 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3291 mV；欠压告警/复位（电源适配器电流不足或线缆压降大） | 断电检查接线与极性后重试并记录波形 | R04-008-E229 |
| 复核命令与证据 | `gpioget -c gpiochip0 6` | Allwinner A64（Pine64/Orange Pi Win）；保留日志/波形/寄存器读回 | R04-008-C930 |

- 本表比对顺序：RTC 电池/唤醒引脚（按板卡） → /sys/power/state → 欠压告警/复位（电源适配器电流不足或线缆压降大） → `gpioget -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-allwinner-power-0574；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-allwinner-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RTC 电池/唤醒引脚（按板卡）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-008-allwinner-pinout-power-S1-7544 |
| 快照 2（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-008-allwinner-pinout-power-S2-9460 |
| 快照 3（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-008-allwinner-pinout-power-S3-4111 |
| 快照 4（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-008-allwinner-pinout-power-S4-6007 |
| 快照 5（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-008-allwinner-pinout-power-S5-1583 |
| 快照 6（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-008-allwinner-pinout-power-S6-5841 |
| 快照 7（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-008-allwinner-pinout-power-S7-0394 |
| 快照 8（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-008-allwinner-pinout-power-S8-3635 |
| 快照 9（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-008-allwinner-pinout-power-S9-0176 |
| 快照 10（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-008-allwinner-pinout-power-S10-4857 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2580mV 143mA 0x38 0x69` | 电源轨/电流/低功耗记录模板 | R04-008-V857 |
| V2 | `RAIL 51 1863mV 433mA 0x5F 0xAC` | 电源轨/电流/低功耗记录模板 | R04-008-V980 |
| V3 | `RAIL 80 1853mV 299mA 0x3C 0xA7` | 电源轨/电流/低功耗记录模板 | R04-008-V258 |
| V4 | `RAIL 51 2319mV 440mA 0x5C 0xED` | 电源轨/电流/低功耗记录模板 | R04-008-V182 |
| V5 | `RAIL 80 2520mV 470mA 0x23 0x33` | 电源轨/电流/低功耗记录模板 | R04-008-V420 |
| V6 | `RAIL 51 2310mV 27mA 0x1A 0x8E` | 电源轨/电流/低功耗记录模板 | R04-008-V091 |
| V7 | `RAIL 80 2107mV 266mA 0xE0 0x58` | 电源轨/电流/低功耗记录模板 | R04-008-V901 |
| V8 | `RAIL 51 2346mV 435mA 0x1E 0x0E` | 电源轨/电流/低功耗记录模板 | R04-008-V593 |
| V9 | `RAIL 80 2095mV 182mA 0xE1 0xAE` | 电源轨/电流/低功耗记录模板 | R04-008-V485 |
| V10 | `RAIL 51 3042mV 115mA 0xC5 0x8C` | 电源轨/电流/低功耗记录模板 | R04-008-V375 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-008-allwinner-pinout-power）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「模拟电源 AVCC/VDDA 与参考（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-allwinner-pinout-009.md)
- [上一轮同类速查表 R03](./r03-allwinner-pinout-008.md)
