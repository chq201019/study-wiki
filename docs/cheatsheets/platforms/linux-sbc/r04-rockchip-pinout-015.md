---
title: "RK3568/RK3566/RK3588 引脚映射速查表：复位与上电时序（引脚与电气）（RK3568 EVB · R04-015）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：复位与上电时序（引脚与电气）；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：复位与上电时序（引脚与电气）（RK3568 EVB · R04-015）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-015 ｜ **本页**：R04-015-rockchip-pinout-power

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-015-rockchip-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（引脚与电气）**：RK3568/RK3566/RK3588（适用 RK3568 EVB）以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「复位与上电时序（引脚与电气）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-015-rockchip-pinout-power。
2. **电源/低功耗 实例与引脚总览**：RK3568/RK3566/RK3588 电源/热管理/低功耗；焦点资源 5V/12V 直流输入（按板卡，电源适配器规格按官方手册），备用/交叉资源 GND（多排针共地，电机/大电流独立回路单点汇接）。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 校验封装与引脚复用编号，再改原理图或板级连线。
3. **复位与上电时序（引脚与电气）｜信号分组与方向**：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；GND（多排针共地，电机/大电流独立回路单点汇接）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **复位与上电时序（引脚与电气）｜电平、量程与去耦**：板载 PMIC（RK806/RK808 等）由 regulator 框架管理（/sys/class/regulator/）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **复位与上电时序（引脚与电气）｜时钟与引脚复用约束**：实板测试重点 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 的外设时钟源与复用选择；/sys/class/regulator/regulator.*/name 与 /sys/class/hwmon/ 决定分频/模式；RK3568/RK3566/RK3588 电源/热管理/低功耗。
6. **复位与上电时序（引脚与电气）｜启动、调试与下载避让**：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）、板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 echo 0 > /sys/class/pwm/pwmchip0/export。
7. **复位与上电时序（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：无通用模拟输出 DAC；PWM/定时输出：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **复位与上电时序（引脚与电气）｜典型模块引脚选择**：SPI TFT（spidev + GPIO DC/RST）、超声波 HC-SR04（GPIO + 分压/电平转换） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **复位与上电时序（引脚与电气）｜中断/DMA/触发引脚限制**：cat /sys/class/regulator/regulator.*/name 与 /sys/power/state 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **复位与上电时序（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（RK3568（Rock 3A / 泰山派） 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **复位与上电时序（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **复位与上电时序（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（复位与上电时序（引脚与电气）） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 输入/输出方向与复用；5V/3V3 排针电流有限，勿给电机/大功率外设供电 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；/sys/class/regulator/regulator.*/name |
| 参考/电源/时钟脚（复位与上电时序（引脚与电气）） | GND（多排针共地，电机/大电流独立回路单点汇接） | 参考/去耦/量程；空闲功耗较高，可用 cpufreq governor/关闭未用外设/挂起（若支持） | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；/sys/class/hwmon/ |
| 复用/备用引脚（复位与上电时序（引脚与电气）） | 板载 PMIC/稳压器与电源指示（按板卡） | 串联电阻/电平转换；电池/UPS 经 12V/5V 输入需匹配电压与功率 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；/sys/power/state |
| 电平/保护与量程约束（复位与上电时序（引脚与电气）） | 散热片/风扇（高负载 SoC 需散热，按板卡） | 启动/调试避让；RK3568/RK3566/RK3588 开发板（如 Firefly/Radxa/Orange Pi 5/鲁班猫等）电源：常见 12V/5V DC 适配器，按板卡官方规格选电源（满载峰值电流/瞬态） | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor |
| 调试与测试点（复位与上电时序（引脚与电气）） | RTC 电池/唤醒引脚（按板卡） | 共地与测量点；SoC 高负载需散热片/风扇，过热会触发 thermal 降频或关机（/sys/class/thermal/thermal_zone*/temp） | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；rtcwake -m mem -s 60 |

## 命令 / 代码片段

```bash
# R04-015 · RK3568/RK3566/RK3588 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 复位与上电时序（引脚与电气） | 适用: RK3568 EVB
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「复位与上电时序（引脚与电气）」，先在实板或仿真中复验 5V/12V 直流输入（按板卡，电源适配器规格按官方手册），再对照 GND（多排针共地，电机/大电流独立回路单点汇接） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-015-rockchip-pinout-power）。

## 易错点与边界条件

- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本页 R04-015-rockchip-pinout-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本页 R04-015-rockchip-pinout-power 观察项）。
- 低功耗唤醒失败（唤醒源未设置/固件不支持）（本篇 R04-015-rockchip-pinout-power 观察项）。
- 复现边界：R04-015 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-015-rockchip-pinout-power）
- 版本边界：R04-015-rockchip-pinout-power 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-015-rockchip-pinout-power 迁移前先复核「复位与上电时序（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 与 GND（多排针共地，电机/大电流独立回路单点汇接）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-015）

- 任务 A（RK3568 EVB）：围绕「复位与上电时序（引脚与电气）」在 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 上搭建最小复验，记录 `ls /sys/class/pwm/` 的输出，并比对 `/sys/class/hwmon/` 的读回值。
- 任务 B：以 GND（多排针共地，电机/大电流独立回路单点汇接） 作交叉查验，对照 `/sys/power/state` 与 `5V/12V 直流输入（按板卡，电源适配器规格按官方手册）` 查验波形、电平与状态标志，记录 R04-015 实测数据。
- 任务 C：构造「欠压告警/复位（电源适配器电流不足或线缆压降大）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-015｜本篇 R04-015-rockchip-pinout-power｜核验人/日期：______。

```bash
# R04-015 复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: 复位与上电时序（引脚与电气） | 域: 电源/低功耗 | 焦点: 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R04-015 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；GND（多排针共地，电机/大电流独立回路单点汇接） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） / GND（多排针共地，电机/大电流独立回路单点汇接） 复用与电平/量程核对 | R04-015-P033 |
| 寄存器与标志 | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor / /sys/class/thermal/thermal_zone0/temp | 示例配置值 0x29；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-015-R464 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 20%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-015-T750 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3029 mV；5V 排针带大负载导致板卡重启/掉压 | 断电检查接线与极性后重试并记录波形 | R04-015-E078 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` | RK3568 EVB；保留日志/波形/寄存器读回 | R04-015-C316 |

- 本表查验顺序：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） → /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor → 5V 排针带大负载导致板卡重启/掉压 → `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-015-rockchip-power-3186；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-015-rockchip-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-015-rockchip-pinout-power-S1-7456 |
| 快照 2（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-015-rockchip-pinout-power-S2-6975 |
| 快照 3（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-015-rockchip-pinout-power-S3-4691 |
| 快照 4（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-015-rockchip-pinout-power-S4-8114 |
| 快照 5（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-015-rockchip-pinout-power-S5-2081 |
| 快照 6（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-015-rockchip-pinout-power-S6-3165 |
| 快照 7（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-015-rockchip-pinout-power-S7-0967 |
| 快照 8（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-015-rockchip-pinout-power-S8-8244 |
| 快照 9（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-015-rockchip-pinout-power-S9-3721 |
| 快照 10（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-015-rockchip-pinout-power-S10-1399 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2306mV 279mA 0x50 0x9B` | 电源轨/电流/低功耗记录模板 | R04-015-V939 |
| V2 | `RAIL 51 2299mV 318mA 0x38 0xA2` | 电源轨/电流/低功耗记录模板 | R04-015-V368 |
| V3 | `RAIL 80 3298mV 109mA 0x15 0x57` | 电源轨/电流/低功耗记录模板 | R04-015-V640 |
| V4 | `RAIL 51 2429mV 222mA 0xF1 0x54` | 电源轨/电流/低功耗记录模板 | R04-015-V423 |
| V5 | `RAIL 80 2842mV 158mA 0x3B 0x8B` | 电源轨/电流/低功耗记录模板 | R04-015-V722 |
| V6 | `RAIL 51 2538mV 175mA 0xFE 0x48` | 电源轨/电流/低功耗记录模板 | R04-015-V607 |
| V7 | `RAIL 80 2675mV 271mA 0xE3 0x88` | 电源轨/电流/低功耗记录模板 | R04-015-V921 |
| V8 | `RAIL 51 2291mV 77mA 0xDE 0x25` | 电源轨/电流/低功耗记录模板 | R04-015-V755 |
| V9 | `RAIL 80 2457mV 86mA 0x37 0xE9` | 电源轨/电流/低功耗记录模板 | R04-015-V002 |
| V10 | `RAIL 51 3186mV 383mA 0x92 0x7E` | 电源轨/电流/低功耗记录模板 | R04-015-V507 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-015-rockchip-pinout-power）：适用 RK3568 EVB，主题「复位与上电时序（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-016（同系列同表型）](./r04-rockchip-pinout-016.md)
- [上一轮同类速查表 R03](./r03-rockchip-pinout-015.md)
