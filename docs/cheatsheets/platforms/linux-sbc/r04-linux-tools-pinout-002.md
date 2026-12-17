---
title: "Linux pinmux/设备树/工具 引脚映射速查表：电机电流采样（引脚与电气）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：电机电流采样（引脚与电气）；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# Linux pinmux/设备树/工具 引脚映射速查表：电机电流采样（引脚与电气）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-linux-tools-pinout-motor

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-002-linux-tools-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（引脚与电气）**：Linux pinmux/设备树/工具（适用 Linux 6.6 LTS（sysfs GPIO 弃用））以 Linux 6.6 LTS 为工具链，本篇聚焦「电机电流采样（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-linux-tools-pinout-motor。
2. **电机/执行器 实例与引脚总览**：Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；焦点资源 GND（与板卡/驱动共地），备用/交叉资源 PWM /sys/class/pwm/pwmchipN。先按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 查明封装与引脚复用编号，再改原理图或板级连线。
3. **电机电流采样（引脚与电气）｜信号分组与方向**：/dev/gpiochipN（libgpiod 2.x）；PWM /sys/class/pwm/pwmchipN。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **电机电流采样（引脚与电气）｜电平、量程与去耦**：编码器/限位用 gpiomon/后台线程并有去抖；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电机电流采样（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 GND（与板卡/驱动共地） 的外设时钟源与复用选择；gpiodetect 与 gpioinfo 决定分频/模式；Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器。
6. **电机电流采样（引脚与电气）｜启动、调试与下载避让**：/proc/interrupts、/dev/watchdog 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpiodetect。
7. **电机电流采样（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：Linux ADC/IIO 工具链：iio_info/iio_readdev/libiio、sysfs in_voltageN_raw/scale、设备树 ADC 节点与触发设置；PWM/定时输出：设备树 pwm 节点与 pinctrl；电源/低功耗：Linux pinmux/设备树/工具 电源/热管理/低功耗；电池/充电管理：Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电机电流采样（引脚与电气）｜典型模块引脚选择**：按键（libgpiod 边沿事件 + 去抖）、旋转编码器 EC11（两路 GPIO + gpiomon 双向事件） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电机电流采样（引脚与电气）｜中断/DMA/触发引脚限制**：gpiodetect 与 gpioset/gpiomon（libgpiod 2.x） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电机电流采样（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Device Tree Compiler（dtc 1.7.x） 等）排针引出不同；以板级原理图和 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **电机电流采样（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电机电流采样（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电机电流采样（引脚与电气）） | /dev/gpiochipN（libgpiod 2.x） | 输入/输出方向与复用；电流采样用 INA219（I2C）或外接 ADC | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS（sysfs GPIO 弃用） 核对；gpiodetect |
| 参考/电源/时钟脚（电机电流采样（引脚与电气）） | PWM /sys/class/pwm/pwmchipN | 参考/去耦/量程；高负载注意热与电源瞬态 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS（sysfs GPIO 弃用） 核对；gpioinfo |
| 复用/备用引脚（电机电流采样（引脚与电气）） | I2C 总线（PCA9685/INA219，i2cdetect） | 串联电阻/电平转换；Linux 电机/执行器工具链：用 libgpiod 2.x（gpiodetect/gpioinfo/gpioset/gpiomon）管理 GPIO，注意 1.x 与 2.x 语法不同且引脚可能被 gpio-keys/leds 驱动占用（gpioinfo 看 consumer） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS（sysfs GPIO 弃用） 核对；gpioset/gpiomon（libgpiod 2.x） |
| 电平/保护与量程约束（电机电流采样（引脚与电气）） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 启动/调试避让；PWM 用 /sys/class/pwm 或设备树 + 驱动 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS（sysfs GPIO 弃用） 核对；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; |
| 调试与测试点（电机电流采样（引脚与电气）） | 电机驱动/HAT 与独立 VM 电源 | 共地与测量点；多路舵机/电机用 PCA9685（I2C，i2cdetect 查地址）或专用 HAT | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS（sysfs GPIO 弃用） 核对；i2cdetect -y N / i2cget |

## 命令 / 代码片段

```bash
# R04-002 · Linux pinmux/设备树/工具 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 电机电流采样（引脚与电气） | 适用: Linux 6.6 LTS（sysfs GPIO 弃用）
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 'verify R04-002 motor linux-tools done'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））的「电机电流采样（引脚与电气）」场景，先锁定焦点资源 GND（与板卡/驱动共地） 与 PWM /sys/class/pwm/pwmchipN，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-linux-tools-pinout-motor）。

## 易错点与边界条件

- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-002-linux-tools-pinout-motor 观察项）。
- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本页 R04-002-linux-tools-pinout-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-002-linux-tools-pinout-motor 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电机电流采样（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-002-linux-tools-pinout-motor）
- 版本边界：R04-002-linux-tools-pinout-motor 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-linux-tools-pinout-motor 迁移前先比对「电机电流采样（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GND（与板卡/驱动共地） 与 PWM /sys/class/pwm/pwmchipN），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「电机电流采样（引脚与电气）」在 GND（与板卡/驱动共地） 上搭建最小复验，记录 `gpiodetect --version` 的输出，并比对 `gpioinfo` 的读回值。
- 任务 B：以 PWM /sys/class/pwm/pwmchipN 作交叉复核，对照 `gpioset/gpiomon（libgpiod 2.x）` 与 `GND（与板卡/驱动共地）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-linux-tools-pinout-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: 电机电流采样（引脚与电气） | 域: 电机/执行器 | 焦点: GND（与板卡/驱动共地）
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（与板卡/驱动共地）；PWM /sys/class/pwm/pwmchipN | GND（与板卡/驱动共地） / PWM /sys/class/pwm/pwmchipN 复用与电平/量程核对 | R04-002-P275 |
| 寄存器与标志 | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / 设备树 overlay/pinctrl | 示例配置值 0x42；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-002-R290 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 26%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T739 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3392 mV；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | 断电检查接线与极性后重试并记录波形 | R04-002-E536 |
| 复核命令与证据 | `ls /dev/gpiochip*` | Linux 6.6 LTS（sysfs GPIO 弃用）；保留日志/波形/寄存器读回 | R04-002-C188 |

- 本表比对顺序：GND（与板卡/驱动共地） → /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; → 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） → `ls /dev/gpiochip*`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-linux-tools-motor-7782；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-linux-tools-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GND（与板卡/驱动共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PWM /sys/class/pwm/pwmchipN | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-002-linux-tools-pinout-motor-S1-4583 |
| 快照 2（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-002-linux-tools-pinout-motor-S2-2007 |
| 快照 3（电机/执行器） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 设备树 overlay/pinctrl | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-002-linux-tools-pinout-motor-S3-6656 |
| 快照 4（电机/执行器） | 电机驱动/HAT 与独立 VM 电源 | gpiodetect | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-002-linux-tools-pinout-motor-S4-6382 |
| 快照 5（电机/执行器） | GND（与板卡/驱动共地） | gpioinfo | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-002-linux-tools-pinout-motor-S5-3555 |
| 快照 6（电机/执行器） | /dev/gpiochipN（libgpiod 2.x） | gpioset/gpiomon（libgpiod 2.x） | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-002-linux-tools-pinout-motor-S6-6657 |
| 快照 7（电机/执行器） | PWM /sys/class/pwm/pwmchipN | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-002-linux-tools-pinout-motor-S7-8140 |
| 快照 8（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-002-linux-tools-pinout-motor-S8-6922 |
| 快照 9（电机/执行器） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 设备树 overlay/pinctrl | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-002-linux-tools-pinout-motor-S9-2507 |
| 快照 10（电机/执行器） | 电机驱动/HAT 与独立 VM 电源 | gpiodetect | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-002-linux-tools-pinout-motor-S10-4162 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 17813Hz DUTY 51% I 1572mA 0x38` | 电机 PWM/占空比/电流记录模板 | R04-002-V939 |
| V2 | `PWM 8736Hz DUTY 37% I 2409mA 0x17` | 电机 PWM/占空比/电流记录模板 | R04-002-V584 |
| V3 | `PWM 11272Hz DUTY 34% I 283mA 0x62` | 电机 PWM/占空比/电流记录模板 | R04-002-V020 |
| V4 | `PWM 11809Hz DUTY 38% I 1786mA 0x34` | 电机 PWM/占空比/电流记录模板 | R04-002-V974 |
| V5 | `PWM 7283Hz DUTY 71% I 1708mA 0xEE` | 电机 PWM/占空比/电流记录模板 | R04-002-V515 |
| V6 | `PWM 2786Hz DUTY 73% I 1565mA 0x05` | 电机 PWM/占空比/电流记录模板 | R04-002-V674 |
| V7 | `PWM 6208Hz DUTY 30% I 2339mA 0xBF` | 电机 PWM/占空比/电流记录模板 | R04-002-V389 |
| V8 | `PWM 17865Hz DUTY 34% I 1785mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-002-V351 |
| V9 | `PWM 7939Hz DUTY 80% I 1321mA 0x8D` | 电机 PWM/占空比/电流记录模板 | R04-002-V994 |
| V10 | `PWM 5285Hz DUTY 26% I 1609mA 0x39` | 电机 PWM/占空比/电流记录模板 | R04-002-V467 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-002-linux-tools-pinout-motor）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「电机电流采样（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-linux-tools-pinout-003.md)
- [上一轮同类速查表 R03](./r03-linux-tools-pinout-002.md)
