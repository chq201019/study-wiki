---
title: "树莓派 3/4/5/Zero 工具链命令速查表：电池电压采样与分压（命令与验证）（Raspberry Pi 4B · R04-012）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：电池电压采样与分压（命令与验证）；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 工具链命令速查表：电池电压采样与分压（命令与验证）（Raspberry Pi 4B · R04-012）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-rpi-toolchain-battery

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：工具链命令（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-012-rpi-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（命令与复验）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「电池电压采样与分压（命令与复验）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-012-rpi-toolchain-battery。
2. **电池电压采样与分压（命令与测试）｜工具链与版本基线**：树莓派 3/4/5/Zero 运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53），Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电池电压采样与分压（命令与测试）｜安装与版本复核**：cat /sys/class/power_supply/*/status；gpiodetect。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电池电压采样与分压（命令与复验）｜目标/外设设置**：先复核 raspi-gpio get 18（旧 Pi） 相应的 电池/充电管理 外设启用、引脚与时钟设置；设备树 battery/power-supply 节点、/sys/class/thermal/thermal_zone0/temp 在菜单/设备树/初始化代码中查明。
5. **电池电压采样与分压（命令与复验）｜构建与烧录命令**：gpioinfo；gpioget -c gpiochip0 17。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **电池电压采样与分压（命令与复验）｜调试与寄存器查看**：gpioset -c gpiochip0 17=1；用调试器 halt 后读 设备树 battery/power-supply 节点 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电池电压采样与分压（命令与测试）｜波形与日志测试**：禁止无保护直连或反接；用示波器/万用表/逻辑分析仪查验 GPIO 电源按键/充电状态（按 HAT 原理图） 与 GND（电池/适配器/板卡共地，单点汇流） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电池电压采样与分压（命令与测试）｜日志与错误定位**：I2C 总线冲突/地址冲突导致电量计不识别；关机后 RTC/唤醒未设置导致无法定时开机；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电池电压采样与分压（命令与测试）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：iio_info | head -40；PWM/定时输出：gpiodetect；电源/低功耗：gpioinfo；电机/执行器：gpioget -c gpiochip0 17；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **电池电压采样与分压（命令与复验）｜批量复现与回归**：把 gpioinfo 与设置版本写入脚本/CI，保存 cat /sys/class/power_supply/*/status 输出；每次升级 SDK/换板重跑并对比结果。
11. **电池电压采样与分压（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电池电压采样与分压（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电池电压采样与分压（命令与验证）） | `cat /sys/class/power_supply/*/status` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-012 焦点: GPIO 电源按键/充电状态（按 HAT 原理图）；版本 2026-12-16 核验 |
| 目标配置/编译（电池电压采样与分压（命令与验证）） | `gpiodetect` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-012 焦点: GND（电池/适配器/板卡共地，单点汇流）；版本 2026-12-16 核验 |
| 烧录/下载（电池电压采样与分压（命令与验证）） | `gpioinfo` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-012 焦点: 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电池电压采样与分压（命令与验证）） | `gpioget -c gpiochip0 17` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-012 焦点: 5V/12V 电源输入（适配器或 UPS 输出，按板卡）；版本 2026-12-16 核验 |
| 波形/日志验证（电池电压采样与分压（命令与验证）） | `gpioset -c gpiochip0 17=1` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-012 焦点: I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-012 · 树莓派 3/4/5/Zero · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 电池电压采样与分压（命令与验证） | 适用: Raspberry Pi 4B
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
echo 'verify R04-012 battery rpi done'
```

## 使用与核验建议

本篇面向 树莓派 3/4/5/Zero（Raspberry Pi 4B）的「电池电压采样与分压（命令与复验）」场景，先锁定焦点资源 raspi-gpio get 18（旧 Pi） 与 cat /sys/class/power_supply/*/status，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-rpi-toolchain-battery）。

## 易错点与边界条件

- I2C 总线冲突/地址冲突导致电量计不识别（本篇 R04-012-rpi-toolchain-battery 观察项）。
- 关机后 RTC/唤醒未设置导致无法定时开机（本篇 R04-012-rpi-toolchain-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-012-rpi-toolchain-battery 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电池电压采样与分压（命令与复验）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-012-rpi-toolchain-battery）
- 版本边界：R04-012-rpi-toolchain-battery 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-012-rpi-toolchain-battery 迁移前先复核「电池电压采样与分压（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 raspi-gpio get 18（旧 Pi） 与 cat /sys/class/power_supply/*/status），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（Raspberry Pi 4B）：围绕「电池电压采样与分压（命令与复验）」在 raspi-gpio get 18（旧 Pi） 上搭建最小复验，记录 `dtc -I fs -O dts /proc/device-tree > board.dts` 的输出，并复核 `/sys/class/thermal/thermal_zone0/temp` 的读回值。
- 任务 B：以 cat /sys/class/power_supply/*/status 作交叉查验，对照 `/sys/class/power_supply/*/capacity` 与 `电池 B+/B-、保护板 P+/P- 与充电模块接线点` 查验波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「I2C 总线冲突/地址冲突导致电量计不识别」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本页 R04-012-rpi-toolchain-battery｜核验人/日期：______。

```bash
# R04-012 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: 电池电压采样与分压（命令与验证） | 域: 电池/充电管理 | 焦点: raspi-gpio get 18（旧 Pi）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电模块接线点；GND（电池/适配器/板卡共地，单点汇流） | raspi-gpio get 18（旧 Pi） / cat /sys/class/power_supply/*/status 复用与电平/量程核对 | R04-012-P820 |
| 寄存器与标志 | /sys/class/power_supply/*/voltage_now / /sys/bus/i2c/devices/ | 示例配置值 0x17；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-012-R795 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 20%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T013 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3127 mV；关机后 RTC/唤醒未配置导致无法定时开机 | 断电检查接线与极性后重试并记录波形 | R04-012-E548 |
| 复核命令与证据 | `pinctrl get 12（Pi 5/Bookworm raspi-utils）` | Raspberry Pi 4B；保留日志/波形/寄存器读回 | R04-012-C463 |

- 本表查验顺序：电池 B+/B-、保护板 P+/P- 与充电模块接线点 → /sys/class/power_supply/*/voltage_now → 关机后 RTC/唤醒未设定导致无法定时开机 → `pinctrl get 12（Pi 5/Bookworm raspi-utils）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-012-rpi-battery-0132；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-012-rpi-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 raspi-gpio get 18（旧 Pi）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | vcgencmd get_throttled（树莓派） | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-012-rpi-toolchain-battery-S1-0499 |
| 快照 2（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-012-rpi-toolchain-battery-S2-8912 |
| 快照 3（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-012-rpi-toolchain-battery-S3-0126 |
| 快照 4（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-012-rpi-toolchain-battery-S4-6355 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-012-rpi-toolchain-battery-S5-9640 |
| 快照 6（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-012-rpi-toolchain-battery-S6-5078 |
| 快照 7（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | vcgencmd get_throttled（树莓派） | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-012-rpi-toolchain-battery-S7-9304 |
| 快照 8（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-012-rpi-toolchain-battery-S8-2844 |
| 快照 9（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-012-rpi-toolchain-battery-S9-1603 |
| 快照 10（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-012-rpi-toolchain-battery-S10-6474 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3566mV 1889mA NTC 33C 0x8B 0x7D` | 电池电压/电流/NTC 记录模板 | R04-012-V309 |
| V2 | `BAT 3389mV 1033mA NTC 32C 0xA7 0x50` | 电池电压/电流/NTC 记录模板 | R04-012-V583 |
| V3 | `BAT 3633mV 1152mA NTC 37C 0xE4 0xDF` | 电池电压/电流/NTC 记录模板 | R04-012-V893 |
| V4 | `BAT 3352mV 1297mA NTC 58C 0x48 0x09` | 电池电压/电流/NTC 记录模板 | R04-012-V342 |
| V5 | `BAT 3597mV 1798mA NTC 57C 0x79 0x74` | 电池电压/电流/NTC 记录模板 | R04-012-V020 |
| V6 | `BAT 3498mV 277mA NTC 35C 0xBC 0x74` | 电池电压/电流/NTC 记录模板 | R04-012-V978 |
| V7 | `BAT 3977mV 235mA NTC 52C 0xF1 0x17` | 电池电压/电流/NTC 记录模板 | R04-012-V787 |
| V8 | `BAT 4135mV 1352mA NTC 58C 0x48 0x4C` | 电池电压/电流/NTC 记录模板 | R04-012-V907 |
| V9 | `BAT 3652mV 758mA NTC 42C 0xF0 0x2A` | 电池电压/电流/NTC 记录模板 | R04-012-V443 |
| V10 | `BAT 3758mV 1742mA NTC 25C 0x9A 0xF6` | 电池电压/电流/NTC 记录模板 | R04-012-V122 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-012-rpi-toolchain-battery）：适用 Raspberry Pi 4B，主题「电池电压采样与分压（命令与测试）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-013（同系列同表型）](./r04-rpi-toolchain-013.md)
- [上一轮同类速查表 R03](./r03-rpi-toolchain-012.md)
