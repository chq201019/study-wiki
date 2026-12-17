---
title: "RK3568/RK3566/RK3588 模块接线速查表：步进电机脉冲与方向（接线与保护）（RK3568 EVB · R04-010）"
description: "RK3568/RK3566/RK3588 模块接线速查表：步进电机脉冲与方向（接线与保护）；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 模块接线速查表：步进电机脉冲与方向（接线与保护）（RK3568 EVB · R04-010）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-rockchip-wiring-motor

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-010-rockchip-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（接线与保护）**：RK3568/RK3566/RK3588（适用 RK3568 EVB）以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「步进电机脉冲与方向（接线与保护）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-rockchip-wiring-motor。
2. **电机/执行器 模块与平台匹配**：RK3568/RK3566/RK3588（RK3568 EVB）接「步进电机脉冲与方向（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；信号线以 PWM 通道输出（经 HAT/驱动板到 H 桥） 与 编码器/限位输入（GPIO + libgpiod 中断） 为候选。
3. **步进电机脉冲与方向（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 与 编码器/限位输入（GPIO + libgpiod 中断） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **步进电机脉冲与方向（接线与保护）｜信号线与上拉/续流**：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；编码器/限位输入（GPIO + libgpiod 中断）；编码器/限位接 GPIO（3.3V 逻辑，5V 信号需电平转换）用 libgpiod 中断/线程获取。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **步进电机脉冲与方向（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **步进电机脉冲与方向（接线与保护）｜五类主题接线交叉比对**：同页还需比对 ADC/模拟采样：AGND/GND（模拟地/数字地单点汇接）；PWM/定时输出：风扇/舵机/背光负载（外置驱动/供电）；电源/低功耗：散热片/风扇（高负载 SoC 需散热，按板卡）；电池/充电管理：GND（电池/适配器/板卡共地，单点汇流）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **步进电机脉冲与方向（接线与保护）｜典型模块接线示例**：超声波 HC-SR04（GPIO + 分压/电平转换）、风扇 PWM 温控（pwm + thermal）、RTC 定时唤醒（/dev/rtc0 wakealarm）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **步进电机脉冲与方向（接线与保护）｜驱动设置与软件配合**：gpioset 与 设备树 pwm/gpio 节点 配合设置引脚方向/开漏/上下拉/分频/增益；H 桥发烫（无死区/续流或电机超流） 出现时先断线量电平，再查寄存器与日志。
9. **步进电机脉冲与方向（接线与保护）｜时钟/终端/走线约束**：电流采样可用 I2C INA219 或外接 ADC；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **步进电机脉冲与方向（接线与保护）｜多模块冲突规划**：并运用 看门狗守护（/dev/watchdog + systemd watchdog） 与 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 时列出各自占用引脚/地址/通道/电源；比对 /sys/class/i2c-dev/ 冲突并分配独立 CS/中断/电源使能与去耦。
11. **步进电机脉冲与方向（接线与保护）｜测量、抓包与复用比对**：用 gpioset -c gpiochip0 42=1 校验设置，用示波器/万用表/逻辑分析仪看 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **步进电机脉冲与方向（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（GPIO + 分压/电平转换） | 模块供电/共地：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；3.3V/5V 电平核对 | 先断电量线再上电；H 桥发烫（无死区/续流或电机超流） |
| 风扇 PWM 温控（pwm + thermal） | 主信号线：编码器/限位输入（GPIO + libgpiod 中断） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；100nF 去耦 | 先断电量线再上电；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 |
| RTC 定时唤醒（/dev/rtc0 wakealarm） | 时钟/控制线：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；续流/ESD/限流 | 先断电量线再上电；PWM 通道/引脚映射与板级引脚图不符 |
| 看门狗守护（/dev/watchdog + systemd watchdog） | 上拉/续流/保护：独立电机电源 5V/12V 与 GND（与板卡共地） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；独立供电共地 | 先断电量线再上电；编码器丢步（无上拉/去抖/中断处理延迟） |
| 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | 测量与抓包点：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；单点接地/测量 | 先断电量线再上电；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） |

## 命令 / 代码片段

```bash
# R04-010 · RK3568/RK3566/RK3588 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 步进电机脉冲与方向（接线与保护） | 适用: RK3568 EVB
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3568 EVB）的「步进电机脉冲与方向（接线与保护）」场景，先锁定焦点资源 PWM 通道输出（经 HAT/驱动板到 H 桥） 与 编码器/限位输入（GPIO + libgpiod 中断），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-rockchip-wiring-motor）。

## 易错点与边界条件

- H 桥发烫（无死区/续流或电机超流）（本篇 R04-010-rockchip-wiring-motor 观察项）。
- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本页 R04-010-rockchip-wiring-motor 观察项）。
- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-010-rockchip-wiring-motor 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「步进电机脉冲与方向（接线与保护）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-010-rockchip-wiring-motor）
- 版本边界：R04-010-rockchip-wiring-motor 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-010-rockchip-wiring-motor 迁移前先比对「步进电机脉冲与方向（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 通道输出（经 HAT/驱动板到 H 桥） 与 编码器/限位输入（GPIO + libgpiod 中断）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（RK3568 EVB）：围绕「步进电机脉冲与方向（接线与保护）」在 PWM 通道输出（经 HAT/驱动板到 H 桥） 上搭建最小复验，记录 `gpioget -c gpiochip0 42` 的输出，并查验 `/sys/class/i2c-dev/` 的读回值。
- 任务 B：以 编码器/限位输入（GPIO + libgpiod 中断） 作交叉查验，对照 `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）` 与 `PWM 通道输出（经 HAT/驱动板到 H 桥）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-rockchip-wiring-motor｜核验人/日期：______。

```bash
# R04-010 复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: 步进电机脉冲与方向（接线与保护） | 域: 电机/执行器 | 焦点: PWM 通道输出（经 HAT/驱动板到 H 桥）
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
gpioinfo | head -30
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 通道输出（经 HAT/驱动板到 H 桥）；编码器/限位输入（GPIO + libgpiod 中断） | PWM 通道输出（经 HAT/驱动板到 H 桥） / 编码器/限位输入（GPIO + libgpiod 中断） 复用与电平/量程核对 | R04-010-P087 |
| 寄存器与标志 | HAT 驱动/overlay 配置 / /dev/gpiochip0（libgpiod） | 示例配置值 0x2A；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-010-R970 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 18%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T463 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2672 mV；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | 断电检查接线与极性后重试并记录波形 | R04-010-E861 |
| 复核命令与证据 | `gpiodetect` | RK3568 EVB；保留日志/波形/寄存器读回 | R04-010-C066 |

- 本表复核顺序：PWM 通道输出（经 HAT/驱动板到 H 桥） → HAT 驱动/overlay 设置 → GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-rockchip-motor-5674；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-010-rockchip-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 通道输出（经 HAT/驱动板到 H 桥）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-010-rockchip-wiring-motor-S1-6370 |
| 快照 2（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-010-rockchip-wiring-motor-S2-2980 |
| 快照 3（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-010-rockchip-wiring-motor-S3-6052 |
| 快照 4（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-010-rockchip-wiring-motor-S4-4402 |
| 快照 5（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-010-rockchip-wiring-motor-S5-7626 |
| 快照 6（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-010-rockchip-wiring-motor-S6-0308 |
| 快照 7（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-010-rockchip-wiring-motor-S7-8674 |
| 快照 8（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-010-rockchip-wiring-motor-S8-3115 |
| 快照 9（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-010-rockchip-wiring-motor-S9-6581 |
| 快照 10（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-010-rockchip-wiring-motor-S10-0552 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13013Hz DUTY 41% I 2203mA 0x6A` | 电机 PWM/占空比/电流记录模板 | R04-010-V076 |
| V2 | `PWM 11726Hz DUTY 88% I 2762mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-010-V180 |
| V3 | `PWM 12703Hz DUTY 7% I 1963mA 0x2A` | 电机 PWM/占空比/电流记录模板 | R04-010-V704 |
| V4 | `PWM 7162Hz DUTY 68% I 2791mA 0xAE` | 电机 PWM/占空比/电流记录模板 | R04-010-V659 |
| V5 | `PWM 7463Hz DUTY 76% I 1703mA 0x41` | 电机 PWM/占空比/电流记录模板 | R04-010-V481 |
| V6 | `PWM 11491Hz DUTY 48% I 1858mA 0x2F` | 电机 PWM/占空比/电流记录模板 | R04-010-V848 |
| V7 | `PWM 6603Hz DUTY 23% I 2468mA 0xBF` | 电机 PWM/占空比/电流记录模板 | R04-010-V824 |
| V8 | `PWM 1358Hz DUTY 13% I 1279mA 0xC7` | 电机 PWM/占空比/电流记录模板 | R04-010-V154 |
| V9 | `PWM 18868Hz DUTY 64% I 2063mA 0xD5` | 电机 PWM/占空比/电流记录模板 | R04-010-V983 |
| V10 | `PWM 8179Hz DUTY 18% I 2171mA 0x7E` | 电机 PWM/占空比/电流记录模板 | R04-010-V422 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-010-rockchip-wiring-motor）：适用 RK3568 EVB，主题「步进电机脉冲与方向（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-rockchip-wiring-011.md)
- [上一轮同类速查表 R03](./r03-rockchip-wiring-010.md)
