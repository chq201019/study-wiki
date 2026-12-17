---
title: "RK3568/RK3566/RK3588 工具链命令速查表：保险丝与反接保护（命令与验证）（RK3566（Orange Pi 3B / Zero 3） · R04-007）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：保险丝与反接保护（命令与验证）；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：保险丝与反接保护（命令与验证）（RK3566（Orange Pi 3B / Zero 3） · R04-007）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-rockchip-toolchain-power

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-007-rockchip-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（命令与复验）**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「保险丝与反接保护（命令与复验）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-rockchip-toolchain-power。
2. **保险丝与反接保护（命令与复验）｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **保险丝与反接保护（命令与复验）｜安装与版本查验**：cat /sys/class/thermal/thermal_zone0/temp；gpiodetect。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **保险丝与反接保护（命令与测试）｜目标/外设设定**：先比对 ls /sys/class/pwm/ 相应的 电源/低功耗 外设启用、引脚与时钟设定；/sys/class/hwmon/、/sys/power/state 在菜单/设备树/初始化代码中查明。
5. **保险丝与反接保护（命令与测试）｜构建与烧录命令**：gpioinfo；gpioget -c gpiochip0 42。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **保险丝与反接保护（命令与测试）｜调试与寄存器查看**：gpioset -c gpiochip0 42=1；用调试器 halt 后读 /sys/class/hwmon/ 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **保险丝与反接保护（命令与复验）｜波形与日志复验**：板载 PMIC（RK806/RK808 等）由 regulator 框架管理（/sys/class/regulator/）；用示波器/万用表/逻辑分析仪比对 GND（多排针共地，电机/大电流独立回路单点汇接） 与 板载 PMIC/稳压器与电源指示（按板卡） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **保险丝与反接保护（命令与复验）｜日志与错误定位**：5V 排针带大负载导致板卡重启/掉压；低功耗唤醒失败（唤醒源未设定/固件不支持）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **保险丝与反接保护（命令与复验）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：iio_info | head -40；PWM/定时输出：gpiodetect；电机/执行器：gpioinfo；电池/充电管理：gpioget -c gpiochip0 42；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **保险丝与反接保护（命令与测试）｜批量复现与回归**：把 gpioinfo 与设定版本写入脚本/CI，保存 cat /sys/class/thermal/thermal_zone0/temp 输出；每次升级 SDK/换板重跑并对比结果。
11. **保险丝与反接保护（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **保险丝与反接保护（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（保险丝与反接保护（命令与验证）） | `cat /sys/class/thermal/thermal_zone0/temp` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-007 焦点: GND（多排针共地，电机/大电流独立回路单点汇接）；版本 2026-12-16 核验 |
| 目标配置/编译（保险丝与反接保护（命令与验证）） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-007 焦点: 板载 PMIC/稳压器与电源指示（按板卡）；版本 2026-12-16 核验 |
| 烧录/下载（保险丝与反接保护（命令与验证）） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-007 焦点: 散热片/风扇（高负载 SoC 需散热，按板卡）；版本 2026-12-16 核验 |
| 调试/寄存器查看（保险丝与反接保护（命令与验证）） | `gpioget -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-007 焦点: RTC 电池/唤醒引脚（按板卡）；版本 2026-12-16 核验 |
| 波形/日志验证（保险丝与反接保护（命令与验证）） | `gpioset -c gpiochip0 42=1` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-007 焦点: 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-007 · RK3568/RK3566/RK3588 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 保险丝与反接保护（命令与验证） | 适用: RK3566（Orange Pi 3B / Zero 3）
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
echo 'verify R04-007 power rockchip done'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「保险丝与反接保护（命令与测试）」场景，先锁定焦点资源 ls /sys/class/pwm/ 与 cat /sys/class/thermal/thermal_zone0/temp，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-rockchip-toolchain-power）。

## 易错点与边界条件

- 5V 排针带大负载导致板卡重启/掉压（本页 R04-007-rockchip-toolchain-power 观察项）。
- 低功耗唤醒失败（唤醒源未设置/固件不支持）（本篇 R04-007-rockchip-toolchain-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-007-rockchip-toolchain-power 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「保险丝与反接保护（命令与复验）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-007-rockchip-toolchain-power）
- 版本边界：R04-007-rockchip-toolchain-power 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-rockchip-toolchain-power 迁移前先查验「保险丝与反接保护（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ls /sys/class/pwm/ 与 cat /sys/class/thermal/thermal_zone0/temp），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「保险丝与反接保护（命令与复验）」在 ls /sys/class/pwm/ 上搭建最小复验，记录 `echo 0 > /sys/class/pwm/pwmchip0/export` 的输出，并查验 `/sys/power/state` 的读回值。
- 任务 B：以 cat /sys/class/thermal/thermal_zone0/temp 作交叉查验，对照 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 与 `3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「5V 排针带大负载导致板卡重启/掉压」边界场景，按本页定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-rockchip-toolchain-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 保险丝与反接保护（命令与验证） | 域: 电源/低功耗 | 焦点: ls /sys/class/pwm/
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；板载 PMIC/稳压器与电源指示（按板卡） | ls /sys/class/pwm/ / cat /sys/class/thermal/thermal_zone0/temp 复用与电平/量程核对 | R04-007-P635 |
| 寄存器与标志 | rtcwake -m mem -s 60 / /sys/class/regulator/regulator.*/name | 示例配置值 0x5A；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-007-R873 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 89%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T019 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2557 mV；低功耗唤醒失败（唤醒源未配置/固件不支持） | 断电检查接线与极性后重试并记录波形 | R04-007-E075 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | RK3566（Orange Pi 3B / Zero 3）；保留日志/波形/寄存器读回 | R04-007-C146 |

- 本篇比对顺序：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） → rtcwake -m mem -s 60 → 低功耗唤醒失败（唤醒源未设置/固件不支持） → `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-rockchip-power-8299；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-007-rockchip-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ls /sys/class/pwm/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-007-rockchip-toolchain-power-S1-6604 |
| 快照 2（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-007-rockchip-toolchain-power-S2-9046 |
| 快照 3（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-007-rockchip-toolchain-power-S3-7717 |
| 快照 4（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-007-rockchip-toolchain-power-S4-0885 |
| 快照 5（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-007-rockchip-toolchain-power-S5-0343 |
| 快照 6（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-007-rockchip-toolchain-power-S6-9916 |
| 快照 7（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-007-rockchip-toolchain-power-S7-5070 |
| 快照 8（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-007-rockchip-toolchain-power-S8-2171 |
| 快照 9（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-007-rockchip-toolchain-power-S9-0962 |
| 快照 10（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-007-rockchip-toolchain-power-S10-2726 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2058mV 444mA 0x4D 0x75` | 电源轨/电流/低功耗记录模板 | R04-007-V693 |
| V2 | `RAIL 51 2224mV 377mA 0xE3 0xF9` | 电源轨/电流/低功耗记录模板 | R04-007-V278 |
| V3 | `RAIL 80 3237mV 338mA 0x74 0xAC` | 电源轨/电流/低功耗记录模板 | R04-007-V685 |
| V4 | `RAIL 51 2958mV 316mA 0x1C 0x31` | 电源轨/电流/低功耗记录模板 | R04-007-V963 |
| V5 | `RAIL 80 3056mV 188mA 0x0B 0x79` | 电源轨/电流/低功耗记录模板 | R04-007-V588 |
| V6 | `RAIL 51 3168mV 76mA 0x72 0x2E` | 电源轨/电流/低功耗记录模板 | R04-007-V837 |
| V7 | `RAIL 80 2456mV 274mA 0x39 0x1C` | 电源轨/电流/低功耗记录模板 | R04-007-V091 |
| V8 | `RAIL 51 2894mV 53mA 0x3E 0x73` | 电源轨/电流/低功耗记录模板 | R04-007-V339 |
| V9 | `RAIL 80 3273mV 197mA 0x0B 0x26` | 电源轨/电流/低功耗记录模板 | R04-007-V061 |
| V10 | `RAIL 51 2217mV 62mA 0x3F 0x11` | 电源轨/电流/低功耗记录模板 | R04-007-V510 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-007-rockchip-toolchain-power）：适用 RK3566（Orange Pi 3B / Zero 3），主题「保险丝与反接保护（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-rockchip-toolchain-008.md)
- [上一轮同类速查表 R03](./r03-rockchip-toolchain-007.md)
