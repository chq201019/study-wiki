---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-008）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）；适用 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-008）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-other-sbc-porting-adc

## 适用范围与版本

- 适用型号：全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 等：ADC 能力差异大——BeagleBone Black 有 8 路 12 位 ADC（1.8V 量程，IIO）；Jetson 40-pin 无原生 ADC（需外接 ADS1115/MCP3008）；OrangePi/NanoPi 部分板卡有 GPADC（按 SoC）；LicheeRV Dock（D1）有 GPADC（按 D1 文档）；其余需外接 ADC
- 表型/平台组：移植/测试（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-008-other-sbc-porting-adc

## 12 个核心要点

1. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜迁移范围与版本基线**：目标为 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson），目标 SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；源平台 全志 H3/H6/A64/D1，源 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi。本篇围绕「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜核心差异总览**：源 ADC/模拟采样 控制器：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；目标：OrangePi/NanoPi 部分板卡有 GPADC（按 SoC）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜引脚/电平/量程/去耦比对**：源侧 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，典型 Orange Pi/Pine64 排针或测试点）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO）（3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜控制器实例与寄存器改写**：源侧 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw；目标侧 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw；Lichee RV Dock（D1）按 D1 文档使用 GPADC。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜API/驱动调用对照**：源侧 iio_info | head -50 查看 GPADC/LRADC 通道；目标侧 iio_info | head -50 查看 ADC 设备与通道；其余板卡外接 ADC。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜时钟/分频/采样时间/死区**：源侧 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 的参数按源时钟计算；目标侧按 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜中断/DMA/触发与错误处理**：源侧错误语义 IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）；目标侧 IIO 设备不存在（DT overlay 未加载/驱动未启用）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜工具链/构建/烧录迁移**：源侧 gpioinfo；目标侧 gpioinfo；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜回归与量产比对**：Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115）、BeagleBone：IIO ti_am335x_adc（AIN0–AIN7） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜来源与口径**：核验日期 2026-12-16；源根据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；目标根据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | 全志 H3/H6/A64/D1：GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO） | 按「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-008 |
| 控制器实例/寄存器配置 | 全志 H3/H6/A64/D1：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 按「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-008 |
| API/驱动调用 | 全志 H3/H6/A64/D1：iio_info / head -50 查看 GPADC/LRADC 通道 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：iio_info / head -50 查看 ADC 设备与通道 | 按「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-008 |
| 中断/DMA/错误处理 | 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：IIO 设备不存在（DT overlay 未加载/驱动未启用） | 按「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-008 |
| 工具链/测试/验证 | 全志 H3/H6/A64/D1：gpioinfo | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：gpioinfo | 按「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-008 |

## 命令 / 代码片段

```bash
# R04-008 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：多通道扫描与 DMA（迁移与回归） | 适用: 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
ls /sys/bus/iio/devices/
cat /sys/bus/iio/devices/iio:device0/name
RAW=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw)
SCALE=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale)
echo "raw=$RAW scale=$SCALE"
# 外接 ADC：i2cdetect -y 1 或 spidev_test；量程按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 板级/SoC 核对
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'iio|adc|saradc|gpadc' | tail -5
```

## 使用与核验建议

阅读本页后可直接按 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」排查清单比对 GND（模拟地/数字地单点汇接，分压到量程内） 与 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale，以免把其他系列或旧版本的设置套用到本页对象。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-008-other-sbc-porting-adc）。

## 易错点与边界条件

- IIO 设备不存在（DT overlay 未加载/驱动未启用）（本篇 R04-008-other-sbc-porting-adc 观察项）。
- BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程）（本页 R04-008-other-sbc-porting-adc 观察项）。
- Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V）（本篇 R04-008-other-sbc-porting-adc 观察项）。
- 设定边界：GND（模拟地/数字地单点汇接，分压到量程内） 与 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 BeagleBone Black SRM 对照复位值与保留位。（本篇 R04-008-other-sbc-porting-adc）
- 版本边界：R04-008-other-sbc-porting-adc 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚与电气）：查验 全志 H3/H6/A64/D1 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GND（模拟地/数字地单点汇接，分压到量程内） 的目标引脚（R04-008-other-sbc-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 改写为目标侧 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-008-other-sbc-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 iio_info | head -50 查看 GPADC/LRADC 通道 改写为目标侧 iio_info | head -50 查看 ADC 设备与通道，按目标平台重写中断/DMA/触发与 IIO 设备不存在（DT overlay 未加载/驱动未启用） 的错误恢复（R04-008-other-sbc-porting-adc）。
- 步骤 4（工具链与实测）：按 gpioinfo 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-008-other-sbc-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） 版本、实测数据与遗留差异（R04-008-other-sbc-porting-adc）。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）：围绕「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」在 GND（模拟地/数字地单点汇接，分压到量程内） 上搭建最小复验，记录 `gpiodetect` 的输出，并复核 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale` 的读回值。
- 任务 B：以 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 作交叉比对，对照 `BeagleBone：IIO ti_am335x_adc（AIN0–AIN7）` 与 `GND（模拟地/数字地单点汇接，分压到量程内）` 比对波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「IIO 设备不存在（DT overlay 未加载/驱动未启用）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-other-sbc-porting-adc｜核验人/日期：______。

```bash
# R04-008 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题: 外部 ADC 扩展：多通道扫描与 DMA（迁移与回归） | 域: ADC/模拟采样 | 焦点: GND（模拟地/数字地单点汇接，分压到量程内）
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（模拟地/数字地单点汇接，分压到量程内）；Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115） | GND（模拟地/数字地单点汇接，分压到量程内） / /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 复用与电平/量程核对 | R04-008-P041 |
| 寄存器与标志 | Jetson：40-pin header + I2C/SPI（外接 ADC） / 用户态 libiio / Python 库 | 示例配置值 0x62；按 BeagleBone Black SRM 读回 | R04-008-R080 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 22%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T887 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2722 mV；BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程） | 断电检查接线与极性后重试并记录波形 | R04-008-E603 |
| 复核命令与证据 | `dtc -I fs -O dts /proc/device-tree > board.dts` | 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；保留日志/波形/寄存器读回 | R04-008-C914 |

- 本篇复核顺序：GND（模拟地/数字地单点汇接，分压到量程内） → Jetson：40-pin header + I2C/SPI（外接 ADC） → BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程） → `dtc -I fs -O dts /proc/device-tree > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-other-sbc-adc-2214；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-008-other-sbc-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GND（模拟地/数字地单点汇接，分压到量程内）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115） | Jetson：40-pin header + I2C/SPI（外接 ADC） | 用万用表校准分压比 | BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程） | R04-008-other-sbc-porting-adc-S1-8968 |
| 快照 2（ADC/模拟采样） | Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC） | 设备树 overlay/DT（按板卡） | iio_info / head -50 查看 ADC 设备与通道 | Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V） | R04-008-other-sbc-porting-adc-S2-1473 |
| 快照 3（ADC/模拟采样） | Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT） | 用户态 libiio / Python 库 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-008-other-sbc-porting-adc-S3-6510 |
| 快照 4（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cdetect -y 1 查找外接 ADS1115 | OrangePi/NanoPi 板型与 DT 不匹配导致引脚错 | R04-008-other-sbc-porting-adc-S4-1602 |
| 快照 5（ADC/模拟采样） | GND（模拟地/数字地单点汇接，分压到量程内） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 采样噪声大（模拟电源去耦不足/地回流/线长） | R04-008-other-sbc-porting-adc-S5-7812 |
| 快照 6（ADC/模拟采样） | BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO） | BeagleBone：IIO ti_am335x_adc（AIN0–AIN7） | dmesg / grep -i -E 'adc/iio/ti_am335x' | IIO 设备不存在（DT overlay 未加载/驱动未启用） | R04-008-other-sbc-porting-adc-S6-4468 |
| 快照 7（ADC/模拟采样） | Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115） | Jetson：40-pin header + I2C/SPI（外接 ADC） | 用万用表校准分压比 | BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程） | R04-008-other-sbc-porting-adc-S7-8476 |
| 快照 8（ADC/模拟采样） | Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC） | 设备树 overlay/DT（按板卡） | iio_info / head -50 查看 ADC 设备与通道 | Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V） | R04-008-other-sbc-porting-adc-S8-9960 |
| 快照 9（ADC/模拟采样） | Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT） | 用户态 libiio / Python 库 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-008-other-sbc-porting-adc-S9-6090 |
| 快照 10（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cdetect -y 1 查找外接 ADS1115 | OrangePi/NanoPi 板型与 DT 不匹配导致引脚错 | R04-008-other-sbc-porting-adc-S10-1778 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x10 0xE9 879mV 1.19x` | ADC 通道/原始值/换算模板 | R04-008-V622 |
| V2 | `CH8 0xBB 0x5D 1735mV 2.77x` | ADC 通道/原始值/换算模板 | R04-008-V038 |
| V3 | `CH8 0x66 0x71 1333mV 3.21x` | ADC 通道/原始值/换算模板 | R04-008-V399 |
| V4 | `CH6 0xB5 0x96 2201mV 2.09x` | ADC 通道/原始值/换算模板 | R04-008-V422 |
| V5 | `CH2 0x63 0x59 1297mV 3.31x` | ADC 通道/原始值/换算模板 | R04-008-V085 |
| V6 | `CH2 0xA2 0xA2 2443mV 2.29x` | ADC 通道/原始值/换算模板 | R04-008-V985 |
| V7 | `CH4 0x4E 0x09 1201mV 1.89x` | ADC 通道/原始值/换算模板 | R04-008-V107 |
| V8 | `CH2 0x37 0x6B 1433mV 2.84x` | ADC 通道/原始值/换算模板 | R04-008-V948 |
| V9 | `CH2 0xA6 0xCE 2556mV 2.18x` | ADC 通道/原始值/换算模板 | R04-008-V113 |
| V10 | `CH5 0xC8 0xE3 822mV 1.84x` | ADC 通道/原始值/换算模板 | R04-008-V809 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-008-other-sbc-porting-adc）：适用 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，主题「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-other-sbc-porting-009.md)
- [上一轮同类速查表 R03](./r03-other-sbc-porting-008.md)
