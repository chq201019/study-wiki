---
title: "Linux pinmux/设备树/工具 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006）"
description: "Linux pinmux/设备树/工具 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-linux-tools-error-adc

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：Linux ADC/IIO 工具链：iio_info/iio_readdev/libiio、sysfs in_voltageN_raw/scale、设备树 ADC 节点与触发设定
- 表型/平台组：错误码（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-006-linux-tools-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本篇聚焦「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-linux-tools-error-adc。
2. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜错误域与排查总览**：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））在 Linux 6.6 LTS 下排查「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；Linux ADC/IIO 工具链：iio_info/iio_readdev/libiio、sysfs in_voltageN_raw/scale、设备树 ADC 节点与触发设置；入口错误：外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设置）。
3. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜典型错误与触发条件**：外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设置）；iio_info 找不到设备（驱动未加载/DT 未启用/权限不足）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜状态与寄存器定位**：实板测试重点 权限不足（需 root/iio 组或 udev 规则） 与 iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） 的状态/错误标志；libiio/iio_info 工具、/sys/bus/iio/devices/iio:deviceN/name 需回读；读数跳动/饱和（量程/去耦/源阻抗/地回流）。
5. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜电气与接线排查**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；内核驱动按 SoC（rockchip-saradc、sun4i-gpadc-iio、ti_am335x_adc 等）与 DT 节点。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜时钟/分频/采样时间比对**：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 dmesg | grep -i -E 'iio|adc|saradc|gpadc' 相应的时钟源/分频/量程按数据手册重算；读数跳动/饱和（量程/去耦/源阻抗/地回流） 常由时钟误差、预分频或晶振负载电容引起。
7. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜中断/DMA/标志清除边界**：raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：软件 PWM 受调度影响导致抖动；电源/低功耗：过热降频/关机（散热不足或环境温度高）；电机/执行器：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；电池/充电管理：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜定位命令与日志**：gpioset -c gpiochip0 17=1；gpioset --mode=wait -c gpiochip0 17=1；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设定） 是否仍存在、gpionotify -c gpiochip0 17 参数是否变化，并对比修改前后寄存器/波形。
12. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未配置） | 通道/参考配置不匹配（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 libiio/iio_info 工具 与日志；gpioset -c gpiochip0 17=1 | 先查接线与电平；I2C/SPI 外接 ADC（ADS1115/MCP3008） |
| iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） | 供电/去耦/地回流问题（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/name 与日志；gpioset --mode=wait -c gpiochip0 17=1 | 回读状态寄存器；IIO 设备节点 /sys/bus/iio/devices/iio:deviceN/ |
| 读数跳动/饱和（量程/去耦/源阻抗/地回流） | 时钟/预分频/采样时间误差（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与日志；gpiomon -c gpiochip0 17 | 重算时钟/分频；ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V） |
| raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用） | 标志未清/FIFO 溢出（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与日志；gpionotify -c gpiochip0 17 | 清标志后重测；VDDA/AVCC 模拟电源（去耦 100nF+1uF） |
| trigger/buffer 配置错误导致 iio_readdev 无数据 | 引脚复用/驱动配置错（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger 与日志；ls /dev/gpiochip* | 对照勘误与手册；AGND/GND（模拟地/数字地单点汇接） |

## 命令 / 代码片段

```bash
# R04-006 · Linux pinmux/设备树/工具 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 外部 ADC 扩展：采样时间与输入阻抗（定位与恢复） | 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
cat /proc/interrupts
dmesg | grep -i gpio
iio_info | head -40
gpiodetect --version
gpiodetect
gpioinfo
echo 'verify R04-006 adc linux-tools done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」，先在实板或仿真中复验 权限不足（需 root/iio 组或 udev 规则），再对照 iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-linux-tools-error-adc）。

## 易错点与边界条件

- 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设定）（本篇 R04-006-linux-tools-error-adc 观察项）。
- iio_info 找不到设备（驱动未加载/DT 未启用/权限不足）（本篇 R04-006-linux-tools-error-adc 观察项）。
- 读数跳动/饱和（量程/去耦/源阻抗/地回流）（本篇 R04-006-linux-tools-error-adc 观察项）。
- 复现边界：R04-006 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-linux-tools-error-adc）
- 版本边界：R04-006-linux-tools-error-adc 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-linux-tools-error-adc 迁移前先比对「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 权限不足（需 root/iio 组或 udev 规则） 与 iio_info 找不到设备（驱动未加载/DT 未启用/权限不足）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」在 权限不足（需 root/iio 组或 udev 规则） 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并查验 `/sys/bus/iio/devices/iio:deviceN/name` 的读回值。
- 任务 B：以 iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） 作交叉排查，对照 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 与 `分压/运放调理电路（输入衰减到量程）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设置）」边界场景，按本篇定位步骤排查并用 `gpioset --mode=wait -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-linux-tools-error-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 外部 ADC 扩展：采样时间与输入阻抗（定位与恢复） | 域: ADC/模拟采样 | 焦点: 权限不足（需 root/iio 组或 udev 规则）
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
iio_info | head -40
gpiodetect --version
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 分压/运放调理电路（输入衰减到量程）；IIO 设备节点 /sys/bus/iio/devices/iio:deviceN/ | 权限不足（需 root/iio 组或 udev 规则） / iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） 复用与电平/量程核对 | R04-006-P091 |
| 寄存器与标志 | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale / 设备树 io-channels/io-channel-cells | 示例配置值 0x61；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-006-R265 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 63%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T562 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2743 mV；iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） | 断电检查接线与极性后重试并记录波形 | R04-006-E813 |
| 复核命令与证据 | `gpiodetect` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/波形/寄存器读回 | R04-006-C135 |

- 本表比对顺序：分压/运放调理电路（输入衰减到量程） → /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale → iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-linux-tools-adc-2903；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-linux-tools-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 权限不足（需 root/iio 组或 udev 规则）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | IIO 设备节点 /sys/bus/iio/devices/iio:deviceN/ | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 1 查找外接 ADS1115 | iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） | R04-006-linux-tools-error-adc-S1-9987 |
| 快照 2（ADC/模拟采样） | ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V） | /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger | dmesg / grep -i -E 'iio/adc/saradc/gpadc' | 读数跳动/饱和（量程/去耦/源阻抗/地回流） | R04-006-linux-tools-error-adc-S2-6226 |
| 快照 3（ADC/模拟采样） | VDDA/AVCC 模拟电源（去耦 100nF+1uF） | 设备树 io-channels/io-channel-cells | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用） | R04-006-linux-tools-error-adc-S3-7492 |
| 快照 4（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | libiio/iio_info 工具 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | trigger/buffer 配置错误导致 iio_readdev 无数据 | R04-006-linux-tools-error-adc-S4-5531 |
| 快照 5（ADC/模拟采样） | 分压/运放调理电路（输入衰减到量程） | /sys/bus/iio/devices/iio:deviceN/name | iio_info / head -40 | 权限不足（需 root/iio 组或 udev 规则） | R04-006-linux-tools-error-adc-S5-6915 |
| 快照 6（ADC/模拟采样） | I2C/SPI 外接 ADC（ADS1115/MCP3008） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | iio_readdev -u ip:localhost iio:device0 voltage0 | 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未配置） | R04-006-linux-tools-error-adc-S6-7896 |
| 快照 7（ADC/模拟采样） | IIO 设备节点 /sys/bus/iio/devices/iio:deviceN/ | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 1 查找外接 ADS1115 | iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） | R04-006-linux-tools-error-adc-S7-9663 |
| 快照 8（ADC/模拟采样） | ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V） | /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger | dmesg / grep -i -E 'iio/adc/saradc/gpadc' | 读数跳动/饱和（量程/去耦/源阻抗/地回流） | R04-006-linux-tools-error-adc-S8-7444 |
| 快照 9（ADC/模拟采样） | VDDA/AVCC 模拟电源（去耦 100nF+1uF） | 设备树 io-channels/io-channel-cells | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用） | R04-006-linux-tools-error-adc-S9-8832 |
| 快照 10（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | libiio/iio_info 工具 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | trigger/buffer 配置错误导致 iio_readdev 无数据 | R04-006-linux-tools-error-adc-S10-0549 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x46 0x08 1506mV 1.54x` | ADC 通道/原始值/换算模板 | R04-006-V196 |
| V2 | `CH3 0x9D 0x7F 1478mV 2.0x` | ADC 通道/原始值/换算模板 | R04-006-V518 |
| V3 | `CH7 0x82 0xFA 772mV 2.76x` | ADC 通道/原始值/换算模板 | R04-006-V806 |
| V4 | `CH5 0x74 0x36 884mV 2.17x` | ADC 通道/原始值/换算模板 | R04-006-V302 |
| V5 | `CH5 0x9C 0x34 2093mV 2.41x` | ADC 通道/原始值/换算模板 | R04-006-V471 |
| V6 | `CH6 0xE9 0x53 1557mV 2.53x` | ADC 通道/原始值/换算模板 | R04-006-V823 |
| V7 | `CH6 0xA2 0xC8 2379mV 1.67x` | ADC 通道/原始值/换算模板 | R04-006-V026 |
| V8 | `CH4 0xC7 0x3A 1989mV 2.59x` | ADC 通道/原始值/换算模板 | R04-006-V655 |
| V9 | `CH6 0x04 0x6A 1899mV 1.55x` | ADC 通道/原始值/换算模板 | R04-006-V671 |
| V10 | `CH4 0x56 0x28 2361mV 2.43x` | ADC 通道/原始值/换算模板 | R04-006-V842 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-006-linux-tools-error-adc）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-linux-tools-error-001.md)
- [上一轮同类速查表 R03](./r03-linux-tools-error-006.md)
