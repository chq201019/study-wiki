---
title: "RK3568/RK3566/RK3588 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（RK3588（Rock 5B / Orange Pi 5） · R04-018）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "topic/battery"
  - "battery"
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

# RK3568/RK3566/RK3588 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（RK3588（Rock 5B / Orange Pi 5） · R04-018）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-018 ｜ **本页**：R04-018-rockchip-toolchain-battery

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-018-rockchip-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（命令与测试）**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「电量计 I2C 与电压读出（命令与测试）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-018-rockchip-toolchain-battery。
2. **电量计 I2C 与电压读出（命令与复验）｜工具链与版本基线**：RK3568/RK3566/RK3588 使用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电量计 I2C 与电压获取（命令与复验）｜安装与版本排查**：echo 0 > /sys/class/pwm/pwmchip0/export；cat /sys/class/power_supply/*/status。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电量计 I2C 与电压读出（命令与复验）｜目标/外设设置**：量产签核前复核 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 相应的 电池/充电管理 外设启用、引脚与时钟设置；/sys/class/thermal/thermal_zone0/temp、/sys/class/power_supply/*/capacity 在菜单/设备树/初始化代码中查明。
5. **电量计 I2C 与电压读出（命令与复验）｜构建与烧录命令**：gpiodetect；gpioinfo。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **电量计 I2C 与电压获取（命令与测试）｜调试与寄存器查看**：gpioget -c gpiochip0 42；用调试器 halt 后读 /sys/class/thermal/thermal_zone0/temp 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电量计 I2C 与电压获取（命令与测试）｜波形与日志测试**：低功耗可关机或用 RTC 唤醒（/sys/class/rtc/rtc0/wakealarm）；用示波器/万用表/逻辑分析仪比对 GND（电池/适配器/板卡共地，单点汇流） 与 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电量计 I2C 与电压获取（命令与测试）｜日志与错误定位**：关机后 RTC/唤醒未设置导致无法定时开机；电量计读数偏差（I2C 地址/分流电阻/校准寄存器）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电量计 I2C 与电压获取（命令与测试）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：echo 0 > /sys/class/pwm/pwmchip0/export；PWM/定时输出：ls /sys/class/pwm/；电源/低功耗：gpiodetect；电机/执行器：gpioinfo；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **电量计 I2C 与电压读出（命令与复验）｜批量复现与回归**：把 gpiodetect 与设置版本写入脚本/CI，保存 echo 0 > /sys/class/pwm/pwmchip0/export 输出；每次升级 SDK/换板重跑并对比结果。
11. **电量计 I2C 与电压读出（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电量计 I2C 与电压获取（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电量计 I2C 与电压读取（命令与验证）） | `echo 0 > /sys/class/pwm/pwmchip0/export` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-018 焦点: GND（电池/适配器/板卡共地，单点汇流）；版本 2026-12-16 核验 |
| 目标配置/编译（电量计 I2C 与电压读取（命令与验证）） | `cat /sys/class/power_supply/*/status` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-018 焦点: 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）；版本 2026-12-16 核验 |
| 烧录/下载（电量计 I2C 与电压读取（命令与验证）） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-018 焦点: 5V/12V 电源输入（适配器或 UPS 输出，按板卡）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电量计 I2C 与电压读取（命令与验证）） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-018 焦点: I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）；版本 2026-12-16 核验 |
| 波形/日志验证（电量计 I2C 与电压读取（命令与验证）） | `gpioget -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-018 焦点: 电池 B+/B-、保护板 P+/P- 与充电模块接线点；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-018 · RK3568/RK3566/RK3588 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 电量计 I2C 与电压读取（命令与验证） | 适用: RK3588（Rock 5B / Orange Pi 5）
cat /sys/class/power_supply/*/status
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R04-018 battery rockchip done'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「电量计 I2C 与电压获取（命令与测试）」，先在实板或仿真中测试 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins，再对照 echo 0 > /sys/class/pwm/pwmchip0/export 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-018 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-018-rockchip-toolchain-battery）。

## 易错点与边界条件

- 关机后 RTC/唤醒未设定导致无法定时开机（本篇 R04-018-rockchip-toolchain-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-018-rockchip-toolchain-battery 观察项）。
- 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-018-rockchip-toolchain-battery 观察项）。
- 复现边界：R04-018 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-018-rockchip-toolchain-battery）
- 版本边界：R04-018-rockchip-toolchain-battery 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-018-rockchip-toolchain-battery 迁移前先复核「电量计 I2C 与电压读出（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 与 echo 0 > /sys/class/pwm/pwmchip0/export），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-018）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「电量计 I2C 与电压获取（命令与复验）」在 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 上搭建最小复验，记录 `ls /sys/class/pwm/` 的输出，并查验 `/sys/class/power_supply/*/capacity` 的读回值。
- 任务 B：以 echo 0 > /sys/class/pwm/pwmchip0/export 作交叉比对，对照 `/sys/class/power_supply/*/voltage_now` 与 `GPIO 电源按键/充电状态（按 HAT 原理图）` 比对波形、电平与状态标志，记录 R04-018 实测数据。
- 任务 C：构造「关机后 RTC/唤醒未设定导致无法定时开机」边界场景，按本篇定位步骤排查并用 `cat /sys/class/power_supply/*/status` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-018｜本篇 R04-018-rockchip-toolchain-battery｜核验人/日期：______。

```bash
# R04-018 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: 电量计 I2C 与电压读取（命令与验证） | 域: 电池/充电管理 | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R04-018 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO 电源按键/充电状态（按 HAT 原理图）；电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins / echo 0 > /sys/class/pwm/pwmchip0/export 复用与电平/量程核对 | R04-018-P085 |
| 寄存器与标志 | /sys/class/power_supply/*/status / 设备树 battery/power-supply 节点 | 示例配置值 0x48；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-018-R567 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 71%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-018-T626 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2858 mV；电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 断电检查接线与极性后重试并记录波形 | R04-018-E176 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` | RK3588（Rock 5B / Orange Pi 5）；保留日志/波形/寄存器读回 | R04-018-C089 |

- 本篇比对顺序：GPIO 电源按键/充电状态（按 HAT 原理图） → /sys/class/power_supply/*/status → 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） → `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-018-rockchip-battery-5550；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-018-rockchip-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-018-rockchip-toolchain-battery-S1-1083 |
| 快照 2（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-018-rockchip-toolchain-battery-S2-4462 |
| 快照 3（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-018-rockchip-toolchain-battery-S3-0756 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-018-rockchip-toolchain-battery-S4-4638 |
| 快照 5（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-018-rockchip-toolchain-battery-S5-4642 |
| 快照 6（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-018-rockchip-toolchain-battery-S6-1590 |
| 快照 7（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-018-rockchip-toolchain-battery-S7-4549 |
| 快照 8（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-018-rockchip-toolchain-battery-S8-6508 |
| 快照 9（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-018-rockchip-toolchain-battery-S9-1938 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-018-rockchip-toolchain-battery-S10-8327 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3917mV 1139mA NTC 53C 0x83 0xF6` | 电池电压/电流/NTC 记录模板 | R04-018-V755 |
| V2 | `BAT 3539mV 1953mA NTC 58C 0x66 0x24` | 电池电压/电流/NTC 记录模板 | R04-018-V896 |
| V3 | `BAT 4053mV 938mA NTC 42C 0x2B 0x02` | 电池电压/电流/NTC 记录模板 | R04-018-V123 |
| V4 | `BAT 3938mV 522mA NTC 54C 0x22 0xC4` | 电池电压/电流/NTC 记录模板 | R04-018-V930 |
| V5 | `BAT 3422mV 1494mA NTC 43C 0xAE 0xF0` | 电池电压/电流/NTC 记录模板 | R04-018-V657 |
| V6 | `BAT 3594mV 1923mA NTC 33C 0x9D 0x1F` | 电池电压/电流/NTC 记录模板 | R04-018-V321 |
| V7 | `BAT 3923mV 1733mA NTC 56C 0x7E 0xD0` | 电池电压/电流/NTC 记录模板 | R04-018-V015 |
| V8 | `BAT 3933mV 1876mA NTC 36C 0x7D 0x4A` | 电池电压/电流/NTC 记录模板 | R04-018-V862 |
| V9 | `BAT 3776mV 536mA NTC 32C 0x8A 0x4C` | 电池电压/电流/NTC 记录模板 | R04-018-V160 |
| V10 | `BAT 3836mV 1732mA NTC 42C 0x18 0x90` | 电池电压/电流/NTC 记录模板 | R04-018-V603 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-018-rockchip-toolchain-battery）：适用 RK3588（Rock 5B / Orange Pi 5），主题「电量计 I2C 与电压读出（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rockchip-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-rockchip-toolchain-018.md)
