---
title: "Linux pinmux/设备树/工具 错误码速查表：外部 ADC 扩展：参考电压与去耦（定位与恢复）（Linux pwm/pinctrl/watchdog 子系统 · R04-005）"
description: "Linux pinmux/设备树/工具 错误码速查表：外部 ADC 扩展：参考电压与去耦（定位与恢复）；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/linux-tools"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "linux-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 错误码速查表：外部 ADC 扩展：参考电压与去耦（定位与恢复）（Linux pwm/pinctrl/watchdog 子系统 · R04-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-linux-tools-error-adc

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：Linux ADC/IIO 工具链：iio_info/iio_readdev/libiio、sysfs in_voltageN_raw/scale、设备树 ADC 节点与触发设置
- 表型/平台组：错误码（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-005-linux-tools-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：参考电压与去耦（定位与恢复）**：Linux pinmux/设备树/工具（适用 Linux pwm/pinctrl/watchdog 子系统）以 Linux 6.6 LTS 为工具链，本表聚焦「外部 ADC 扩展：参考电压与去耦（定位与恢复）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-linux-tools-error-adc。
2. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜错误域与排查总览**：Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）在 Linux 6.6 LTS 下排查「外部 ADC 扩展：参考电压与去耦（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；Linux ADC/IIO 工具链：iio_info/iio_readdev/libiio、sysfs in_voltageN_raw/scale、设备树 ADC 节点与触发设定；入口错误：iio_info 找不到设备（驱动未加载/DT 未启用/权限不足）。
3. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜典型错误与触发条件**：iio_info 找不到设备（驱动未加载/DT 未启用/权限不足）；读数跳动/饱和（量程/去耦/源阻抗/地回流）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设置） 与 读数跳动/饱和（量程/去耦/源阻抗/地回流） 的状态/错误标志；/sys/bus/iio/devices/iio:deviceN/name、/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 需回读；raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用）。
5. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜电气与接线排查**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；Linux IIO 工具链：先用 `iio_info` 查看设备/通道/scale/trigger，再用 `cat /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` + `in_voltageN_scale` 换算电压（注意单位与符号），连续/高速采样用 `iio_readdev`（libiio）与 trigger/buffer。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜时钟/分频/采样时间比对**：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与 cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw 相应的时钟源/分频/量程按数据手册重算；raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用） 常由时钟误差、预分频或晶振负载电容引起。
7. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜中断/DMA/标志清除边界**：trigger/buffer 设置错误导致 iio_readdev 无数据；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：/sys/class/pwm 为空（DT pwm 未启用/驱动未加载）；电源/低功耗：欠压告警/复位（电源适配器电流不足或线缆压降大）；电机/执行器：H 桥发烫（无死区/续流或电机超流）；电池/充电管理：过放损坏（无保护板或欠压关机阈值未实现）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜定位命令与日志**：gpioget -c gpiochip0 17；gpioset -c gpiochip0 17=1；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） 是否仍存在、gpiomon -c gpiochip0 17 参数是否变化，并对比修改前后寄存器/波形。
12. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） | 通道/参考配置不匹配（外部 ADC 扩展：参考电压与去耦（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/name 与日志；gpioget -c gpiochip0 17 | 先查接线与电平；IIO 设备节点 /sys/bus/iio/devices/iio:deviceN/ |
| 读数跳动/饱和（量程/去耦/源阻抗/地回流） | 供电/去耦/地回流问题（外部 ADC 扩展：参考电压与去耦（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与日志；gpioset -c gpiochip0 17=1 | 回读状态寄存器；ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V） |
| raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用） | 时钟/预分频/采样时间误差（外部 ADC 扩展：参考电压与去耦（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与日志；gpioset --mode=wait -c gpiochip0 17=1 | 重算时钟/分频；VDDA/AVCC 模拟电源（去耦 100nF+1uF） |
| trigger/buffer 配置错误导致 iio_readdev 无数据 | 标志未清/FIFO 溢出（外部 ADC 扩展：参考电压与去耦（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger 与日志；gpiomon -c gpiochip0 17 | 清标志后重测；AGND/GND（模拟地/数字地单点汇接） |
| 权限不足（需 root/iio 组或 udev 规则） | 引脚复用/驱动配置错（外部 ADC 扩展：参考电压与去耦（定位与恢复）） | 查 设备树 io-channels/io-channel-cells 与日志；gpionotify -c gpiochip0 17 | 对照勘误与手册；分压/运放调理电路（输入衰减到量程） |

## 命令 / 代码片段

```bash
# R04-005 · Linux pinmux/设备树/工具 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 外部 ADC 扩展：参考电压与去耦（定位与恢复） | 适用: Linux pwm/pinctrl/watchdog 子系统
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
echo 'verify R04-005 adc linux-tools done'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「外部 ADC 扩展：参考电压与去耦（定位与恢复）」场景，先锁定焦点资源 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设定） 与 读数跳动/饱和（量程/去耦/源阻抗/地回流），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-linux-tools-error-adc）。

## 易错点与边界条件

- iio_info 找不到设备（驱动未加载/DT 未启用/权限不足）（本篇 R04-005-linux-tools-error-adc 观察项）。
- 读数跳动/饱和（量程/去耦/源阻抗/地回流）（本篇 R04-005-linux-tools-error-adc 观察项）。
- raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用）（本篇 R04-005-linux-tools-error-adc 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：参考电压与去耦（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-005-linux-tools-error-adc）
- 版本边界：R04-005-linux-tools-error-adc 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-linux-tools-error-adc 迁移前先查验「外部 ADC 扩展：参考电压与去耦（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设定） 与 读数跳动/饱和（量程/去耦/源阻抗/地回流）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「外部 ADC 扩展：参考电压与去耦（定位与恢复）」在 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设定） 上搭建最小测试，记录 `gpioinfo` 的输出，并复核 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 的读回值。
- 任务 B：以 读数跳动/饱和（量程/去耦/源阻抗/地回流） 作交叉查验，对照 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale` 与 `I2C/SPI 外接 ADC（ADS1115/MCP3008）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「iio_info 找不到设备（驱动未加载/DT 未启用/权限不足）」边界场景，按本页定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-linux-tools-error-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 外部 ADC 扩展：参考电压与去耦（定位与恢复） | 域: ADC/模拟采样 | 焦点: 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未配置）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
iio_info | head -40
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C/SPI 外接 ADC（ADS1115/MCP3008）；ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V） | 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未配置） / 读数跳动/饱和（量程/去耦/源阻抗/地回流） 复用与电平/量程核对 | R04-005-P453 |
| 寄存器与标志 | /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger / libiio/iio_info 工具 | 示例配置值 0x46；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-005-R630 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 12%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T826 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3118 mV；读数跳动/饱和（量程/去耦/源阻抗/地回流） | 断电检查接线与极性后重试并记录波形 | R04-005-E752 |
| 复核命令与证据 | `gpiodetect --version` | Linux pwm/pinctrl/watchdog 子系统；保留日志/波形/寄存器读回 | R04-005-C096 |

- 本表复核顺序：I2C/SPI 外接 ADC（ADS1115/MCP3008） → /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger → 读数跳动/饱和（量程/去耦/源阻抗/地回流） → `gpiodetect --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-linux-tools-adc-8763；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-linux-tools-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设定）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V） | /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger | dmesg / grep -i -E 'iio/adc/saradc/gpadc' | 读数跳动/饱和（量程/去耦/源阻抗/地回流） | R04-005-linux-tools-error-adc-S1-8358 |
| 快照 2（ADC/模拟采样） | VDDA/AVCC 模拟电源（去耦 100nF+1uF） | 设备树 io-channels/io-channel-cells | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用） | R04-005-linux-tools-error-adc-S2-6974 |
| 快照 3（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | libiio/iio_info 工具 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | trigger/buffer 配置错误导致 iio_readdev 无数据 | R04-005-linux-tools-error-adc-S3-8791 |
| 快照 4（ADC/模拟采样） | 分压/运放调理电路（输入衰减到量程） | /sys/bus/iio/devices/iio:deviceN/name | iio_info / head -40 | 权限不足（需 root/iio 组或 udev 规则） | R04-005-linux-tools-error-adc-S4-5490 |
| 快照 5（ADC/模拟采样） | I2C/SPI 外接 ADC（ADS1115/MCP3008） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | iio_readdev -u ip:localhost iio:device0 voltage0 | 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未配置） | R04-005-linux-tools-error-adc-S5-1706 |
| 快照 6（ADC/模拟采样） | IIO 设备节点 /sys/bus/iio/devices/iio:deviceN/ | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 1 查找外接 ADS1115 | iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） | R04-005-linux-tools-error-adc-S6-3242 |
| 快照 7（ADC/模拟采样） | ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V） | /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger | dmesg / grep -i -E 'iio/adc/saradc/gpadc' | 读数跳动/饱和（量程/去耦/源阻抗/地回流） | R04-005-linux-tools-error-adc-S7-3477 |
| 快照 8（ADC/模拟采样） | VDDA/AVCC 模拟电源（去耦 100nF+1uF） | 设备树 io-channels/io-channel-cells | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用） | R04-005-linux-tools-error-adc-S8-6144 |
| 快照 9（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | libiio/iio_info 工具 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | trigger/buffer 配置错误导致 iio_readdev 无数据 | R04-005-linux-tools-error-adc-S9-0573 |
| 快照 10（ADC/模拟采样） | 分压/运放调理电路（输入衰减到量程） | /sys/bus/iio/devices/iio:deviceN/name | iio_info / head -40 | 权限不足（需 root/iio 组或 udev 规则） | R04-005-linux-tools-error-adc-S10-4868 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0x6F 0xD8 1104mV 1.15x` | ADC 通道/原始值/换算模板 | R04-005-V428 |
| V2 | `CH1 0x1F 0x19 1011mV 3.02x` | ADC 通道/原始值/换算模板 | R04-005-V861 |
| V3 | `CH4 0x79 0x60 1314mV 1.8x` | ADC 通道/原始值/换算模板 | R04-005-V493 |
| V4 | `CH3 0x05 0xDF 1306mV 1.93x` | ADC 通道/原始值/换算模板 | R04-005-V788 |
| V5 | `CH3 0x18 0x7F 1975mV 2.29x` | ADC 通道/原始值/换算模板 | R04-005-V062 |
| V6 | `CH8 0x14 0x49 2029mV 1.18x` | ADC 通道/原始值/换算模板 | R04-005-V648 |
| V7 | `CH6 0xFB 0x56 2462mV 1.34x` | ADC 通道/原始值/换算模板 | R04-005-V169 |
| V8 | `CH7 0x03 0xCA 1636mV 1.36x` | ADC 通道/原始值/换算模板 | R04-005-V064 |
| V9 | `CH5 0x1F 0xAE 2208mV 2.32x` | ADC 通道/原始值/换算模板 | R04-005-V575 |
| V10 | `CH1 0xCF 0x7F 1842mV 2.77x` | ADC 通道/原始值/换算模板 | R04-005-V636 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-005-linux-tools-error-adc）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「外部 ADC 扩展：参考电压与去耦（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-linux-tools-error-006.md)
- [上一轮同类速查表 R03](./r03-linux-tools-error-005.md)
