---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-010）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-010）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-other-sbc-peripheral-motor

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-010-other-sbc-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（寄存器与设置）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「H 桥互补 PWM 与死区（寄存器与设置）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-010-other-sbc-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；本篇聚焦「H 桥互补 PWM 与死区（寄存器与设置）」，寄存器/位域名称以 BeagleBone Black SRM 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **H 桥互补 PWM 与死区（寄存器与设置）｜控制与命令寄存器**：/sys/class/i2c-dev/、PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）；评审与测试时重点看 HAT 驱动/overlay 设置 的启停位、模式位与时钟使能；电流采样可用外接 ADC/INA219（I2C）。
4. **H 桥互补 PWM 与死区（寄存器与设置）｜状态与错误标志**：HAT 驱动/overlay 设置、/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **H 桥互补 PWM 与死区（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；BeagleBone ADC 为 1.8V 量程，Jetson 无原生 ADC；Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与 Jetson 12-pin/按键排针（按模组载板） 的复用编号要在初始化前锁定。
6. **H 桥互补 PWM 与死区（寄存器与设定）｜中断/DMA/触发器设定**：/dev/gpiochip0（libgpiod）、设备树 pwm/gpio 节点 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ls /sys/class/pwm/ 与 i2cdetect -y 1（HAT/电流传感器） 配合运用时注意缓冲生命周期与错误回调。
7. **H 桥互补 PWM 与死区（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：Jetson：40-pin header + I2C/SPI（外接 ADC）；PWM/定时输出：设备树 pwm 节点 + pinctrl；电源/低功耗：rtcwake -m mem -s 60；电池/充电管理：/sys/class/power_supply/*/capacity；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **H 桥互补 PWM 与死区（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 HAT 驱动/overlay 设置 与 /dev/gpiochip0（libgpiod） 校验写入生效。
9. **H 桥互补 PWM 与死区（寄存器与设置）｜寄存器读回与排错**：用调试器或 config-pin P9.12 gpio（BeagleBone） 读回关键寄存器；PWM 通道/引脚映射与板级引脚图不符 是「H 桥互补 PWM 与死区（寄存器与设置）」高发异常；对照 BeagleBone Black SRM 的复位值与勘误表排查。
10. **H 桥互补 PWM 与死区（寄存器与设置）｜中断优先级与并发保护**：编码器丢步（无上拉/去抖/中断处理延迟）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **H 桥互补 PWM 与死区（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /sys/class/i2c-dev/ 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **H 桥互补 PWM 与死区（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/class/i2c-dev/ | 控制/使能寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | 编码器/限位接 GPIO（3.3V 逻辑，5V 信号需电平转换）用 libgpiod/Jetson.GPIO 读取 | 先时钟/复位再配置；查 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 与 GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 |
| PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | 状态/错误标志（H 桥互补 PWM 与死区（寄存器与配置）） | 电流采样可用外接 ADC/INA219（I2C） | 先时钟/复位再配置；查 HAT 驱动/overlay 配置 与 PWM 通道/引脚映射与板级引脚图不符 |
| HAT 驱动/overlay 配置 | 数据/结果寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | BeagleBone ADC 为 1.8V 量程，Jetson 无原生 ADC | 先时钟/复位再配置；查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 编码器丢步（无上拉/去抖/中断处理延迟） |
| /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 时钟/引脚复用配置（H 桥互补 PWM 与死区（寄存器与配置）） | GPIO 不可直驱电机 | 先时钟/复位再配置；查 /dev/gpiochip0（libgpiod） 与 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） |
| /dev/gpiochip0（libgpiod） | 中断/DMA/触发配置（H 桥互补 PWM 与死区（寄存器与配置）） | 高负载注意散热与电源瞬态 | 先时钟/复位再配置；查 设备树 pwm/gpio 节点 与 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） |

## 命令 / 代码片段

```bash
# R04-010 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电机/执行器 | 核验日期 2026-12-16
# 主题: H 桥互补 PWM 与死区（寄存器与配置） | 适用: Lichee RV Dock / MangoPi MQ-Pro（D1）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Lichee RV Dock / MangoPi MQ-Pro（D1））的「H 桥互补 PWM 与死区（寄存器与设置）」时，把 HAT 驱动/overlay 设置 作为入口、/dev/gpiochip0（libgpiod） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-other-sbc-peripheral-motor）。

## 易错点与边界条件

- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本篇 R04-010-other-sbc-peripheral-motor 观察项）。
- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-010-other-sbc-peripheral-motor 观察项）。
- 编码器丢步（无上拉/去抖/中断处理延迟）（本篇 R04-010-other-sbc-peripheral-motor 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 HAT 驱动/overlay 设置 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-010-other-sbc-peripheral-motor）
- 版本边界：R04-010-other-sbc-peripheral-motor 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-010-other-sbc-peripheral-motor 迁移前先比对「H 桥互补 PWM 与死区（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 HAT 驱动/overlay 设定 与 /dev/gpiochip0（libgpiod）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「H 桥互补 PWM 与死区（寄存器与设定）」在 HAT 驱动/overlay 设定 上搭建最小测试，记录 `config-pin -q P9.12（BeagleBone）` 的输出，并比对 `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）` 的读回值。
- 任务 B：以 /dev/gpiochip0（libgpiod） 作交叉查验，对照 `HAT 驱动/overlay 设定` 与 `H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突」边界场景，按本篇定位步骤排查并用 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-other-sbc-peripheral-motor｜核验人/日期：______。

```bash
# R04-010 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: H 桥互补 PWM 与死区（寄存器与配置） | 域: 电机/执行器 | 焦点: HAT 驱动/overlay 配置
gpioinfo | head -30
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | HAT 驱动/overlay 配置 / /dev/gpiochip0（libgpiod） 复用与电平/量程核对 | R04-010-P757 |
| 寄存器与标志 | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / 设备树 pwm/gpio 节点 | 示例配置值 0x4C；按 BeagleBone Black SRM 读回 | R04-010-R518 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 54%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T048 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2608 mV；PWM 通道/引脚映射与板级引脚图不符 | 断电检查接线与极性后重试并记录波形 | R04-010-E407 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/波形/寄存器读回 | R04-010-C459 |

- 本表查验顺序：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） → /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; → PWM 通道/引脚映射与板级引脚图不符 → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-other-sbc-motor-9496；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-010-other-sbc-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 HAT 驱动/overlay 设定。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-010-other-sbc-peripheral-motor-S1-6489 |
| 快照 2（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-010-other-sbc-peripheral-motor-S2-3067 |
| 快照 3（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-010-other-sbc-peripheral-motor-S3-9984 |
| 快照 4（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-010-other-sbc-peripheral-motor-S4-3745 |
| 快照 5（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-010-other-sbc-peripheral-motor-S5-0168 |
| 快照 6（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-010-other-sbc-peripheral-motor-S6-5626 |
| 快照 7（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-010-other-sbc-peripheral-motor-S7-7034 |
| 快照 8（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-010-other-sbc-peripheral-motor-S8-3616 |
| 快照 9（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-010-other-sbc-peripheral-motor-S9-3701 |
| 快照 10（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-010-other-sbc-peripheral-motor-S10-0993 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 9574Hz DUTY 27% I 1695mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-010-V476 |
| V2 | `PWM 14832Hz DUTY 40% I 2338mA 0xDB` | 电机 PWM/占空比/电流记录模板 | R04-010-V118 |
| V3 | `PWM 2095Hz DUTY 63% I 2206mA 0x00` | 电机 PWM/占空比/电流记录模板 | R04-010-V805 |
| V4 | `PWM 13038Hz DUTY 51% I 595mA 0xD8` | 电机 PWM/占空比/电流记录模板 | R04-010-V601 |
| V5 | `PWM 14706Hz DUTY 40% I 1745mA 0x02` | 电机 PWM/占空比/电流记录模板 | R04-010-V416 |
| V6 | `PWM 9895Hz DUTY 20% I 1735mA 0x2C` | 电机 PWM/占空比/电流记录模板 | R04-010-V456 |
| V7 | `PWM 13745Hz DUTY 60% I 100mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-010-V103 |
| V8 | `PWM 4935Hz DUTY 5% I 505mA 0xF8` | 电机 PWM/占空比/电流记录模板 | R04-010-V221 |
| V9 | `PWM 4700Hz DUTY 20% I 2681mA 0xF9` | 电机 PWM/占空比/电流记录模板 | R04-010-V235 |
| V10 | `PWM 1505Hz DUTY 76% I 2184mA 0xEB` | 电机 PWM/占空比/电流记录模板 | R04-010-V477 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-010-other-sbc-peripheral-motor）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「H 桥互补 PWM 与死区（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-other-sbc-periph-011.md)
- [上一轮同类速查表 R03](./r03-other-sbc-periph-010.md)
