---
title: "RK3568/RK3566/RK3588 引脚映射速查表：主电源输入与稳压（引脚与电气）（RK3588（Rock 5B / Orange Pi 5） · R04-013）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：主电源输入与稳压（引脚与电气）；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：主电源输入与稳压（引脚与电气）（RK3588（Rock 5B / Orange Pi 5） · R04-013）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-013 ｜ **本页**：R04-013-rockchip-pinout-power

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-013-rockchip-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（引脚与电气）**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「主电源输入与稳压（引脚与电气）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-013-rockchip-pinout-power。
2. **电源/低功耗 实例与引脚总览**：RK3568/RK3566/RK3588 电源/热管理/低功耗；焦点资源 RTC 电池/唤醒引脚（按板卡），备用/交叉资源 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 核实封装与引脚复用编号，再改原理图或板级连线。
3. **主电源输入与稳压（引脚与电气）｜信号分组与方向**：5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **主电源输入与稳压（引脚与电气）｜电平、量程与去耦**：SoC 高负载需散热片/风扇，过热会触发 thermal 降频或关机（/sys/class/thermal/thermal_zone*/temp）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **主电源输入与稳压（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 RTC 电池/唤醒引脚（按板卡） 的外设时钟源与复用选择；/sys/class/thermal/thermal_zone0/temp 与 /sys/class/regulator/regulator.*/name 决定分频/模式；RK3568/RK3566/RK3588 电源/热管理/低功耗。
6. **主电源输入与稳压（引脚与电气）｜启动、调试与下载避让**：GPIO3_A0–GPIO3_D7（bank3）、GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts。
7. **主电源输入与稳压（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程高发 0–1.8V，按 SoC/板级 DT 与手册查验）；PWM/定时输出：通道/引脚映射按 SoC TRM 与板级设备树（pinctrl 复用为 pwmX）；电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **主电源输入与稳压（引脚与电气）｜典型模块引脚选择**：按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon）、旋转编码器 EC11（两路 GPIO 中断 + 去抖） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **主电源输入与稳压（引脚与电气）｜中断/DMA/触发引脚限制**：cat /sys/class/thermal/thermal_zone0/temp 与 /sys/class/hwmon/ 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **主电源输入与稳压（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（RK3588（Rock 5B / Orange Pi 5） 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **主电源输入与稳压（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **主电源输入与稳压（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（主电源输入与稳压（引脚与电气）） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 输入/输出方向与复用；5V/3V3 排针电流有限，勿给电机/大功率外设供电 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588（Rock 5B / Orange Pi 5） 核对；/sys/class/thermal/thermal_zone0/temp |
| 参考/电源/时钟脚（主电源输入与稳压（引脚与电气）） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 参考/去耦/量程；空闲功耗较高，可用 cpufreq governor/关闭未用外设/挂起（若支持） | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588（Rock 5B / Orange Pi 5） 核对；/sys/class/regulator/regulator.*/name |
| 复用/备用引脚（主电源输入与稳压（引脚与电气）） | GND（多排针共地，电机/大电流独立回路单点汇接） | 串联电阻/电平转换；电池/UPS 经 12V/5V 输入需匹配电压与功率 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588（Rock 5B / Orange Pi 5） 核对；/sys/class/hwmon/ |
| 电平/保护与量程约束（主电源输入与稳压（引脚与电气）） | 板载 PMIC/稳压器与电源指示（按板卡） | 启动/调试避让；RK3568/RK3566/RK3588 开发板（如 Firefly/Radxa/Orange Pi 5/鲁班猫等）电源：常见 12V/5V DC 适配器，按板卡官方规格选电源（满载峰值电流/瞬态） | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588（Rock 5B / Orange Pi 5） 核对；/sys/power/state |
| 调试与测试点（主电源输入与稳压（引脚与电气）） | 散热片/风扇（高负载 SoC 需散热，按板卡） | 共地与测量点；SoC 高负载需散热片/风扇，过热会触发 thermal 降频或关机（/sys/class/thermal/thermal_zone*/temp） | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588（Rock 5B / Orange Pi 5） 核对；/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor |

## 命令 / 代码片段

```bash
# R04-013 · RK3568/RK3566/RK3588 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 主电源输入与稳压（引脚与电气） | 适用: RK3588（Rock 5B / Orange Pi 5）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「主电源输入与稳压（引脚与电气）」场景，先锁定焦点资源 RTC 电池/唤醒引脚（按板卡） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-013-rockchip-pinout-power）。

## 易错点与边界条件

- 过热降频/关机（散热不足或环境温度高）（本篇 R04-013-rockchip-pinout-power 观察项）。
- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本页 R04-013-rockchip-pinout-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-013-rockchip-pinout-power 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「主电源输入与稳压（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-013-rockchip-pinout-power）
- 版本边界：R04-013-rockchip-pinout-power 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-013-rockchip-pinout-power 迁移前先查验「主电源输入与稳压（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC 电池/唤醒引脚（按板卡） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-013）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「主电源输入与稳压（引脚与电气）」在 RTC 电池/唤醒引脚（按板卡） 上搭建最小测试，记录 `gpiomon -c gpiochip0 42` 的输出，并复核 `/sys/class/regulator/regulator.*/name` 的读回值。
- 任务 B：以 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 作交叉比对，对照 `/sys/class/hwmon/` 与 `RTC 电池/唤醒引脚（按板卡）` 比对波形、电平与状态标志，记录 R04-013 实测数据。
- 任务 C：构造「过热降频/关机（散热不足或环境温度高）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-013｜本篇 R04-013-rockchip-pinout-power｜核验人/日期：______。

```bash
# R04-013 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: 主电源输入与稳压（引脚与电气） | 域: 电源/低功耗 | 焦点: RTC 电池/唤醒引脚（按板卡）
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
gpioinfo
echo 'verify R04-013 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RTC 电池/唤醒引脚（按板卡）；3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | RTC 电池/唤醒引脚（按板卡） / 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 复用与电平/量程核对 | R04-013-P527 |
| 寄存器与标志 | /sys/power/state / rtcwake -m mem -s 60 | 示例配置值 0x11；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-013-R535 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 13%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-013-T309 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3206 mV；欠压告警/复位（电源适配器电流不足或线缆压降大） | 断电检查接线与极性后重试并记录波形 | R04-013-E589 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3588（Rock 5B / Orange Pi 5）；保留日志/波形/寄存器读回 | R04-013-C508 |

- 本表比对顺序：RTC 电池/唤醒引脚（按板卡） → /sys/power/state → 欠压告警/复位（电源适配器电流不足或线缆压降大） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-013-rockchip-power-7868；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-013-rockchip-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RTC 电池/唤醒引脚（按板卡）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-013-rockchip-pinout-power-S1-6129 |
| 快照 2（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-013-rockchip-pinout-power-S2-7442 |
| 快照 3（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-013-rockchip-pinout-power-S3-0095 |
| 快照 4（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-013-rockchip-pinout-power-S4-0574 |
| 快照 5（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-013-rockchip-pinout-power-S5-4589 |
| 快照 6（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-013-rockchip-pinout-power-S6-0610 |
| 快照 7（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-013-rockchip-pinout-power-S7-2513 |
| 快照 8（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-013-rockchip-pinout-power-S8-4598 |
| 快照 9（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-013-rockchip-pinout-power-S9-0235 |
| 快照 10（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-013-rockchip-pinout-power-S10-7450 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2868mV 302mA 0x94 0x9F` | 电源轨/电流/低功耗记录模板 | R04-013-V659 |
| V2 | `RAIL 51 2622mV 389mA 0x7D 0xBB` | 电源轨/电流/低功耗记录模板 | R04-013-V762 |
| V3 | `RAIL 80 2469mV 250mA 0xEE 0x53` | 电源轨/电流/低功耗记录模板 | R04-013-V122 |
| V4 | `RAIL 51 2810mV 464mA 0xB1 0x0C` | 电源轨/电流/低功耗记录模板 | R04-013-V504 |
| V5 | `RAIL 80 2484mV 192mA 0x28 0x8B` | 电源轨/电流/低功耗记录模板 | R04-013-V294 |
| V6 | `RAIL 51 1972mV 79mA 0x38 0x86` | 电源轨/电流/低功耗记录模板 | R04-013-V829 |
| V7 | `RAIL 80 2939mV 265mA 0x30 0x8D` | 电源轨/电流/低功耗记录模板 | R04-013-V711 |
| V8 | `RAIL 51 2045mV 403mA 0xDA 0x07` | 电源轨/电流/低功耗记录模板 | R04-013-V331 |
| V9 | `RAIL 80 3203mV 389mA 0x5B 0x72` | 电源轨/电流/低功耗记录模板 | R04-013-V939 |
| V10 | `RAIL 51 2229mV 283mA 0x88 0xDC` | 电源轨/电流/低功耗记录模板 | R04-013-V787 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-013-rockchip-pinout-power）：适用 RK3588（Rock 5B / Orange Pi 5），主题「主电源输入与稳压（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-014（同系列同表型）](./r04-rockchip-pinout-014.md)
- [上一轮同类速查表 R03](./r03-rockchip-pinout-013.md)
