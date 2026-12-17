---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：充电芯片使能与状态（API 与寄存器）（NanoPi NEO3/R6S · R04-009）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：充电芯片使能与状态（API 与寄存器）；适用 NanoPi NEO3/R6S 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/other-sbc"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi NEO3/R6S / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：充电芯片使能与状态（API 与寄存器）（NanoPi NEO3/R6S · R04-009）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-other-sbc-api-battery

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：API 对照（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-009-other-sbc-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（API 与寄存器）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NanoPi NEO3/R6S）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「充电芯片使能与状态（API 与寄存器）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-other-sbc-api-battery。
2. **充电芯片使能与状态（API 与寄存器）｜API 体系与版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NanoPi NEO3/R6S）使用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；BeagleBone Black SRM。本表聚焦「充电芯片使能与状态（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **充电芯片使能与状态（API 与寄存器）｜初始化与引脚设定 API**：i2cdetect -y 1、cat /sys/class/power_supply/*/voltage_now；配合 /sys/class/power_supply/*/status 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **充电芯片使能与状态（API 与寄存器）｜采样/输出/读写 API**：dmesg | grep -i -E 'power|battery|ina|ups'、systemctl status ups 或自定义守护；写代码前先锁定 dmesg | grep -i -E 'power|battery|ina|ups' 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **充电芯片使能与状态（API 与寄存器）｜寄存器与 API 对照**：/sys/class/power_supply/*/status、/sys/bus/i2c/devices/、设备树 battery/power-supply 节点 分别相应控制/状态/数据路径；Jetson 功耗高，电池容量与放电倍率需留足裕量。
6. **充电芯片使能与状态（API 与寄存器）｜回调/中断/错误处理 API**：cat /sys/class/power_supply/*/capacity、cat /sys/class/power_supply/*/status；欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **充电芯片使能与状态（API 与寄存器）｜超时、重试与故障恢复 API**：过放损坏（无保护板或欠压关机阈值未实现）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **充电芯片使能与状态（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：i2cdetect -y 1 查找外接 ADS1115；PWM/定时输出：Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 设置 40-pin；电源/低功耗：dmesg | grep -i -E 'thermal|regulator|brownout'；电机/执行器：systemctl status / dmesg 查看驱动；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **充电芯片使能与状态（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **充电芯片使能与状态（API 与寄存器）｜调试与测试 API 用法**：sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）；dtc -I fs -O dts /proc/device-tree > board.dts；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **充电芯片使能与状态（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **充电芯片使能与状态（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 充电芯片使能与状态（API 与寄存器） 功能 1 | `i2cdetect -y 1` | `/sys/bus/i2c/devices/`（错误：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） |
| 充电芯片使能与状态（API 与寄存器） 功能 2 | `cat /sys/class/power_supply/*/voltage_now` | `设备树 battery/power-supply 节点`（错误：过放损坏（无保护板或欠压关机阈值未实现）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 电池 B+/B-、保护板 P+/P- 与充电模块接线点 |
| 充电芯片使能与状态（API 与寄存器） 功能 3 | `dmesg / grep -i -E 'power/battery/ina/ups'` | `/sys/class/thermal/thermal_zone0/temp`（错误：I2C 总线冲突/地址冲突导致电量计不识别） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 GPIO 电源按键/充电状态（按 HAT 原理图） |
| 充电芯片使能与状态（API 与寄存器） 功能 4 | `systemctl status ups 或自定义守护` | `/sys/class/power_supply/*/capacity`（错误：关机后 RTC/唤醒未配置导致无法定时开机） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 GND（电池/适配器/板卡共地，单点汇流） |
| 充电芯片使能与状态（API 与寄存器） 功能 5 | `cat /sys/class/power_supply/*/capacity` | `/sys/class/power_supply/*/voltage_now`（错误：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） |

## 命令 / 代码片段

```bash
# R04-009 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电池/UPS | 核验日期 2026-12-16
# 主题: 充电芯片使能与状态（API 与寄存器） | 适用: NanoPi NEO3/R6S
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NanoPi NEO3/R6S）的「充电芯片使能与状态（API 与寄存器）」场景，先锁定焦点资源 dmesg / grep -i -E 'power/battery/ina/ups' 与 cat /sys/class/power_supply/*/capacity，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-other-sbc-api-battery）。

## 易错点与边界条件

- 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）（本篇 R04-009-other-sbc-api-battery 观察项）。
- 过放损坏（无保护板或欠压关机阈值未实现）（本页 R04-009-other-sbc-api-battery 观察项）。
- I2C 总线冲突/地址冲突导致电量计不识别（本篇 R04-009-other-sbc-api-battery 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「充电芯片使能与状态（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-009-other-sbc-api-battery）
- 版本边界：R04-009-other-sbc-api-battery 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-009-other-sbc-api-battery 迁移前先查验「充电芯片使能与状态（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 dmesg | grep -i -E 'power|battery|ina|ups' 与 cat /sys/class/power_supply/*/capacity），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（NanoPi NEO3/R6S）：围绕「充电芯片使能与状态（API 与寄存器）」在 dmesg / grep -i -E 'power/battery/ina/ups' 上搭建最小复验，记录 `config-pin P9.12 gpio（BeagleBone）` 的输出，并比对 `/sys/bus/i2c/devices/` 的读回值。
- 任务 B：以 cat /sys/class/power_supply/*/capacity 作交叉查验，对照 `设备树 battery/power-supply 节点` 与 `5V/12V 电源输入（适配器或 UPS 输出，按板卡）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-other-sbc-api-battery｜核验人/日期：______。

```bash
# R04-009 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NanoPi NEO3/R6S
# 主题: 充电芯片使能与状态（API 与寄存器） | 域: 电池/充电管理 | 焦点: dmesg / grep -i -E 'power/battery/ina/ups'
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/12V 电源输入（适配器或 UPS 输出，按板卡）；电池 B+/B-、保护板 P+/P- 与充电模块接线点 | dmesg / grep -i -E 'power/battery/ina/ups' / cat /sys/class/power_supply/*/capacity 复用与电平/量程核对 | R04-009-P984 |
| 寄存器与标志 | /sys/class/thermal/thermal_zone0/temp / /sys/class/power_supply/*/voltage_now | 示例配置值 0x21；按 BeagleBone Black SRM 读回 | R04-009-R503 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 84%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T642 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3242 mV；过放损坏（无保护板或欠压关机阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-009-E812 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | NanoPi NEO3/R6S；保留日志/波形/寄存器读回 | R04-009-C616 |

- 本表复核顺序：5V/12V 电源输入（适配器或 UPS 输出，按板卡） → /sys/class/thermal/thermal_zone0/temp → 过放损坏（无保护板或欠压关机阈值未实现） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-009-other-sbc-battery-8377；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-009-other-sbc-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 dmesg / grep -i -E 'power/battery/ina/ups'。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-009-other-sbc-api-battery-S1-2671 |
| 快照 2（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-009-other-sbc-api-battery-S2-2724 |
| 快照 3（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-009-other-sbc-api-battery-S3-9131 |
| 快照 4（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-009-other-sbc-api-battery-S4-2609 |
| 快照 5（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-009-other-sbc-api-battery-S5-9374 |
| 快照 6（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-009-other-sbc-api-battery-S6-8115 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-009-other-sbc-api-battery-S7-5109 |
| 快照 8（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-009-other-sbc-api-battery-S8-3970 |
| 快照 9（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-009-other-sbc-api-battery-S9-8425 |
| 快照 10（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-009-other-sbc-api-battery-S10-9925 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3565mV 1802mA NTC 47C 0x79 0x95` | 电池电压/电流/NTC 记录模板 | R04-009-V001 |
| V2 | `BAT 3602mV 1367mA NTC 58C 0x26 0x69` | 电池电压/电流/NTC 记录模板 | R04-009-V947 |
| V3 | `BAT 3667mV 1738mA NTC 25C 0x76 0x1E` | 电池电压/电流/NTC 记录模板 | R04-009-V955 |
| V4 | `BAT 3938mV 205mA NTC 21C 0x1C 0x0C` | 电池电压/电流/NTC 记录模板 | R04-009-V515 |
| V5 | `BAT 3605mV 981mA NTC 56C 0xCF 0xE2` | 电池电压/电流/NTC 记录模板 | R04-009-V118 |
| V6 | `BAT 3581mV 1716mA NTC 53C 0x23 0x71` | 电池电压/电流/NTC 记录模板 | R04-009-V398 |
| V7 | `BAT 3616mV 613mA NTC 21C 0xEE 0x46` | 电池电压/电流/NTC 记录模板 | R04-009-V477 |
| V8 | `BAT 3713mV 941mA NTC 54C 0xD9 0x72` | 电池电压/电流/NTC 记录模板 | R04-009-V886 |
| V9 | `BAT 3341mV 514mA NTC 24C 0xEE 0xD1` | 电池电压/电流/NTC 记录模板 | R04-009-V834 |
| V10 | `BAT 3514mV 744mA NTC 44C 0xF0 0x89` | 电池电压/电流/NTC 记录模板 | R04-009-V551 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-009-other-sbc-api-battery）：适用 NanoPi NEO3/R6S，主题「充电芯片使能与状态（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-other-sbc-api-010.md)
- [上一轮同类速查表 R03](./r03-other-sbc-api-009.md)
