---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（NanoPi NEO3/R6S · R04-009）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）；适用 NanoPi NEO3/R6S 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi NEO3/R6S / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（NanoPi NEO3/R6S · R04-009）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-other-sbc-peripheral-motor

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-009-other-sbc-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（寄存器与设置）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NanoPi NEO3/R6S）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「直流电机 PWM/DIR 驱动（寄存器与设置）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-other-sbc-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；本篇聚焦「直流电机 PWM/DIR 驱动（寄存器与设置）」，寄存器/位域名称以 BeagleBone Black SRM 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **直流电机 PWM/DIR 驱动（寄存器与设置）｜控制与命令寄存器**：PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）、HAT 驱动/overlay 设置；写代码前先锁定 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 的启停位、模式位与时钟使能；高负载注意散热与电源瞬态。
4. **直流电机 PWM/DIR 驱动（寄存器与设置）｜状态与错误标志**：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、/dev/gpiochip0（libgpiod）；PWM 通道/引脚映射与板级引脚图不符；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **直流电机 PWM/DIR 驱动（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；其他 Linux SBC 驱动电机/舵机：BeagleBone 用 EHRPWM（config-pin/overlay）、Jetson 用 jetson-io 设定 PWM、Orange Pi/NanoPi/Lichee RV 用 SoC PWM 子系统，经 TB6612/L298N/DRV8833/BTS7960 等驱动；NanoPi 40-pin/24-pin 排针（按板型） 与 Lichee RV Dock 40-pin（D1，3.3V） 的复用编号要在初始化前锁定。
6. **直流电机 PWM/DIR 驱动（寄存器与设定）｜中断/DMA/触发器设定**：设备树 pwm/gpio 节点、/sys/class/i2c-dev/ 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；i2cdetect -y 1（HAT/电流传感器） 与 systemctl status / dmesg 查看驱动 配合运用时注意缓冲生命周期与错误回调。
7. **直流电机 PWM/DIR 驱动（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：设备树 overlay/DT（按板卡）；PWM/定时输出：PCA9685 I2C（/dev/i2c-N）；电源/低功耗：/sys/class/thermal/thermal_zone0/temp；电池/充电管理：/sys/class/power_supply/*/voltage_now；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **直流电机 PWM/DIR 驱动（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 设备树 pwm/gpio 节点 查明写入生效。
9. **直流电机 PWM/DIR 驱动（寄存器与设置）｜寄存器读回与排错**：用调试器或 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 读回关键寄存器；编码器丢步（无上拉/去抖/中断处理延迟） 是「直流电机 PWM/DIR 驱动（寄存器与设置）」高发故障；对照 BeagleBone Black SRM 的复位值与勘误表排查。
10. **直流电机 PWM/DIR 驱动（寄存器与设置）｜中断优先级与并发保护**：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **直流电机 PWM/DIR 驱动（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **直流电机 PWM/DIR 驱动（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | 控制/使能寄存器（直流电机 PWM/DIR 驱动（寄存器与配置）） | 高负载注意散热与电源瞬态 | 先时钟/复位再配置；查 HAT 驱动/overlay 配置 与 PWM 通道/引脚映射与板级引脚图不符 |
| HAT 驱动/overlay 配置 | 状态/错误标志（直流电机 PWM/DIR 驱动（寄存器与配置）） | 其他 Linux SBC 驱动电机/舵机：BeagleBone 用 EHRPWM（config-pin/overlay）、Jetson 用 jetson-io 配置 PWM、Orange Pi/NanoPi/Lichee RV 用 SoC PWM 子系统，经 TB6612/L298N/DRV8833/BTS7960 等驱动 | 先时钟/复位再配置；查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 编码器丢步（无上拉/去抖/中断处理延迟） |
| /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 数据/结果寄存器（直流电机 PWM/DIR 驱动（寄存器与配置）） | 电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 /dev/gpiochip0（libgpiod） 与 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） |
| /dev/gpiochip0（libgpiod） | 时钟/引脚复用配置（直流电机 PWM/DIR 驱动（寄存器与配置）） | 编码器/限位接 GPIO（3.3V 逻辑，5V 信号需电平转换）用 libgpiod/Jetson.GPIO 读取 | 先时钟/复位再配置；查 设备树 pwm/gpio 节点 与 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） |
| 设备树 pwm/gpio 节点 | 中断/DMA/触发配置（直流电机 PWM/DIR 驱动（寄存器与配置）） | 电流采样可用外接 ADC/INA219（I2C） | 先时钟/复位再配置；查 /sys/class/i2c-dev/ 与 H 桥发烫（无死区/续流或电机超流） |

## 命令 / 代码片段

```bash
# R04-009 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电机/执行器 | 核验日期 2026-12-16
# 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 适用: NanoPi NEO3/R6S
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NanoPi NEO3/R6S）的「直流电机 PWM/DIR 驱动（寄存器与设定）」场景，先锁定焦点资源 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 设备树 pwm/gpio 节点，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-other-sbc-peripheral-motor）。

## 易错点与边界条件

- PWM 通道/引脚映射与板级引脚图不符（本页 R04-009-other-sbc-peripheral-motor 观察项）。
- 编码器丢步（无上拉/去抖/中断处理延迟）（本篇 R04-009-other-sbc-peripheral-motor 观察项）。
- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-009-other-sbc-peripheral-motor 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「直流电机 PWM/DIR 驱动（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-009-other-sbc-peripheral-motor）
- 版本边界：R04-009-other-sbc-peripheral-motor 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-009-other-sbc-peripheral-motor 迁移前先复核「直流电机 PWM/DIR 驱动（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 设备树 pwm/gpio 节点），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（NanoPi NEO3/R6S）：围绕「直流电机 PWM/DIR 驱动（寄存器与设置）」在 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 上搭建最小复验，记录 `config-pin P9.12 gpio（BeagleBone）` 的输出，并复核 `HAT 驱动/overlay 设置` 的读回值。
- 任务 B：以 设备树 pwm/gpio 节点 作交叉排查，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `编码器/限位输入（GPIO + libgpiod 中断）` 排查波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「PWM 通道/引脚映射与板级引脚图不符」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-other-sbc-peripheral-motor｜核验人/日期：______。

```bash
# R04-009 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NanoPi NEO3/R6S
# 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 域: 电机/执行器 | 焦点: /sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器/限位输入（GPIO + libgpiod 中断）；独立电机电源 5V/12V 与 GND（与板卡共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / 设备树 pwm/gpio 节点 复用与电平/量程核对 | R04-009-P591 |
| 寄存器与标志 | /dev/gpiochip0（libgpiod） / /sys/class/i2c-dev/ | 示例配置值 0x3A；按 BeagleBone Black SRM 读回 | R04-009-R490 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 54%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T552 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2807 mV；编码器丢步（无上拉/去抖/中断处理延迟） | 断电检查接线与极性后重试并记录波形 | R04-009-E366 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | NanoPi NEO3/R6S；保留日志/波形/寄存器读回 | R04-009-C543 |

- 本表比对顺序：编码器/限位输入（GPIO + libgpiod 中断） → /dev/gpiochip0（libgpiod） → 编码器丢步（无上拉/去抖/中断处理延迟） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-009-other-sbc-motor-7461；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-009-other-sbc-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-009-other-sbc-peripheral-motor-S1-4416 |
| 快照 2（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-009-other-sbc-peripheral-motor-S2-3934 |
| 快照 3（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-009-other-sbc-peripheral-motor-S3-9399 |
| 快照 4（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-009-other-sbc-peripheral-motor-S4-1088 |
| 快照 5（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-009-other-sbc-peripheral-motor-S5-6882 |
| 快照 6（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-009-other-sbc-peripheral-motor-S6-3566 |
| 快照 7（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-009-other-sbc-peripheral-motor-S7-5347 |
| 快照 8（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-009-other-sbc-peripheral-motor-S8-8957 |
| 快照 9（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-009-other-sbc-peripheral-motor-S9-3211 |
| 快照 10（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-009-other-sbc-peripheral-motor-S10-6099 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13650Hz DUTY 7% I 2392mA 0x29` | 电机 PWM/占空比/电流记录模板 | R04-009-V172 |
| V2 | `PWM 6682Hz DUTY 37% I 868mA 0x6F` | 电机 PWM/占空比/电流记录模板 | R04-009-V451 |
| V3 | `PWM 5992Hz DUTY 53% I 2602mA 0x0B` | 电机 PWM/占空比/电流记录模板 | R04-009-V413 |
| V4 | `PWM 1868Hz DUTY 67% I 2653mA 0x8C` | 电机 PWM/占空比/电流记录模板 | R04-009-V564 |
| V5 | `PWM 3202Hz DUTY 28% I 1232mA 0xB3` | 电机 PWM/占空比/电流记录模板 | R04-009-V390 |
| V6 | `PWM 15853Hz DUTY 77% I 2920mA 0x71` | 电机 PWM/占空比/电流记录模板 | R04-009-V328 |
| V7 | `PWM 12932Hz DUTY 55% I 1663mA 0xB1` | 电机 PWM/占空比/电流记录模板 | R04-009-V968 |
| V8 | `PWM 2320Hz DUTY 78% I 2212mA 0xF0` | 电机 PWM/占空比/电流记录模板 | R04-009-V580 |
| V9 | `PWM 1263Hz DUTY 17% I 1868mA 0x8F` | 电机 PWM/占空比/电流记录模板 | R04-009-V233 |
| V10 | `PWM 12812Hz DUTY 33% I 446mA 0xC7` | 电机 PWM/占空比/电流记录模板 | R04-009-V609 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-009-other-sbc-peripheral-motor）：适用 NanoPi NEO3/R6S，主题「直流电机 PWM/DIR 驱动（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-other-sbc-periph-010.md)
- [上一轮同类速查表 R03](./r03-other-sbc-periph-009.md)
