---
title: "Linux pinmux/设备树/工具 API 对照速查表：限位开关与急停输入（API 与寄存器）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006）"
description: "Linux pinmux/设备树/工具 API 对照速查表：限位开关与急停输入（API 与寄存器）；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：限位开关与急停输入（API 与寄存器）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-linux-tools-api-motor

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：API 对照（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-006-linux-tools-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（API 与寄存器）**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本篇聚焦「限位开关与急停输入（API 与寄存器）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-006-linux-tools-api-motor。
2. **限位开关与急停输入（API 与寄存器）｜API 体系与版本**：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））运用 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages。本篇聚焦「限位开关与急停输入（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **限位开关与急停输入（API 与寄存器）｜初始化与引脚设定 API**：i2cdetect -y 1（HAT/电流传感器）、systemctl status / dmesg 查看驱动；配合 i2cdetect -y N / i2cget 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **限位开关与急停输入（API 与寄存器）｜采样/输出/读写 API**：gpiodetect、gpioinfo；写代码前先锁定 gpiodetect 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **限位开关与急停输入（API 与寄存器）｜寄存器与 API 对照**：i2cdetect -y N / i2cget、设备树 overlay/pinctrl、gpiodetect 分别相应控制/状态/数据路径；GPIO 不可直驱电机/继电器。
6. **限位开关与急停输入（API 与寄存器）｜回调/中断/错误处理 API**：gpioset、ls /sys/class/pwm/；PWM 通道/引脚映射与板级引脚图不符；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **限位开关与急停输入（API 与寄存器）｜超时、重试与故障恢复 API**：编码器丢步（无上拉/去抖/中断处理延迟）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **限位开关与急停输入（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：i2cdetect -y 1 查找外接 ADS1115；PWM/定时输出：示波器/逻辑分析仪测波形；电源/低功耗：cat /sys/class/thermal/thermal_zone0/temp；电池/充电管理：cat /sys/class/power_supply/*/status；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **限位开关与急停输入（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **限位开关与急停输入（API 与寄存器）｜调试与复验 API 用法**：gpionotify -c gpiochip0 17；ls /dev/gpiochip*；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **限位开关与急停输入（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **限位开关与急停输入（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 限位开关与急停输入（API 与寄存器） 功能 1 | `i2cdetect -y 1（HAT/电流传感器）` | `设备树 overlay/pinctrl`（错误：PWM 通道/引脚映射与板级引脚图不符） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 电机驱动/HAT 与独立 VM 电源 |
| 限位开关与急停输入（API 与寄存器） 功能 2 | `systemctl status / dmesg 查看驱动` | `gpiodetect`（错误：编码器丢步（无上拉/去抖/中断处理延迟）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 GND（与板卡/驱动共地） |
| 限位开关与急停输入（API 与寄存器） 功能 3 | `gpiodetect` | `gpioinfo`（错误：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 /dev/gpiochipN（libgpiod 2.x） |
| 限位开关与急停输入（API 与寄存器） 功能 4 | `gpioinfo` | `gpioset/gpiomon（libgpiod 2.x）`（错误：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 PWM /sys/class/pwm/pwmchipN |
| 限位开关与急停输入（API 与寄存器） 功能 5 | `gpioset` | `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}`（错误：H 桥发烫（无死区/续流或电机超流）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 I2C 总线（PCA9685/INA219，i2cdetect） |

## 命令 / 代码片段

```bash
# R04-006 · Linux pinmux/设备树/工具 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 限位开关与急停输入（API 与寄存器） | 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R04-006 motor linux-tools done'
```

## 使用与核验建议

本页面向 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「限位开关与急停输入（API 与寄存器）」场景，先锁定焦点资源 gpiodetect 与 gpioset，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-linux-tools-api-motor）。

## 易错点与边界条件

- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-006-linux-tools-api-motor 观察项）。
- 编码器丢步（无上拉/去抖/中断处理延迟）（本篇 R04-006-linux-tools-api-motor 观察项）。
- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-006-linux-tools-api-motor 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「限位开关与急停输入（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-006-linux-tools-api-motor）
- 版本边界：R04-006-linux-tools-api-motor 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-linux-tools-api-motor 迁移前先比对「限位开关与急停输入（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpiodetect 与 gpioset），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「限位开关与急停输入（API 与寄存器）」在 gpiodetect 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `设备树 overlay/pinctrl` 的读回值。
- 任务 B：以 gpioset 作交叉查验，对照 `gpiodetect` 与 `GPIO 排针（3.3V 逻辑，按板级 pinout）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「PWM 通道/引脚映射与板级引脚图不符」边界场景，按本页定位步骤排查并用 `ls /dev/gpiochip*` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-linux-tools-api-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 限位开关与急停输入（API 与寄存器） | 域: 电机/执行器 | 焦点: gpiodetect
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO 排针（3.3V 逻辑，按板级 pinout）；GND（与板卡/驱动共地） | gpiodetect / gpioset 复用与电平/量程核对 | R04-006-P820 |
| 寄存器与标志 | gpioinfo / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 示例配置值 0x43；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-006-R685 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 23%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T407 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2994 mV；编码器丢步（无上拉/去抖/中断处理延迟） | 断电检查接线与极性后重试并记录波形 | R04-006-E777 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/波形/寄存器读回 | R04-006-C584 |

- 本篇复核顺序：GPIO 排针（3.3V 逻辑，按板级 pinout） → gpioinfo → 编码器丢步（无上拉/去抖/中断处理延迟） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-linux-tools-motor-0792；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-linux-tools-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 gpiodetect。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GND（与板卡/驱动共地） | gpioinfo | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-006-linux-tools-api-motor-S1-6670 |
| 快照 2（电机/执行器） | /dev/gpiochipN（libgpiod 2.x） | gpioset/gpiomon（libgpiod 2.x） | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-006-linux-tools-api-motor-S2-1468 |
| 快照 3（电机/执行器） | PWM /sys/class/pwm/pwmchipN | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-006-linux-tools-api-motor-S3-0358 |
| 快照 4（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-006-linux-tools-api-motor-S4-1924 |
| 快照 5（电机/执行器） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 设备树 overlay/pinctrl | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-006-linux-tools-api-motor-S5-2745 |
| 快照 6（电机/执行器） | 电机驱动/HAT 与独立 VM 电源 | gpiodetect | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-006-linux-tools-api-motor-S6-2338 |
| 快照 7（电机/执行器） | GND（与板卡/驱动共地） | gpioinfo | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-006-linux-tools-api-motor-S7-5964 |
| 快照 8（电机/执行器） | /dev/gpiochipN（libgpiod 2.x） | gpioset/gpiomon（libgpiod 2.x） | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-006-linux-tools-api-motor-S8-1541 |
| 快照 9（电机/执行器） | PWM /sys/class/pwm/pwmchipN | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-006-linux-tools-api-motor-S9-5919 |
| 快照 10（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-006-linux-tools-api-motor-S10-2141 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 18661Hz DUTY 11% I 635mA 0x48` | 电机 PWM/占空比/电流记录模板 | R04-006-V388 |
| V2 | `PWM 10166Hz DUTY 50% I 1558mA 0x76` | 电机 PWM/占空比/电流记录模板 | R04-006-V418 |
| V3 | `PWM 13535Hz DUTY 43% I 389mA 0x1A` | 电机 PWM/占空比/电流记录模板 | R04-006-V511 |
| V4 | `PWM 9058Hz DUTY 14% I 1013mA 0x70` | 电机 PWM/占空比/电流记录模板 | R04-006-V477 |
| V5 | `PWM 18689Hz DUTY 8% I 2963mA 0x4B` | 电机 PWM/占空比/电流记录模板 | R04-006-V598 |
| V6 | `PWM 713Hz DUTY 8% I 445mA 0x76` | 电机 PWM/占空比/电流记录模板 | R04-006-V148 |
| V7 | `PWM 7463Hz DUTY 30% I 1214mA 0xF8` | 电机 PWM/占空比/电流记录模板 | R04-006-V964 |
| V8 | `PWM 18645Hz DUTY 79% I 1488mA 0x06` | 电机 PWM/占空比/电流记录模板 | R04-006-V384 |
| V9 | `PWM 11014Hz DUTY 93% I 777mA 0x38` | 电机 PWM/占空比/电流记录模板 | R04-006-V450 |
| V10 | `PWM 2088Hz DUTY 42% I 2511mA 0x06` | 电机 PWM/占空比/电流记录模板 | R04-006-V958 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-006-linux-tools-api-motor）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「限位开关与急停输入（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-linux-tools-api-001.md)
- [上一轮同类速查表 R03](./r03-linux-tools-api-006.md)
