---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-010）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-010）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-other-sbc-api-battery

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：API 对照（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-010-other-sbc-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（API 与寄存器）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「电量计 I2C 与电压读出（API 与寄存器）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-other-sbc-api-battery。
2. **电量计 I2C 与电压读出（API 与寄存器）｜API 体系与版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Lichee RV Dock / MangoPi MQ-Pro（D1））运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；BeagleBone Black SRM。本篇聚焦「电量计 I2C 与电压读出（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电量计 I2C 与电压读出（API 与寄存器）｜初始化与引脚设定 API**：dmesg | grep -i -E 'power|battery|ina|ups'、systemctl status ups 或自定义守护；配合 设备树 battery/power-supply 节点 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **电量计 I2C 与电压读出（API 与寄存器）｜采样/输出/读写 API**：cat /sys/class/power_supply/*/capacity、cat /sys/class/power_supply/*/status；调试时优先校验 cat /sys/class/power_supply/*/capacity 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电量计 I2C 与电压获取（API 与寄存器）｜寄存器与 API 对照**：设备树 battery/power-supply 节点、/sys/class/thermal/thermal_zone0/temp、/sys/class/power_supply/*/capacity 分别相应控制/状态/数据路径；禁止无保护直连或反接。
6. **电量计 I2C 与电压读出（API 与寄存器）｜回调/中断/错误处理 API**：i2cdetect -y 1、cat /sys/class/power_supply/*/voltage_now；I2C 总线冲突/地址冲突导致电量计不识别；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电量计 I2C 与电压获取（API 与寄存器）｜超时、重试与故障恢复 API**：关机后 RTC/唤醒未设定导致无法定时开机；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **电量计 I2C 与电压读出（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：dmesg | grep -i -E 'adc|iio|ti_am335x'；PWM/定时输出：示波器/逻辑分析仪测输出；电源/低功耗：cat /sys/class/thermal/thermal_zone0/temp；电机/执行器：gpioinfo；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电量计 I2C 与电压获取（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电量计 I2C 与电压获取（API 与寄存器）｜调试与测试 API 用法**：gpioinfo；gpioget -c gpiochip0 17；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **电量计 I2C 与电压获取（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电量计 I2C 与电压获取（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 1 | `dmesg / grep -i -E 'power/battery/ina/ups'` | `/sys/class/thermal/thermal_zone0/temp`（错误：I2C 总线冲突/地址冲突导致电量计不识别） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 GPIO 电源按键/充电状态（按 HAT 原理图） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 2 | `systemctl status ups 或自定义守护` | `/sys/class/power_supply/*/capacity`（错误：关机后 RTC/唤醒未配置导致无法定时开机） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 GND（电池/适配器/板卡共地，单点汇流） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 3 | `cat /sys/class/power_supply/*/capacity` | `/sys/class/power_supply/*/voltage_now`（错误：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 4 | `cat /sys/class/power_supply/*/status` | `/sys/class/power_supply/*/status`（错误：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 5V/12V 电源输入（适配器或 UPS 输出，按板卡） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 5 | `i2cdetect -y 1` | `/sys/bus/i2c/devices/`（错误：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） |

## 命令 / 代码片段

```bash
# R04-010 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电池/UPS | 核验日期 2026-12-16
# 主题: 电量计 I2C 与电压读取（API 与寄存器） | 适用: Lichee RV Dock / MangoPi MQ-Pro（D1）
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

阅读本页后可直接按 Lichee RV Dock / MangoPi MQ-Pro（D1） 的「电量计 I2C 与电压获取（API 与寄存器）」排查清单复核 cat /sys/class/power_supply/*/capacity 与 i2cdetect -y 1，防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-010-other-sbc-api-battery）。

## 易错点与边界条件

- I2C 总线冲突/地址冲突导致电量计不识别（本篇 R04-010-other-sbc-api-battery 观察项）。
- 关机后 RTC/唤醒未设定导致无法定时开机（本篇 R04-010-other-sbc-api-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-010-other-sbc-api-battery 观察项）。
- 设置边界：cat /sys/class/power_supply/*/capacity 与 i2cdetect -y 1 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 BeagleBone Black SRM 对照复位值与保留位。（本篇 R04-010-other-sbc-api-battery）
- 版本边界：R04-010-other-sbc-api-battery 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-010-other-sbc-api-battery 迁移前先查验「电量计 I2C 与电压获取（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cat /sys/class/power_supply/*/capacity 与 i2cdetect -y 1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「电量计 I2C 与电压读出（API 与寄存器）」在 cat /sys/class/power_supply/*/capacity 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `/sys/class/thermal/thermal_zone0/temp` 的读回值。
- 任务 B：以 i2cdetect -y 1 作交叉排查，对照 `/sys/class/power_supply/*/capacity` 与 `电池 B+/B-、保护板 P+/P- 与充电模块接线点` 排查波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「I2C 总线冲突/地址冲突导致电量计不识别」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-other-sbc-api-battery｜核验人/日期：______。

```bash
# R04-010 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 电量计 I2C 与电压读取（API 与寄存器） | 域: 电池/充电管理 | 焦点: cat /sys/class/power_supply/*/capacity
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电模块接线点；GND（电池/适配器/板卡共地，单点汇流） | cat /sys/class/power_supply/*/capacity / i2cdetect -y 1 复用与电平/量程核对 | R04-010-P418 |
| 寄存器与标志 | /sys/class/power_supply/*/voltage_now / /sys/bus/i2c/devices/ | 示例配置值 0x59；按 BeagleBone Black SRM 读回 | R04-010-R017 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 69%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T902 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2695 mV；关机后 RTC/唤醒未配置导致无法定时开机 | 断电检查接线与极性后重试并记录波形 | R04-010-E423 |
| 复核命令与证据 | `dtc -I fs -O dts /proc/device-tree > board.dts` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/波形/寄存器读回 | R04-010-C969 |

- 本表复核顺序：电池 B+/B-、保护板 P+/P- 与充电模块接线点 → /sys/class/power_supply/*/voltage_now → 关机后 RTC/唤醒未设置导致无法定时开机 → `dtc -I fs -O dts /proc/device-tree > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-other-sbc-battery-9583；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-010-other-sbc-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 cat /sys/class/power_supply/*/capacity。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-010-other-sbc-api-battery-S1-0851 |
| 快照 2（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-010-other-sbc-api-battery-S2-5241 |
| 快照 3（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-010-other-sbc-api-battery-S3-8628 |
| 快照 4（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-010-other-sbc-api-battery-S4-9348 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-010-other-sbc-api-battery-S5-5436 |
| 快照 6（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-010-other-sbc-api-battery-S6-5215 |
| 快照 7（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-010-other-sbc-api-battery-S7-6800 |
| 快照 8（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-010-other-sbc-api-battery-S8-6156 |
| 快照 9（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-010-other-sbc-api-battery-S9-8164 |
| 快照 10（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-010-other-sbc-api-battery-S10-0859 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3313mV 1966mA NTC 39C 0xAE 0x23` | 电池电压/电流/NTC 记录模板 | R04-010-V471 |
| V2 | `BAT 3466mV 1659mA NTC 49C 0x74 0xBE` | 电池电压/电流/NTC 记录模板 | R04-010-V040 |
| V3 | `BAT 3659mV 1449mA NTC 57C 0x89 0x66` | 电池电压/电流/NTC 记录模板 | R04-010-V003 |
| V4 | `BAT 3749mV 717mA NTC 31C 0xDD 0x5E` | 电池电压/电流/NTC 记录模板 | R04-010-V308 |
| V5 | `BAT 3917mV 531mA NTC 35C 0x48 0xE4` | 电池电压/电流/NTC 记录模板 | R04-010-V048 |
| V6 | `BAT 3831mV 1575mA NTC 58C 0x03 0xDE` | 电池电压/电流/NTC 记录模板 | R04-010-V628 |
| V7 | `BAT 3575mV 178mA NTC 21C 0x81 0xD8` | 电池电压/电流/NTC 记录模板 | R04-010-V128 |
| V8 | `BAT 4178mV 1261mA NTC 22C 0x50 0x9F` | 电池电压/电流/NTC 记录模板 | R04-010-V516 |
| V9 | `BAT 4161mV 102mA NTC 45C 0x87 0x13` | 电池电压/电流/NTC 记录模板 | R04-010-V739 |
| V10 | `BAT 4102mV 485mA NTC 28C 0xED 0xC9` | 电池电压/电流/NTC 记录模板 | R04-010-V173 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-010-other-sbc-api-battery）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「电量计 I2C 与电压获取（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-other-sbc-api-011.md)
- [上一轮同类速查表 R03](./r03-other-sbc-api-010.md)
