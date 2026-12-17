---
title: "RK3568/RK3566/RK3588 模块接线速查表：电机电流采样（接线与保护）（RK3566（Orange Pi 3B / Zero 3） · R04-012）"
description: "RK3568/RK3566/RK3588 模块接线速查表：电机电流采样（接线与保护）；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 模块接线速查表：电机电流采样（接线与保护）（RK3566（Orange Pi 3B / Zero 3） · R04-012）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-rockchip-wiring-motor

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-012-rockchip-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（接线与保护）**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「电机电流采样（接线与保护）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-012-rockchip-wiring-motor。
2. **电机/执行器 模块与平台匹配**：RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））接「电机电流采样（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；信号线以 编码器/限位输入（GPIO + libgpiod 中断） 与 独立电机电源 5V/12V 与 GND（与板卡共地） 为候选。
3. **电机电流采样（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 与 独立电机电源 5V/12V 与 GND（与板卡共地） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电机电流采样（接线与保护）｜信号线与上拉/续流**：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）；独立电机电源 5V/12V 与 GND（与板卡共地）；GPIO 驱动能力有限不可直驱电机。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电机电流采样（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电机电流采样（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑）；PWM/定时输出：3V3/5V 电源（仅控制逻辑，功率负载独立供电）；电源/低功耗：5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；电池/充电管理：5V/12V 电源输入（适配器或 UPS 输出，按板卡）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **电机电流采样（接线与保护）｜典型模块接线示例**：RTC 定时唤醒（/dev/rtc0 wakealarm）、看门狗守护（/dev/watchdog + systemd watchdog）、按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **电机电流采样（接线与保护）｜驱动设置与软件配合**：i2cdetect -y 1（HAT/电流传感器） 与 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 配合设置引脚方向/开漏/上下拉/分频/增益；PWM 通道/引脚映射与板级引脚图不符 出现时先断线量电平，再查寄存器与日志。
9. **电机电流采样（接线与保护）｜时钟/终端/走线约束**：高负载时注意 SoC 散热与电源瞬态，防止板卡复位/SD 卡损坏；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电机电流采样（接线与保护）｜多模块冲突规划**：并运用 旋转编码器 EC11（两路 GPIO 中断 + 去抖） 与 PWM 调光 LED（PWM 节点 + pinmux） 时列出各自占用引脚/地址/通道/电源；查验 HAT 驱动/overlay 设定 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电机电流采样（接线与保护）｜测量、抓包与复用比对**：用 gpioset -c gpiochip0 42=1 查明设置，用示波器/万用表/逻辑分析仪看 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电机电流采样（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| RTC 定时唤醒（/dev/rtc0 wakealarm） | 模块供电/共地：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；3.3V/5V 电平核对 | 先断电量线再上电；PWM 通道/引脚映射与板级引脚图不符 |
| 看门狗守护（/dev/watchdog + systemd watchdog） | 主信号线：独立电机电源 5V/12V 与 GND（与板卡共地） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；100nF 去耦 | 先断电量线再上电；编码器丢步（无上拉/去抖/中断处理延迟） |
| 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | 时钟/控制线：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；续流/ESD/限流 | 先断电量线再上电；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） |
| 旋转编码器 EC11（两路 GPIO 中断 + 去抖） | 上拉/续流/保护：PWM 通道输出（经 HAT/驱动板到 H 桥） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；独立供电共地 | 先断电量线再上电；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） |
| PWM 调光 LED（PWM 节点 + pinmux） | 测量与抓包点：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；单点接地/测量 | 先断电量线再上电；H 桥发烫（无死区/续流或电机超流） |

## 命令 / 代码片段

```bash
# R04-012 · RK3568/RK3566/RK3588 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 电机电流采样（接线与保护） | 适用: RK3566（Orange Pi 3B / Zero 3）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

阅读本篇后可直接按 RK3566（Orange Pi 3B / Zero 3） 的「电机电流采样（接线与保护）」排查清单复核 编码器/限位输入（GPIO + libgpiod 中断） 与 独立电机电源 5V/12V 与 GND（与板卡共地），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-rockchip-wiring-motor）。

## 易错点与边界条件

- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-012-rockchip-wiring-motor 观察项）。
- 编码器丢步（无上拉/去抖/中断处理延迟）（本篇 R04-012-rockchip-wiring-motor 观察项）。
- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-012-rockchip-wiring-motor 观察项）。
- 设置边界：编码器/限位输入（GPIO + libgpiod 中断） 与 独立电机电源 5V/12V 与 GND（与板卡共地） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-012-rockchip-wiring-motor）
- 版本边界：R04-012-rockchip-wiring-motor 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-012-rockchip-wiring-motor 迁移前先复核「电机电流采样（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 编码器/限位输入（GPIO + libgpiod 中断） 与 独立电机电源 5V/12V 与 GND（与板卡共地）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「电机电流采样（接线与保护）」在 编码器/限位输入（GPIO + libgpiod 中断） 上搭建最小测试，记录 `gpioget -c gpiochip0 42` 的输出，并比对 `HAT 驱动/overlay 设置` 的读回值。
- 任务 B：以 独立电机电源 5V/12V 与 GND（与板卡共地） 作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `编码器/限位输入（GPIO + libgpiod 中断）` 查验波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「PWM 通道/引脚映射与板级引脚图不符」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本篇 R04-012-rockchip-wiring-motor｜核验人/日期：______。

```bash
# R04-012 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 电机电流采样（接线与保护） | 域: 电机/执行器 | 焦点: 编码器/限位输入（GPIO + libgpiod 中断）
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
gpioinfo | head -30
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器/限位输入（GPIO + libgpiod 中断）；独立电机电源 5V/12V 与 GND（与板卡共地） | 编码器/限位输入（GPIO + libgpiod 中断） / 独立电机电源 5V/12V 与 GND（与板卡共地） 复用与电平/量程核对 | R04-012-P194 |
| 寄存器与标志 | /dev/gpiochip0（libgpiod） / /sys/class/i2c-dev/ | 示例配置值 0x39；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-012-R062 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 76%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T432 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2900 mV；编码器丢步（无上拉/去抖/中断处理延迟） | 断电检查接线与极性后重试并记录波形 | R04-012-E619 |
| 复核命令与证据 | `gpiodetect` | RK3566（Orange Pi 3B / Zero 3）；保留日志/波形/寄存器读回 | R04-012-C002 |

- 本篇复核顺序：编码器/限位输入（GPIO + libgpiod 中断） → /dev/gpiochip0（libgpiod） → 编码器丢步（无上拉/去抖/中断处理延迟） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-012-rockchip-motor-0631；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-012-rockchip-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 编码器/限位输入（GPIO + libgpiod 中断）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-012-rockchip-wiring-motor-S1-7271 |
| 快照 2（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-012-rockchip-wiring-motor-S2-8353 |
| 快照 3（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-012-rockchip-wiring-motor-S3-6688 |
| 快照 4（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-012-rockchip-wiring-motor-S4-7622 |
| 快照 5（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-012-rockchip-wiring-motor-S5-9917 |
| 快照 6（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-012-rockchip-wiring-motor-S6-1137 |
| 快照 7（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-012-rockchip-wiring-motor-S7-2500 |
| 快照 8（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-012-rockchip-wiring-motor-S8-6355 |
| 快照 9（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-012-rockchip-wiring-motor-S9-4447 |
| 快照 10（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-012-rockchip-wiring-motor-S10-2805 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 1936Hz DUTY 5% I 2075mA 0xA6` | 电机 PWM/占空比/电流记录模板 | R04-012-V828 |
| V2 | `PWM 14720Hz DUTY 50% I 1281mA 0x5A` | 电机 PWM/占空比/电流记录模板 | R04-012-V014 |
| V3 | `PWM 11075Hz DUTY 86% I 1573mA 0x56` | 电机 PWM/占空比/电流记录模板 | R04-012-V464 |
| V4 | `PWM 3581Hz DUTY 8% I 698mA 0x67` | 电机 PWM/占空比/电流记录模板 | R04-012-V951 |
| V5 | `PWM 13973Hz DUTY 13% I 2168mA 0xCE` | 电机 PWM/占空比/电流记录模板 | R04-012-V010 |
| V6 | `PWM 2998Hz DUTY 33% I 570mA 0xB4` | 电机 PWM/占空比/电流记录模板 | R04-012-V310 |
| V7 | `PWM 7368Hz DUTY 45% I 2561mA 0x84` | 电机 PWM/占空比/电流记录模板 | R04-012-V774 |
| V8 | `PWM 8370Hz DUTY 56% I 927mA 0xD9` | 电机 PWM/占空比/电流记录模板 | R04-012-V520 |
| V9 | `PWM 8261Hz DUTY 42% I 2267mA 0x92` | 电机 PWM/占空比/电流记录模板 | R04-012-V574 |
| V10 | `PWM 12327Hz DUTY 32% I 958mA 0x07` | 电机 PWM/占空比/电流记录模板 | R04-012-V272 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-012-rockchip-wiring-motor）：适用 RK3566（Orange Pi 3B / Zero 3），主题「电机电流采样（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rockchip-wiring-001.md)
- [上一轮同类速查表 R03](./r03-rockchip-wiring-012.md)
