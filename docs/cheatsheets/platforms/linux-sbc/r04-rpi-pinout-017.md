---
title: "树莓派 3/4/5/Zero 引脚映射速查表：电池电压采样与分压（引脚与电气）（Raspberry Pi 4B · R04-017）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：电池电压采样与分压（引脚与电气）；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# 树莓派 3/4/5/Zero 引脚映射速查表：电池电压采样与分压（引脚与电气）（Raspberry Pi 4B · R04-017）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-017 ｜ **本页**：R04-017-rpi-pinout-battery

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-017-rpi-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（引脚与电气）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「电池电压采样与分压（引脚与电气）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-017-rpi-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；焦点资源 电池 B+/B-、保护板 P+/P- 与充电模块接线点，备用/交叉资源 GND（电池/适配器/板卡共地，单点汇流）。先按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 查明封装与引脚复用编号，再改原理图或板级连线。
3. **电池电压采样与分压（引脚与电气）｜信号分组与方向**：GPIO 电源按键/充电状态（按 HAT 原理图）；GND（电池/适配器/板卡共地，单点汇流）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **电池电压采样与分压（引脚与电气）｜电平、量程与去耦**：低功耗可关机并用 RTC/外部唤醒（树莓派自身定时开机支持有限，需 RTC HAT 或 MCU 辅助）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电池电压采样与分压（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 电池 B+/B-、保护板 P+/P- 与充电模块接线点 的外设时钟源与复用选择；设备树 battery/power-supply 节点 与 /sys/class/thermal/thermal_zone0/temp 决定分频/模式；树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径。
6. **电池电压采样与分压（引脚与电气）｜启动、调试与下载避让**：物理 11/13：GPIO17/GPIO27、物理 12：GPIO18（PWM0/时钟） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 raspi-gpio get 18（旧 Pi）。
7. **电池电压采样与分压（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；PWM/定时输出：也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM；电源/低功耗：树莓派 3/4/5/Zero 电源/热管理/低功耗；电机/执行器：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电池电压采样与分压（引脚与电气）｜典型模块引脚选择**：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）、低功耗唤醒按键（GPIO3/17 中断 + 事件循环） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电池电压采样与分压（引脚与电气）｜中断/DMA/触发引脚限制**：dmesg | grep -i -E 'power|battery|ina|ups' 与 /sys/class/power_supply/*/capacity 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电池电压采样与分压（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi CM4 等）排针引出不同；以板级原理图和 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **电池电压采样与分压（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电池电压采样与分压（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电池电压采样与分压（引脚与电气）） | GPIO 电源按键/充电状态（按 HAT 原理图） | 输入/输出方向与复用；充电模块与电池保护板按电池规格选型（过充/过放/过流/温度保护） | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；设备树 battery/power-supply 节点 |
| 参考/电源/时钟脚（电池电压采样与分压（引脚与电气）） | GND（电池/适配器/板卡共地，单点汇流） | 参考/去耦/量程；禁止无保护直连或反接 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；/sys/class/thermal/thermal_zone0/temp |
| 复用/备用引脚（电池电压采样与分压（引脚与电气）） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 串联电阻/电平转换；低功耗可关机并用 RTC/外部唤醒（树莓派自身定时开机支持有限，需 RTC HAT 或 MCU 辅助） | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；/sys/class/power_supply/*/capacity |
| 电平/保护与量程约束（电池电压采样与分压（引脚与电气）） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | 启动/调试避让；树莓派（3/4/5/Zero）电池/UPS：使用 UPS HAT 或 5V 充电模块 + 锂电池组（多节并联需 BMS 保护板与均衡），Pi 5 需 5V/5A 级别供电，电池容量/放电倍率要满足峰值电流 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；/sys/class/power_supply/*/voltage_now |
| 调试与测试点（电池电压采样与分压（引脚与电气）） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 共地与测量点；电量计可用 INA219/MAX17048（I2C），通过 /sys/class/power_supply 或用户态库读取 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；/sys/class/power_supply/*/status |

## 命令 / 代码片段

```bash
# R04-017 · 树莓派 3/4/5/Zero · 电池/UPS | 核验日期 2026-12-16
# 主题: 电池电压采样与分压（引脚与电气） | 适用: Raspberry Pi 4B
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 4B 的「电池电压采样与分压（引脚与电气）」查验清单比对 电池 B+/B-、保护板 P+/P- 与充电模块接线点 与 GND（电池/适配器/板卡共地，单点汇流），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-017 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-017-rpi-pinout-battery）。

## 易错点与边界条件

- I2C 总线冲突/地址冲突导致电量计不识别（本篇 R04-017-rpi-pinout-battery 观察项）。
- 关机后 RTC/唤醒未设置导致无法定时开机（本篇 R04-017-rpi-pinout-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-017-rpi-pinout-battery 观察项）。
- 设置边界：电池 B+/B-、保护板 P+/P- 与充电模块接线点 与 GND（电池/适配器/板卡共地，单点汇流） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R04-017-rpi-pinout-battery）
- 版本边界：R04-017-rpi-pinout-battery 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-017-rpi-pinout-battery 迁移前先复核「电池电压采样与分压（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池 B+/B-、保护板 P+/P- 与充电模块接线点 与 GND（电池/适配器/板卡共地，单点汇流）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-017）

- 任务 A（Raspberry Pi 4B）：围绕「电池电压采样与分压（引脚与电气）」在 电池 B+/B-、保护板 P+/P- 与充电模块接线点 上搭建最小复验，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并比对 `/sys/class/thermal/thermal_zone0/temp` 的读回值。
- 任务 B：以 GND（电池/适配器/板卡共地，单点汇流） 作交叉查验，对照 `/sys/class/power_supply/*/capacity` 与 `电池 B+/B-、保护板 P+/P- 与充电模块接线点` 查验波形、电平与状态标志，记录 R04-017 实测数据。
- 任务 C：构造「I2C 总线冲突/地址冲突导致电量计不识别」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-017｜本篇 R04-017-rpi-pinout-battery｜核验人/日期：______。

```bash
# R04-017 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: 电池电压采样与分压（引脚与电气） | 域: 电池/充电管理 | 焦点: 电池 B+/B-、保护板 P+/P- 与充电模块接线点
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-017 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电模块接线点；GND（电池/适配器/板卡共地，单点汇流） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 / GND（电池/适配器/板卡共地，单点汇流） 复用与电平/量程核对 | R04-017-P538 |
| 寄存器与标志 | /sys/class/power_supply/*/voltage_now / /sys/bus/i2c/devices/ | 示例配置值 0x3A；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-017-R721 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 10%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-017-T432 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3003 mV；关机后 RTC/唤醒未配置导致无法定时开机 | 断电检查接线与极性后重试并记录波形 | R04-017-E092 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Raspberry Pi 4B；保留日志/波形/寄存器读回 | R04-017-C962 |

- 本篇比对顺序：电池 B+/B-、保护板 P+/P- 与充电模块接线点 → /sys/class/power_supply/*/voltage_now → 关机后 RTC/唤醒未设置导致无法定时开机 → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-017-rpi-battery-9743；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-017-rpi-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 电池 B+/B-、保护板 P+/P- 与充电模块接线点。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | vcgencmd get_throttled（树莓派） | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-017-rpi-pinout-battery-S1-9731 |
| 快照 2（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-017-rpi-pinout-battery-S2-0960 |
| 快照 3（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-017-rpi-pinout-battery-S3-6726 |
| 快照 4（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-017-rpi-pinout-battery-S4-5764 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-017-rpi-pinout-battery-S5-5717 |
| 快照 6（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-017-rpi-pinout-battery-S6-2630 |
| 快照 7（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | vcgencmd get_throttled（树莓派） | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-017-rpi-pinout-battery-S7-4142 |
| 快照 8（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-017-rpi-pinout-battery-S8-5851 |
| 快照 9（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-017-rpi-pinout-battery-S9-6718 |
| 快照 10（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-017-rpi-pinout-battery-S10-7152 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3585mV 1357mA NTC 28C 0x36 0x57` | 电池电压/电流/NTC 记录模板 | R04-017-V715 |
| V2 | `BAT 3957mV 708mA NTC 37C 0x0F 0xC4` | 电池电压/电流/NTC 记录模板 | R04-017-V208 |
| V3 | `BAT 4108mV 1197mA NTC 42C 0x73 0xA0` | 电池电压/电流/NTC 记录模板 | R04-017-V163 |
| V4 | `BAT 3897mV 1482mA NTC 55C 0xD1 0x93` | 电池电压/电流/NTC 记录模板 | R04-017-V125 |
| V5 | `BAT 3482mV 515mA NTC 54C 0x1D 0xA9` | 电池电压/电流/NTC 记录模板 | R04-017-V682 |
| V6 | `BAT 3815mV 1594mA NTC 25C 0x58 0x29` | 电池电压/电流/NTC 记录模板 | R04-017-V306 |
| V7 | `BAT 3894mV 1825mA NTC 32C 0x8D 0x12` | 电池电压/电流/NTC 记录模板 | R04-017-V279 |
| V8 | `BAT 4125mV 592mA NTC 28C 0x1B 0xB4` | 电池电压/电流/NTC 记录模板 | R04-017-V068 |
| V9 | `BAT 3492mV 1928mA NTC 57C 0x4A 0xDB` | 电池电压/电流/NTC 记录模板 | R04-017-V455 |
| V10 | `BAT 3628mV 537mA NTC 45C 0x9B 0x06` | 电池电压/电流/NTC 记录模板 | R04-017-V792 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-017-rpi-pinout-battery）：适用 Raspberry Pi 4B，主题「电池电压采样与分压（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-018（同系列同表型）](./r04-rpi-pinout-018.md)
- [上一轮同类速查表 R03](./r03-rpi-pinout-017.md)
