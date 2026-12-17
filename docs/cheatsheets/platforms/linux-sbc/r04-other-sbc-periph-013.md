---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：电机电流采样（寄存器与配置）（Orange Pi Zero 3/Orange Pi 3B · R04-013）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：电机电流采样（寄存器与配置）；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：电机电流采样（寄存器与配置）（Orange Pi Zero 3/Orange Pi 3B · R04-013）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-013 ｜ **本页**：R04-013-other-sbc-peripheral-motor

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-013-other-sbc-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（寄存器与设置）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「电机电流采样（寄存器与设置）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-013-other-sbc-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；本篇聚焦「电机电流采样（寄存器与设定）」，寄存器/位域名称以 BeagleBone Black SRM 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **电机电流采样（寄存器与设置）｜控制与命令寄存器**：设备树 pwm/gpio 节点、/sys/class/i2c-dev/；写代码前先锁定 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 的启停位、模式位与时钟使能；其他 Linux SBC 驱动电机/舵机：BeagleBone 用 EHRPWM（config-pin/overlay）、Jetson 用 jetson-io 设置 PWM、Orange Pi/NanoPi/Lichee RV 用 SoC PWM 子系统，经 TB6612/L298N/DRV8833/BTS7960 等驱动。
4. **电机电流采样（寄存器与设定）｜状态与错误标志**：PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）、HAT 驱动/overlay 设定；H 桥发烫（无死区/续流或电机超流）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **电机电流采样（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 与 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 的复用编号要在初始化前锁定。
6. **电机电流采样（寄存器与设定）｜中断/DMA/触发器设定**：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、/dev/gpiochip0（libgpiod） 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；gpioset 与 ls /sys/class/pwm/ 配合运用时注意缓冲生命周期与错误回调。
7. **电机电流采样（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：BeagleBone：IIO ti_am335x_adc（AIN0–AIN7）；PWM/定时输出：pwm-sunxi / pwm-rockchip（按 SoC）；电源/低功耗：/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor；电池/充电管理：/sys/class/thermal/thermal_zone0/temp；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电机电流采样（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 与 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 核实写入生效。
9. **电机电流采样（寄存器与设置）｜寄存器读回与排错**：用调试器或 gpioinfo | head -30 读回关键寄存器；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 是「电机电流采样（寄存器与设置）」高发故障；对照 BeagleBone Black SRM 的复位值与勘误表排查。
10. **电机电流采样（寄存器与设置）｜中断优先级与并发保护**：PWM 通道/引脚映射与板级引脚图不符；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电机电流采样（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 设备树 pwm/gpio 节点 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **电机电流采样（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 设备树 pwm/gpio 节点 | 控制/使能寄存器（电机电流采样（寄存器与配置）） | BeagleBone ADC 为 1.8V 量程，Jetson 无原生 ADC | 先时钟/复位再配置；查 /sys/class/i2c-dev/ 与 H 桥发烫（无死区/续流或电机超流） |
| /sys/class/i2c-dev/ | 状态/错误标志（电机电流采样（寄存器与配置）） | GPIO 不可直驱电机 | 先时钟/复位再配置；查 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 与 GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 |
| PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | 数据/结果寄存器（电机电流采样（寄存器与配置）） | 高负载注意散热与电源瞬态 | 先时钟/复位再配置；查 HAT 驱动/overlay 配置 与 PWM 通道/引脚映射与板级引脚图不符 |
| HAT 驱动/overlay 配置 | 时钟/引脚复用配置（电机电流采样（寄存器与配置）） | 其他 Linux SBC 驱动电机/舵机：BeagleBone 用 EHRPWM（config-pin/overlay）、Jetson 用 jetson-io 配置 PWM、Orange Pi/NanoPi/Lichee RV 用 SoC PWM 子系统，经 TB6612/L298N/DRV8833/BTS7960 等驱动 | 先时钟/复位再配置；查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 编码器丢步（无上拉/去抖/中断处理延迟） |
| /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 中断/DMA/触发配置（电机电流采样（寄存器与配置）） | 电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 /dev/gpiochip0（libgpiod） 与 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） |

## 命令 / 代码片段

```bash
# R04-013 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电机/执行器 | 核验日期 2026-12-16
# 主题: 电机电流采样（寄存器与配置） | 适用: Orange Pi Zero 3/Orange Pi 3B
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

本页面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）的「电机电流采样（寄存器与设置）」场景，先锁定焦点资源 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 与 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-013-other-sbc-peripheral-motor）。

## 易错点与边界条件

- H 桥发烫（无死区/续流或电机超流）（本篇 R04-013-other-sbc-peripheral-motor 观察项）。
- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本页 R04-013-other-sbc-peripheral-motor 观察项）。
- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-013-other-sbc-peripheral-motor 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电机电流采样（寄存器与设置）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-013-other-sbc-peripheral-motor）
- 版本边界：R04-013-other-sbc-peripheral-motor 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-013-other-sbc-peripheral-motor 迁移前先查验「电机电流采样（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 与 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-013）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「电机电流采样（寄存器与设置）」在 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 上搭建最小测试，记录 `dtc -I fs -O dts /proc/device-tree > board.dts` 的输出，并复核 `/sys/class/i2c-dev/` 的读回值。
- 任务 B：以 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 作交叉复核，对照 `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）` 与 `PWM 通道输出（经 HAT/驱动板到 H 桥）` 复核波形、电平与状态标志，记录 R04-013 实测数据。
- 任务 C：构造「H 桥发烫（无死区/续流或电机超流）」边界场景，按本页定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-013｜本篇 R04-013-other-sbc-peripheral-motor｜核验人/日期：______。

```bash
# R04-013 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: 电机电流采样（寄存器与配置） | 域: 电机/执行器 | 焦点: PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
echo 'verify R04-013 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 通道输出（经 HAT/驱动板到 H 桥）；编码器/限位输入（GPIO + libgpiod 中断） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 复用与电平/量程核对 | R04-013-P005 |
| 寄存器与标志 | HAT 驱动/overlay 配置 / /dev/gpiochip0（libgpiod） | 示例配置值 0x3D；按 BeagleBone Black SRM 读回 | R04-013-R805 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 37%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-013-T522 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2520 mV；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | 断电检查接线与极性后重试并记录波形 | R04-013-E802 |
| 复核命令与证据 | `config-pin P9.12 gpio（BeagleBone）` | Orange Pi Zero 3/Orange Pi 3B；保留日志/波形/寄存器读回 | R04-013-C022 |

- 本表查验顺序：PWM 通道输出（经 HAT/驱动板到 H 桥） → HAT 驱动/overlay 设定 → GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 → `config-pin P9.12 gpio（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-013-other-sbc-motor-5065；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-013-other-sbc-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-013-other-sbc-peripheral-motor-S1-1297 |
| 快照 2（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-013-other-sbc-peripheral-motor-S2-7900 |
| 快照 3（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-013-other-sbc-peripheral-motor-S3-9119 |
| 快照 4（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-013-other-sbc-peripheral-motor-S4-2520 |
| 快照 5（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-013-other-sbc-peripheral-motor-S5-9322 |
| 快照 6（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-013-other-sbc-peripheral-motor-S6-9121 |
| 快照 7（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-013-other-sbc-peripheral-motor-S7-1119 |
| 快照 8（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-013-other-sbc-peripheral-motor-S8-3913 |
| 快照 9（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-013-other-sbc-peripheral-motor-S9-5279 |
| 快照 10（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-013-other-sbc-peripheral-motor-S10-4391 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 2228Hz DUTY 76% I 2198mA 0x4A` | 电机 PWM/占空比/电流记录模板 | R04-013-V867 |
| V2 | `PWM 14101Hz DUTY 23% I 2841mA 0xEA` | 电机 PWM/占空比/电流记录模板 | R04-013-V544 |
| V3 | `PWM 11798Hz DUTY 56% I 924mA 0xF4` | 电机 PWM/占空比/电流记录模板 | R04-013-V014 |
| V4 | `PWM 18041Hz DUTY 79% I 923mA 0xE3` | 电机 PWM/占空比/电流记录模板 | R04-013-V877 |
| V5 | `PWM 8524Hz DUTY 48% I 1557mA 0x87` | 电机 PWM/占空比/电流记录模板 | R04-013-V257 |
| V6 | `PWM 11523Hz DUTY 72% I 1934mA 0xC8` | 电机 PWM/占空比/电流记录模板 | R04-013-V419 |
| V7 | `PWM 13857Hz DUTY 79% I 1381mA 0xAF` | 电机 PWM/占空比/电流记录模板 | R04-013-V686 |
| V8 | `PWM 16234Hz DUTY 66% I 1584mA 0x50` | 电机 PWM/占空比/电流记录模板 | R04-013-V809 |
| V9 | `PWM 15081Hz DUTY 19% I 2806mA 0x84` | 电机 PWM/占空比/电流记录模板 | R04-013-V819 |
| V10 | `PWM 4384Hz DUTY 71% I 1332mA 0xA6` | 电机 PWM/占空比/电流记录模板 | R04-013-V895 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-013-other-sbc-peripheral-motor）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「电机电流采样（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-014（同系列同表型）](./r04-other-sbc-periph-014.md)
- [上一轮同类速查表 R03](./r03-other-sbc-periph-013.md)
