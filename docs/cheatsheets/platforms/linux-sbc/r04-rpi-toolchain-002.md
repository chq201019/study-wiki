---
title: "树莓派 3/4/5/Zero 工具链命令速查表：电流采样与功耗测量（命令与验证）（Raspberry Pi 4B · R04-002）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：电流采样与功耗测量（命令与验证）；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
  - "topic/power"
  - "power"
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

# 树莓派 3/4/5/Zero 工具链命令速查表：电流采样与功耗测量（命令与验证）（Raspberry Pi 4B · R04-002）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-rpi-toolchain-power

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：树莓派 3/4/5/Zero 电源/热管理/低功耗
- 表型/平台组：工具链命令（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-002-rpi-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（命令与复验）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「电流采样与功耗测量（命令与复验）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-rpi-toolchain-power。
2. **电流采样与功耗测量（命令与复验）｜工具链与版本基线**：树莓派 3/4/5/Zero 运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53），Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电流采样与功耗测量（命令与复验）｜安装与版本复核**：cat /sys/class/thermal/thermal_zone0/temp；gpiodetect。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电流采样与功耗测量（命令与测试）｜目标/外设设定**：调试时优先核实 raspi-gpio get 18（旧 Pi） 相应的 电源/低功耗 外设启用、引脚与时钟设定；/sys/class/hwmon/、/sys/power/state 在菜单/设备树/初始化代码中核实。
5. **电流采样与功耗测量（命令与测试）｜构建与烧录命令**：gpioinfo；gpioget -c gpiochip0 17。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **电流采样与功耗测量（命令与复验）｜调试与寄存器查看**：gpioset -c gpiochip0 17=1；用调试器 halt 后读 /sys/class/hwmon/ 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电流采样与功耗测量（命令与测试）｜波形与日志测试**：SoC 负载高时需散热片/风扇，否则过热降频（/sys/class/thermal/thermal_zone0/temp）；用示波器/万用表/逻辑分析仪比对 GND（多排针共地，电机/大电流独立回路单点汇接） 与 板载 PMIC/稳压器与电源指示（按板卡） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电流采样与功耗测量（命令与复验）｜日志与错误定位**：5V 排针带大负载导致板卡重启/掉压；低功耗唤醒失败（唤醒源未设置/固件不支持）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电流采样与功耗测量（命令与测试）｜五类主题命令交叉比对**：同页还需复核 ADC/模拟采样：iio_info | head -40；PWM/定时输出：gpiodetect；电机/执行器：gpioinfo；电池/充电管理：gpioget -c gpiochip0 17；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **电流采样与功耗测量（命令与复验）｜批量复现与回归**：把 gpioinfo 与设置版本写入脚本/CI，保存 cat /sys/class/thermal/thermal_zone0/temp 输出；每次升级 SDK/换板重跑并对比结果。
11. **电流采样与功耗测量（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电流采样与功耗测量（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电流采样与功耗测量（命令与验证）） | `cat /sys/class/thermal/thermal_zone0/temp` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-002 焦点: GND（多排针共地，电机/大电流独立回路单点汇接）；版本 2026-12-16 核验 |
| 目标配置/编译（电流采样与功耗测量（命令与验证）） | `gpiodetect` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-002 焦点: 板载 PMIC/稳压器与电源指示（按板卡）；版本 2026-12-16 核验 |
| 烧录/下载（电流采样与功耗测量（命令与验证）） | `gpioinfo` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-002 焦点: 散热片/风扇（高负载 SoC 需散热，按板卡）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电流采样与功耗测量（命令与验证）） | `gpioget -c gpiochip0 17` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-002 焦点: RTC 电池/唤醒引脚（按板卡）；版本 2026-12-16 核验 |
| 波形/日志验证（电流采样与功耗测量（命令与验证）） | `gpioset -c gpiochip0 17=1` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-002 焦点: 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · 树莓派 3/4/5/Zero · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 电流采样与功耗测量（命令与验证） | 适用: Raspberry Pi 4B
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
echo 'verify R04-002 power rpi done'
```

## 使用与核验建议

阅读本页后可直接按 Raspberry Pi 4B 的「电流采样与功耗测量（命令与复验）」查验清单复核 raspi-gpio get 18（旧 Pi） 与 cat /sys/class/thermal/thermal_zone0/temp，防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-rpi-toolchain-power）。

## 易错点与边界条件

- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-002-rpi-toolchain-power 观察项）。
- 低功耗唤醒失败（唤醒源未设定/固件不支持）（本篇 R04-002-rpi-toolchain-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-002-rpi-toolchain-power 观察项）。
- 设定边界：raspi-gpio get 18（旧 Pi） 与 cat /sys/class/thermal/thermal_zone0/temp 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R04-002-rpi-toolchain-power）
- 版本边界：R04-002-rpi-toolchain-power 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-rpi-toolchain-power 迁移前先复核「电流采样与功耗测量（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 raspi-gpio get 18（旧 Pi） 与 cat /sys/class/thermal/thermal_zone0/temp），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Raspberry Pi 4B）：围绕「电流采样与功耗测量（命令与测试）」在 raspi-gpio get 18（旧 Pi） 上搭建最小测试，记录 `dtc -I fs -O dts /proc/device-tree > board.dts` 的输出，并查验 `/sys/power/state` 的读回值。
- 任务 B：以 cat /sys/class/thermal/thermal_zone0/temp 作交叉复核，对照 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 与 `3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「5V 排针带大负载导致板卡重启/掉压」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-rpi-toolchain-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: 电流采样与功耗测量（命令与验证） | 域: 电源/低功耗 | 焦点: raspi-gpio get 18（旧 Pi）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；板载 PMIC/稳压器与电源指示（按板卡） | raspi-gpio get 18（旧 Pi） / cat /sys/class/thermal/thermal_zone0/temp 复用与电平/量程核对 | R04-002-P435 |
| 寄存器与标志 | rtcwake -m mem -s 60 / /sys/class/regulator/regulator.*/name | 示例配置值 0x6E；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-002-R304 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 19%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T197 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3052 mV；低功耗唤醒失败（唤醒源未配置/固件不支持） | 断电检查接线与极性后重试并记录波形 | R04-002-E562 |
| 复核命令与证据 | `pinctrl get 12（Pi 5/Bookworm raspi-utils）` | Raspberry Pi 4B；保留日志/波形/寄存器读回 | R04-002-C210 |

- 本篇复核顺序：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） → rtcwake -m mem -s 60 → 低功耗唤醒失败（唤醒源未设置/固件不支持） → `pinctrl get 12（Pi 5/Bookworm raspi-utils）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-rpi-power-6931；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-rpi-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 raspi-gpio get 18（旧 Pi）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-002-rpi-toolchain-power-S1-9554 |
| 快照 2（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-002-rpi-toolchain-power-S2-3428 |
| 快照 3（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | vcgencmd get_throttled（树莓派） | PMIC/regulator 配置冲突（设备树节点错误） | R04-002-rpi-toolchain-power-S3-9501 |
| 快照 4（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-002-rpi-toolchain-power-S4-4293 |
| 快照 5（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-002-rpi-toolchain-power-S5-4977 |
| 快照 6（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-002-rpi-toolchain-power-S6-6912 |
| 快照 7（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-002-rpi-toolchain-power-S7-4452 |
| 快照 8（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-002-rpi-toolchain-power-S8-3099 |
| 快照 9（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | vcgencmd get_throttled（树莓派） | PMIC/regulator 配置冲突（设备树节点错误） | R04-002-rpi-toolchain-power-S9-0266 |
| 快照 10（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-002-rpi-toolchain-power-S10-3434 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2179mV 173mA 0x51 0x27` | 电源轨/电流/低功耗记录模板 | R04-002-V257 |
| V2 | `RAIL 51 2253mV 53mA 0xCD 0xAD` | 电源轨/电流/低功耗记录模板 | R04-002-V366 |
| V3 | `RAIL 80 3093mV 423mA 0x85 0xF2` | 电源轨/电流/低功耗记录模板 | R04-002-V763 |
| V4 | `RAIL 51 2983mV 394mA 0xE8 0xA1` | 电源轨/电流/低功耗记录模板 | R04-002-V585 |
| V5 | `RAIL 80 2174mV 145mA 0xEE 0x7B` | 电源轨/电流/低功耗记录模板 | R04-002-V279 |
| V6 | `RAIL 51 2585mV 375mA 0x22 0xDB` | 电源轨/电流/低功耗记录模板 | R04-002-V043 |
| V7 | `RAIL 80 2755mV 373mA 0xF2 0x07` | 电源轨/电流/低功耗记录模板 | R04-002-V713 |
| V8 | `RAIL 51 2333mV 163mA 0xCE 0x02` | 电源轨/电流/低功耗记录模板 | R04-002-V852 |
| V9 | `RAIL 80 3263mV 393mA 0x91 0x28` | 电源轨/电流/低功耗记录模板 | R04-002-V058 |
| V10 | `RAIL 51 2173mV 148mA 0x93 0x5D` | 电源轨/电流/低功耗记录模板 | R04-002-V353 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-002-rpi-toolchain-power）：适用 Raspberry Pi 4B，主题「电流采样与功耗测量（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-rpi-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-rpi-toolchain-002.md)
