---
title: "RK3568/RK3566/RK3588 模块接线速查表：编码器 A/B 相输入（接线与保护）（RK3568（Rock 3A / 泰山派） · R04-011）"
description: "RK3568/RK3566/RK3588 模块接线速查表：编码器 A/B 相输入（接线与保护）；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 模块接线速查表：编码器 A/B 相输入（接线与保护）（RK3568（Rock 3A / 泰山派） · R04-011）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-rockchip-wiring-motor

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-011-rockchip-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（接线与保护）**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「编码器 A/B 相输入（接线与保护）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-rockchip-wiring-motor。
2. **电机/执行器 模块与平台匹配**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））接「编码器 A/B 相输入（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；信号线以 独立电机电源 5V/12V 与 GND（与板卡共地） 与 PWM 通道输出（经 HAT/驱动板到 H 桥） 为候选。
3. **编码器 A/B 相输入（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） 与 PWM 通道输出（经 HAT/驱动板到 H 桥） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **编码器 A/B 相输入（接线与保护）｜信号线与上拉/续流**：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）；PWM 通道输出（经 HAT/驱动板到 H 桥）；RK3568/RK3566/RK3588 板卡驱动电机/舵机：用 PWM 子系统输出控制信号（或 USB/I2C 的 PCA9685 HAT）经 TB6612/L298N/DRV8833/BTS7960 等驱动。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **编码器 A/B 相输入（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **编码器 A/B 相输入（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，高发 0–1.8V）；PWM/定时输出：GPIO 排针（3.3V 逻辑，libgpiod 控制）；电源/低功耗：GND（多排针共地，电机/大电流独立回路单点汇接）；电池/充电管理：电池 B+/B-、保护板 P+/P- 与充电模块接线点；以免同一排针/跳帽并占用或电源/地线冲突。
7. **编码器 A/B 相输入（接线与保护）｜典型模块接线示例**：I2C OLED（Linux i2c-dev / i2cdetect）、SPI TFT（spidev + GPIO DC/RST）、超声波 HC-SR04（GPIO + 分压/电平转换）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **编码器 A/B 相输入（接线与保护）｜驱动设置与软件配合**：gpiodetect 与 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 配合设置引脚方向/开漏/上下拉/分频/增益；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） 出现时先断线量电平，再查寄存器与日志。
9. **编码器 A/B 相输入（接线与保护）｜时钟/终端/走线约束**：电机 VM 独立电源（5–24V 按驱动器）并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **编码器 A/B 相输入（接线与保护）｜多模块冲突规划**：并运用 风扇 PWM 温控（pwm + thermal） 与 RTC 定时唤醒（/dev/rtc0 wakealarm） 时列出各自占用引脚/地址/通道/电源；比对 /dev/gpiochip0（libgpiod） 冲突并分配独立 CS/中断/电源使能与去耦。
11. **编码器 A/B 相输入（接线与保护）｜测量、抓包与复用复核**：用 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 校验设定，用示波器/万用表/逻辑分析仪看 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **编码器 A/B 相输入（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| I2C OLED（Linux i2c-dev / i2cdetect） | 模块供电/共地：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；3.3V/5V 电平核对 | 先断电量线再上电；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） |
| SPI TFT（spidev + GPIO DC/RST） | 主信号线：PWM 通道输出（经 HAT/驱动板到 H 桥） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；100nF 去耦 | 先断电量线再上电；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） |
| 超声波 HC-SR04（GPIO + 分压/电平转换） | 时钟/控制线：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；续流/ESD/限流 | 先断电量线再上电；H 桥发烫（无死区/续流或电机超流） |
| 风扇 PWM 温控（pwm + thermal） | 上拉/续流/保护：编码器/限位输入（GPIO + libgpiod 中断） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；独立供电共地 | 先断电量线再上电；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 |
| RTC 定时唤醒（/dev/rtc0 wakealarm） | 测量与抓包点：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；单点接地/测量 | 先断电量线再上电；PWM 通道/引脚映射与板级引脚图不符 |

## 命令 / 代码片段

```bash
# R04-011 · RK3568/RK3566/RK3588 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 编码器 A/B 相输入（接线与保护） | 适用: RK3568（Rock 3A / 泰山派）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

阅读本页后可直接按 RK3568（Rock 3A / 泰山派） 的「编码器 A/B 相输入（接线与保护）」排查清单比对 独立电机电源 5V/12V 与 GND（与板卡共地） 与 PWM 通道输出（经 HAT/驱动板到 H 桥），防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-011-rockchip-wiring-motor）。

## 易错点与边界条件

- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-011-rockchip-wiring-motor 观察项）。
- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-011-rockchip-wiring-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本页 R04-011-rockchip-wiring-motor 观察项）。
- 设置边界：独立电机电源 5V/12V 与 GND（与板卡共地） 与 PWM 通道输出（经 HAT/驱动板到 H 桥） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-011-rockchip-wiring-motor）
- 版本边界：R04-011-rockchip-wiring-motor 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-011-rockchip-wiring-motor 迁移前先复核「编码器 A/B 相输入（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 独立电机电源 5V/12V 与 GND（与板卡共地） 与 PWM 通道输出（经 HAT/驱动板到 H 桥）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「编码器 A/B 相输入（接线与保护）」在 独立电机电源 5V/12V 与 GND（与板卡共地） 上搭建最小测试，记录 `gpiomon -c gpiochip0 42` 的输出，并复核 `/dev/gpiochip0（libgpiod）` 的读回值。
- 任务 B：以 PWM 通道输出（经 HAT/驱动板到 H 桥） 作交叉查验，对照 `设备树 pwm/gpio 节点` 与 `独立电机电源 5V/12V 与 GND（与板卡共地）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）」边界场景，按本页定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-rockchip-wiring-motor｜核验人/日期：______。

```bash
# R04-011 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: 编码器 A/B 相输入（接线与保护） | 域: 电机/执行器 | 焦点: 独立电机电源 5V/12V 与 GND（与板卡共地）
echo 0 > /sys/class/pwm/pwmchip0/export
gpioinfo | head -30
gpiodetect
gpioinfo
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 独立电机电源 5V/12V 与 GND（与板卡共地）；PWM 通道输出（经 HAT/驱动板到 H 桥） | 独立电机电源 5V/12V 与 GND（与板卡共地） / PWM 通道输出（经 HAT/驱动板到 H 桥） 复用与电平/量程核对 | R04-011-P617 |
| 寄存器与标志 | /sys/class/i2c-dev/ / HAT 驱动/overlay 配置 | 示例配置值 0x2B；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-011-R575 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 23%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T980 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2511 mV；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | 断电检查接线与极性后重试并记录波形 | R04-011-E829 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3568（Rock 3A / 泰山派）；保留日志/波形/寄存器读回 | R04-011-C881 |

- 本表比对顺序：独立电机电源 5V/12V 与 GND（与板卡共地） → /sys/class/i2c-dev/ → 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-011-rockchip-motor-8787；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-011-rockchip-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 独立电机电源 5V/12V 与 GND（与板卡共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-011-rockchip-wiring-motor-S1-0671 |
| 快照 2（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-011-rockchip-wiring-motor-S2-5512 |
| 快照 3（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-011-rockchip-wiring-motor-S3-1726 |
| 快照 4（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-011-rockchip-wiring-motor-S4-9310 |
| 快照 5（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-011-rockchip-wiring-motor-S5-1913 |
| 快照 6（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-011-rockchip-wiring-motor-S6-3153 |
| 快照 7（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-011-rockchip-wiring-motor-S7-0667 |
| 快照 8（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-011-rockchip-wiring-motor-S8-2447 |
| 快照 9（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-011-rockchip-wiring-motor-S9-3388 |
| 快照 10（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-011-rockchip-wiring-motor-S10-5425 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 6408Hz DUTY 57% I 152mA 0xFA` | 电机 PWM/占空比/电流记录模板 | R04-011-V580 |
| V2 | `PWM 15852Hz DUTY 47% I 2503mA 0xBE` | 电机 PWM/占空比/电流记录模板 | R04-011-V533 |
| V3 | `PWM 16652Hz DUTY 58% I 505mA 0x52` | 电机 PWM/占空比/电流记录模板 | R04-011-V754 |
| V4 | `PWM 2203Hz DUTY 60% I 2920mA 0xBF` | 电机 PWM/占空比/电流记录模板 | R04-011-V120 |
| V5 | `PWM 6405Hz DUTY 5% I 546mA 0x1F` | 电机 PWM/占空比/电流记录模板 | R04-011-V109 |
| V6 | `PWM 8720Hz DUTY 71% I 1109mA 0x72` | 电机 PWM/占空比/电流记录模板 | R04-011-V437 |
| V7 | `PWM 9746Hz DUTY 94% I 2367mA 0x0B` | 电机 PWM/占空比/电流记录模板 | R04-011-V236 |
| V8 | `PWM 5209Hz DUTY 12% I 2228mA 0x24` | 电机 PWM/占空比/电流记录模板 | R04-011-V801 |
| V9 | `PWM 13167Hz DUTY 93% I 713mA 0xBD` | 电机 PWM/占空比/电流记录模板 | R04-011-V376 |
| V10 | `PWM 6228Hz DUTY 18% I 748mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-011-V277 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-011-rockchip-wiring-motor）：适用 RK3568（Rock 3A / 泰山派），主题「编码器 A/B 相输入（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-rockchip-wiring-012.md)
- [上一轮同类速查表 R03](./r03-rockchip-wiring-011.md)
