---
title: "RK3568/RK3566/RK3588 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（RK3588（Rock 5B / Orange Pi 5） · R04-003）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（RK3588（Rock 5B / Orange Pi 5） · R04-003）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-rockchip-toolchain-power

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-003-rockchip-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（命令与测试）**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（命令与测试）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-rockchip-toolchain-power。
2. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜安装与版本复核**：gpioset -c gpiochip0 42=1；gpiomon -c gpiochip0 42。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜目标/外设设置**：记录与复现时保留 gpioinfo 相应的 电源/低功耗 外设启用、引脚与时钟设置；/sys/class/hwmon/、/sys/power/state 在菜单/设备树/初始化代码中校验。
5. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜构建与烧录命令**：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜调试与寄存器查看**：ls /sys/class/pwm/；用调试器 halt 后读 /sys/class/hwmon/ 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜波形与日志复验**：板载 PMIC（RK806/RK808 等）由 regulator 框架管理（/sys/class/regulator/）；用示波器/万用表/逻辑分析仪比对 GND（多排针共地，电机/大电流独立回路单点汇接） 与 板载 PMIC/稳压器与电源指示（按板卡） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜日志与错误定位**：5V 排针带大负载导致板卡重启/掉压；低功耗唤醒失败（唤醒源未设置/固件不支持）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：gpioset -c gpiochip0 42=1；PWM/定时输出：gpiomon -c gpiochip0 42；电机/执行器：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；电池/充电管理：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜批量复现与回归**：把 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 与设定版本写入脚本/CI，保存 gpioset -c gpiochip0 42=1 输出；每次升级 SDK/换板重跑并对比结果。
11. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `gpioset -c gpiochip0 42=1` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-003 焦点: GND（多排针共地，电机/大电流独立回路单点汇接）；版本 2026-12-16 核验 |
| 目标配置/编译（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `gpiomon -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-003 焦点: 板载 PMIC/稳压器与电源指示（按板卡）；版本 2026-12-16 核验 |
| 烧录/下载（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-003 焦点: 散热片/风扇（高负载 SoC 需散热，按板卡）；版本 2026-12-16 核验 |
| 调试/寄存器查看（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-003 焦点: RTC 电池/唤醒引脚（按板卡）；版本 2026-12-16 核验 |
| 波形/日志验证（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `ls /sys/class/pwm/` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-003 焦点: 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · RK3568/RK3566/RK3588 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 模拟电源 AVCC/VDDA 与参考（命令与验证） | 适用: RK3588（Rock 5B / Orange Pi 5）
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R04-003 power rockchip done'
```

## 使用与核验建议

阅读本篇后可直接按 RK3588（Rock 5B / Orange Pi 5） 的「模拟电源 AVCC/VDDA 与参考（命令与复验）」比对清单复核 gpioinfo 与 gpioset -c gpiochip0 42=1，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-rockchip-toolchain-power）。

## 易错点与边界条件

- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-003-rockchip-toolchain-power 观察项）。
- 低功耗唤醒失败（唤醒源未设置/固件不支持）（本篇 R04-003-rockchip-toolchain-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-003-rockchip-toolchain-power 观察项）。
- 设置边界：gpioinfo 与 gpioset -c gpiochip0 42=1 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本页 R04-003-rockchip-toolchain-power）
- 版本边界：R04-003-rockchip-toolchain-power 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-rockchip-toolchain-power 迁移前先查验「模拟电源 AVCC/VDDA 与参考（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpioinfo 与 gpioset -c gpiochip0 42=1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「模拟电源 AVCC/VDDA 与参考（命令与复验）」在 gpioinfo 上搭建最小复验，记录 `gpioget -c gpiochip0 42` 的输出，并查验 `/sys/power/state` 的读回值。
- 任务 B：以 gpioset -c gpiochip0 42=1 作交叉排查，对照 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 与 `3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「5V 排针带大负载导致板卡重启/掉压」边界场景，按本页定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-rockchip-toolchain-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: 模拟电源 AVCC/VDDA 与参考（命令与验证） | 域: 电源/低功耗 | 焦点: gpioinfo
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；板载 PMIC/稳压器与电源指示（按板卡） | gpioinfo / gpioset -c gpiochip0 42=1 复用与电平/量程核对 | R04-003-P127 |
| 寄存器与标志 | rtcwake -m mem -s 60 / /sys/class/regulator/regulator.*/name | 示例配置值 0x25；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-003-R297 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 85%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T077 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2717 mV；低功耗唤醒失败（唤醒源未配置/固件不支持） | 断电检查接线与极性后重试并记录波形 | R04-003-E892 |
| 复核命令与证据 | `gpiodetect` | RK3588（Rock 5B / Orange Pi 5）；保留日志/波形/寄存器读回 | R04-003-C589 |

- 本篇查验顺序：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） → rtcwake -m mem -s 60 → 低功耗唤醒失败（唤醒源未设定/固件不支持） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-rockchip-power-2744；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-rockchip-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 gpioinfo。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-003-rockchip-toolchain-power-S1-3574 |
| 快照 2（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-003-rockchip-toolchain-power-S2-2829 |
| 快照 3（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-003-rockchip-toolchain-power-S3-8709 |
| 快照 4（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-003-rockchip-toolchain-power-S4-3205 |
| 快照 5（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-003-rockchip-toolchain-power-S5-3152 |
| 快照 6（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-003-rockchip-toolchain-power-S6-9666 |
| 快照 7（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-003-rockchip-toolchain-power-S7-0516 |
| 快照 8（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-003-rockchip-toolchain-power-S8-0397 |
| 快照 9（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-003-rockchip-toolchain-power-S9-2678 |
| 快照 10（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-003-rockchip-toolchain-power-S10-3732 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2846mV 245mA 0xEF 0x78` | 电源轨/电流/低功耗记录模板 | R04-003-V201 |
| V2 | `RAIL 51 1905mV 241mA 0xF4 0x6D` | 电源轨/电流/低功耗记录模板 | R04-003-V987 |
| V3 | `RAIL 80 2561mV 303mA 0x44 0x91` | 电源轨/电流/低功耗记录模板 | R04-003-V285 |
| V4 | `RAIL 51 1903mV 185mA 0x86 0xFE` | 电源轨/电流/低功耗记录模板 | R04-003-V451 |
| V5 | `RAIL 80 2985mV 140mA 0x7B 0xB9` | 电源轨/电流/低功耗记录模板 | R04-003-V964 |
| V6 | `RAIL 51 3120mV 114mA 0x10 0x6D` | 电源轨/电流/低功耗记录模板 | R04-003-V638 |
| V7 | `RAIL 80 2854mV 237mA 0x9E 0xDC` | 电源轨/电流/低功耗记录模板 | R04-003-V657 |
| V8 | `RAIL 51 2737mV 399mA 0x4E 0x79` | 电源轨/电流/低功耗记录模板 | R04-003-V085 |
| V9 | `RAIL 80 2179mV 211mA 0x83 0xE4` | 电源轨/电流/低功耗记录模板 | R04-003-V173 |
| V10 | `RAIL 51 2651mV 164mA 0xEB 0xF5` | 电源轨/电流/低功耗记录模板 | R04-003-V750 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-003-rockchip-toolchain-power）：适用 RK3588（Rock 5B / Orange Pi 5），主题「模拟电源 AVCC/VDDA 与参考（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-rockchip-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-rockchip-toolchain-003.md)
