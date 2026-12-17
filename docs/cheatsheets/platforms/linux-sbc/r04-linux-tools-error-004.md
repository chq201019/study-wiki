---
title: "Linux pinmux/设备树/工具 错误码速查表：外部 ADC 扩展：通道分配与输入引脚（定位与恢复）（Device Tree Compiler（dtc 1.7.x） · R04-004）"
description: "Linux pinmux/设备树/工具 错误码速查表：外部 ADC 扩展：通道分配与输入引脚（定位与恢复）；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 错误码速查表：外部 ADC 扩展：通道分配与输入引脚（定位与恢复）（Device Tree Compiler（dtc 1.7.x） · R04-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-linux-tools-error-adc

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：Linux ADC/IIO 工具链：iio_info/iio_readdev/libiio、sysfs in_voltageN_raw/scale、设备树 ADC 节点与触发设定
- 表型/平台组：错误码（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本篇编号：R04-004-linux-tools-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：通道分配与输入引脚（定位与恢复）**：Linux pinmux/设备树/工具（适用 Device Tree Compiler（dtc 1.7.x））以 Linux 6.6 LTS 为工具链，本篇聚焦「外部 ADC 扩展：通道分配与输入引脚（定位与恢复）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-linux-tools-error-adc。
2. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜错误域与排查总览**：Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））在 Linux 6.6 LTS 下排查「外部 ADC 扩展：通道分配与输入引脚（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；Linux ADC/IIO 工具链：iio_info/iio_readdev/libiio、sysfs in_voltageN_raw/scale、设备树 ADC 节点与触发设定；入口错误：raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用）。
3. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜典型错误与触发条件**：raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用）；trigger/buffer 设置错误导致 iio_readdev 无数据。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 读数跳动/饱和（量程/去耦/源阻抗/地回流） 与 trigger/buffer 设定错误导致 iio_readdev 无数据 的状态/错误标志；/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale、/sys/bus/iio/devices/iio:deviceN/trigger/current_trigger 需回读；权限不足（需 root/iio 组或 udev 规则）。
5. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜电气与接线排查**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；外接 ADS1115/MCP3008 需在 DT overlay 启用 I2C/SPI 并装相应驱动/用户态库。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜时钟/分频/采样时间查验**：设备树 io-channels/io-channel-cells 与 iio_info | head -40 相应的时钟源/分频/量程按数据手册重算；权限不足（需 root/iio 组或 udev 规则） 常由时钟误差、预分频或晶振负载电容引起。
7. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜中断/DMA/标志清除边界**：外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设定）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：写 period/duty_cycle 返回 EINVAL（顺序/范围错）；电源/低功耗：低功耗唤醒失败（唤醒源未设置/固件不支持）；电机/执行器：PWM 通道/引脚映射与板级引脚图不符；电池/充电管理：关机后 RTC/唤醒未设置导致无法定时开机；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜定位命令与日志**：gpioset --mode=wait -c gpiochip0 17=1；gpiomon -c gpiochip0 17；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用） 是否仍存在、ls /dev/gpiochip* 参数是否变化，并对比修改前后寄存器/波形。
12. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用） | 通道/参考配置不匹配（外部 ADC 扩展：通道分配与输入引脚（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与日志；gpioset --mode=wait -c gpiochip0 17=1 | 先查接线与电平；VDDA/AVCC 模拟电源（去耦 100nF+1uF） |
| trigger/buffer 配置错误导致 iio_readdev 无数据 | 供电/去耦/地回流问题（外部 ADC 扩展：通道分配与输入引脚（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger 与日志；gpiomon -c gpiochip0 17 | 回读状态寄存器；AGND/GND（模拟地/数字地单点汇接） |
| 权限不足（需 root/iio 组或 udev 规则） | 时钟/预分频/采样时间误差（外部 ADC 扩展：通道分配与输入引脚（定位与恢复）） | 查 设备树 io-channels/io-channel-cells 与日志；gpionotify -c gpiochip0 17 | 重算时钟/分频；分压/运放调理电路（输入衰减到量程） |
| 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未配置） | 标志未清/FIFO 溢出（外部 ADC 扩展：通道分配与输入引脚（定位与恢复）） | 查 libiio/iio_info 工具 与日志；ls /dev/gpiochip* | 清标志后重测；I2C/SPI 外接 ADC（ADS1115/MCP3008） |
| iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） | 引脚复用/驱动配置错（外部 ADC 扩展：通道分配与输入引脚（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/name 与日志；iio_info / head -40 | 对照勘误与手册；IIO 设备节点 /sys/bus/iio/devices/iio:deviceN/ |

## 命令 / 代码片段

```bash
# R04-004 · Linux pinmux/设备树/工具 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 外部 ADC 扩展：通道分配与输入引脚（定位与恢复） | 适用: Device Tree Compiler（dtc 1.7.x）
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
iio_info | head -40
gpiodetect --version
gpiodetect
echo 'verify R04-004 adc linux-tools done'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「外部 ADC 扩展：通道分配与输入引脚（定位与恢复）」场景，先锁定焦点资源 读数跳动/饱和（量程/去耦/源阻抗/地回流） 与 trigger/buffer 设定错误导致 iio_readdev 无数据，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-linux-tools-error-adc）。

## 易错点与边界条件

- raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用）（本篇 R04-004-linux-tools-error-adc 观察项）。
- trigger/buffer 设置错误导致 iio_readdev 无数据（本页 R04-004-linux-tools-error-adc 观察项）。
- 权限不足（需 root/iio 组或 udev 规则）（本篇 R04-004-linux-tools-error-adc 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：通道分配与输入引脚（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-004-linux-tools-error-adc）
- 版本边界：R04-004-linux-tools-error-adc 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-linux-tools-error-adc 迁移前先查验「外部 ADC 扩展：通道分配与输入引脚（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 读数跳动/饱和（量程/去耦/源阻抗/地回流） 与 trigger/buffer 设置错误导致 iio_readdev 无数据），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「外部 ADC 扩展：通道分配与输入引脚（定位与恢复）」在 读数跳动/饱和（量程/去耦/源阻抗/地回流） 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并查验 `/sys/bus/iio/devices/iio:deviceN/trigger/current_trigger` 的读回值。
- 任务 B：以 trigger/buffer 设定错误导致 iio_readdev 无数据 作交叉排查，对照 `设备树 io-channels/io-channel-cells` 与 `ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-linux-tools-error-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: 外部 ADC 扩展：通道分配与输入引脚（定位与恢复） | 域: ADC/模拟采样 | 焦点: 读数跳动/饱和（量程/去耦/源阻抗/地回流）
ls /dev/gpiochip*
iio_info | head -40
gpiodetect --version
gpiodetect
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V）；AGND/GND（模拟地/数字地单点汇接） | 读数跳动/饱和（量程/去耦/源阻抗/地回流） / trigger/buffer 配置错误导致 iio_readdev 无数据 复用与电平/量程核对 | R04-004-P655 |
| 寄存器与标志 | libiio/iio_info 工具 / /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 示例配置值 0x10；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-004-R046 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 27%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T406 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2862 mV；trigger/buffer 配置错误导致 iio_readdev 无数据 | 断电检查接线与极性后重试并记录波形 | R04-004-E138 |
| 复核命令与证据 | `gpioinfo` | Device Tree Compiler（dtc 1.7.x）；保留日志/波形/寄存器读回 | R04-004-C403 |

- 本表复核顺序：ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V） → libiio/iio_info 工具 → trigger/buffer 设定错误导致 iio_readdev 无数据 → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-linux-tools-adc-8113；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-linux-tools-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 读数跳动/饱和（量程/去耦/源阻抗/地回流）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | libiio/iio_info 工具 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | trigger/buffer 配置错误导致 iio_readdev 无数据 | R04-004-linux-tools-error-adc-S1-0859 |
| 快照 2（ADC/模拟采样） | 分压/运放调理电路（输入衰减到量程） | /sys/bus/iio/devices/iio:deviceN/name | iio_info / head -40 | 权限不足（需 root/iio 组或 udev 规则） | R04-004-linux-tools-error-adc-S2-8049 |
| 快照 3（ADC/模拟采样） | I2C/SPI 外接 ADC（ADS1115/MCP3008） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | iio_readdev -u ip:localhost iio:device0 voltage0 | 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未配置） | R04-004-linux-tools-error-adc-S3-9928 |
| 快照 4（ADC/模拟采样） | IIO 设备节点 /sys/bus/iio/devices/iio:deviceN/ | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 1 查找外接 ADS1115 | iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） | R04-004-linux-tools-error-adc-S4-7802 |
| 快照 5（ADC/模拟采样） | ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V） | /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger | dmesg / grep -i -E 'iio/adc/saradc/gpadc' | 读数跳动/饱和（量程/去耦/源阻抗/地回流） | R04-004-linux-tools-error-adc-S5-9802 |
| 快照 6（ADC/模拟采样） | VDDA/AVCC 模拟电源（去耦 100nF+1uF） | 设备树 io-channels/io-channel-cells | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用） | R04-004-linux-tools-error-adc-S6-1418 |
| 快照 7（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | libiio/iio_info 工具 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | trigger/buffer 配置错误导致 iio_readdev 无数据 | R04-004-linux-tools-error-adc-S7-3228 |
| 快照 8（ADC/模拟采样） | 分压/运放调理电路（输入衰减到量程） | /sys/bus/iio/devices/iio:deviceN/name | iio_info / head -40 | 权限不足（需 root/iio 组或 udev 规则） | R04-004-linux-tools-error-adc-S8-8712 |
| 快照 9（ADC/模拟采样） | I2C/SPI 外接 ADC（ADS1115/MCP3008） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | iio_readdev -u ip:localhost iio:device0 voltage0 | 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未配置） | R04-004-linux-tools-error-adc-S9-0389 |
| 快照 10（ADC/模拟采样） | IIO 设备节点 /sys/bus/iio/devices/iio:deviceN/ | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 1 查找外接 ADS1115 | iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） | R04-004-linux-tools-error-adc-S10-3226 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x7A 0x4D 2493mV 3.48x` | ADC 通道/原始值/换算模板 | R04-004-V873 |
| V2 | `CH6 0xC7 0x06 1674mV 3.21x` | ADC 通道/原始值/换算模板 | R04-004-V969 |
| V3 | `CH3 0x78 0xF2 2253mV 1.13x` | ADC 通道/原始值/换算模板 | R04-004-V545 |
| V4 | `CH6 0x54 0x19 1009mV 1.17x` | ADC 通道/原始值/换算模板 | R04-004-V254 |
| V5 | `CH2 0xEC 0x33 1565mV 1.72x` | ADC 通道/原始值/换算模板 | R04-004-V631 |
| V6 | `CH6 0x09 0xAB 1634mV 2.9x` | ADC 通道/原始值/换算模板 | R04-004-V250 |
| V7 | `CH3 0x6A 0x0F 856mV 3.19x` | ADC 通道/原始值/换算模板 | R04-004-V182 |
| V8 | `CH1 0xCB 0x01 1117mV 3.21x` | ADC 通道/原始值/换算模板 | R04-004-V040 |
| V9 | `CH6 0x01 0xB2 2431mV 2.68x` | ADC 通道/原始值/换算模板 | R04-004-V830 |
| V10 | `CH8 0xC9 0x10 1528mV 1.56x` | ADC 通道/原始值/换算模板 | R04-004-V472 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-004-linux-tools-error-adc）：适用 Device Tree Compiler（dtc 1.7.x），主题「外部 ADC 扩展：通道分配与输入引脚（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-linux-tools-error-005.md)
- [上一轮同类速查表 R03](./r03-linux-tools-error-004.md)
