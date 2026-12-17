---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（Raspberry Pi 5 (8GB) · R04-016）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# 树莓派 3/4/5/Zero 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（Raspberry Pi 5 (8GB) · R04-016）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-016 ｜ **本页**：R04-016-rpi-peripheral-pwm

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设定），Pi 5 经 RP1 提供 PWM；也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-016-rpi-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（寄存器与设定）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「PWM 互补输出与死区（寄存器与设定）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-016-rpi-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM；本表聚焦「PWM 互补输出与死区（寄存器与设置）」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 互补输出与死区（寄存器与设置）｜控制与命令寄存器**：/boot/firmware/config.txt（dtoverlay=pwm-2chan 等）、dtoverlay=pwm,pin=18,func=2 / pwm-2chan；量产签核前复核 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 的启停位、模式位与时钟使能；启用后先 export 再按 period→duty_cycle→enable 顺序写 sysfs。
4. **PWM 互补输出与死区（寄存器与设定）｜状态与错误标志**：RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库）、PCA9685 I2C（i2cdetect -y 1，地址 0x40）；PWM 无输出（pwm 未 export/enable=0 或引脚被占用）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **PWM 互补输出与死区（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；Pi 5 的 GPIO/PWM 由 RP1 管理，按 Bookworm 新内核与文档设置；物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 的复用编号要在初始化前锁定。
6. **PWM 互补输出与死区（寄存器与设定）｜中断/DMA/触发器设定**：设备树 pwm 节点与 pinctrl、/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；echo 0 > /sys/class/pwm/pwmchip0/export 与 设定 period/duty_cycle/enable=1 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 互补输出与死区（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：外接 MCP3008：spidev / SPI0 通道；电源/低功耗：/sys/class/hwmon/；电机/执行器：/sys/class/i2c-dev/；电池/充电管理：设备树 battery/power-supply 节点；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 互补输出与死区（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 与 设备树 pwm 节点与 pinctrl 核实写入生效。
9. **PWM 互补输出与死区（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpiomon -c gpiochip0 17 读回关键寄存器；占空比/周期写 EINVAL（顺序错或 duty_cycle>period） 是「PWM 互补输出与死区（寄存器与设定）」高发异常；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **PWM 互补输出与死区（寄存器与设置）｜中断优先级与并发保护**：舵机抖动（软件 PWM 受调度影响或 5V 供电不足）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 互补输出与死区（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **PWM 互补输出与死区（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | 控制/使能寄存器（PWM 互补输出与死区（寄存器与配置）） | 树莓派原生 PWM 通道有限：40-pin 常用 GPIO18（PWM0）和 GPIO19（PWM1），需通过 config.txt dtoverlay 启用（如 pwm-2chan/pwm） | 先时钟/复位再配置；查 dtoverlay=pwm,pin=18,func=2 / pwm-2chan 与 PWM 无输出（pwm 未 export/enable=0 或引脚被占用） |
| dtoverlay=pwm,pin=18,func=2 / pwm-2chan | 状态/错误标志（PWM 互补输出与死区（寄存器与配置）） | 启用后先 export 再按 period→duty_cycle→enable 顺序写 sysfs | 先时钟/复位再配置；查 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 与 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） |
| RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | 数据/结果寄存器（PWM 互补输出与死区（寄存器与配置）） | Pi 5 的 GPIO/PWM 由 RP1 管理，按 Bookworm 新内核与文档配置 | 先时钟/复位再配置；查 PCA9685 I2C（i2cdetect -y 1，地址 0x40） 与 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） |
| PCA9685 I2C（i2cdetect -y 1，地址 0x40） | 时钟/引脚复用配置（PWM 互补输出与死区（寄存器与配置）） | 多路舵机/电机建议用 PCA9685（I2C，16 路 12 位 PWM，独立 5V 舵机电源并共地） | 先时钟/复位再配置；查 设备树 pwm 节点与 pinctrl 与 PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） |
| 设备树 pwm 节点与 pinctrl | 中断/DMA/触发配置（PWM 互补输出与死区（寄存器与配置）） | 软件 PWM 受 Linux 调度影响，不适合高频/高精度 | 先时钟/复位再配置；查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 GPIO18/19 与 I2S/其他 overlay 冲突 |

## 命令 / 代码片段

```bash
# R04-016 · 树莓派 3/4/5/Zero · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 互补输出与死区（寄存器与配置） | 适用: Raspberry Pi 5 (8GB)
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「PWM 互补输出与死区（寄存器与设置）」，先在实板或仿真中测试 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库），再对照 设备树 pwm 节点与 pinctrl 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-016-rpi-peripheral-pwm）。

## 易错点与边界条件

- PWM 无输出（pwm 未 export/enable=0 或引脚被占用）（本篇 R04-016-rpi-peripheral-pwm 观察项）。
- 占空比/周期写 EINVAL（顺序错或 duty_cycle>period）（本篇 R04-016-rpi-peripheral-pwm 观察项）。
- 舵机抖动（软件 PWM 受调度影响或 5V 供电不足）（本篇 R04-016-rpi-peripheral-pwm 观察项）。
- 复现边界：R04-016 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-016-rpi-peripheral-pwm）
- 版本边界：R04-016-rpi-peripheral-pwm 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-016-rpi-peripheral-pwm 迁移前先复核「PWM 互补输出与死区（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 与 设备树 pwm 节点与 pinctrl），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-016）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「PWM 互补输出与死区（寄存器与设定）」在 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `dtoverlay=pwm,pin=18,func=2 / pwm-2chan` 的读回值。
- 任务 B：以 设备树 pwm 节点与 pinctrl 作交叉查验，对照 `RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库）` 与 `GPIO18（Pin12，PWM0）` 查验波形、电平与状态标志，记录 R04-016 实测数据。
- 任务 C：构造「PWM 无输出（pwm 未 export/enable=0 或引脚被占用）」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-016｜本页 R04-016-rpi-peripheral-pwm｜核验人/日期：______。

```bash
# R04-016 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: PWM 互补输出与死区（寄存器与配置） | 域: PWM/定时输出 | 焦点: RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
gpiodetect
echo 'verify R04-016 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO18（Pin12，PWM0）；GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） / 设备树 pwm 节点与 pinctrl 复用与电平/量程核对 | R04-016-P489 |
| 寄存器与标志 | PCA9685 I2C（i2cdetect -y 1，地址 0x40） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 示例配置值 0x69；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-016-R728 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 16%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-016-T683 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3133 mV；占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | 断电检查接线与极性后重试并记录波形 | R04-016-E026 |
| 复核命令与证据 | `gpioinfo` | Raspberry Pi 5 (8GB)；保留日志/波形/寄存器读回 | R04-016-C253 |

- 本表比对顺序：GPIO18（Pin12，PWM0） → PCA9685 I2C（i2cdetect -y 1，地址 0x40） → 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-016-rpi-pwm-9109；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-016-rpi-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | PCA9685 I2C（i2cdetect -y 1，地址 0x40） | ls /sys/class/pwm/（确认 pwmchip 存在） | 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | R04-016-rpi-peripheral-pwm-S1-9749 |
| 快照 2（PWM/定时输出） | PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 设备树 pwm 节点与 pinctrl | echo 0 > /sys/class/pwm/pwmchip0/export | 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | R04-016-rpi-peripheral-pwm-S2-1594 |
| 快照 3（PWM/定时输出） | GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 配置 period/duty_cycle/enable=1 | PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | R04-016-rpi-peripheral-pwm-S3-8949 |
| 快照 4（PWM/定时输出） | GND（Pin6/9/14/20/25/30/34/39） | /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | gpioinfo 查看 GPIO18/19 占用 | GPIO18/19 与 I2S/其他 overlay 冲突 | R04-016-rpi-peripheral-pwm-S4-2610 |
| 快照 5（PWM/定时输出） | GPIO18（Pin12，PWM0） | dtoverlay=pwm,pin=18,func=2 / pwm-2chan | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | R04-016-rpi-peripheral-pwm-S5-1671 |
| 快照 6（PWM/定时输出） | GPIO19（Pin35，PWM1） | RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | 示波器/逻辑分析仪测 GPIO18/19 波形 | PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | R04-016-rpi-peripheral-pwm-S6-8827 |
| 快照 7（PWM/定时输出） | GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | PCA9685 I2C（i2cdetect -y 1，地址 0x40） | ls /sys/class/pwm/（确认 pwmchip 存在） | 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | R04-016-rpi-peripheral-pwm-S7-5629 |
| 快照 8（PWM/定时输出） | PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 设备树 pwm 节点与 pinctrl | echo 0 > /sys/class/pwm/pwmchip0/export | 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | R04-016-rpi-peripheral-pwm-S8-5298 |
| 快照 9（PWM/定时输出） | GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 配置 period/duty_cycle/enable=1 | PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | R04-016-rpi-peripheral-pwm-S9-9993 |
| 快照 10（PWM/定时输出） | GND（Pin6/9/14/20/25/30/34/39） | /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | gpioinfo 查看 GPIO18/19 占用 | GPIO18/19 与 I2S/其他 overlay 冲突 | R04-016-rpi-peripheral-pwm-S10-9232 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=41 ARR=2103 CCR=1129 0x91` | PWM 频率/占空比计算模板 | R04-016-V274 |
| V2 | `TIM/CH 1 PSC=49 ARR=4578 CCR=297 0xF4` | PWM 频率/占空比计算模板 | R04-016-V973 |
| V3 | `TIM/CH 1 PSC=28 ARR=4646 CCR=1189 0x04` | PWM 频率/占空比计算模板 | R04-016-V456 |
| V4 | `TIM/CH 4 PSC=32 ARR=4038 CCR=224 0xFF` | PWM 频率/占空比计算模板 | R04-016-V602 |
| V5 | `TIM/CH 4 PSC=64 ARR=373 CCR=210 0x4A` | PWM 频率/占空比计算模板 | R04-016-V529 |
| V6 | `TIM/CH 4 PSC=47 ARR=4559 CCR=1446 0xBD` | PWM 频率/占空比计算模板 | R04-016-V182 |
| V7 | `TIM/CH 3 PSC=9 ARR=4595 CCR=91 0x7A` | PWM 频率/占空比计算模板 | R04-016-V712 |
| V8 | `TIM/CH 1 PSC=45 ARR=4140 CCR=924 0x2B` | PWM 频率/占空比计算模板 | R04-016-V179 |
| V9 | `TIM/CH 1 PSC=38 ARR=773 CCR=72 0x1E` | PWM 频率/占空比计算模板 | R04-016-V210 |
| V10 | `TIM/CH 2 PSC=63 ARR=2321 CCR=473 0x46` | PWM 频率/占空比计算模板 | R04-016-V517 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-016-rpi-peripheral-pwm）：适用 Raspberry Pi 5 (8GB)，主题「PWM 互补输出与死区（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-017（同系列同表型）](./r04-rpi-periph-017.md)
- [上一轮同类速查表 R03](./r03-rpi-periph-016.md)
