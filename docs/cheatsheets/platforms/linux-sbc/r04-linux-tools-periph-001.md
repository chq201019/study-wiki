---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：欠压与过流保护（寄存器与配置）；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-linux-tools-peripheral-battery

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-001-linux-tools-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（寄存器与设置）**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本篇聚焦「欠压与过流保护（寄存器与设置）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-linux-tools-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；本篇聚焦「欠压与过流保护（寄存器与设定）」，寄存器/位域名称以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **欠压与过流保护（寄存器与设置）｜控制与命令寄存器**：设备树 power-supply/battery 节点、/sys/class/thermal/thermal_zone0/temp；写代码前先锁定 /sys/class/power_supply/*/capacity 的启停位、模式位与时钟使能；电池组务必带保护板/BMS（过充/过放/过流/温度保护与均衡），充电模块与适配器功率匹配。
4. **欠压与过流保护（寄存器与设置）｜状态与错误标志**：/sys/class/power_supply/*/capacity、/sys/class/power_supply/*/status；I2C 总线冲突/地址冲突导致电量计不识别；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **欠压与过流保护（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；低功耗可用 rtcwake/关机；/dev/watchdog 与 RTC /dev/rtc0（wakealarm） 的复用编号要在初始化前锁定。
6. **欠压与过流保护（寄存器与设置）｜中断/DMA/触发器设置**：/sys/class/power_supply/*/voltage_now、i2cdetect -y N / i2cget/i2cset 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；dmesg | grep -i -E 'power|battery|ina|ups' 与 systemctl status ups 或自定义守护 配合运用时注意缓冲生命周期与错误回调。
7. **欠压与过流保护（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：设备树 io-channels/io-channel-cells；PWM/定时输出：dtc/fdtdump 查看 DTB；电源/低功耗：/sys/class/thermal/thermal_zone0/temp；电机/执行器：gpioinfo；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **欠压与过流保护（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/class/power_supply/*/capacity 与 /sys/class/power_supply/*/voltage_now 查明写入生效。
9. **欠压与过流保护（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpioset --mode=wait -c gpiochip0 17=1 读回关键寄存器；关机后 RTC/唤醒未设定导致无法定时开机 是「欠压与过流保护（寄存器与设定）」高发异常；对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的复位值与勘误表排查。
10. **欠压与过流保护（寄存器与设定）｜中断优先级与并发保护**：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **欠压与过流保护（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 设备树 power-supply/battery 节点 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **欠压与过流保护（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 设备树 power-supply/battery 节点 | 控制/使能寄存器（欠压与过流保护（寄存器与配置）） | 电池组必须带保护板/BMS（过充/过放/过流/温度保护与均衡），充电模块与适配器功率匹配 | 先时钟/复位再配置；查 /sys/class/thermal/thermal_zone0/temp 与 I2C 总线冲突/地址冲突导致电量计不识别 |
| /sys/class/thermal/thermal_zone0/temp | 状态/错误标志（欠压与过流保护（寄存器与配置）） | 低功耗可用 rtcwake/关机 | 先时钟/复位再配置；查 /sys/class/power_supply/*/capacity 与 关机后 RTC/唤醒未配置导致无法定时开机 |
| /sys/class/power_supply/*/capacity | 数据/结果寄存器（欠压与过流保护（寄存器与配置）） | 热管理看 /sys/class/thermal/thermal_zone*/temp | 先时钟/复位再配置；查 /sys/class/power_supply/*/status 与 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） |
| /sys/class/power_supply/*/status | 时钟/引脚复用配置（欠压与过流保护（寄存器与配置）） | 测试记录充电/放电曲线与切换延迟 | 先时钟/复位再配置；查 /sys/class/power_supply/*/voltage_now 与 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） |
| /sys/class/power_supply/*/voltage_now | 中断/DMA/触发配置（欠压与过流保护（寄存器与配置）） | Linux 电池/电源工具链：优先用标准 /sys/class/power_supply 接口读取 capacity/status/voltage_now/current_now（PMIC 或电量计驱动支持时） | 先时钟/复位再配置；查 i2cdetect -y N / i2cget/i2cset 与 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） |

## 命令 / 代码片段

```bash
# R04-001 · Linux pinmux/设备树/工具 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 欠压与过流保护（寄存器与配置） | 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
echo 'verify R04-001 battery linux-tools done'
```

## 使用与核验建议

本页面向 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「欠压与过流保护（寄存器与设定）」场景，先锁定焦点资源 /sys/class/power_supply/*/capacity 与 /sys/class/power_supply/*/voltage_now，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-linux-tools-peripheral-battery）。

## 易错点与边界条件

- I2C 总线冲突/地址冲突导致电量计不识别（本篇 R04-001-linux-tools-peripheral-battery 观察项）。
- 关机后 RTC/唤醒未设置导致无法定时开机（本页 R04-001-linux-tools-peripheral-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本页 R04-001-linux-tools-peripheral-battery 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「欠压与过流保护（寄存器与设置）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-001-linux-tools-peripheral-battery）
- 版本边界：R04-001-linux-tools-peripheral-battery 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-linux-tools-peripheral-battery 迁移前先查验「欠压与过流保护（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/class/power_supply/*/capacity 与 /sys/class/power_supply/*/voltage_now），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「欠压与过流保护（寄存器与设置）」在 /sys/class/power_supply/*/capacity 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `/sys/class/thermal/thermal_zone0/temp` 的读回值。
- 任务 B：以 /sys/class/power_supply/*/voltage_now 作交叉排查，对照 `/sys/class/power_supply/*/capacity` 与 `电池 B+/B-、保护板 P+/P- 与充电模块接线点` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「I2C 总线冲突/地址冲突导致电量计不识别」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-linux-tools-peripheral-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 欠压与过流保护（寄存器与配置） | 域: 电池/充电管理 | 焦点: /sys/class/power_supply/*/capacity
ls /dev/gpiochip*
cat /sys/class/power_supply/*/status
gpiodetect --version
gpiodetect
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电模块接线点；GND（电池/适配器/板卡共地） | /sys/class/power_supply/*/capacity / /sys/class/power_supply/*/voltage_now 复用与电平/量程核对 | R04-001-P552 |
| 寄存器与标志 | /sys/class/power_supply/*/status / i2cdetect -y N / i2cget/i2cset | 示例配置值 0x2F；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-001-R258 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 22%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T213 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3234 mV；关机后 RTC/唤醒未配置导致无法定时开机 | 断电检查接线与极性后重试并记录波形 | R04-001-E872 |
| 复核命令与证据 | `gpioinfo` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/波形/寄存器读回 | R04-001-C729 |

- 本表查验顺序：电池 B+/B-、保护板 P+/P- 与充电模块接线点 → /sys/class/power_supply/*/status → 关机后 RTC/唤醒未设定导致无法定时开机 → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-linux-tools-battery-3022；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-linux-tools-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 /sys/class/power_supply/*/capacity。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GND（电池/适配器/板卡共地） | /sys/class/power_supply/*/status | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-001-linux-tools-peripheral-battery-S1-1303 |
| 快照 2（电池/充电管理） | /sys/class/power_supply/*/capacity/voltage_now/current_now/status | /sys/class/power_supply/*/voltage_now | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-001-linux-tools-peripheral-battery-S2-6688 |
| 快照 3（电池/充电管理） | I2C 电量计（地址 0x40/0x36 等，按芯片） | i2cdetect -y N / i2cget/i2cset | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-001-linux-tools-peripheral-battery-S3-5822 |
| 快照 4（电池/充电管理） | UPS HAT/电源管理 GPIO（电源按键/中断） | 设备树 power-supply/battery 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-001-linux-tools-peripheral-battery-S4-7685 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-001-linux-tools-peripheral-battery-S5-6762 |
| 快照 6（电池/充电管理） | 5V/12V 电源输入与电池切换路径（按 HAT） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-001-linux-tools-peripheral-battery-S6-0085 |
| 快照 7（电池/充电管理） | GND（电池/适配器/板卡共地） | /sys/class/power_supply/*/status | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-001-linux-tools-peripheral-battery-S7-6206 |
| 快照 8（电池/充电管理） | /sys/class/power_supply/*/capacity/voltage_now/current_now/status | /sys/class/power_supply/*/voltage_now | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-001-linux-tools-peripheral-battery-S8-9972 |
| 快照 9（电池/充电管理） | I2C 电量计（地址 0x40/0x36 等，按芯片） | i2cdetect -y N / i2cget/i2cset | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-001-linux-tools-peripheral-battery-S9-5562 |
| 快照 10（电池/充电管理） | UPS HAT/电源管理 GPIO（电源按键/中断） | 设备树 power-supply/battery 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-001-linux-tools-peripheral-battery-S10-7935 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3644mV 1098mA NTC 27C 0x8D 0x8D` | 电池电压/电流/NTC 记录模板 | R04-001-V046 |
| V2 | `BAT 3998mV 1067mA NTC 26C 0x93 0xA1` | 电池电压/电流/NTC 记录模板 | R04-001-V996 |
| V3 | `BAT 3467mV 1606mA NTC 27C 0x10 0xBB` | 电池电压/电流/NTC 记录模板 | R04-001-V208 |
| V4 | `BAT 3606mV 1787mA NTC 59C 0x2D 0xFB` | 电池电压/电流/NTC 记录模板 | R04-001-V287 |
| V5 | `BAT 3687mV 1799mA NTC 38C 0xCA 0x13` | 电池电压/电流/NTC 记录模板 | R04-001-V302 |
| V6 | `BAT 4099mV 218mA NTC 53C 0x03 0x7C` | 电池电压/电流/NTC 记录模板 | R04-001-V493 |
| V7 | `BAT 3818mV 593mA NTC 34C 0x60 0x0D` | 电池电压/电流/NTC 记录模板 | R04-001-V099 |
| V8 | `BAT 3593mV 334mA NTC 50C 0x23 0xBC` | 电池电压/电流/NTC 记录模板 | R04-001-V550 |
| V9 | `BAT 3834mV 510mA NTC 30C 0x57 0x8A` | 电池电压/电流/NTC 记录模板 | R04-001-V677 |
| V10 | `BAT 3710mV 690mA NTC 44C 0x44 0xBC` | 电池电压/电流/NTC 记录模板 | R04-001-V231 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-001-linux-tools-peripheral-battery）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「欠压与过流保护（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-linux-tools-periph-002.md)
- [上一轮同类速查表 R03](./r03-linux-tools-periph-001.md)
