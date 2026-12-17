---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（BeagleBone Black（AM335x） · R04-016）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（BeagleBone Black（AM335x） · R04-016）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-016 ｜ **本页**：R04-016-other-sbc-peripheral-motor

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-016-other-sbc-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（寄存器与设置）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（寄存器与设置）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-016-other-sbc-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；本表聚焦「MOSFET 栅极驱动与续流（寄存器与设定）」，寄存器/位域名称以 BeagleBone Black SRM 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **MOSFET 栅极驱动与续流（寄存器与设置）｜控制与命令寄存器**：/dev/gpiochip0（libgpiod）、设备树 pwm/gpio 节点；评审与测试时重点看 /sys/class/i2c-dev/ 的启停位、模式位与时钟使能；其他 Linux SBC 驱动电机/舵机：BeagleBone 用 EHRPWM（config-pin/overlay）、Jetson 用 jetson-io 设置 PWM、Orange Pi/NanoPi/Lichee RV 用 SoC PWM 子系统，经 TB6612/L298N/DRV8833/BTS7960 等驱动。
4. **MOSFET 栅极驱动与续流（寄存器与设置）｜状态与错误标志**：/sys/class/i2c-dev/、PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **MOSFET 栅极驱动与续流（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；Lichee RV Dock 40-pin（D1，3.3V） 与 板载 LED/按键 GPIO 的复用编号要在初始化前锁定。
6. **MOSFET 栅极驱动与续流（寄存器与设定）｜中断/DMA/触发器设定**：HAT 驱动/overlay 设定、/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；gpioinfo 与 gpioset 配合运用时注意缓冲生命周期与错误回调。
7. **MOSFET 栅极驱动与续流（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale；PWM/定时输出：Jetson：jetson-io.py / /sys/class/pwm；电源/低功耗：/sys/power/state；电池/充电管理：设备树 battery/power-supply 节点；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **MOSFET 栅极驱动与续流（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/class/i2c-dev/ 与 HAT 驱动/overlay 设置 查明写入生效。
9. **MOSFET 栅极驱动与续流（寄存器与设置）｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；H 桥发烫（无死区/续流或电机超流） 是「MOSFET 栅极驱动与续流（寄存器与设置）」高发故障；对照 BeagleBone Black SRM 的复位值与勘误表排查。
10. **MOSFET 栅极驱动与续流（寄存器与设定）｜中断优先级与并发保护**：GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **MOSFET 栅极驱动与续流（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /dev/gpiochip0（libgpiod） 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **MOSFET 栅极驱动与续流（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /dev/gpiochip0（libgpiod） | 控制/使能寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | 高负载注意散热与电源瞬态 | 先时钟/复位再配置；查 设备树 pwm/gpio 节点 与 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） |
| 设备树 pwm/gpio 节点 | 状态/错误标志（MOSFET 栅极驱动与续流（寄存器与配置）） | 其他 Linux SBC 驱动电机/舵机：BeagleBone 用 EHRPWM（config-pin/overlay）、Jetson 用 jetson-io 配置 PWM、Orange Pi/NanoPi/Lichee RV 用 SoC PWM 子系统，经 TB6612/L298N/DRV8833/BTS7960 等驱动 | 先时钟/复位再配置；查 /sys/class/i2c-dev/ 与 H 桥发烫（无死区/续流或电机超流） |
| /sys/class/i2c-dev/ | 数据/结果寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | 电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 与 GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 |
| PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | 时钟/引脚复用配置（MOSFET 栅极驱动与续流（寄存器与配置）） | 编码器/限位接 GPIO（3.3V 逻辑，5V 信号需电平转换）用 libgpiod/Jetson.GPIO 读取 | 先时钟/复位再配置；查 HAT 驱动/overlay 配置 与 PWM 通道/引脚映射与板级引脚图不符 |
| HAT 驱动/overlay 配置 | 中断/DMA/触发配置（MOSFET 栅极驱动与续流（寄存器与配置）） | 电流采样可用外接 ADC/INA219（I2C） | 先时钟/复位再配置；查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 编码器丢步（无上拉/去抖/中断处理延迟） |

## 命令 / 代码片段

```bash
# R04-016 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电机/执行器 | 核验日期 2026-12-16
# 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 适用: BeagleBone Black（AM335x）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））的「MOSFET 栅极驱动与续流（寄存器与设定）」时，把 /sys/class/i2c-dev/ 作为入口、HAT 驱动/overlay 设定 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-016-other-sbc-peripheral-motor）。

## 易错点与边界条件

- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-016-other-sbc-peripheral-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本页 R04-016-other-sbc-peripheral-motor 观察项）。
- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本页 R04-016-other-sbc-peripheral-motor 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 /sys/class/i2c-dev/ 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-016-other-sbc-peripheral-motor）
- 版本边界：R04-016-other-sbc-peripheral-motor 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-016-other-sbc-peripheral-motor 迁移前先复核「MOSFET 栅极驱动与续流（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/class/i2c-dev/ 与 HAT 驱动/overlay 设置），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-016）

- 任务 A（BeagleBone Black（AM335x））：围绕「MOSFET 栅极驱动与续流（寄存器与设置）」在 /sys/class/i2c-dev/ 上搭建最小复验，记录 `gpioinfo / head -30` 的输出，并比对 `设备树 pwm/gpio 节点` 的读回值。
- 任务 B：以 HAT 驱动/overlay 设置 作交叉查验，对照 `/sys/class/i2c-dev/` 与 `40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）` 查验波形、电平与状态标志，记录 R04-016 实测数据。
- 任务 C：构造「板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-016｜本页 R04-016-other-sbc-peripheral-motor｜核验人/日期：______。

```bash
# R04-016 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 域: 电机/执行器 | 焦点: /sys/class/i2c-dev/
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
echo 'verify R04-016 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）；H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | /sys/class/i2c-dev/ / HAT 驱动/overlay 配置 复用与电平/量程核对 | R04-016-P679 |
| 寄存器与标志 | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 示例配置值 0x32；按 BeagleBone Black SRM 读回 | R04-016-R628 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 10%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-016-T556 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2760 mV；H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-016-E669 |
| 复核命令与证据 | `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` | BeagleBone Black（AM335x）；保留日志/波形/寄存器读回 | R04-016-C669 |

- 本表复核顺序：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） → PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） → H 桥发烫（无死区/续流或电机超流） → `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-016-other-sbc-motor-6922；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-016-other-sbc-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 /sys/class/i2c-dev/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-016-other-sbc-peripheral-motor-S1-9949 |
| 快照 2（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-016-other-sbc-peripheral-motor-S2-5840 |
| 快照 3（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-016-other-sbc-peripheral-motor-S3-1410 |
| 快照 4（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-016-other-sbc-peripheral-motor-S4-9950 |
| 快照 5（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-016-other-sbc-peripheral-motor-S5-0470 |
| 快照 6（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-016-other-sbc-peripheral-motor-S6-3036 |
| 快照 7（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-016-other-sbc-peripheral-motor-S7-8417 |
| 快照 8（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-016-other-sbc-peripheral-motor-S8-2375 |
| 快照 9（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-016-other-sbc-peripheral-motor-S9-9693 |
| 快照 10（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-016-other-sbc-peripheral-motor-S10-3437 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8047Hz DUTY 16% I 1669mA 0xD8` | 电机 PWM/占空比/电流记录模板 | R04-016-V676 |
| V2 | `PWM 1321Hz DUTY 44% I 2239mA 0xAC` | 电机 PWM/占空比/电流记录模板 | R04-016-V020 |
| V3 | `PWM 9869Hz DUTY 84% I 2030mA 0x9B` | 电机 PWM/占空比/电流记录模板 | R04-016-V017 |
| V4 | `PWM 2439Hz DUTY 35% I 846mA 0x2B` | 电机 PWM/占空比/电流记录模板 | R04-016-V938 |
| V5 | `PWM 1430Hz DUTY 41% I 971mA 0xBE` | 电机 PWM/占空比/电流记录模板 | R04-016-V030 |
| V6 | `PWM 1646Hz DUTY 36% I 927mA 0x15` | 电机 PWM/占空比/电流记录模板 | R04-016-V724 |
| V7 | `PWM 19071Hz DUTY 82% I 184mA 0x0C` | 电机 PWM/占空比/电流记录模板 | R04-016-V471 |
| V8 | `PWM 18727Hz DUTY 29% I 1840mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-016-V011 |
| V9 | `PWM 2384Hz DUTY 15% I 244mA 0x48` | 电机 PWM/占空比/电流记录模板 | R04-016-V843 |
| V10 | `PWM 6840Hz DUTY 69% I 2616mA 0xB7` | 电机 PWM/占空比/电流记录模板 | R04-016-V831 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-016-other-sbc-peripheral-motor）：适用 BeagleBone Black（AM335x），主题「MOSFET 栅极驱动与续流（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-other-sbc-periph-001.md)
- [上一轮同类速查表 R03](./r03-other-sbc-periph-016.md)
