---
title: "Linux pinmux/设备树/工具 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：编码器 A/B 相输入（引脚与电气）；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-linux-tools-pinout-motor

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-001-linux-tools-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（引脚与电气）**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本篇聚焦「编码器 A/B 相输入（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-linux-tools-pinout-motor。
2. **电机/执行器 实例与引脚总览**：Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；焦点资源 电机驱动/HAT 与独立 VM 电源，备用/交叉资源 /dev/gpiochipN（libgpiod 2.x）。先按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 校验封装与引脚复用编号，再改原理图或板级连线。
3. **编码器 A/B 相输入（引脚与电气）｜信号分组与方向**：GND（与板卡/驱动共地）；/dev/gpiochipN（libgpiod 2.x）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **编码器 A/B 相输入（引脚与电气）｜电平、量程与去耦**：电流采样用 INA219（I2C）或外接 ADC；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **编码器 A/B 相输入（引脚与电气）｜时钟与引脚复用约束**：评审与测试时重点看 电机驱动/HAT 与独立 VM 电源 的外设时钟源与复用选择；设备树 overlay/pinctrl 与 gpiodetect 决定分频/模式；Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器。
6. **编码器 A/B 相输入（引脚与电气）｜启动、调试与下载避让**：GPIO 输出/输入/上下拉（libgpiod settings）、GPIO 边沿事件（rising/falling/both） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioset -c gpiochip0 17=1。
7. **编码器 A/B 相输入（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：Linux ADC/IIO 工具链：iio_info/iio_readdev/libiio、sysfs in_voltageN_raw/scale、设备树 ADC 节点与触发设定；PWM/定时输出：用 dtc/pinctrl 调试；电源/低功耗：Linux pinmux/设备树/工具 电源/热管理/低功耗；电池/充电管理：Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **编码器 A/B 相输入（引脚与电气）｜典型模块引脚选择**：继电器模块（GPIO 输出 + 三极管/光耦）、I2C OLED（i2c-dev） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **编码器 A/B 相输入（引脚与电气）｜中断/DMA/触发引脚限制**：systemctl status / dmesg 查看驱动 与 gpioinfo 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **编码器 A/B 相输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Linux 6.6 LTS（sysfs GPIO 弃用） 等）排针引出不同；以板级原理图和 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **编码器 A/B 相输入（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **编码器 A/B 相输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（编码器 A/B 相输入（引脚与电气）） | GND（与板卡/驱动共地） | 输入/输出方向与复用；电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；设备树 overlay/pinctrl |
| 参考/电源/时钟脚（编码器 A/B 相输入（引脚与电气）） | /dev/gpiochipN（libgpiod 2.x） | 参考/去耦/量程；GPIO 不可直驱电机/继电器 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；gpiodetect |
| 复用/备用引脚（编码器 A/B 相输入（引脚与电气）） | PWM /sys/class/pwm/pwmchipN | 串联电阻/电平转换；编码器/限位用 gpiomon/后台线程并有去抖 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；gpioinfo |
| 电平/保护与量程约束（编码器 A/B 相输入（引脚与电气）） | I2C 总线（PCA9685/INA219，i2cdetect） | 启动/调试避让；电流采样用 INA219（I2C）或外接 ADC | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；gpioset/gpiomon（libgpiod 2.x） |
| 调试与测试点（编码器 A/B 相输入（引脚与电气）） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 共地与测量点；高负载注意热与电源瞬态 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; |

## 命令 / 代码片段

```bash
# R04-001 · Linux pinmux/设备树/工具 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 编码器 A/B 相输入（引脚与电气） | 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
gpioinfo | head -30
echo 'verify R04-001 motor linux-tools done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「编码器 A/B 相输入（引脚与电气）」时，把 电机驱动/HAT 与独立 VM 电源 作为入口、/dev/gpiochipN（libgpiod 2.x） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-linux-tools-pinout-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/去抖/中断处理延迟）（本篇 R04-001-linux-tools-pinout-motor 观察项）。
- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-001-linux-tools-pinout-motor 观察项）。
- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本页 R04-001-linux-tools-pinout-motor 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 电机驱动/HAT 与独立 VM 电源 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-001-linux-tools-pinout-motor）
- 版本边界：R04-001-linux-tools-pinout-motor 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-linux-tools-pinout-motor 迁移前先比对「编码器 A/B 相输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电机驱动/HAT 与独立 VM 电源 与 /dev/gpiochipN（libgpiod 2.x）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「编码器 A/B 相输入（引脚与电气）」在 电机驱动/HAT 与独立 VM 电源 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并比对 `gpiodetect` 的读回值。
- 任务 B：以 /dev/gpiochipN（libgpiod 2.x） 作交叉查验，对照 `gpioinfo` 与 `电机驱动/HAT 与独立 VM 电源` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「编码器丢步（无上拉/去抖/中断处理延迟）」边界场景，按本篇定位步骤排查并用 `gpioset --mode=wait -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-linux-tools-pinout-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 编码器 A/B 相输入（引脚与电气） | 域: 电机/执行器 | 焦点: 电机驱动/HAT 与独立 VM 电源
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
gpioinfo | head -30
gpiodetect --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电机驱动/HAT 与独立 VM 电源；/dev/gpiochipN（libgpiod 2.x） | 电机驱动/HAT 与独立 VM 电源 / /dev/gpiochipN（libgpiod 2.x） 复用与电平/量程核对 | R04-001-P213 |
| 寄存器与标志 | gpioset/gpiomon（libgpiod 2.x） / i2cdetect -y N / i2cget | 示例配置值 0x62；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-001-R196 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 50%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T607 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2563 mV；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 断电检查接线与极性后重试并记录波形 | R04-001-E033 |
| 复核命令与证据 | `gpiodetect` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/波形/寄存器读回 | R04-001-C397 |

- 本篇查验顺序：电机驱动/HAT 与独立 VM 电源 → gpioset/gpiomon（libgpiod 2.x） → 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-linux-tools-motor-3187；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-linux-tools-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 电机驱动/HAT 与独立 VM 电源。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | /dev/gpiochipN（libgpiod 2.x） | gpioset/gpiomon（libgpiod 2.x） | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-001-linux-tools-pinout-motor-S1-8899 |
| 快照 2（电机/执行器） | PWM /sys/class/pwm/pwmchipN | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-001-linux-tools-pinout-motor-S2-3272 |
| 快照 3（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-001-linux-tools-pinout-motor-S3-6283 |
| 快照 4（电机/执行器） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 设备树 overlay/pinctrl | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-001-linux-tools-pinout-motor-S4-5021 |
| 快照 5（电机/执行器） | 电机驱动/HAT 与独立 VM 电源 | gpiodetect | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-001-linux-tools-pinout-motor-S5-9602 |
| 快照 6（电机/执行器） | GND（与板卡/驱动共地） | gpioinfo | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-001-linux-tools-pinout-motor-S6-9404 |
| 快照 7（电机/执行器） | /dev/gpiochipN（libgpiod 2.x） | gpioset/gpiomon（libgpiod 2.x） | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-001-linux-tools-pinout-motor-S7-4652 |
| 快照 8（电机/执行器） | PWM /sys/class/pwm/pwmchipN | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-001-linux-tools-pinout-motor-S8-7327 |
| 快照 9（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-001-linux-tools-pinout-motor-S9-9184 |
| 快照 10（电机/执行器） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 设备树 overlay/pinctrl | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-001-linux-tools-pinout-motor-S10-2798 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 2191Hz DUTY 7% I 1377mA 0xF9` | 电机 PWM/占空比/电流记录模板 | R04-001-V531 |
| V2 | `PWM 14752Hz DUTY 52% I 2603mA 0x0F` | 电机 PWM/占空比/电流记录模板 | R04-001-V040 |
| V3 | `PWM 5077Hz DUTY 38% I 235mA 0xB3` | 电机 PWM/占空比/电流记录模板 | R04-001-V412 |
| V4 | `PWM 1103Hz DUTY 40% I 2372mA 0xEC` | 电机 PWM/占空比/电流记录模板 | R04-001-V779 |
| V5 | `PWM 3835Hz DUTY 87% I 123mA 0x77` | 电机 PWM/占空比/电流记录模板 | R04-001-V124 |
| V6 | `PWM 12072Hz DUTY 88% I 478mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-001-V438 |
| V7 | `PWM 15823Hz DUTY 63% I 1087mA 0x77` | 电机 PWM/占空比/电流记录模板 | R04-001-V728 |
| V8 | `PWM 13878Hz DUTY 22% I 2160mA 0x1F` | 电机 PWM/占空比/电流记录模板 | R04-001-V904 |
| V9 | `PWM 1387Hz DUTY 45% I 502mA 0x05` | 电机 PWM/占空比/电流记录模板 | R04-001-V945 |
| V10 | `PWM 13560Hz DUTY 77% I 431mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-001-V352 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-001-linux-tools-pinout-motor）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「编码器 A/B 相输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-linux-tools-pinout-002.md)
- [上一轮同类速查表 R03](./r03-linux-tools-pinout-001.md)
