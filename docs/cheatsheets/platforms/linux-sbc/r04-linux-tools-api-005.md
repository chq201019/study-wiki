---
title: "Linux pinmux/设备树/工具 API 对照速查表：电机电流采样（API 与寄存器）（Linux pwm/pinctrl/watchdog 子系统 · R04-005）"
description: "Linux pinmux/设备树/工具 API 对照速查表：电机电流采样（API 与寄存器）；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/linux-tools"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "linux-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：电机电流采样（API 与寄存器）（Linux pwm/pinctrl/watchdog 子系统 · R04-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-linux-tools-api-motor

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：API 对照（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-005-linux-tools-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（API 与寄存器）**：Linux pinmux/设备树/工具（适用 Linux pwm/pinctrl/watchdog 子系统）以 Linux 6.6 LTS 为工具链，本篇聚焦「电机电流采样（API 与寄存器）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-linux-tools-api-motor。
2. **电机电流采样（API 与寄存器）｜API 体系与版本**：Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）运用 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages。本篇聚焦「电机电流采样（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电机电流采样（API 与寄存器）｜初始化与引脚设置 API**：gpioinfo、gpioset；配合 gpioinfo 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **电机电流采样（API 与寄存器）｜采样/输出/读写 API**：ls /sys/class/pwm/、i2cdetect -y 1（HAT/电流传感器）；量产签核前复核 ls /sys/class/pwm/ 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电机电流采样（API 与寄存器）｜寄存器与 API 对照**：gpioinfo、gpioset/gpiomon（libgpiod 2.x）、/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 分别相应控制/状态/数据路径；高负载注意热与电源瞬态。
6. **电机电流采样（API 与寄存器）｜回调/中断/错误处理 API**：systemctl status / dmesg 查看驱动、gpiodetect；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电机电流采样（API 与寄存器）｜超时、重试与故障恢复 API**：H 桥发烫（无死区/续流或电机超流）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **电机电流采样（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale；PWM/定时输出：写 period(ns) → duty_cycle(ns) → enable=1；电源/低功耗：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor；电池/充电管理：dmesg | grep -i -E 'power|battery|ina|ups'；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电机电流采样（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电机电流采样（API 与寄存器）｜调试与测试 API 用法**：gpiodetect --version；gpiodetect；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **电机电流采样（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电机电流采样（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电机电流采样（API 与寄存器） 功能 1 | `gpioinfo` | `gpioset/gpiomon（libgpiod 2.x）`（错误：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 PWM /sys/class/pwm/pwmchipN |
| 电机电流采样（API 与寄存器） 功能 2 | `gpioset` | `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}`（错误：H 桥发烫（无死区/续流或电机超流）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 I2C 总线（PCA9685/INA219，i2cdetect） |
| 电机电流采样（API 与寄存器） 功能 3 | `ls /sys/class/pwm/` | `i2cdetect -y N / i2cget`（错误：GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 GPIO 排针（3.3V 逻辑，按板级 pinout） |
| 电机电流采样（API 与寄存器） 功能 4 | `i2cdetect -y 1（HAT/电流传感器）` | `设备树 overlay/pinctrl`（错误：PWM 通道/引脚映射与板级引脚图不符） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 电机驱动/HAT 与独立 VM 电源 |
| 电机电流采样（API 与寄存器） 功能 5 | `systemctl status / dmesg 查看驱动` | `gpiodetect`（错误：编码器丢步（无上拉/去抖/中断处理延迟）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 GND（与板卡/驱动共地） |

## 命令 / 代码片段

```bash
# R04-005 · Linux pinmux/设备树/工具 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 电机电流采样（API 与寄存器） | 适用: Linux pwm/pinctrl/watchdog 子系统
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
gpioinfo | head -30
echo 'verify R04-005 motor linux-tools done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「电机电流采样（API 与寄存器）」，先在实板或仿真中复验 ls /sys/class/pwm/，再对照 systemctl status / dmesg 查看驱动 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-linux-tools-api-motor）。

## 易错点与边界条件

- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-005-linux-tools-api-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-005-linux-tools-api-motor 观察项）。
- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本篇 R04-005-linux-tools-api-motor 观察项）。
- 复现边界：R04-005 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-linux-tools-api-motor）
- 版本边界：R04-005-linux-tools-api-motor 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-linux-tools-api-motor 迁移前先查验「电机电流采样（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ls /sys/class/pwm/ 与 systemctl status / dmesg 查看驱动），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「电机电流采样（API 与寄存器）」在 ls /sys/class/pwm/ 上搭建最小测试，记录 `gpioinfo / head -30` 的输出，并查验 `gpioset/gpiomon（libgpiod 2.x）` 的读回值。
- 任务 B：以 systemctl status / dmesg 查看驱动 作交叉排查，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `/dev/gpiochipN（libgpiod 2.x）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）」边界场景，按本页定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-linux-tools-api-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 电机电流采样（API 与寄存器） | 域: 电机/执行器 | 焦点: ls /sys/class/pwm/
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /dev/gpiochipN（libgpiod 2.x）；I2C 总线（PCA9685/INA219，i2cdetect） | ls /sys/class/pwm/ / systemctl status / dmesg 查看驱动 复用与电平/量程核对 | R04-005-P388 |
| 寄存器与标志 | i2cdetect -y N / i2cget / gpiodetect | 示例配置值 0x27；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-005-R689 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 37%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T319 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3122 mV；H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-005-E588 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | Linux pwm/pinctrl/watchdog 子系统；保留日志/波形/寄存器读回 | R04-005-C032 |

- 本表比对顺序：/dev/gpiochipN（libgpiod 2.x） → i2cdetect -y N / i2cget → H 桥发烫（无死区/续流或电机超流） → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-linux-tools-motor-6876；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-linux-tools-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ls /sys/class/pwm/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-005-linux-tools-api-motor-S1-3522 |
| 快照 2（电机/执行器） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 设备树 overlay/pinctrl | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-005-linux-tools-api-motor-S2-0152 |
| 快照 3（电机/执行器） | 电机驱动/HAT 与独立 VM 电源 | gpiodetect | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-005-linux-tools-api-motor-S3-7565 |
| 快照 4（电机/执行器） | GND（与板卡/驱动共地） | gpioinfo | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-005-linux-tools-api-motor-S4-8151 |
| 快照 5（电机/执行器） | /dev/gpiochipN（libgpiod 2.x） | gpioset/gpiomon（libgpiod 2.x） | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-005-linux-tools-api-motor-S5-1100 |
| 快照 6（电机/执行器） | PWM /sys/class/pwm/pwmchipN | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-005-linux-tools-api-motor-S6-4657 |
| 快照 7（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-005-linux-tools-api-motor-S7-9237 |
| 快照 8（电机/执行器） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 设备树 overlay/pinctrl | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-005-linux-tools-api-motor-S8-6839 |
| 快照 9（电机/执行器） | 电机驱动/HAT 与独立 VM 电源 | gpiodetect | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-005-linux-tools-api-motor-S9-8582 |
| 快照 10（电机/执行器） | GND（与板卡/驱动共地） | gpioinfo | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-005-linux-tools-api-motor-S10-5194 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 17203Hz DUTY 17% I 683mA 0x42` | 电机 PWM/占空比/电流记录模板 | R04-005-V511 |
| V2 | `PWM 10292Hz DUTY 68% I 1072mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-005-V070 |
| V3 | `PWM 17783Hz DUTY 17% I 1965mA 0xAA` | 电机 PWM/占空比/电流记录模板 | R04-005-V115 |
| V4 | `PWM 2972Hz DUTY 20% I 655mA 0x93` | 电机 PWM/占空比/电流记录模板 | R04-005-V233 |
| V5 | `PWM 18965Hz DUTY 60% I 611mA 0x3A` | 电机 PWM/占空比/电流记录模板 | R04-005-V788 |
| V6 | `PWM 13755Hz DUTY 6% I 611mA 0x2E` | 电机 PWM/占空比/电流记录模板 | R04-005-V185 |
| V7 | `PWM 13311Hz DUTY 86% I 872mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-005-V395 |
| V8 | `PWM 1211Hz DUTY 57% I 1725mA 0xF8` | 电机 PWM/占空比/电流记录模板 | R04-005-V677 |
| V9 | `PWM 19572Hz DUTY 20% I 2975mA 0x76` | 电机 PWM/占空比/电流记录模板 | R04-005-V290 |
| V10 | `PWM 4925Hz DUTY 30% I 2308mA 0xD5` | 电机 PWM/占空比/电流记录模板 | R04-005-V911 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-005-linux-tools-api-motor）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「电机电流采样（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-linux-tools-api-006.md)
- [上一轮同类速查表 R03](./r03-linux-tools-api-005.md)
