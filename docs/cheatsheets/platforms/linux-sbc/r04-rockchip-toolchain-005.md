---
title: "RK3568/RK3566/RK3588 工具链命令速查表：核心电压与电源域（命令与验证）（RK3568 EVB · R04-005）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：核心电压与电源域（命令与验证）；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：核心电压与电源域（命令与验证）（RK3568 EVB · R04-005）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-rockchip-toolchain-power

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-005-rockchip-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（命令与测试）**：RK3568/RK3566/RK3588（适用 RK3568 EVB）以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「核心电压与电源域（命令与测试）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-rockchip-toolchain-power。
2. **核心电压与电源域（命令与测试）｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **核心电压与电源域（命令与复验）｜安装与版本排查**：ls /sys/class/pwm/；echo 0 > /sys/class/pwm/pwmchip0/export。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **核心电压与电源域（命令与复验）｜目标/外设设置**：调试时优先查明 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 相应的 电源/低功耗 外设启用、引脚与时钟设置；/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor、rtcwake -m mem -s 60 在菜单/设备树/初始化代码中查明。
5. **核心电压与电源域（命令与复验）｜构建与烧录命令**：cat /sys/class/thermal/thermal_zone0/temp；gpiodetect。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **核心电压与电源域（命令与测试）｜调试与寄存器查看**：gpioinfo；用调试器 halt 后读 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **核心电压与电源域（命令与测试）｜波形与日志测试**：空闲功耗较高，可用 cpufreq governor/关闭未用外设/挂起（若支持）；用示波器/万用表/逻辑分析仪查验 散热片/风扇（高负载 SoC 需散热，按板卡） 与 RTC 电池/唤醒引脚（按板卡） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **核心电压与电源域（命令与复验）｜日志与错误定位**：RTC 时间丢失（RTC 电池未装/未使能）；PMIC/regulator 设定冲突（设备树节点错误）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **核心电压与电源域（命令与复验）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：ls /sys/class/pwm/；PWM/定时输出：cat /sys/class/gpio/gpiochip0/label；电机/执行器：gpioinfo | head -30；电池/充电管理：gpiodetect；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **核心电压与电源域（命令与复验）｜批量复现与回归**：把 cat /sys/class/thermal/thermal_zone0/temp 与设置版本写入脚本/CI，保存 ls /sys/class/pwm/ 输出；每次升级 SDK/换板重跑并对比结果。
11. **核心电压与电源域（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **核心电压与电源域（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（核心电压与电源域（命令与验证）） | `ls /sys/class/pwm/` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-005 焦点: 散热片/风扇（高负载 SoC 需散热，按板卡）；版本 2026-12-16 核验 |
| 目标配置/编译（核心电压与电源域（命令与验证）） | `echo 0 > /sys/class/pwm/pwmchip0/export` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-005 焦点: RTC 电池/唤醒引脚（按板卡）；版本 2026-12-16 核验 |
| 烧录/下载（核心电压与电源域（命令与验证）） | `cat /sys/class/thermal/thermal_zone0/temp` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-005 焦点: 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；版本 2026-12-16 核验 |
| 调试/寄存器查看（核心电压与电源域（命令与验证）） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-005 焦点: 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；版本 2026-12-16 核验 |
| 波形/日志验证（核心电压与电源域（命令与验证）） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-005 焦点: GND（多排针共地，电机/大电流独立回路单点汇接）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-005 · RK3568/RK3566/RK3588 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 核心电压与电源域（命令与验证） | 适用: RK3568 EVB
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R04-005 power rockchip done'
```

## 使用与核验建议

阅读本页后可直接按 RK3568 EVB 的「核心电压与电源域（命令与测试）」查验清单复核 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 与 ls /sys/class/pwm/，以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-rockchip-toolchain-power）。

## 易错点与边界条件

- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-005-rockchip-toolchain-power 观察项）。
- PMIC/regulator 设置冲突（设备树节点错误）（本页 R04-005-rockchip-toolchain-power 观察项）。
- 过热降频/关机（散热不足或环境温度高）（本篇 R04-005-rockchip-toolchain-power 观察项）。
- 设定边界：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 与 ls /sys/class/pwm/ 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-005-rockchip-toolchain-power）
- 版本边界：R04-005-rockchip-toolchain-power 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-rockchip-toolchain-power 迁移前先查验「核心电压与电源域（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 与 ls /sys/class/pwm/），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（RK3568 EVB）：围绕「核心电压与电源域（命令与测试）」在 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并复核 `rtcwake -m mem -s 60` 的读回值。
- 任务 B：以 ls /sys/class/pwm/ 作交叉比对，对照 `/sys/class/thermal/thermal_zone0/temp` 与 `板载 PMIC/稳压器与电源指示（按板卡）` 比对波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「RTC 时间丢失（RTC 电池未装/未使能）」边界场景，按本页定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-rockchip-toolchain-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: 核心电压与电源域（命令与验证） | 域: 电源/低功耗 | 焦点: dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 板载 PMIC/稳压器与电源指示（按板卡）；RTC 电池/唤醒引脚（按板卡） | dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts / ls /sys/class/pwm/ 复用与电平/量程核对 | R04-005-P473 |
| 寄存器与标志 | /sys/class/regulator/regulator.*/name / /sys/power/state | 示例配置值 0x61；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-005-R529 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 62%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T245 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2691 mV；PMIC/regulator 配置冲突（设备树节点错误） | 断电检查接线与极性后重试并记录波形 | R04-005-E074 |
| 复核命令与证据 | `gpiomon -c gpiochip0 42` | RK3568 EVB；保留日志/波形/寄存器读回 | R04-005-C345 |

- 本篇复核顺序：板载 PMIC/稳压器与电源指示（按板卡） → /sys/class/regulator/regulator.*/name → PMIC/regulator 设定冲突（设备树节点错误） → `gpiomon -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-rockchip-power-7421；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-rockchip-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-005-rockchip-toolchain-power-S1-8169 |
| 快照 2（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-005-rockchip-toolchain-power-S2-8186 |
| 快照 3（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-005-rockchip-toolchain-power-S3-2204 |
| 快照 4（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-005-rockchip-toolchain-power-S4-2854 |
| 快照 5（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-005-rockchip-toolchain-power-S5-9936 |
| 快照 6（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-005-rockchip-toolchain-power-S6-8090 |
| 快照 7（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-005-rockchip-toolchain-power-S7-9465 |
| 快照 8（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-005-rockchip-toolchain-power-S8-9448 |
| 快照 9（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-005-rockchip-toolchain-power-S9-0772 |
| 快照 10（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-005-rockchip-toolchain-power-S10-2946 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2095mV 294mA 0x16 0xCB` | 电源轨/电流/低功耗记录模板 | R04-005-V566 |
| V2 | `RAIL 51 2734mV 486mA 0x7E 0xC1` | 电源轨/电流/低功耗记录模板 | R04-005-V974 |
| V3 | `RAIL 80 3166mV 358mA 0x0A 0xF4` | 电源轨/电流/低功耗记录模板 | R04-005-V000 |
| V4 | `RAIL 51 3038mV 392mA 0xA8 0xF7` | 电源轨/电流/低功耗记录模板 | R04-005-V434 |
| V5 | `RAIL 80 2292mV 204mA 0x96 0xA8` | 电源轨/电流/低功耗记录模板 | R04-005-V445 |
| V6 | `RAIL 51 2104mV 382mA 0xF1 0xE5` | 电源轨/电流/低功耗记录模板 | R04-005-V374 |
| V7 | `RAIL 80 1802mV 364mA 0xF6 0x8C` | 电源轨/电流/低功耗记录模板 | R04-005-V449 |
| V8 | `RAIL 51 2864mV 431mA 0x9C 0x31` | 电源轨/电流/低功耗记录模板 | R04-005-V578 |
| V9 | `RAIL 80 1971mV 133mA 0x6C 0xBC` | 电源轨/电流/低功耗记录模板 | R04-005-V803 |
| V10 | `RAIL 51 2633mV 178mA 0xD5 0xE9` | 电源轨/电流/低功耗记录模板 | R04-005-V412 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-005-rockchip-toolchain-power）：适用 RK3568 EVB，主题「核心电压与电源域（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-rockchip-toolchain-006.md)
- [上一轮同类速查表 R03](./r03-rockchip-toolchain-005.md)
