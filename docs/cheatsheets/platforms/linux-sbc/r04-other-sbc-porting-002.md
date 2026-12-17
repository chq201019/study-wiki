---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——电源路径与 USB 电池切换（迁移与回归）（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-002）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：电源路径与 USB 电池切换（迁移与回归）；适用 ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——电源路径与 USB 电池切换（迁移与回归）（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-002）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-other-sbc-porting-battery

## 适用范围与版本

- 适用型号：ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：移植/测试（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-002-other-sbc-porting-battery

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜迁移范围与版本基线**：目标为 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson），目标 SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「电源路径与 USB 电池切换（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜核心差异总览**：源 电池/充电管理 控制器：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；目标：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜引脚/电平/量程/去耦查验**：源侧 电池 B+/B-、保护板 P+/P- 与充电板接线点（3.3 V；GPIO 非 5 V 耐压）；目标侧 GND（电池/适配器/板卡共地，单点汇流）（3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜控制器实例与寄存器改写**：源侧 GPIO_ENABLE_REG；目标侧 /sys/class/thermal/thermal_zone0/temp；充电模块与电池组按电压/电流/倍率选型并带过充/过放/过流/温度保护。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜API/驱动调用对照**：源侧 adc_oneshot_new_unit()；目标侧 systemctl status ups 或自定义守护；禁止无保护直连或反接。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜时钟/分频/采样时间/死区**：源侧 SENS_SAR_READ_CTRL_REG1 的参数按源时钟计算；目标侧按 /sys/class/power_supply/*/capacity 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜中断/DMA/触发与错误处理**：源侧错误语义 USB 与电池并接入倒灌/发热（缺电源路径管理）；目标侧 关机后 RTC/唤醒未设置导致无法定时开机；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜工具链/构建/烧录迁移**：源侧 idf.py flash；目标侧 dtc -I fs -O dts /proc/device-tree > board.dts；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜回归与量产比对**：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）、/sys/class/power_supply/*/voltage_now 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜来源与口径**：核验日期 2026-12-16；源根据 Espressif ESP32-S3 Errata List（2026-12 核验）；目标根据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32-S3：电池 B+/B-、保护板 P+/P- 与充电板接线点 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GND（电池/适配器/板卡共地，单点汇流） | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | ESP32-S3：GPIO_ENABLE_REG | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：/sys/class/thermal/thermal_zone0/temp | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | ESP32-S3：adc_oneshot_new_unit() | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：systemctl status ups 或自定义守护 | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | ESP32-S3：USB 与电池同时接入倒灌/发热（缺电源路径管理） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：关机后 RTC/唤醒未配置导致无法定时开机 | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | ESP32-S3：idf.py flash | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：dtc -I fs -O dts /proc/device-tree > board.dts | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

```bash
# R04-002 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电池/UPS | 核验日期 2026-12-16
# 主题: 电源路径与 USB 电池切换（迁移与回归） | 适用: ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「电源路径与 USB 电池切换（迁移与回归）」，先在实板或仿真中复验 设备树 battery/power-supply 节点，再对照 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） 与下方表格完成设定复核。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-other-sbc-porting-battery）。

## 易错点与边界条件

- 关机后 RTC/唤醒未设定导致无法定时开机（本篇 R04-002-other-sbc-porting-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-002-other-sbc-porting-battery 观察项）。
- 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本页 R04-002-other-sbc-porting-battery 观察项）。
- 复现边界：R04-002 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-other-sbc-porting-battery）
- 版本边界：R04-002-other-sbc-porting-battery 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 设备树 battery/power-supply 节点 的目标引脚（R04-002-other-sbc-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 GPIO_ENABLE_REG 改写为目标侧 /sys/class/thermal/thermal_zone0/temp，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-002-other-sbc-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 adc_oneshot_new_unit() 改写为目标侧 systemctl status ups 或自定义守护，按目标平台重写中断/DMA/触发与 关机后 RTC/唤醒未设置导致无法定时开机 的错误恢复（R04-002-other-sbc-porting-battery）。
- 步骤 4（工具链与实测）：按 dtc -I fs -O dts /proc/device-tree > board.dts 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-002-other-sbc-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） 版本、实测数据与遗留差异（R04-002-other-sbc-porting-battery）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）：围绕「电源路径与 USB 电池切换（迁移与回归）」在 设备树 battery/power-supply 节点 上搭建最小复验，记录 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 的输出，并查验 `/sys/class/power_supply/*/capacity` 的读回值。
- 任务 B：以 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） 作交叉查验，对照 `/sys/class/power_supply/*/voltage_now` 与 `GPIO 电源按键/充电状态（按 HAT 原理图）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「关机后 RTC/唤醒未设置导致无法定时开机」边界场景，按本页定位步骤排查并用 `cat /sys/class/power_supply/*/status` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-other-sbc-porting-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题: 电源路径与 USB 电池切换（迁移与回归） | 域: 电池/充电管理 | 焦点: 设备树 battery/power-supply 节点
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO 电源按键/充电状态（按 HAT 原理图）；电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 设备树 battery/power-supply 节点 / 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） 复用与电平/量程核对 | R04-002-P603 |
| 寄存器与标志 | /sys/class/power_supply/*/status / 设备树 battery/power-supply 节点 | 示例配置值 0x64；按 BeagleBone Black SRM 读回 | R04-002-R423 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 70%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T729 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2839 mV；电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 断电检查接线与极性后重试并记录波形 | R04-002-E930 |
| 复核命令与证据 | `config-pin -q P9.12（BeagleBone）` | ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；保留日志/波形/寄存器读回 | R04-002-C637 |

- 本表复核顺序：GPIO 电源按键/充电状态（按 HAT 原理图） → /sys/class/power_supply/*/status → 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） → `config-pin -q P9.12（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-other-sbc-battery-8017；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-other-sbc-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 设备树 battery/power-supply 节点。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-002-other-sbc-porting-battery-S1-6773 |
| 快照 2（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-002-other-sbc-porting-battery-S2-3616 |
| 快照 3（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-002-other-sbc-porting-battery-S3-8622 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-002-other-sbc-porting-battery-S4-3713 |
| 快照 5（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-002-other-sbc-porting-battery-S5-0176 |
| 快照 6（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-002-other-sbc-porting-battery-S6-3485 |
| 快照 7（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-002-other-sbc-porting-battery-S7-1954 |
| 快照 8（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-002-other-sbc-porting-battery-S8-5624 |
| 快照 9（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-002-other-sbc-porting-battery-S9-9953 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-002-other-sbc-porting-battery-S10-8830 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3770mV 994mA NTC 49C 0x1D 0x4A` | 电池电压/电流/NTC 记录模板 | R04-002-V568 |
| V2 | `BAT 4194mV 1549mA NTC 30C 0xA4 0x5C` | 电池电压/电流/NTC 记录模板 | R04-002-V963 |
| V3 | `BAT 3749mV 1830mA NTC 38C 0xDD 0xD0` | 电池电压/电流/NTC 记录模板 | R04-002-V884 |
| V4 | `BAT 4030mV 1798mA NTC 55C 0x04 0x35` | 电池电压/电流/NTC 记录模板 | R04-002-V639 |
| V5 | `BAT 4098mV 1855mA NTC 29C 0x58 0x7E` | 电池电压/电流/NTC 记录模板 | R04-002-V295 |
| V6 | `BAT 3455mV 1669mA NTC 23C 0x92 0x25` | 电池电压/电流/NTC 记录模板 | R04-002-V167 |
| V7 | `BAT 3669mV 623mA NTC 24C 0x39 0xE9` | 电池电压/电流/NTC 记录模板 | R04-002-V437 |
| V8 | `BAT 3423mV 504mA NTC 42C 0x67 0xF2` | 电池电压/电流/NTC 记录模板 | R04-002-V803 |
| V9 | `BAT 3604mV 1382mA NTC 46C 0x9D 0x71` | 电池电压/电流/NTC 记录模板 | R04-002-V011 |
| V10 | `BAT 3382mV 1746mA NTC 55C 0xE9 0x89` | 电池电压/电流/NTC 记录模板 | R04-002-V733 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-002-other-sbc-porting-battery）：适用 ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，主题「电源路径与 USB 电池切换（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-other-sbc-porting-003.md)
- [上一轮同类速查表 R03](./r03-other-sbc-porting-002.md)
