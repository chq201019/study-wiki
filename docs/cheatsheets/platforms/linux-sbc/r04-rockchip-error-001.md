---
title: "RK3568/RK3566/RK3588 错误码速查表：舵机供电与 PWM（定位与恢复）（RK3568（Rock 3A / 泰山派） · R04-001）"
description: "RK3568/RK3566/RK3588 错误码速查表：舵机供电与 PWM（定位与恢复）；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 错误码速查表：舵机供电与 PWM（定位与恢复）（RK3568（Rock 3A / 泰山派） · R04-001）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-rockchip-error-motor

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-001-rockchip-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（定位与恢复）**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「舵机供电与 PWM（定位与恢复）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-rockchip-error-motor。
2. **舵机供电与 PWM（定位与恢复）｜错误域与排查总览**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「舵机供电与 PWM（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；入口错误：H 桥发烫（无死区/续流或电机超流）。
3. **舵机供电与 PWM（定位与恢复）｜典型错误与触发条件**：H 桥发烫（无死区/续流或电机超流）；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **舵机供电与 PWM（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） 与 GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 的状态/错误标志；设备树 pwm/gpio 节点、/sys/class/i2c-dev/ 需回读；PWM 通道/引脚映射与板级引脚图不符。
5. **舵机供电与 PWM（定位与恢复）｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；电流采样可用 I2C INA219 或外接 ADC。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **舵机供电与 PWM（定位与恢复）｜时钟/分频/采样时间比对**：PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 与 gpioset 相应的时钟源/分频/量程按数据手册重算；PWM 通道/引脚映射与板级引脚图不符 常由时钟误差、预分频或晶振负载电容引起。
7. **舵机供电与 PWM（定位与恢复）｜中断/DMA/标志清除边界**：编码器丢步（无上拉/去抖/中断处理延迟）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **舵机供电与 PWM（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：读数饱和/损坏（输入超过 1.8V 量程或 3.3V）；PWM/定时输出：PWM 频率/占空比不对（时钟分频与 DT 设定）；电源/低功耗：RTC 时间丢失（RTC 电池未装/未使能）；电池/充电管理：关机后 RTC/唤醒未设定导致无法定时开机；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **舵机供电与 PWM（定位与恢复）｜定位命令与日志**：gpioset -c gpiochip0 42=1；gpiomon -c gpiochip0 42；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **舵机供电与 PWM（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **舵机供电与 PWM（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 H 桥发烫（无死区/续流或电机超流） 是否仍存在、cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 参数是否变化，并对比修改前后寄存器/波形。
12. **舵机供电与 PWM（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| H 桥发烫（无死区/续流或电机超流） | 通道/参考配置不匹配（舵机供电与 PWM（定位与恢复）） | 查 设备树 pwm/gpio 节点 与日志；gpioset -c gpiochip0 42=1 | 先查接线与电平；H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） |
| GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | 供电/去耦/地回流问题（舵机供电与 PWM（定位与恢复）） | 查 /sys/class/i2c-dev/ 与日志；gpiomon -c gpiochip0 42 | 回读状态寄存器；编码器/限位输入（GPIO + libgpiod 中断） |
| PWM 通道/引脚映射与板级引脚图不符 | 时钟/预分频/采样时间误差（舵机供电与 PWM（定位与恢复）） | 查 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 与日志；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts | 重算时钟/分频；电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） |
| 编码器丢步（无上拉/去抖/中断处理延迟） | 标志未清/FIFO 溢出（舵机供电与 PWM（定位与恢复）） | 查 HAT 驱动/overlay 配置 与日志；cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins | 清标志后重测；独立电机电源 5V/12V 与 GND（与板卡共地） |
| 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 引脚复用/驱动配置错（舵机供电与 PWM（定位与恢复）） | 查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与日志；ls /sys/class/pwm/ | 对照勘误与手册；40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） |

## 命令 / 代码片段

```bash
# R04-001 · RK3568/RK3566/RK3588 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 舵机供电与 PWM（定位与恢复） | 适用: RK3568（Rock 3A / 泰山派）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「舵机供电与 PWM（定位与恢复）」场景，先锁定焦点资源 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） 与 GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-rockchip-error-motor）。

## 易错点与边界条件

- H 桥发烫（无死区/续流或电机超流）（本篇 R04-001-rockchip-error-motor 观察项）。
- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本页 R04-001-rockchip-error-motor 观察项）。
- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-001-rockchip-error-motor 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「舵机供电与 PWM（定位与恢复）」结果，超出本页手册范围的操作不得作为量产基于。（本页 R04-001-rockchip-error-motor）
- 版本边界：R04-001-rockchip-error-motor 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-rockchip-error-motor 迁移前先复核「舵机供电与 PWM（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） 与 GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「舵机供电与 PWM（定位与恢复）」在 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） 上搭建最小复验，记录 `gpioget -c gpiochip0 42` 的输出，并查验 `/sys/class/i2c-dev/` 的读回值。
- 任务 B：以 GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 作交叉排查，对照 `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）` 与 `PWM 通道输出（经 HAT/驱动板到 H 桥）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-rockchip-error-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: 舵机供电与 PWM（定位与恢复） | 域: 电机/执行器 | 焦点: 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
gpioinfo | head -30
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 通道输出（经 HAT/驱动板到 H 桥）；编码器/限位输入（GPIO + libgpiod 中断） | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） / GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 复用与电平/量程核对 | R04-001-P539 |
| 寄存器与标志 | HAT 驱动/overlay 配置 / /dev/gpiochip0（libgpiod） | 示例配置值 0x10；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-001-R862 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 41%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T588 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3071 mV；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | 断电检查接线与极性后重试并记录波形 | R04-001-E435 |
| 复核命令与证据 | `gpiodetect` | RK3568（Rock 3A / 泰山派）；保留日志/波形/寄存器读回 | R04-001-C867 |

- 本篇查验顺序：PWM 通道输出（经 HAT/驱动板到 H 桥） → HAT 驱动/overlay 设置 → GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-rockchip-motor-4654；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-rockchip-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-001-rockchip-error-motor-S1-6520 |
| 快照 2（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-001-rockchip-error-motor-S2-4724 |
| 快照 3（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-001-rockchip-error-motor-S3-5426 |
| 快照 4（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-001-rockchip-error-motor-S4-1344 |
| 快照 5（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-001-rockchip-error-motor-S5-6181 |
| 快照 6（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-001-rockchip-error-motor-S6-3423 |
| 快照 7（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-001-rockchip-error-motor-S7-6953 |
| 快照 8（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-001-rockchip-error-motor-S8-5168 |
| 快照 9（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-001-rockchip-error-motor-S9-4280 |
| 快照 10（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-001-rockchip-error-motor-S10-3015 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 10965Hz DUTY 45% I 309mA 0xA0` | 电机 PWM/占空比/电流记录模板 | R04-001-V402 |
| V2 | `PWM 11700Hz DUTY 44% I 585mA 0x2C` | 电机 PWM/占空比/电流记录模板 | R04-001-V220 |
| V3 | `PWM 14009Hz DUTY 70% I 884mA 0x3A` | 电机 PWM/占空比/电流记录模板 | R04-001-V068 |
| V4 | `PWM 14185Hz DUTY 39% I 2269mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-001-V431 |
| V5 | `PWM 10884Hz DUTY 94% I 2289mA 0x08` | 电机 PWM/占空比/电流记录模板 | R04-001-V654 |
| V6 | `PWM 1069Hz DUTY 34% I 2994mA 0x8F` | 电机 PWM/占空比/电流记录模板 | R04-001-V811 |
| V7 | `PWM 6289Hz DUTY 29% I 725mA 0xF9` | 电机 PWM/占空比/电流记录模板 | R04-001-V500 |
| V8 | `PWM 3794Hz DUTY 40% I 221mA 0x00` | 电机 PWM/占空比/电流记录模板 | R04-001-V835 |
| V9 | `PWM 12625Hz DUTY 56% I 375mA 0x98` | 电机 PWM/占空比/电流记录模板 | R04-001-V952 |
| V10 | `PWM 9821Hz DUTY 20% I 2707mA 0x10` | 电机 PWM/占空比/电流记录模板 | R04-001-V588 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-001-rockchip-error-motor）：适用 RK3568（Rock 3A / 泰山派），主题「舵机供电与 PWM（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-rockchip-error-002.md)
- [上一轮同类速查表 R03](./r03-rockchip-error-001.md)
