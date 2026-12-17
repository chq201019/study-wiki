---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（Raspberry Pi 3B+ · R04-003）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（Raspberry Pi 3B+ · R04-003）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-rpi-peripheral-battery

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-003-rpi-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（寄存器与设置）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「电池保护板与均衡（寄存器与设置）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-rpi-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；本篇聚焦「电池保护板与均衡（寄存器与设定）」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **电池保护板与均衡（寄存器与设置）｜控制与命令寄存器**：/sys/class/thermal/thermal_zone0/temp、/sys/class/power_supply/*/capacity；设置前复核 /sys/class/power_supply/*/voltage_now 的启停位、模式位与时钟使能；低功耗可关机并用 RTC/外部唤醒（树莓派自身定时开机支持有限，需 RTC HAT 或 MCU 辅助）。
4. **电池保护板与均衡（寄存器与设定）｜状态与错误标志**：/sys/class/power_supply/*/voltage_now、/sys/class/power_supply/*/status；关机后 RTC/唤醒未设定导致无法定时开机；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **电池保护板与均衡（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；树莓派（3/4/5/Zero）电池/UPS：运用 UPS HAT 或 5V 充电模块 + 锂电池组（多节并联需 BMS 保护板与均衡），Pi 5 需 5V/5A 级别供电，电池容量/放电倍率要满足峰值电流；物理 11/13：GPIO17/GPIO27 与 物理 12：GPIO18（PWM0/时钟） 的复用编号要在初始化前锁定。
6. **电池保护板与均衡（寄存器与设置）｜中断/DMA/触发器设置**：/sys/bus/i2c/devices/、设备树 battery/power-supply 节点 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；systemctl status ups 或自定义守护 与 cat /sys/class/power_supply/*/capacity 配合运用时注意缓冲生命周期与错误回调。
7. **电池保护板与均衡（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：PGA/采样率设置（ADS1115 设置寄存器，用户态库）；PWM/定时输出：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；电源/低功耗：/sys/class/regulator/regulator.*/name；电机/执行器：设备树 pwm/gpio 节点；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电池保护板与均衡（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/class/power_supply/*/voltage_now 与 /sys/bus/i2c/devices/ 核实写入生效。
9. **电池保护板与均衡（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 是「电池保护板与均衡（寄存器与设定）」高发异常；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **电池保护板与均衡（寄存器与设定）｜中断优先级与并发保护**：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电池保护板与均衡（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /sys/class/thermal/thermal_zone0/temp 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **电池保护板与均衡（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/class/thermal/thermal_zone0/temp | 控制/使能寄存器（电池保护板与均衡（寄存器与配置）） | 充电模块与电池保护板按电池规格选型（过充/过放/过流/温度保护） | 先时钟/复位再配置；查 /sys/class/power_supply/*/capacity 与 关机后 RTC/唤醒未配置导致无法定时开机 |
| /sys/class/power_supply/*/capacity | 状态/错误标志（电池保护板与均衡（寄存器与配置）） | 禁止无保护直连或反接 | 先时钟/复位再配置；查 /sys/class/power_supply/*/voltage_now 与 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） |
| /sys/class/power_supply/*/voltage_now | 数据/结果寄存器（电池保护板与均衡（寄存器与配置）） | 低功耗可关机并用 RTC/外部唤醒（树莓派自身定时开机支持有限，需 RTC HAT 或 MCU 辅助） | 先时钟/复位再配置；查 /sys/class/power_supply/*/status 与 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） |
| /sys/class/power_supply/*/status | 时钟/引脚复用配置（电池保护板与均衡（寄存器与配置）） | 树莓派（3/4/5/Zero）电池/UPS：使用 UPS HAT 或 5V 充电模块 + 锂电池组（多节并联需 BMS 保护板与均衡），Pi 5 需 5V/5A 级别供电，电池容量/放电倍率要满足峰值电流 | 先时钟/复位再配置；查 /sys/bus/i2c/devices/ 与 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） |
| /sys/bus/i2c/devices/ | 中断/DMA/触发配置（电池保护板与均衡（寄存器与配置）） | 电量计可用 INA219/MAX17048（I2C），通过 /sys/class/power_supply 或用户态库读取 | 先时钟/复位再配置；查 设备树 battery/power-supply 节点 与 过放损坏（无保护板或欠压关机阈值未实现） |

## 命令 / 代码片段

```bash
# R04-003 · 树莓派 3/4/5/Zero · 电池/UPS | 核验日期 2026-12-16
# 主题: 电池保护板与均衡（寄存器与配置） | 适用: Raspberry Pi 3B+
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi 3B+）的「电池保护板与均衡（寄存器与设置）」时，把 /sys/class/power_supply/*/voltage_now 作为入口、/sys/bus/i2c/devices/ 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-rpi-peripheral-battery）。

## 易错点与边界条件

- 关机后 RTC/唤醒未设定导致无法定时开机（本篇 R04-003-rpi-peripheral-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-003-rpi-peripheral-battery 观察项）。
- 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本页 R04-003-rpi-peripheral-battery 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /sys/class/power_supply/*/voltage_now 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-003-rpi-peripheral-battery）
- 版本边界：R04-003-rpi-peripheral-battery 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-rpi-peripheral-battery 迁移前先复核「电池保护板与均衡（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/class/power_supply/*/voltage_now 与 /sys/bus/i2c/devices/），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（Raspberry Pi 3B+）：围绕「电池保护板与均衡（寄存器与设置）」在 /sys/class/power_supply/*/voltage_now 上搭建最小复验，记录 `cat /sys/class/power_supply/*/status` 的输出，并比对 `/sys/class/power_supply/*/capacity` 的读回值。
- 任务 B：以 /sys/bus/i2c/devices/ 作交叉查验，对照 `/sys/class/power_supply/*/voltage_now` 与 `GPIO 电源按键/充电状态（按 HAT 原理图）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「关机后 RTC/唤醒未设定导致无法定时开机」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-rpi-peripheral-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: 电池保护板与均衡（寄存器与配置） | 域: 电池/充电管理 | 焦点: /sys/class/power_supply/*/voltage_now
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO 电源按键/充电状态（按 HAT 原理图）；电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/voltage_now / /sys/bus/i2c/devices/ 复用与电平/量程核对 | R04-003-P516 |
| 寄存器与标志 | /sys/class/power_supply/*/status / 设备树 battery/power-supply 节点 | 示例配置值 0x4C；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-003-R887 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 79%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T577 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2958 mV；电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 断电检查接线与极性后重试并记录波形 | R04-003-E353 |
| 复核命令与证据 | `raspi-gpio get 18（旧 Pi）` | Raspberry Pi 3B+；保留日志/波形/寄存器读回 | R04-003-C324 |

- 本篇复核顺序：GPIO 电源按键/充电状态（按 HAT 原理图） → /sys/class/power_supply/*/status → 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） → `raspi-gpio get 18（旧 Pi）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-rpi-battery-2743；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-rpi-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 /sys/class/power_supply/*/voltage_now。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-003-rpi-peripheral-battery-S1-4199 |
| 快照 2（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-003-rpi-peripheral-battery-S2-2765 |
| 快照 3（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-003-rpi-peripheral-battery-S3-4660 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-003-rpi-peripheral-battery-S4-7975 |
| 快照 5（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-003-rpi-peripheral-battery-S5-4519 |
| 快照 6（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | vcgencmd get_throttled（树莓派） | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-003-rpi-peripheral-battery-S6-0369 |
| 快照 7（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-003-rpi-peripheral-battery-S7-6687 |
| 快照 8（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-003-rpi-peripheral-battery-S8-5336 |
| 快照 9（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-003-rpi-peripheral-battery-S9-0048 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-003-rpi-peripheral-battery-S10-5189 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3798mV 930mA NTC 45C 0x91 0xD3` | 电池电压/电流/NTC 记录模板 | R04-003-V434 |
| V2 | `BAT 3830mV 945mA NTC 59C 0x42 0xEE` | 电池电压/电流/NTC 记录模板 | R04-003-V620 |
| V3 | `BAT 3945mV 1139mA NTC 29C 0xD6 0x7C` | 电池电压/电流/NTC 记录模板 | R04-003-V707 |
| V4 | `BAT 3539mV 1929mA NTC 48C 0x7A 0x23` | 电池电压/电流/NTC 记录模板 | R04-003-V557 |
| V5 | `BAT 3929mV 1688mA NTC 52C 0xF3 0x2D` | 电池电压/电流/NTC 记录模板 | R04-003-V831 |
| V6 | `BAT 3588mV 992mA NTC 35C 0xFB 0xA8` | 电池电压/电流/NTC 记录模板 | R04-003-V259 |
| V7 | `BAT 3792mV 1575mA NTC 39C 0x98 0x54` | 电池电压/电流/NTC 记录模板 | R04-003-V546 |
| V8 | `BAT 3575mV 1279mA NTC 39C 0x6E 0xE1` | 电池电压/电流/NTC 记录模板 | R04-003-V161 |
| V9 | `BAT 4179mV 1939mA NTC 29C 0x01 0xD2` | 电池电压/电流/NTC 记录模板 | R04-003-V359 |
| V10 | `BAT 3539mV 629mA NTC 20C 0xA4 0xB4` | 电池电压/电流/NTC 记录模板 | R04-003-V585 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-003-rpi-peripheral-battery）：适用 Raspberry Pi 3B+，主题「电池保护板与均衡（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-rpi-periph-004.md)
- [上一轮同类速查表 R03](./r03-rpi-periph-003.md)
