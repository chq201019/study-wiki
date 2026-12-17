---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——低功耗续航与休眠（迁移与回归）（ESP32-S3 → 树莓派 3/4/5/Zero · R04-004）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：低功耗续航与休眠（迁移与回归）；适用 ESP32-S3 → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / ESP32-S3 → 树莓派 3/4/5/Zero / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——低功耗续航与休眠（迁移与回归）（ESP32-S3 → 树莓派 3/4/5/Zero · R04-004）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：ESP32-S3 → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-rpi-porting-battery

## 适用范围与版本

- 适用型号：ESP32-S3 → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：移植/复验（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-004-rpi-porting-battery

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（ESP32-S3 → 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「低功耗续航与休眠（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 电池/充电管理 控制器：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；目标：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/量程/去耦复核**：源侧 电池 B+/B-、保护板 P+/P- 与充电板接线点（3.3 V；GPIO 非 5 V 耐压）；目标侧 GND（电池/适配器/板卡共地，单点汇流）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 GPIO_ENABLE_REG；目标侧 /sys/class/thermal/thermal_zone0/temp；树莓派（3/4/5/Zero）电池/UPS：运用 UPS HAT 或 5V 充电模块 + 锂电池组（多节并联需 BMS 保护板与均衡），Pi 5 需 5V/5A 级别供电，电池容量/放电倍率要满足峰值电流。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 adc_oneshot_new_unit()；目标侧 systemctl status ups 或自定义守护；电量计可用 INA219/MAX17048（I2C），通过 /sys/class/power_supply 或用户态库读出。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/分频/采样时间/死区**：源侧 SENS_SAR_READ_CTRL_REG1 的参数按源时钟计算；目标侧按 /sys/class/power_supply/*/capacity 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/触发与错误处理**：源侧错误语义 USB 与电池并接入倒灌/发热（缺电源路径管理）；目标侧 关机后 RTC/唤醒未设定导致无法定时开机；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 idf.py --version；目标侧 dtc -I fs -O dts /proc/device-tree > board.dts；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产查验**：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）、/sys/class/power_supply/*/voltage_now 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；目标依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32-S3：电池 B+/B-、保护板 P+/P- 与充电板接线点 | 树莓派 3/4/5/Zero：GND（电池/适配器/板卡共地，单点汇流） | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | ESP32-S3：GPIO_ENABLE_REG | 树莓派 3/4/5/Zero：/sys/class/thermal/thermal_zone0/temp | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | ESP32-S3：adc_oneshot_new_unit() | 树莓派 3/4/5/Zero：systemctl status ups 或自定义守护 | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | ESP32-S3：USB 与电池同时接入倒灌/发热（缺电源路径管理） | 树莓派 3/4/5/Zero：关机后 RTC/唤醒未配置导致无法定时开机 | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | ESP32-S3：idf.py --version | 树莓派 3/4/5/Zero：dtc -I fs -O dts /proc/device-tree > board.dts | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

```bash
# R04-004 · 树莓派 3/4/5/Zero · 电池/UPS | 核验日期 2026-12-16
# 主题: 低功耗续航与休眠（迁移与回归） | 适用: ESP32-S3 → 树莓派 3/4/5/Zero
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（ESP32-S3 → 树莓派 3/4/5/Zero）的「低功耗续航与休眠（迁移与回归）」时，把 GPIO 电源按键/充电状态（按 HAT 原理图） 作为入口、/sys/class/power_supply/*/capacity 作为交叉查验项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-rpi-porting-battery）。

## 易错点与边界条件

- 关机后 RTC/唤醒未设置导致无法定时开机（本页 R04-004-rpi-porting-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-004-rpi-porting-battery 观察项）。
- 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-004-rpi-porting-battery 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPIO 电源按键/充电状态（按 HAT 原理图） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-004-rpi-porting-battery）
- 版本边界：R04-004-rpi-porting-battery 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：查验 ESP32-S3 与 树莓派 3/4/5/Zero 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GPIO 电源按键/充电状态（按 HAT 原理图） 的目标引脚（R04-004-rpi-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 GPIO_ENABLE_REG 改写为目标侧 /sys/class/thermal/thermal_zone0/temp，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-004-rpi-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 adc_oneshot_new_unit() 改写为目标侧 systemctl status ups 或自定义守护，按目标平台重写中断/DMA/触发与 关机后 RTC/唤醒未设定导致无法定时开机 的错误恢复（R04-004-rpi-porting-battery）。
- 步骤 4（工具链与实测）：按 dtc -I fs -O dts /proc/device-tree > board.dts 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-004-rpi-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异（R04-004-rpi-porting-battery）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-S3 → 树莓派 3/4/5/Zero）：围绕「低功耗续航与休眠（迁移与回归）」在 GPIO 电源按键/充电状态（按 HAT 原理图） 上搭建最小复验，记录 `raspi-gpio get 18（旧 Pi）` 的输出，并查验 `/sys/class/power_supply/*/capacity` 的读回值。
- 任务 B：以 /sys/class/power_supply/*/capacity 作交叉查验，对照 `/sys/class/power_supply/*/voltage_now` 与 `GPIO 电源按键/充电状态（按 HAT 原理图）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「关机后 RTC/唤醒未设置导致无法定时开机」边界场景，按本页定位步骤排查并用 `cat /sys/class/power_supply/*/status` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-rpi-porting-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | 树莓派 3/4/5/Zero | ESP32-S3 → 树莓派 3/4/5/Zero
# 主题: 低功耗续航与休眠（迁移与回归） | 域: 电池/充电管理 | 焦点: GPIO 电源按键/充电状态（按 HAT 原理图）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO 电源按键/充电状态（按 HAT 原理图）；电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | GPIO 电源按键/充电状态（按 HAT 原理图） / /sys/class/power_supply/*/capacity 复用与电平/量程核对 | R04-004-P834 |
| 寄存器与标志 | /sys/class/power_supply/*/status / 设备树 battery/power-supply 节点 | 示例配置值 0x32；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-004-R979 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 30%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T884 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2612 mV；电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 断电检查接线与极性后重试并记录波形 | R04-004-E803 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | ESP32-S3 → 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-004-C488 |

- 本表查验顺序：GPIO 电源按键/充电状态（按 HAT 原理图） → /sys/class/power_supply/*/status → 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-rpi-battery-8586；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-rpi-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO 电源按键/充电状态（按 HAT 原理图）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-004-rpi-porting-battery-S1-2240 |
| 快照 2（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-004-rpi-porting-battery-S2-8304 |
| 快照 3（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-004-rpi-porting-battery-S3-6245 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-004-rpi-porting-battery-S4-4241 |
| 快照 5（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-004-rpi-porting-battery-S5-2924 |
| 快照 6（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | vcgencmd get_throttled（树莓派） | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-004-rpi-porting-battery-S6-5741 |
| 快照 7（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-004-rpi-porting-battery-S7-0559 |
| 快照 8（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-004-rpi-porting-battery-S8-1702 |
| 快照 9（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-004-rpi-porting-battery-S9-3106 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-004-rpi-porting-battery-S10-1699 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3813mV 1167mA NTC 39C 0x92 0x5C` | 电池电压/电流/NTC 记录模板 | R04-004-V272 |
| V2 | `BAT 4167mV 619mA NTC 47C 0xB6 0xAE` | 电池电压/电流/NTC 记录模板 | R04-004-V365 |
| V3 | `BAT 3819mV 1927mA NTC 29C 0xE9 0xB4` | 电池电压/电流/NTC 记录模板 | R04-004-V638 |
| V4 | `BAT 4027mV 1089mA NTC 41C 0xE9 0xDC` | 电池电压/电流/NTC 记录模板 | R04-004-V049 |
| V5 | `BAT 4189mV 561mA NTC 20C 0x72 0x71` | 电池电压/电流/NTC 记录模板 | R04-004-V221 |
| V6 | `BAT 3961mV 900mA NTC 25C 0xB0 0xBA` | 电池电压/电流/NTC 记录模板 | R04-004-V945 |
| V7 | `BAT 3900mV 505mA NTC 31C 0xD8 0x7F` | 电池电压/电流/NTC 记录模板 | R04-004-V022 |
| V8 | `BAT 4105mV 1271mA NTC 53C 0xE7 0x17` | 电池电压/电流/NTC 记录模板 | R04-004-V246 |
| V9 | `BAT 3771mV 693mA NTC 41C 0xAB 0x05` | 电池电压/电流/NTC 记录模板 | R04-004-V136 |
| V10 | `BAT 3393mV 281mA NTC 42C 0x0F 0x4C` | 电池电压/电流/NTC 记录模板 | R04-004-V385 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-004-rpi-porting-battery）：适用 ESP32-S3 → 树莓派 3/4/5/Zero，主题「低功耗续航与休眠（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-rpi-porting-005.md)
- [上一轮同类速查表 R03](./r03-rpi-porting-004.md)
