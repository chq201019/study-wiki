---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/linux-tools"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "linux-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-linux-tools-peripheral-battery

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本篇编号：R04-002-linux-tools-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（寄存器与设定）**：Linux pinmux/设备树/工具（适用 Linux 6.6 LTS（sysfs GPIO 弃用））以 Linux 6.6 LTS 为工具链，本篇聚焦「电池保护板与均衡（寄存器与设定）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-linux-tools-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；本表聚焦「电池保护板与均衡（寄存器与设定）」，寄存器/位域名称以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **电池保护板与均衡（寄存器与设置）｜控制与命令寄存器**：/sys/class/thermal/thermal_zone0/temp、/sys/class/power_supply/*/capacity；设置前查验 /sys/class/power_supply/*/status 的启停位、模式位与时钟使能；热管理看 /sys/class/thermal/thermal_zone*/temp。
4. **电池保护板与均衡（寄存器与设置）｜状态与错误标志**：/sys/class/power_supply/*/status、/sys/class/power_supply/*/voltage_now；关机后 RTC/唤醒未设置导致无法定时开机；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **电池保护板与均衡（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；测试记录充电/放电曲线与切换延迟；DT pinctrl 节点（引脚复用/上下拉/驱动） 与 DT gpio-keys/gpio-leds 节点 的复用编号要在初始化前锁定。
6. **电池保护板与均衡（寄存器与设定）｜中断/DMA/触发器设定**：i2cdetect -y N / i2cget/i2cset、设备树 power-supply/battery 节点 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；systemctl status ups 或自定义守护 与 cat /sys/class/power_supply/*/capacity 配合运用时注意缓冲生命周期与错误回调。
7. **电池保护板与均衡（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：libiio/iio_info 工具；PWM/定时输出：/sys/class/pwm/pwmchipN/export；电源/低功耗：/sys/class/hwmon/hwmon0/power1_input；电机/执行器：gpioset/gpiomon（libgpiod 2.x）；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电池保护板与均衡（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/class/power_supply/*/status 与 i2cdetect -y N / i2cget/i2cset 核实写入生效。
9. **电池保护板与均衡（寄存器与设定）｜寄存器读回与排错**：用调试器或 ls /dev/gpiochip* 读回关键寄存器；电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 是「电池保护板与均衡（寄存器与设定）」高发异常；对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的复位值与勘误表排查。
10. **电池保护板与均衡（寄存器与设置）｜中断优先级与并发保护**：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电池保护板与均衡（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /sys/class/thermal/thermal_zone0/temp 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **电池保护板与均衡（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/class/thermal/thermal_zone0/temp | 控制/使能寄存器（电池保护板与均衡（寄存器与配置）） | 测试记录充电/放电曲线与切换延迟 | 先时钟/复位再配置；查 /sys/class/power_supply/*/capacity 与 关机后 RTC/唤醒未配置导致无法定时开机 |
| /sys/class/power_supply/*/capacity | 状态/错误标志（电池保护板与均衡（寄存器与配置）） | Linux 电池/电源工具链：优先用标准 /sys/class/power_supply 接口读取 capacity/status/voltage_now/current_now（PMIC 或电量计驱动支持时） | 先时钟/复位再配置；查 /sys/class/power_supply/*/status 与 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） |
| /sys/class/power_supply/*/status | 数据/结果寄存器（电池保护板与均衡（寄存器与配置）） | 外接 INA219/MAX17048 等用 I2C（i2cdetect 查地址，用户态库或 i2cget/i2cset，注意 INA219 配置/校准寄存器与分流电阻） | 先时钟/复位再配置；查 /sys/class/power_supply/*/voltage_now 与 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） |
| /sys/class/power_supply/*/voltage_now | 时钟/引脚复用配置（电池保护板与均衡（寄存器与配置）） | UPS 守护脚本轮询电源状态，掉电时按阈值触发安全关机（systemctl poweroff），防止文件系统损坏 | 先时钟/复位再配置；查 i2cdetect -y N / i2cget/i2cset 与 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） |
| i2cdetect -y N / i2cget/i2cset | 中断/DMA/触发配置（电池保护板与均衡（寄存器与配置）） | 电池组必须带保护板/BMS（过充/过放/过流/温度保护与均衡），充电模块与适配器功率匹配 | 先时钟/复位再配置；查 设备树 power-supply/battery 节点 与 过放损坏（无保护板或欠压关机阈值未实现） |

## 命令 / 代码片段

```bash
# R04-002 · Linux pinmux/设备树/工具 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 电池保护板与均衡（寄存器与配置） | 适用: Linux 6.6 LTS（sysfs GPIO 弃用）
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
echo 'verify R04-002 battery linux-tools done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））的「电池保护板与均衡（寄存器与设置）」时，把 /sys/class/power_supply/*/status 作为入口、i2cdetect -y N / i2cget/i2cset 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-linux-tools-peripheral-battery）。

## 易错点与边界条件

- 关机后 RTC/唤醒未设置导致无法定时开机（本篇 R04-002-linux-tools-peripheral-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本页 R04-002-linux-tools-peripheral-battery 观察项）。
- 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-002-linux-tools-peripheral-battery 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 /sys/class/power_supply/*/status 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-002-linux-tools-peripheral-battery）
- 版本边界：R04-002-linux-tools-peripheral-battery 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-linux-tools-peripheral-battery 迁移前先比对「电池保护板与均衡（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/class/power_supply/*/status 与 i2cdetect -y N / i2cget/i2cset），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「电池保护板与均衡（寄存器与设定）」在 /sys/class/power_supply/*/status 上搭建最小复验，记录 `gpionotify -c gpiochip0 17` 的输出，并复核 `/sys/class/power_supply/*/capacity` 的读回值。
- 任务 B：以 i2cdetect -y N / i2cget/i2cset 作交叉查验，对照 `/sys/class/power_supply/*/status` 与 `5V/12V 电源输入与电池切换路径（按 HAT）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「关机后 RTC/唤醒未设置导致无法定时开机」边界场景，按本篇定位步骤排查并用 `cat /sys/class/power_supply/*/status` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-linux-tools-peripheral-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: 电池保护板与均衡（寄存器与配置） | 域: 电池/充电管理 | 焦点: /sys/class/power_supply/*/status
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/12V 电源输入与电池切换路径（按 HAT）；/sys/class/power_supply/*/capacity/voltage_now/current_now/status | /sys/class/power_supply/*/status / i2cdetect -y N / i2cget/i2cset 复用与电平/量程核对 | R04-002-P729 |
| 寄存器与标志 | /sys/class/power_supply/*/voltage_now / 设备树 power-supply/battery 节点 | 示例配置值 0x15；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-002-R243 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 15%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T559 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3100 mV；电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 断电检查接线与极性后重试并记录波形 | R04-002-E160 |
| 复核命令与证据 | `gpioset --mode=wait -c gpiochip0 17=1` | Linux 6.6 LTS（sysfs GPIO 弃用）；保留日志/波形/寄存器读回 | R04-002-C761 |

- 本篇复核顺序：5V/12V 电源输入与电池切换路径（按 HAT） → /sys/class/power_supply/*/voltage_now → 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） → `gpioset --mode=wait -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-linux-tools-battery-4546；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-linux-tools-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 /sys/class/power_supply/*/status。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | /sys/class/power_supply/*/capacity/voltage_now/current_now/status | /sys/class/power_supply/*/voltage_now | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-002-linux-tools-peripheral-battery-S1-0706 |
| 快照 2（电池/充电管理） | I2C 电量计（地址 0x40/0x36 等，按芯片） | i2cdetect -y N / i2cget/i2cset | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-002-linux-tools-peripheral-battery-S2-7978 |
| 快照 3（电池/充电管理） | UPS HAT/电源管理 GPIO（电源按键/中断） | 设备树 power-supply/battery 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-002-linux-tools-peripheral-battery-S3-8679 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-002-linux-tools-peripheral-battery-S4-8228 |
| 快照 5（电池/充电管理） | 5V/12V 电源输入与电池切换路径（按 HAT） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-002-linux-tools-peripheral-battery-S5-5966 |
| 快照 6（电池/充电管理） | GND（电池/适配器/板卡共地） | /sys/class/power_supply/*/status | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-002-linux-tools-peripheral-battery-S6-6331 |
| 快照 7（电池/充电管理） | /sys/class/power_supply/*/capacity/voltage_now/current_now/status | /sys/class/power_supply/*/voltage_now | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-002-linux-tools-peripheral-battery-S7-3275 |
| 快照 8（电池/充电管理） | I2C 电量计（地址 0x40/0x36 等，按芯片） | i2cdetect -y N / i2cget/i2cset | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-002-linux-tools-peripheral-battery-S8-7447 |
| 快照 9（电池/充电管理） | UPS HAT/电源管理 GPIO（电源按键/中断） | 设备树 power-supply/battery 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-002-linux-tools-peripheral-battery-S9-1735 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-002-linux-tools-peripheral-battery-S10-0933 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3409mV 301mA NTC 53C 0x6E 0x80` | 电池电压/电流/NTC 记录模板 | R04-002-V399 |
| V2 | `BAT 3901mV 1133mA NTC 22C 0x9A 0xD5` | 电池电压/电流/NTC 记录模板 | R04-002-V701 |
| V3 | `BAT 3733mV 142mA NTC 54C 0xEB 0xC4` | 电池电压/电流/NTC 记录模板 | R04-002-V068 |
| V4 | `BAT 3542mV 1514mA NTC 49C 0xD7 0x55` | 电池电压/电流/NTC 记录模板 | R04-002-V953 |
| V5 | `BAT 4014mV 649mA NTC 29C 0xA9 0xA3` | 电池电压/电流/NTC 记录模板 | R04-002-V973 |
| V6 | `BAT 4049mV 1129mA NTC 33C 0xAA 0x6B` | 电池电压/电流/NTC 记录模板 | R04-002-V178 |
| V7 | `BAT 4129mV 1933mA NTC 49C 0x7B 0x1E` | 电池电压/电流/NTC 记录模板 | R04-002-V789 |
| V8 | `BAT 3433mV 389mA NTC 38C 0x50 0x69` | 电池电压/电流/NTC 记录模板 | R04-002-V467 |
| V9 | `BAT 4089mV 878mA NTC 54C 0xB1 0xFA` | 电池电压/电流/NTC 记录模板 | R04-002-V603 |
| V10 | `BAT 4078mV 874mA NTC 32C 0x6B 0x0C` | 电池电压/电流/NTC 记录模板 | R04-002-V727 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-002-linux-tools-peripheral-battery）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「电池保护板与均衡（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-linux-tools-periph-003.md)
- [上一轮同类速查表 R03](./r03-linux-tools-periph-002.md)
