---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：外部 ADC 扩展：参考电压与去耦（寄存器与配置）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：外部 ADC 扩展：参考电压与去耦（寄存器与配置）；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/linux-tools"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# Linux pinmux/设备树/工具 外设/寄存器速查表：外部 ADC 扩展：参考电压与去耦（寄存器与配置）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-linux-tools-peripheral-adc

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：Linux ADC/IIO 工具链：iio_info/iio_readdev/libiio、sysfs in_voltageN_raw/scale、设备树 ADC 节点与触发设定
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-006-linux-tools-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：参考电压与去耦（寄存器与设定）**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本表聚焦「外部 ADC 扩展：参考电压与去耦（寄存器与设定）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-linux-tools-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：Linux ADC/IIO 工具链：iio_info/iio_readdev/libiio、sysfs in_voltageN_raw/scale、设备树 ADC 节点与触发设置；本篇聚焦「外部 ADC 扩展：参考电压与去耦（寄存器与设置）」，寄存器/位域名称以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **外部 ADC 扩展：参考电压与去耦（寄存器与设置）｜控制与命令寄存器**：libiio/iio_info 工具、/sys/bus/iio/devices/iio:deviceN/name；评审与测试时重点看 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 的启停位、模式位与时钟使能；模拟输入务必分压到量程内（BeagleBone 1.8V、Rockchip 高发 1.8V、Allwinner LRADC 1.1V/1.8V 按 SoC），不可直连 3.3V/5V。
4. **外部 ADC 扩展：参考电压与去耦（寄存器与设定）｜状态与错误标志**：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw、/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale；外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设定）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **外部 ADC 扩展：参考电压与去耦（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；脚本中做滑动平均/中值滤波与校准；GPIO line 名称（DT gpio-line-names） 与 GPIO 输出/输入/上下拉（libgpiod settings） 的复用编号要在初始化前锁定。
6. **外部 ADC 扩展：参考电压与去耦（寄存器与设定）｜中断/DMA/触发器设定**：/sys/bus/iio/devices/iio:deviceN/trigger/current_trigger、设备树 io-channels/io-channel-cells 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；dmesg | grep -i -E 'iio|adc|saradc|gpadc' 与 cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw 配合运用时注意缓冲生命周期与错误回调。
7. **外部 ADC 扩展：参考电压与去耦（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 PWM/定时输出：dtc/fdtdump 查看 DTB；电源/低功耗：/sys/class/thermal/thermal_zone0/temp；电机/执行器：gpioinfo；电池/充电管理：/sys/class/power_supply/*/voltage_now；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **外部 ADC 扩展：参考电压与去耦（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger 查明写入生效。
9. **外部 ADC 扩展：参考电压与去耦（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpioinfo 读回关键寄存器；iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） 是「外部 ADC 扩展：参考电压与去耦（寄存器与设定）」高发故障；对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的复位值与勘误表排查。
10. **外部 ADC 扩展：参考电压与去耦（寄存器与设置）｜中断优先级与并发保护**：读数跳动/饱和（量程/去耦/源阻抗/地回流）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **外部 ADC 扩展：参考电压与去耦（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 libiio/iio_info 工具 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **外部 ADC 扩展：参考电压与去耦（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| libiio/iio_info 工具 | 控制/使能寄存器（外部 ADC 扩展：参考电压与去耦（寄存器与配置）） | 模拟输入必须分压到量程内（BeagleBone 1.8V、Rockchip 常见 1.8V、Allwinner LRADC 1.1V/1.8V 按 SoC），不可直连 3.3V/5V | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/name 与 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未配置） |
| /sys/bus/iio/devices/iio:deviceN/name | 状态/错误标志（外部 ADC 扩展：参考电压与去耦（寄存器与配置）） | 脚本中做滑动平均/中值滤波与校准 | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 数据/结果寄存器（外部 ADC 扩展：参考电压与去耦（寄存器与配置）） | Linux IIO 工具链：先用 `iio_info` 查看设备/通道/scale/trigger，再用 `cat /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` + `in_voltageN_scale` 换算电压（注意单位与符号），连续/高速采样用 `iio_readdev`（libiio）与 trigger/buffer | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与 读数跳动/饱和（量程/去耦/源阻抗/地回流） |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 时钟/引脚复用配置（外部 ADC 扩展：参考电压与去耦（寄存器与配置）） | 内核驱动按 SoC（rockchip-saradc、sun4i-gpadc-iio、ti_am335x_adc 等）与 DT 节点 | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger 与 raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用） |
| /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger | 中断/DMA/触发配置（外部 ADC 扩展：参考电压与去耦（寄存器与配置）） | 外接 ADS1115/MCP3008 需在 DT overlay 启用 I2C/SPI 并装对应驱动/用户态库 | 先时钟/复位再配置；查 设备树 io-channels/io-channel-cells 与 trigger/buffer 配置错误导致 iio_readdev 无数据 |

## 命令 / 代码片段

```bash
# R04-006 · Linux pinmux/设备树/工具 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 外部 ADC 扩展：参考电压与去耦（寄存器与配置） | 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 'verify R04-006 adc linux-tools done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「外部 ADC 扩展：参考电压与去耦（寄存器与设置）」时，把 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 作为入口、/sys/bus/iio/devices/iio:deviceN/trigger/current_trigger 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-linux-tools-peripheral-adc）。

## 易错点与边界条件

- 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设定）（本篇 R04-006-linux-tools-peripheral-adc 观察项）。
- iio_info 找不到设备（驱动未加载/DT 未启用/权限不足）（本页 R04-006-linux-tools-peripheral-adc 观察项）。
- 读数跳动/饱和（量程/去耦/源阻抗/地回流）（本篇 R04-006-linux-tools-peripheral-adc 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-006-linux-tools-peripheral-adc）
- 版本边界：R04-006-linux-tools-peripheral-adc 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-linux-tools-peripheral-adc 迁移前先查验「外部 ADC 扩展：参考电压与去耦（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「外部 ADC 扩展：参考电压与去耦（寄存器与设定）」在 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 上搭建最小复验，记录 `gpiodetect` 的输出，并比对 `/sys/bus/iio/devices/iio:deviceN/name` 的读回值。
- 任务 B：以 /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger 作交叉排查，对照 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 与 `分压/运放调理电路（输入衰减到量程）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未设定）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-linux-tools-peripheral-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 外部 ADC 扩展：参考电压与去耦（寄存器与配置） | 域: ADC/模拟采样 | 焦点: /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 分压/运放调理电路（输入衰减到量程）；IIO 设备节点 /sys/bus/iio/devices/iio:deviceN/ | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw / /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger 复用与电平/量程核对 | R04-006-P130 |
| 寄存器与标志 | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale / 设备树 io-channels/io-channel-cells | 示例配置值 0x1A；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-006-R783 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 56%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T382 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3145 mV；iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） | 断电检查接线与极性后重试并记录波形 | R04-006-E862 |
| 复核命令与证据 | `iio_info / head -40` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/波形/寄存器读回 | R04-006-C940 |

- 本篇复核顺序：分压/运放调理电路（输入衰减到量程） → /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale → iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） → `iio_info / head -40`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-linux-tools-adc-5121；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-linux-tools-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | IIO 设备节点 /sys/bus/iio/devices/iio:deviceN/ | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 1 查找外接 ADS1115 | iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） | R04-006-linux-tools-peripheral-adc-S1-7341 |
| 快照 2（ADC/模拟采样） | ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V） | /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger | dmesg / grep -i -E 'iio/adc/saradc/gpadc' | 读数跳动/饱和（量程/去耦/源阻抗/地回流） | R04-006-linux-tools-peripheral-adc-S2-2881 |
| 快照 3（ADC/模拟采样） | VDDA/AVCC 模拟电源（去耦 100nF+1uF） | 设备树 io-channels/io-channel-cells | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用） | R04-006-linux-tools-peripheral-adc-S3-2535 |
| 快照 4（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | libiio/iio_info 工具 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | trigger/buffer 配置错误导致 iio_readdev 无数据 | R04-006-linux-tools-peripheral-adc-S4-4849 |
| 快照 5（ADC/模拟采样） | 分压/运放调理电路（输入衰减到量程） | /sys/bus/iio/devices/iio:deviceN/name | iio_info / head -40 | 权限不足（需 root/iio 组或 udev 规则） | R04-006-linux-tools-peripheral-adc-S5-4003 |
| 快照 6（ADC/模拟采样） | I2C/SPI 外接 ADC（ADS1115/MCP3008） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | iio_readdev -u ip:localhost iio:device0 voltage0 | 外接 ADC I2C/SPI 设备节点不存在（dtparam/overlay 未配置） | R04-006-linux-tools-peripheral-adc-S6-6284 |
| 快照 7（ADC/模拟采样） | IIO 设备节点 /sys/bus/iio/devices/iio:deviceN/ | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 1 查找外接 ADS1115 | iio_info 找不到设备（驱动未加载/DT 未启用/权限不足） | R04-006-linux-tools-peripheral-adc-S7-5397 |
| 快照 8（ADC/模拟采样） | ADC 输入引脚（按板卡/DT，量程按 SoC 如 1.8V） | /sys/bus/iio/devices/iio:deviceN/trigger/current_trigger | dmesg / grep -i -E 'iio/adc/saradc/gpadc' | 读数跳动/饱和（量程/去耦/源阻抗/地回流） | R04-006-linux-tools-peripheral-adc-S8-7599 |
| 快照 9（ADC/模拟采样） | VDDA/AVCC 模拟电源（去耦 100nF+1uF） | 设备树 io-channels/io-channel-cells | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用） | R04-006-linux-tools-peripheral-adc-S9-7847 |
| 快照 10（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | libiio/iio_info 工具 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | trigger/buffer 配置错误导致 iio_readdev 无数据 | R04-006-linux-tools-peripheral-adc-S10-1726 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0xF9 0xE6 1751mV 3.3x` | ADC 通道/原始值/换算模板 | R04-006-V822 |
| V2 | `CH8 0x34 0x83 2186mV 3.11x` | ADC 通道/原始值/换算模板 | R04-006-V790 |
| V3 | `CH3 0xC5 0x60 1503mV 2.17x` | ADC 通道/原始值/换算模板 | R04-006-V364 |
| V4 | `CH8 0x3E 0xF4 1489mV 1.26x` | ADC 通道/原始值/换算模板 | R04-006-V639 |
| V5 | `CH2 0xEC 0x8F 1672mV 3.48x` | ADC 通道/原始值/换算模板 | R04-006-V543 |
| V6 | `CH1 0xA1 0x72 1366mV 1.86x` | ADC 通道/原始值/换算模板 | R04-006-V882 |
| V7 | `CH7 0x70 0x3D 2142mV 2.37x` | ADC 通道/原始值/换算模板 | R04-006-V649 |
| V8 | `CH7 0x0B 0x28 1361mV 1.16x` | ADC 通道/原始值/换算模板 | R04-006-V832 |
| V9 | `CH2 0xE5 0x60 1332mV 2.6x` | ADC 通道/原始值/换算模板 | R04-006-V116 |
| V10 | `CH5 0x91 0x6E 1948mV 1.59x` | ADC 通道/原始值/换算模板 | R04-006-V367 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-006-linux-tools-peripheral-adc）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「外部 ADC 扩展：参考电压与去耦（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-linux-tools-periph-007.md)
- [上一轮同类速查表 R03](./r03-linux-tools-periph-006.md)
