---
title: "RK3568/RK3566/RK3588 工具链命令速查表：充电芯片使能与状态（命令与验证）（RK3566（Orange Pi 3B / Zero 3） · R04-017）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：充电芯片使能与状态（命令与验证）；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：充电芯片使能与状态（命令与验证）（RK3566（Orange Pi 3B / Zero 3） · R04-017）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-017 ｜ **本页**：R04-017-rockchip-toolchain-battery

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-017-rockchip-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（命令与复验）**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「充电芯片使能与状态（命令与复验）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-017-rockchip-toolchain-battery。
2. **充电芯片使能与状态（命令与测试）｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **充电芯片使能与状态（命令与测试）｜安装与版本比对**：ls /sys/class/pwm/；echo 0 > /sys/class/pwm/pwmchip0/export。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **充电芯片使能与状态（命令与测试）｜目标/外设设定**：先复核 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 相应的 电池/充电管理 外设启用、引脚与时钟设定；设备树 battery/power-supply 节点、/sys/class/thermal/thermal_zone0/temp 在菜单/设备树/初始化代码中查明。
5. **充电芯片使能与状态（命令与复验）｜构建与烧录命令**：cat /sys/class/power_supply/*/status；gpiodetect。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **充电芯片使能与状态（命令与测试）｜调试与寄存器查看**：gpioinfo；用调试器 halt 后读 设备树 battery/power-supply 节点 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **充电芯片使能与状态（命令与复验）｜波形与日志复验**：禁止无保护直连或反接；用示波器/万用表/逻辑分析仪复核 GPIO 电源按键/充电状态（按 HAT 原理图） 与 GND（电池/适配器/板卡共地，单点汇流） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **充电芯片使能与状态（命令与复验）｜日志与错误定位**：I2C 总线冲突/地址冲突导致电量计不识别；关机后 RTC/唤醒未设定导致无法定时开机；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **充电芯片使能与状态（命令与测试）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：ls /sys/class/pwm/；PWM/定时输出：cat /sys/class/gpio/gpiochip0/label；电源/低功耗：cat /sys/class/thermal/thermal_zone0/temp；电机/执行器：gpiodetect；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **充电芯片使能与状态（命令与复验）｜批量复现与回归**：把 cat /sys/class/power_supply/*/status 与设置版本写入脚本/CI，保存 ls /sys/class/pwm/ 输出；每次升级 SDK/换板重跑并对比结果。
11. **充电芯片使能与状态（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **充电芯片使能与状态（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（充电芯片使能与状态（命令与验证）） | `ls /sys/class/pwm/` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-017 焦点: GPIO 电源按键/充电状态（按 HAT 原理图）；版本 2026-12-16 核验 |
| 目标配置/编译（充电芯片使能与状态（命令与验证）） | `echo 0 > /sys/class/pwm/pwmchip0/export` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-017 焦点: GND（电池/适配器/板卡共地，单点汇流）；版本 2026-12-16 核验 |
| 烧录/下载（充电芯片使能与状态（命令与验证）） | `cat /sys/class/power_supply/*/status` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-017 焦点: 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）；版本 2026-12-16 核验 |
| 调试/寄存器查看（充电芯片使能与状态（命令与验证）） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-017 焦点: 5V/12V 电源输入（适配器或 UPS 输出，按板卡）；版本 2026-12-16 核验 |
| 波形/日志验证（充电芯片使能与状态（命令与验证）） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-017 焦点: I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-017 · RK3568/RK3566/RK3588 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 充电芯片使能与状态（命令与验证） | 适用: RK3566（Orange Pi 3B / Zero 3）
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify R04-017 battery rockchip done'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「充电芯片使能与状态（命令与测试）」场景，先锁定焦点资源 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 与 ls /sys/class/pwm/，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-017 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-017-rockchip-toolchain-battery）。

## 易错点与边界条件

- I2C 总线冲突/地址冲突导致电量计不识别（本篇 R04-017-rockchip-toolchain-battery 观察项）。
- 关机后 RTC/唤醒未设置导致无法定时开机（本篇 R04-017-rockchip-toolchain-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-017-rockchip-toolchain-battery 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「充电芯片使能与状态（命令与测试）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-017-rockchip-toolchain-battery）
- 版本边界：R04-017-rockchip-toolchain-battery 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-017-rockchip-toolchain-battery 迁移前先查验「充电芯片使能与状态（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 与 ls /sys/class/pwm/），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-017）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「充电芯片使能与状态（命令与测试）」在 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并查验 `/sys/class/thermal/thermal_zone0/temp` 的读回值。
- 任务 B：以 ls /sys/class/pwm/ 作交叉查验，对照 `/sys/class/power_supply/*/capacity` 与 `电池 B+/B-、保护板 P+/P- 与充电模块接线点` 查验波形、电平与状态标志，记录 R04-017 实测数据。
- 任务 C：构造「I2C 总线冲突/地址冲突导致电量计不识别」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-017｜本篇 R04-017-rockchip-toolchain-battery｜核验人/日期：______。

```bash
# R04-017 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 充电芯片使能与状态（命令与验证） | 域: 电池/充电管理 | 焦点: dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R04-017 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电模块接线点；GND（电池/适配器/板卡共地，单点汇流） | dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts / ls /sys/class/pwm/ 复用与电平/量程核对 | R04-017-P777 |
| 寄存器与标志 | /sys/class/power_supply/*/voltage_now / /sys/bus/i2c/devices/ | 示例配置值 0x42；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-017-R276 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 29%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-017-T396 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3147 mV；关机后 RTC/唤醒未配置导致无法定时开机 | 断电检查接线与极性后重试并记录波形 | R04-017-E556 |
| 复核命令与证据 | `gpiomon -c gpiochip0 42` | RK3566（Orange Pi 3B / Zero 3）；保留日志/波形/寄存器读回 | R04-017-C650 |

- 本表比对顺序：电池 B+/B-、保护板 P+/P- 与充电模块接线点 → /sys/class/power_supply/*/voltage_now → 关机后 RTC/唤醒未设置导致无法定时开机 → `gpiomon -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-017-rockchip-battery-5098；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-017-rockchip-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-017-rockchip-toolchain-battery-S1-2494 |
| 快照 2（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-017-rockchip-toolchain-battery-S2-0636 |
| 快照 3（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-017-rockchip-toolchain-battery-S3-3057 |
| 快照 4（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-017-rockchip-toolchain-battery-S4-5741 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-017-rockchip-toolchain-battery-S5-2384 |
| 快照 6（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-017-rockchip-toolchain-battery-S6-9732 |
| 快照 7（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-017-rockchip-toolchain-battery-S7-0394 |
| 快照 8（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-017-rockchip-toolchain-battery-S8-0644 |
| 快照 9（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-017-rockchip-toolchain-battery-S9-9495 |
| 快照 10（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-017-rockchip-toolchain-battery-S10-1216 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3375mV 428mA NTC 41C 0xBB 0x84` | 电池电压/电流/NTC 记录模板 | R04-017-V015 |
| V2 | `BAT 3828mV 801mA NTC 41C 0x17 0xA0` | 电池电压/电流/NTC 记录模板 | R04-017-V584 |
| V3 | `BAT 3401mV 541mA NTC 51C 0x1E 0x9E` | 电池电压/电流/NTC 记录模板 | R04-017-V343 |
| V4 | `BAT 4041mV 111mA NTC 51C 0x1E 0x06` | 电池电压/电流/NTC 记录模板 | R04-017-V752 |
| V5 | `BAT 3911mV 1051mA NTC 30C 0x85 0x46` | 电池电压/电流/NTC 记录模板 | R04-017-V530 |
| V6 | `BAT 3451mV 470mA NTC 22C 0xC2 0xB5` | 电池电压/电流/NTC 记录模板 | R04-017-V195 |
| V7 | `BAT 3470mV 1202mA NTC 57C 0x8A 0x35` | 电池电压/电流/NTC 记录模板 | R04-017-V416 |
| V8 | `BAT 4102mV 1877mA NTC 27C 0x87 0xB0` | 电池电压/电流/NTC 记录模板 | R04-017-V896 |
| V9 | `BAT 3577mV 327mA NTC 41C 0xFA 0x51` | 电池电压/电流/NTC 记录模板 | R04-017-V137 |
| V10 | `BAT 3327mV 1961mA NTC 48C 0x4F 0xB0` | 电池电压/电流/NTC 记录模板 | R04-017-V676 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-017-rockchip-toolchain-battery）：适用 RK3566（Orange Pi 3B / Zero 3），主题「充电芯片使能与状态（命令与测试）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-018（同系列同表型）](./r04-rockchip-toolchain-018.md)
- [上一轮同类速查表 R03](./r03-rockchip-toolchain-017.md)
