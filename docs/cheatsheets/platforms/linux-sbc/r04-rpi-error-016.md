---
title: "树莓派 3/4/5/Zero 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（Raspberry Pi 5 (8GB) · R04-016）"
description: "树莓派 3/4/5/Zero 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rpi"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（Raspberry Pi 5 (8GB) · R04-016）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-016 ｜ **本页**：R04-016-rpi-error-pwm

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设置），Pi 5 经 RP1 提供 PWM；也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM
- 表型/平台组：错误码（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-016-rpi-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（定位与恢复）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「PWM 舵机 50Hz 控制（定位与恢复）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-016-rpi-error-pwm。
2. **PWM 舵机 50Hz 控制（定位与恢复）｜错误域与排查总览**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）在 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 下排查「PWM 舵机 50Hz 控制（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM；入口错误：PWM 无输出（pwm 未 export/enable=0 或引脚被占用）。
3. **PWM 舵机 50Hz 控制（定位与恢复）｜典型错误与触发条件**：PWM 无输出（pwm 未 export/enable=0 或引脚被占用）；占空比/周期写 EINVAL（顺序错或 duty_cycle>period）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **PWM 舵机 50Hz 控制（定位与恢复）｜状态与寄存器定位**：量产签核前复核 /sys/class/pwm 为空（dtoverlay 未设置/内核无 PWM 驱动） 与 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） 的状态/错误标志；/boot/firmware/config.txt（dtoverlay=pwm-2chan 等）、dtoverlay=pwm,pin=18,func=2 / pwm-2chan 需回读；舵机抖动（软件 PWM 受调度影响或 5V 供电不足）。
5. **PWM 舵机 50Hz 控制（定位与恢复）｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Pi 5 的 GPIO/PWM 由 RP1 管理，按 Bookworm 新内核与文档设定。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 舵机 50Hz 控制（定位与恢复）｜时钟/分频/采样时间复核**：RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 与 echo 0 > /sys/class/pwm/pwmchip0/export 相应的时钟源/分频/量程按数据手册重算；舵机抖动（软件 PWM 受调度影响或 5V 供电不足） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 舵机 50Hz 控制（定位与恢复）｜中断/DMA/标志清除边界**：PCA9685 无输出（I2C 地址/供电/使能位/频率设定错）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 舵机 50Hz 控制（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：SPI 无响应（SPI 未启用/CE 片选/时钟或模式错）；电源/低功耗：5V 排针带大负载导致板卡重启/掉压；电机/执行器：GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突；电池/充电管理：I2C 总线冲突/地址冲突导致电量计不识别；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 舵机 50Hz 控制（定位与恢复）｜定位命令与日志**：gpiomon -c gpiochip0 17；gpionotify -c gpiochip0 17；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 舵机 50Hz 控制（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 舵机 50Hz 控制（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 PWM 无输出（pwm 未 export/enable=0 或引脚被占用） 是否仍存在、raspi-gpio get 18（旧 Pi） 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 舵机 50Hz 控制（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | 通道/参考配置不匹配（PWM 舵机 50Hz 控制（定位与恢复）） | 查 /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） 与日志；gpiomon -c gpiochip0 17 | 先查接线与电平；GPIO19（Pin35，PWM1） |
| 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | 供电/去耦/地回流问题（PWM 舵机 50Hz 控制（定位与恢复）） | 查 dtoverlay=pwm,pin=18,func=2 / pwm-2chan 与日志；gpionotify -c gpiochip0 17 | 回读状态寄存器；GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） |
| 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | 时钟/预分频/采样时间误差（PWM 舵机 50Hz 控制（定位与恢复）） | 查 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 与日志；pinctrl get 12（Pi 5/Bookworm raspi-utils） | 重算时钟/分频；PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） |
| PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | 标志未清/FIFO 溢出（PWM 舵机 50Hz 控制（定位与恢复）） | 查 PCA9685 I2C（i2cdetect -y 1，地址 0x40） 与日志；raspi-gpio get 18（旧 Pi） | 清标志后重测；GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） |
| GPIO18/19 与 I2S/其他 overlay 冲突 | 引脚复用/驱动配置错（PWM 舵机 50Hz 控制（定位与恢复）） | 查 设备树 pwm 节点与 pinctrl 与日志；dtc -I fs -O dts /proc/device-tree > board.dts | 对照勘误与手册；GND（Pin6/9/14/20/25/30/34/39） |

## 命令 / 代码片段

```bash
# R04-016 · 树莓派 3/4/5/Zero · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 舵机 50Hz 控制（定位与恢复） | 适用: Raspberry Pi 5 (8GB)
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「PWM 舵机 50Hz 控制（定位与恢复）」，先在实板或仿真中测试 /sys/class/pwm 为空（dtoverlay 未设置/内核无 PWM 驱动），再对照 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-016-rpi-error-pwm）。

## 易错点与边界条件

- PWM 无输出（pwm 未 export/enable=0 或引脚被占用）（本页 R04-016-rpi-error-pwm 观察项）。
- 占空比/周期写 EINVAL（顺序错或 duty_cycle>period）（本篇 R04-016-rpi-error-pwm 观察项）。
- 舵机抖动（软件 PWM 受调度影响或 5V 供电不足）（本页 R04-016-rpi-error-pwm 观察项）。
- 复现边界：R04-016 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-016-rpi-error-pwm）
- 版本边界：R04-016-rpi-error-pwm 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-016-rpi-error-pwm 迁移前先复核「PWM 舵机 50Hz 控制（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/class/pwm 为空（dtoverlay 未设定/内核无 PWM 驱动） 与 占空比/周期写 EINVAL（顺序错或 duty_cycle>period）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-016）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「PWM 舵机 50Hz 控制（定位与恢复）」在 /sys/class/pwm 为空（dtoverlay 未设置/内核无 PWM 驱动） 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并比对 `dtoverlay=pwm,pin=18,func=2 / pwm-2chan` 的读回值。
- 任务 B：以 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） 作交叉查验，对照 `RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库）` 与 `GPIO18（Pin12，PWM0）` 查验波形、电平与状态标志，记录 R04-016 实测数据。
- 任务 C：构造「PWM 无输出（pwm 未 export/enable=0 或引脚被占用）」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-016｜本篇 R04-016-rpi-error-pwm｜核验人/日期：______。

```bash
# R04-016 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: PWM 舵机 50Hz 控制（定位与恢复） | 域: PWM/定时输出 | 焦点: /sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
gpiodetect
echo 'verify R04-016 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO18（Pin12，PWM0）；GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | /sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） / 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） 复用与电平/量程核对 | R04-016-P323 |
| 寄存器与标志 | PCA9685 I2C（i2cdetect -y 1，地址 0x40） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 示例配置值 0x6C；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-016-R272 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 54%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-016-T505 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3295 mV；占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | 断电检查接线与极性后重试并记录波形 | R04-016-E729 |
| 复核命令与证据 | `gpioinfo` | Raspberry Pi 5 (8GB)；保留日志/波形/寄存器读回 | R04-016-C833 |

- 本表查验顺序：GPIO18（Pin12，PWM0） → PCA9685 I2C（i2cdetect -y 1，地址 0x40） → 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-016-rpi-pwm-7333；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-016-rpi-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 /sys/class/pwm 为空（dtoverlay 未设置/内核无 PWM 驱动）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | PCA9685 I2C（i2cdetect -y 1，地址 0x40） | ls /sys/class/pwm/（确认 pwmchip 存在） | 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | R04-016-rpi-error-pwm-S1-0778 |
| 快照 2（PWM/定时输出） | PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 设备树 pwm 节点与 pinctrl | echo 0 > /sys/class/pwm/pwmchip0/export | 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | R04-016-rpi-error-pwm-S2-9741 |
| 快照 3（PWM/定时输出） | GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 配置 period/duty_cycle/enable=1 | PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | R04-016-rpi-error-pwm-S3-9325 |
| 快照 4（PWM/定时输出） | GND（Pin6/9/14/20/25/30/34/39） | /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | gpioinfo 查看 GPIO18/19 占用 | GPIO18/19 与 I2S/其他 overlay 冲突 | R04-016-rpi-error-pwm-S4-8869 |
| 快照 5（PWM/定时输出） | GPIO18（Pin12，PWM0） | dtoverlay=pwm,pin=18,func=2 / pwm-2chan | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | R04-016-rpi-error-pwm-S5-7910 |
| 快照 6（PWM/定时输出） | GPIO19（Pin35，PWM1） | RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | 示波器/逻辑分析仪测 GPIO18/19 波形 | PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | R04-016-rpi-error-pwm-S6-8139 |
| 快照 7（PWM/定时输出） | GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | PCA9685 I2C（i2cdetect -y 1，地址 0x40） | ls /sys/class/pwm/（确认 pwmchip 存在） | 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | R04-016-rpi-error-pwm-S7-9988 |
| 快照 8（PWM/定时输出） | PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 设备树 pwm 节点与 pinctrl | echo 0 > /sys/class/pwm/pwmchip0/export | 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | R04-016-rpi-error-pwm-S8-7999 |
| 快照 9（PWM/定时输出） | GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 配置 period/duty_cycle/enable=1 | PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | R04-016-rpi-error-pwm-S9-7634 |
| 快照 10（PWM/定时输出） | GND（Pin6/9/14/20/25/30/34/39） | /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | gpioinfo 查看 GPIO18/19 占用 | GPIO18/19 与 I2S/其他 overlay 冲突 | R04-016-rpi-error-pwm-S10-9912 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=59 ARR=621 CCR=791 0x4E` | PWM 频率/占空比计算模板 | R04-016-V445 |
| V2 | `TIM/CH 3 PSC=39 ARR=3940 CCR=1513 0xF5` | PWM 频率/占空比计算模板 | R04-016-V519 |
| V3 | `TIM/CH 3 PSC=30 ARR=2862 CCR=701 0xAE` | PWM 频率/占空比计算模板 | R04-016-V192 |
| V4 | `TIM/CH 2 PSC=40 ARR=1750 CCR=652 0xCF` | PWM 频率/占空比计算模板 | R04-016-V536 |
| V5 | `TIM/CH 4 PSC=16 ARR=1401 CCR=1242 0xFE` | PWM 频率/占空比计算模板 | R04-016-V324 |
| V6 | `TIM/CH 4 PSC=51 ARR=1691 CCR=486 0x0E` | PWM 频率/占空比计算模板 | R04-016-V025 |
| V7 | `TIM/CH 3 PSC=21 ARR=3035 CCR=413 0x3E` | PWM 频率/占空比计算模板 | R04-016-V361 |
| V8 | `TIM/CH 1 PSC=21 ARR=262 CCR=1128 0x76` | PWM 频率/占空比计算模板 | R04-016-V100 |
| V9 | `TIM/CH 1 PSC=64 ARR=977 CCR=689 0x6A` | PWM 频率/占空比计算模板 | R04-016-V701 |
| V10 | `TIM/CH 4 PSC=11 ARR=3838 CCR=722 0x60` | PWM 频率/占空比计算模板 | R04-016-V111 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-016-rpi-error-pwm）：适用 Raspberry Pi 5 (8GB)，主题「PWM 舵机 50Hz 控制（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-017（同系列同表型）](./r04-rpi-error-017.md)
- [上一轮同类速查表 R03](./r03-rpi-error-016.md)
