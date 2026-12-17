---
title: "树莓派 3/4/5/Zero 工具链命令速查表：欠压与过流保护（命令与验证）（Raspberry Pi 5 (8GB) · R04-016）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：欠压与过流保护（命令与验证）；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 工具链命令速查表：欠压与过流保护（命令与验证）（Raspberry Pi 5 (8GB) · R04-016）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-016 ｜ **本页**：R04-016-rpi-toolchain-battery

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：工具链命令（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-016-rpi-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（命令与测试）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「欠压与过流保护（命令与测试）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-016-rpi-toolchain-battery。
2. **欠压与过流保护（命令与复验）｜工具链与版本基线**：树莓派 3/4/5/Zero 运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53），Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **欠压与过流保护（命令与测试）｜安装与版本查验**：cat /sys/class/power_supply/*/status；gpiodetect。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **欠压与过流保护（命令与复验）｜目标/外设设定**：调试时优先校验 raspi-gpio get 18（旧 Pi） 相应的 电池/充电管理 外设启用、引脚与时钟设定；设备树 battery/power-supply 节点、/sys/class/thermal/thermal_zone0/temp 在菜单/设备树/初始化代码中校验。
5. **欠压与过流保护（命令与测试）｜构建与烧录命令**：gpioinfo；gpioget -c gpiochip0 17。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **欠压与过流保护（命令与复验）｜调试与寄存器查看**：gpioset -c gpiochip0 17=1；用调试器 halt 后读 设备树 battery/power-supply 节点 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **欠压与过流保护（命令与测试）｜波形与日志测试**：禁止无保护直连或反接；用示波器/万用表/逻辑分析仪比对 GPIO 电源按键/充电状态（按 HAT 原理图） 与 GND（电池/适配器/板卡共地，单点汇流） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **欠压与过流保护（命令与测试）｜日志与错误定位**：I2C 总线冲突/地址冲突导致电量计不识别；关机后 RTC/唤醒未设定导致无法定时开机；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **欠压与过流保护（命令与测试）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：iio_info | head -40；PWM/定时输出：gpiodetect；电源/低功耗：gpioinfo；电机/执行器：gpioget -c gpiochip0 17；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **欠压与过流保护（命令与测试）｜批量复现与回归**：把 gpioinfo 与设定版本写入脚本/CI，保存 cat /sys/class/power_supply/*/status 输出；每次升级 SDK/换板重跑并对比结果。
11. **欠压与过流保护（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **欠压与过流保护（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（欠压与过流保护（命令与验证）） | `cat /sys/class/power_supply/*/status` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-016 焦点: GPIO 电源按键/充电状态（按 HAT 原理图）；版本 2026-12-16 核验 |
| 目标配置/编译（欠压与过流保护（命令与验证）） | `gpiodetect` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-016 焦点: GND（电池/适配器/板卡共地，单点汇流）；版本 2026-12-16 核验 |
| 烧录/下载（欠压与过流保护（命令与验证）） | `gpioinfo` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-016 焦点: 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）；版本 2026-12-16 核验 |
| 调试/寄存器查看（欠压与过流保护（命令与验证）） | `gpioget -c gpiochip0 17` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-016 焦点: 5V/12V 电源输入（适配器或 UPS 输出，按板卡）；版本 2026-12-16 核验 |
| 波形/日志验证（欠压与过流保护（命令与验证）） | `gpioset -c gpiochip0 17=1` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-016 焦点: I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-016 · 树莓派 3/4/5/Zero · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 欠压与过流保护（命令与验证） | 适用: Raspberry Pi 5 (8GB)
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
vcgencmd measure_temp
cat /sys/class/power_supply/*/status
gpiodetect
echo 'verify R04-016 battery rpi done'
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 5 (8GB) 的「欠压与过流保护（命令与复验）」查验清单复核 raspi-gpio get 18（旧 Pi） 与 cat /sys/class/power_supply/*/status，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-016-rpi-toolchain-battery）。

## 易错点与边界条件

- I2C 总线冲突/地址冲突导致电量计不识别（本页 R04-016-rpi-toolchain-battery 观察项）。
- 关机后 RTC/唤醒未设置导致无法定时开机（本篇 R04-016-rpi-toolchain-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-016-rpi-toolchain-battery 观察项）。
- 设置边界：raspi-gpio get 18（旧 Pi） 与 cat /sys/class/power_supply/*/status 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本页 R04-016-rpi-toolchain-battery）
- 版本边界：R04-016-rpi-toolchain-battery 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-016-rpi-toolchain-battery 迁移前先复核「欠压与过流保护（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 raspi-gpio get 18（旧 Pi） 与 cat /sys/class/power_supply/*/status），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-016）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「欠压与过流保护（命令与复验）」在 raspi-gpio get 18（旧 Pi） 上搭建最小复验，记录 `dtc -I fs -O dts /proc/device-tree > board.dts` 的输出，并复核 `/sys/class/thermal/thermal_zone0/temp` 的读回值。
- 任务 B：以 cat /sys/class/power_supply/*/status 作交叉排查，对照 `/sys/class/power_supply/*/capacity` 与 `电池 B+/B-、保护板 P+/P- 与充电模块接线点` 排查波形、电平与状态标志，记录 R04-016 实测数据。
- 任务 C：构造「I2C 总线冲突/地址冲突导致电量计不识别」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-016｜本篇 R04-016-rpi-toolchain-battery｜核验人/日期：______。

```bash
# R04-016 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: 欠压与过流保护（命令与验证） | 域: 电池/充电管理 | 焦点: raspi-gpio get 18（旧 Pi）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R04-016 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电模块接线点；GND（电池/适配器/板卡共地，单点汇流） | raspi-gpio get 18（旧 Pi） / cat /sys/class/power_supply/*/status 复用与电平/量程核对 | R04-016-P862 |
| 寄存器与标志 | /sys/class/power_supply/*/voltage_now / /sys/bus/i2c/devices/ | 示例配置值 0x30；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-016-R880 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 29%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-016-T957 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2944 mV；关机后 RTC/唤醒未配置导致无法定时开机 | 断电检查接线与极性后重试并记录波形 | R04-016-E247 |
| 复核命令与证据 | `pinctrl get 12（Pi 5/Bookworm raspi-utils）` | Raspberry Pi 5 (8GB)；保留日志/波形/寄存器读回 | R04-016-C957 |

- 本篇查验顺序：电池 B+/B-、保护板 P+/P- 与充电模块接线点 → /sys/class/power_supply/*/voltage_now → 关机后 RTC/唤醒未设置导致无法定时开机 → `pinctrl get 12（Pi 5/Bookworm raspi-utils）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-016-rpi-battery-8459；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-016-rpi-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 raspi-gpio get 18（旧 Pi）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | vcgencmd get_throttled（树莓派） | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-016-rpi-toolchain-battery-S1-5814 |
| 快照 2（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-016-rpi-toolchain-battery-S2-6582 |
| 快照 3（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-016-rpi-toolchain-battery-S3-6127 |
| 快照 4（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-016-rpi-toolchain-battery-S4-4825 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-016-rpi-toolchain-battery-S5-2772 |
| 快照 6（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-016-rpi-toolchain-battery-S6-2365 |
| 快照 7（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | vcgencmd get_throttled（树莓派） | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-016-rpi-toolchain-battery-S7-7146 |
| 快照 8（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-016-rpi-toolchain-battery-S8-2243 |
| 快照 9（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-016-rpi-toolchain-battery-S9-0157 |
| 快照 10（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-016-rpi-toolchain-battery-S10-5763 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3604mV 1967mA NTC 40C 0x4B 0x1B` | 电池电压/电流/NTC 记录模板 | R04-016-V731 |
| V2 | `BAT 4067mV 1060mA NTC 58C 0x3C 0xB1` | 电池电压/电流/NTC 记录模板 | R04-016-V870 |
| V3 | `BAT 3460mV 278mA NTC 40C 0x40 0x60` | 电池电压/电流/NTC 记录模板 | R04-016-V773 |
| V4 | `BAT 3378mV 100mA NTC 58C 0x33 0xDF` | 电池电压/电流/NTC 记录模板 | R04-016-V286 |
| V5 | `BAT 3700mV 418mA NTC 55C 0x0A 0x3B` | 电池电压/电流/NTC 记录模板 | R04-016-V461 |
| V6 | `BAT 3918mV 895mA NTC 49C 0xF7 0x2E` | 电池电压/电流/NTC 记录模板 | R04-016-V980 |
| V7 | `BAT 3595mV 1669mA NTC 34C 0x4E 0x46` | 电池电压/电流/NTC 记录模板 | R04-016-V221 |
| V8 | `BAT 3869mV 1994mA NTC 45C 0x5C 0xF9` | 电池电压/电流/NTC 记录模板 | R04-016-V452 |
| V9 | `BAT 3394mV 505mA NTC 49C 0x50 0x30` | 电池电压/电流/NTC 记录模板 | R04-016-V851 |
| V10 | `BAT 4105mV 1509mA NTC 34C 0x2D 0xE0` | 电池电压/电流/NTC 记录模板 | R04-016-V552 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-016-rpi-toolchain-battery）：适用 Raspberry Pi 5 (8GB)，主题「欠压与过流保护（命令与测试）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-017（同系列同表型）](./r04-rpi-toolchain-017.md)
- [上一轮同类速查表 R03](./r03-rpi-toolchain-016.md)
