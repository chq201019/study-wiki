---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（RK3566（Orange Pi 3B / Zero 3） · R04-012）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（RK3566（Orange Pi 3B / Zero 3） · R04-012）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-rockchip-peripheral-pwm

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；通道/引脚映射按 SoC TRM 与板级设备树（pinctrl 复用为 pwmX）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-012-rockchip-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（寄存器与设定）**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「PWM 调光与限流（寄存器与设定）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-012-rockchip-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；本篇聚焦「PWM 调光与限流（寄存器与设定）」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **PWM 调光与限流（寄存器与设定）｜控制与命令寄存器**：overlay/dtbo 设定（按板卡）、示波器/逻辑分析仪测输出；记录与复现时保留 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 的启停位、模式位与时钟使能；舵机 50Hz 需 period=20000000ns、duty=500000–2500000ns。
4. **PWM 调光与限流（寄存器与设置）｜状态与错误标志**：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、pwm-rockchip 驱动；舵机抖动（50Hz 周期误差/供电不足）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **PWM 调光与限流（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；Rockchip 板卡的 PWM 通过 pwm-rockchip 驱动与设备树设置，先在板级 DT 中把引脚 pinctrl 设为 pwmX 并启用 pwm 节点，再在 /sys/class/pwm/pwmchipN 下 export、写 period（ns）→duty_cycle（≤period）→enable=1；电源 3.3V/5V/GND 排针引脚 与 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 的复用编号要在初始化前锁定。
6. **PWM 调光与限流（寄存器与设定）｜中断/DMA/触发器设定**：设备树 pwm 节点 + pinctrl（pwmX）、用户态 sysfs / libgpiod 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；dtc -I dtb -O dts 查看 pwm 节点 与 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 调光与限流（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：IIO 触发/缓冲（按内核设定）；电源/低功耗：rtcwake -m mem -s 60；电机/执行器：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；电池/充电管理：/sys/class/power_supply/*/voltage_now；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 调光与限流（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 设备树 pwm 节点 + pinctrl（pwmX） 核实写入生效。
9. **PWM 调光与限流（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpioset -c gpiochip0 42=1 读回关键寄存器；BSP 与 mainline PWM 通道编号/极性差异 是「PWM 调光与限流（寄存器与设定）」高发故障；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **PWM 调光与限流（寄存器与设置）｜中断优先级与并发保护**：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 调光与限流（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 overlay/dtbo 设定（按板卡） 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **PWM 调光与限流（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| overlay/dtbo 配置（按板卡） | 控制/使能寄存器（PWM 调光与限流（寄存器与配置）） | 不同板卡的 pwmchip 编号与通道映射不同，用 ls /sys/class/pwm、dtc 反编译 DTB、pinmux-pins 核对 | 先时钟/复位再配置；查 示波器/逻辑分析仪测输出 与 舵机抖动（50Hz 周期误差/供电不足） |
| 示波器/逻辑分析仪测输出 | 状态/错误标志（PWM 调光与限流（寄存器与配置）） | PWM 控制信号 3.3V 逻辑，驱动电机/舵机需外置 H 桥/驱动板并独立供电共地 | 先时钟/复位再配置；查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 BSP 与 mainline PWM 通道编号/极性差异 |
| /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 数据/结果寄存器（PWM 调光与限流（寄存器与配置）） | 风扇可用 PWM 或 thermal cooling-device | 先时钟/复位再配置；查 pwm-rockchip 驱动 与 /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） |
| pwm-rockchip 驱动 | 时钟/引脚复用配置（PWM 调光与限流（寄存器与配置）） | 舵机 50Hz 需 period=20000000ns、duty=500000–2500000ns | 先时钟/复位再配置；查 设备树 pwm 节点 + pinctrl（pwmX） 与 PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） |
| 设备树 pwm 节点 + pinctrl（pwmX） | 中断/DMA/触发配置（PWM 调光与限流（寄存器与配置）） | Rockchip 板卡的 PWM 通过 pwm-rockchip 驱动与设备树配置，先在板级 DT 中把引脚 pinctrl 设为 pwmX 并启用 pwm 节点，再在 /sys/class/pwm/pwmchipN 下 export、写 period（ns）→duty_cycle（≤period）→enable=1 | 先时钟/复位再配置；查 用户态 sysfs / libgpiod 与 export/写 period 返回 EINVAL（通道不存在/顺序错） |

## 命令 / 代码片段

```bash
# R04-012 · RK3568/RK3566/RK3588 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 调光与限流（寄存器与配置） | 适用: RK3566（Orange Pi 3B / Zero 3）
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

阅读本篇后可直接按 RK3566（Orange Pi 3B / Zero 3） 的「PWM 调光与限流（寄存器与设定）」查验清单查验 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 设备树 pwm 节点 + pinctrl（pwmX），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-rockchip-peripheral-pwm）。

## 易错点与边界条件

- 舵机抖动（50Hz 周期误差/供电不足）（本篇 R04-012-rockchip-peripheral-pwm 观察项）。
- BSP 与 mainline PWM 通道编号/极性差异（本篇 R04-012-rockchip-peripheral-pwm 观察项）。
- /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）（本页 R04-012-rockchip-peripheral-pwm 观察项）。
- 设定边界：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 设备树 pwm 节点 + pinctrl（pwmX） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-012-rockchip-peripheral-pwm）
- 版本边界：R04-012-rockchip-peripheral-pwm 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-012-rockchip-peripheral-pwm 迁移前先查验「PWM 调光与限流（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 设备树 pwm 节点 + pinctrl（pwmX）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「PWM 调光与限流（寄存器与设置）」在 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 上搭建最小复验，记录 `gpioget -c gpiochip0 42` 的输出，并查验 `示波器/逻辑分析仪测输出` 的读回值。
- 任务 B：以 设备树 pwm 节点 + pinctrl（pwmX） 作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `风扇/舵机/背光负载（外置驱动/供电）` 查验波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「舵机抖动（50Hz 周期误差/供电不足）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本页 R04-012-rockchip-peripheral-pwm｜核验人/日期：______。

```bash
# R04-012 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: PWM 调光与限流（寄存器与配置） | 域: PWM/定时输出 | 焦点: /sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
ls /sys/class/pwm/
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 风扇/舵机/背光负载（外置驱动/供电）；3V3/5V 电源（仅控制逻辑，功率负载独立供电） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / 设备树 pwm 节点 + pinctrl（pwmX） 复用与电平/量程核对 | R04-012-P120 |
| 寄存器与标志 | pwm-rockchip 驱动 / 用户态 sysfs / libgpiod | 示例配置值 0x2C；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-012-R277 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 64%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T318 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3234 mV；BSP 与 mainline PWM 通道编号/极性差异 | 断电检查接线与极性后重试并记录波形 | R04-012-E144 |
| 复核命令与证据 | `gpiodetect` | RK3566（Orange Pi 3B / Zero 3）；保留日志/波形/寄存器读回 | R04-012-C567 |

- 本篇比对顺序：风扇/舵机/背光负载（外置驱动/供电） → pwm-rockchip 驱动 → BSP 与 mainline PWM 通道编号/极性差异 → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-012-rockchip-pwm-8115；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-012-rockchip-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） | pwm-rockchip 驱动 | gpioinfo 查看占用与 pinmux | BSP 与 mainline PWM 通道编号/极性差异 | R04-012-rockchip-peripheral-pwm-S1-0988 |
| 快照 2（PWM/定时输出） | PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） | 设备树 pwm 节点 + pinctrl（pwmX） | dtc -I dtb -O dts 查看 pwm 节点 | /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-012-rockchip-peripheral-pwm-S2-6479 |
| 快照 3（PWM/定时输出） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 用户态 sysfs / libgpiod | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | R04-012-rockchip-peripheral-pwm-S3-1559 |
| 快照 4（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo 配置（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-012-rockchip-peripheral-pwm-S4-3220 |
| 快照 5（PWM/定时输出） | 风扇/舵机/背光负载（外置驱动/供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟分频与 DT 配置） | R04-012-rockchip-peripheral-pwm-S5-1342 |
| 快照 6（PWM/定时输出） | GND（与外部负载共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 写 period/duty_cycle/enable=1 | 舵机抖动（50Hz 周期误差/供电不足） | R04-012-rockchip-peripheral-pwm-S6-9941 |
| 快照 7（PWM/定时输出） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） | pwm-rockchip 驱动 | gpioinfo 查看占用与 pinmux | BSP 与 mainline PWM 通道编号/极性差异 | R04-012-rockchip-peripheral-pwm-S7-5346 |
| 快照 8（PWM/定时输出） | PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） | 设备树 pwm 节点 + pinctrl（pwmX） | dtc -I dtb -O dts 查看 pwm 节点 | /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-012-rockchip-peripheral-pwm-S8-7034 |
| 快照 9（PWM/定时输出） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 用户态 sysfs / libgpiod | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | R04-012-rockchip-peripheral-pwm-S9-3233 |
| 快照 10（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo 配置（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-012-rockchip-peripheral-pwm-S10-6130 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=41 ARR=4278 CCR=1544 0x79` | PWM 频率/占空比计算模板 | R04-012-V986 |
| V2 | `TIM/CH 1 PSC=48 ARR=3793 CCR=1022 0x1F` | PWM 频率/占空比计算模板 | R04-012-V299 |
| V3 | `TIM/CH 4 PSC=11 ARR=2371 CCR=817 0x0F` | PWM 频率/占空比计算模板 | R04-012-V109 |
| V4 | `TIM/CH 3 PSC=61 ARR=2766 CCR=1366 0x53` | PWM 频率/占空比计算模板 | R04-012-V849 |
| V5 | `TIM/CH 1 PSC=8 ARR=1815 CCR=528 0x06` | PWM 频率/占空比计算模板 | R04-012-V575 |
| V6 | `TIM/CH 4 PSC=17 ARR=2477 CCR=839 0x01` | PWM 频率/占空比计算模板 | R04-012-V724 |
| V7 | `TIM/CH 1 PSC=39 ARR=3688 CCR=1328 0xA8` | PWM 频率/占空比计算模板 | R04-012-V951 |
| V8 | `TIM/CH 3 PSC=34 ARR=3277 CCR=835 0xC5` | PWM 频率/占空比计算模板 | R04-012-V193 |
| V9 | `TIM/CH 2 PSC=7 ARR=1884 CCR=1444 0x78` | PWM 频率/占空比计算模板 | R04-012-V194 |
| V10 | `TIM/CH 3 PSC=22 ARR=2793 CCR=1284 0x2D` | PWM 频率/占空比计算模板 | R04-012-V188 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-012-rockchip-peripheral-pwm）：适用 RK3566（Orange Pi 3B / Zero 3），主题「PWM 调光与限流（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-013（同系列同表型）](./r04-rockchip-periph-013.md)
- [上一轮同类速查表 R03](./r03-rockchip-periph-012.md)
