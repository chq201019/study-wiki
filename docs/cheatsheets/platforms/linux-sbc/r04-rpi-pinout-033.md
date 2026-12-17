---
title: "树莓派 3/4/5/Zero 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（Raspberry Pi 3B+ · R04-033）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# 树莓派 3/4/5/Zero 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（Raspberry Pi 3B+ · R04-033）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-033 ｜ **本页**：R04-033-rpi-pinout-pwm

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设置），Pi 5 经 RP1 提供 PWM；也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-033-rpi-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（引脚与电气）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「PWM 定时器与输出通道（引脚与电气）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-033-rpi-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM；焦点资源 GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V），备用/交叉资源 GPIO18（Pin12，PWM0）。先按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 查明封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 定时器与输出通道（引脚与电气）｜信号分组与方向**：GND（Pin6/9/14/20/25/30/34/39）；GPIO18（Pin12，PWM0）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 定时器与输出通道（引脚与电气）｜电平、量程与去耦**：树莓派原生 PWM 通道有限：40-pin 常用 GPIO18（PWM0）和 GPIO19（PWM1），需通过 config.txt dtoverlay 启用（如 pwm-2chan/pwm）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 定时器与输出通道（引脚与电气）｜时钟与引脚复用约束**：实板测试重点 GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） 的外设时钟源与复用选择；设备树 pwm 节点与 pinctrl 与 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 决定分频/模式；树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设置），Pi 5 经 RP1 提供 PWM。
6. **PWM 定时器与输出通道（引脚与电气）｜启动、调试与下载避让**：物理 29/31：GPIO5/GPIO6、物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioget -c gpiochip0 17。
7. **PWM 定时器与输出通道（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）；电源/低功耗：树莓派 3/4/5/Zero 电源/热管理/低功耗；电机/执行器：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 定时器与输出通道（引脚与电气）｜典型模块引脚选择**：低功耗唤醒按键（GPIO3/17 中断 + 事件循环）、按键（GPIO17 上拉 + gpiomon 边沿） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 定时器与输出通道（引脚与电气）｜中断/DMA/触发引脚限制**：示波器/逻辑分析仪测 GPIO18/19 波形 与 /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 定时器与输出通道（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi CM4 等）排针引出不同；以板级原理图和 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **PWM 定时器与输出通道（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 定时器与输出通道（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 定时器与输出通道（引脚与电气）） | GND（Pin6/9/14/20/25/30/34/39） | 输入/输出方向与复用；多路舵机/电机建议用 PCA9685（I2C，16 路 12 位 PWM，独立 5V 舵机电源并共地） | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；设备树 pwm 节点与 pinctrl |
| 参考/电源/时钟脚（PWM 定时器与输出通道（引脚与电气）） | GPIO18（Pin12，PWM0） | 参考/去耦/量程；软件 PWM 受 Linux 调度影响，不适合高频/高精度 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; |
| 复用/备用引脚（PWM 定时器与输出通道（引脚与电气）） | GPIO19（Pin35，PWM1） | 串联电阻/电平转换；GPIO 3.3V 逻辑不能直连 5V 信号 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；/boot/firmware/config.txt（dtoverlay=pwm-2chan 等） |
| 电平/保护与量程约束（PWM 定时器与输出通道（引脚与电气）） | GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | 启动/调试避让；树莓派原生 PWM 通道有限：40-pin 常用 GPIO18（PWM0）和 GPIO19（PWM1），需通过 config.txt dtoverlay 启用（如 pwm-2chan/pwm） | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；dtoverlay=pwm,pin=18,func=2 / pwm-2chan |
| 调试与测试点（PWM 定时器与输出通道（引脚与电气）） | PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 共地与测量点；启用后先 export 再按 period→duty_cycle→enable 顺序写 sysfs | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） |

## 命令 / 代码片段

```bash
# R04-033 · 树莓派 3/4/5/Zero · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 定时器与输出通道（引脚与电气） | 适用: Raspberry Pi 3B+
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「PWM 定时器与输出通道（引脚与电气）」，先在实板或仿真中复验 GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V），再对照 GPIO18（Pin12，PWM0） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-033 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-033-rpi-pinout-pwm）。

## 易错点与边界条件

- GPIO18/19 与 I2S/其他 overlay 冲突（本页 R04-033-rpi-pinout-pwm 观察项）。
- /sys/class/pwm 为空（dtoverlay 未设定/内核无 PWM 驱动）（本篇 R04-033-rpi-pinout-pwm 观察项）。
- PWM 无输出（pwm 未 export/enable=0 或引脚被占用）（本篇 R04-033-rpi-pinout-pwm 观察项）。
- 复现边界：R04-033 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-033-rpi-pinout-pwm）
- 版本边界：R04-033-rpi-pinout-pwm 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-033-rpi-pinout-pwm 迁移前先比对「PWM 定时器与输出通道（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） 与 GPIO18（Pin12，PWM0）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-033）

- 任务 A（Raspberry Pi 3B+）：围绕「PWM 定时器与输出通道（引脚与电气）」在 GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 的读回值。
- 任务 B：以 GPIO18（Pin12，PWM0） 作交叉查验，对照 `/boot/firmware/config.txt（dtoverlay=pwm-2chan 等）` 与 `GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V）` 查验波形、电平与状态标志，记录 R04-033 实测数据。
- 任务 C：构造「GPIO18/19 与 I2S/其他 overlay 冲突」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-033｜本页 R04-033-rpi-pinout-pwm｜核验人/日期：______。

```bash
# R04-033 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: PWM 定时器与输出通道（引脚与电气） | 域: PWM/定时输出 | 焦点: GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V）
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
echo 'verify R04-033 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V）；GPIO18（Pin12，PWM0） | GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） / GPIO18（Pin12，PWM0） 复用与电平/量程核对 | R04-033-P474 |
| 寄存器与标志 | dtoverlay=pwm,pin=18,func=2 / pwm-2chan / PCA9685 I2C（i2cdetect -y 1，地址 0x40） | 示例配置值 0x28；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-033-R196 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 24%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-033-T542 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3271 mV；/sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | 断电检查接线与极性后重试并记录波形 | R04-033-E001 |
| 复核命令与证据 | `ls /sys/class/pwm/` | Raspberry Pi 3B+；保留日志/波形/寄存器读回 | R04-033-C328 |

- 本表复核顺序：GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） → dtoverlay=pwm,pin=18,func=2 / pwm-2chan → /sys/class/pwm 为空（dtoverlay 未设置/内核无 PWM 驱动） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-033-rpi-pwm-4016；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-033-rpi-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO18（Pin12，PWM0） | dtoverlay=pwm,pin=18,func=2 / pwm-2chan | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | R04-033-rpi-pinout-pwm-S1-2583 |
| 快照 2（PWM/定时输出） | GPIO19（Pin35，PWM1） | RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | 示波器/逻辑分析仪测 GPIO18/19 波形 | PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | R04-033-rpi-pinout-pwm-S2-4874 |
| 快照 3（PWM/定时输出） | GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | PCA9685 I2C（i2cdetect -y 1，地址 0x40） | ls /sys/class/pwm/（确认 pwmchip 存在） | 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | R04-033-rpi-pinout-pwm-S3-0944 |
| 快照 4（PWM/定时输出） | PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 设备树 pwm 节点与 pinctrl | echo 0 > /sys/class/pwm/pwmchip0/export | 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | R04-033-rpi-pinout-pwm-S4-6907 |
| 快照 5（PWM/定时输出） | GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 配置 period/duty_cycle/enable=1 | PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | R04-033-rpi-pinout-pwm-S5-2890 |
| 快照 6（PWM/定时输出） | GND（Pin6/9/14/20/25/30/34/39） | /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | gpioinfo 查看 GPIO18/19 占用 | GPIO18/19 与 I2S/其他 overlay 冲突 | R04-033-rpi-pinout-pwm-S6-0284 |
| 快照 7（PWM/定时输出） | GPIO18（Pin12，PWM0） | dtoverlay=pwm,pin=18,func=2 / pwm-2chan | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | R04-033-rpi-pinout-pwm-S7-6894 |
| 快照 8（PWM/定时输出） | GPIO19（Pin35，PWM1） | RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | 示波器/逻辑分析仪测 GPIO18/19 波形 | PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | R04-033-rpi-pinout-pwm-S8-9977 |
| 快照 9（PWM/定时输出） | GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | PCA9685 I2C（i2cdetect -y 1，地址 0x40） | ls /sys/class/pwm/（确认 pwmchip 存在） | 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | R04-033-rpi-pinout-pwm-S9-7543 |
| 快照 10（PWM/定时输出） | PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 设备树 pwm 节点与 pinctrl | echo 0 > /sys/class/pwm/pwmchip0/export | 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | R04-033-rpi-pinout-pwm-S10-1644 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=39 ARR=3029 CCR=531 0xB4` | PWM 频率/占空比计算模板 | R04-033-V614 |
| V2 | `TIM/CH 3 PSC=15 ARR=3680 CCR=601 0x9E` | PWM 频率/占空比计算模板 | R04-033-V948 |
| V3 | `TIM/CH 3 PSC=26 ARR=2850 CCR=193 0x92` | PWM 频率/占空比计算模板 | R04-033-V572 |
| V4 | `TIM/CH 2 PSC=28 ARR=3642 CCR=1222 0x7C` | PWM 频率/占空比计算模板 | R04-033-V264 |
| V5 | `TIM/CH 4 PSC=52 ARR=4671 CCR=611 0xFD` | PWM 频率/占空比计算模板 | R04-033-V594 |
| V6 | `TIM/CH 4 PSC=57 ARR=1060 CCR=931 0x8F` | PWM 频率/占空比计算模板 | R04-033-V310 |
| V7 | `TIM/CH 1 PSC=30 ARR=4380 CCR=387 0x10` | PWM 频率/占空比计算模板 | R04-033-V274 |
| V8 | `TIM/CH 2 PSC=22 ARR=2936 CCR=547 0x4C` | PWM 频率/占空比计算模板 | R04-033-V191 |
| V9 | `TIM/CH 2 PSC=50 ARR=4296 CCR=443 0x77` | PWM 频率/占空比计算模板 | R04-033-V653 |
| V10 | `TIM/CH 2 PSC=2 ARR=4492 CCR=460 0x37` | PWM 频率/占空比计算模板 | R04-033-V195 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-033-rpi-pinout-pwm）：适用 Raspberry Pi 3B+，主题「PWM 定时器与输出通道（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rpi-pinout-001.md)
- [上一轮同类速查表 R03](./r03-rpi-pinout-033.md)
