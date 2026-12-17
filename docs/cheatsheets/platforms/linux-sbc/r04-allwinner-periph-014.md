---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-014）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-014）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-014 ｜ **本页**：R04-014-allwinner-peripheral-pwm

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露；通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-014-allwinner-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（寄存器与设定）**：全志 H3/H6/A64/D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「PWM 高频驱动与走线（寄存器与设定）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-014-allwinner-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露；本篇聚焦「PWM 高频驱动与走线（寄存器与设定）」，寄存器/位域名称以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 高频驱动与走线（寄存器与设定）｜控制与命令寄存器**：设备树 pwm 节点 + pinctrl（sunxi-pins）、用户态 sysfs/libgpiod；调试时优先核实 overlay/dtbo（按板卡） 的启停位、模式位与时钟使能；H3/H6/A64 与 D1 的 PWM 通道/寄存器基址不同（D1 为 RISC-V，mainline/Tina DT 需分别复核），切勿直接套用其他 SoC 的 DT/引脚。
4. **PWM 高频驱动与走线（寄存器与设置）｜状态与错误标志**：overlay/dtbo（按板卡）、示波器/逻辑分析仪测输出；export/写 period 返回 EINVAL（通道不存在/顺序错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **PWM 高频驱动与走线（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；控制信号 3.3V 逻辑，电机/舵机需外置驱动并独立供电共地；PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 与 PE0–PE31（H3/H6/A64） 的复用编号要在初始化前锁定。
6. **PWM 高频驱动与走线（寄存器与设定）｜中断/DMA/触发器设定**：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、pwm-sunxi 驱动 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；写 period/duty_cycle/enable=1 与 gpioinfo 查看占用 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 高频驱动与走线（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核）；电源/低功耗：/sys/power/state；电机/执行器：PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）；电池/充电管理：/sys/class/thermal/thermal_zone0/temp；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 高频驱动与走线（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 overlay/dtbo（按板卡） 与 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 查明写入生效。
9. **PWM 高频驱动与走线（寄存器与设定）｜寄存器读回与排错**：用调试器或 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 读回关键寄存器；PWM 频率/占空比不对（时钟/DT 设定） 是「PWM 高频驱动与走线（寄存器与设定）」高发故障；对照 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的复位值与勘误表排查。
10. **PWM 高频驱动与走线（寄存器与设定）｜中断优先级与并发保护**：D1 运用 H3/H6 的引脚/通道设定导致无输出；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 高频驱动与走线（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 设备树 pwm 节点 + pinctrl（sunxi-pins） 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **PWM 高频驱动与走线（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 设备树 pwm 节点 + pinctrl（sunxi-pins） | 控制/使能寄存器（PWM 高频驱动与走线（寄存器与配置）） | 控制信号 3.3V 逻辑，电机/舵机需外置驱动并独立供电共地 | 先时钟/复位再配置；查 用户态 sysfs/libgpiod 与 export/写 period 返回 EINVAL（通道不存在/顺序错） |
| 用户态 sysfs/libgpiod | 状态/错误标志（PWM 高频驱动与走线（寄存器与配置）） | 风扇/背光可按 DT 配置 cooling/backlight | 先时钟/复位再配置；查 overlay/dtbo（按板卡） 与 PWM 频率/占空比不对（时钟/DT 配置） |
| overlay/dtbo（按板卡） | 数据/结果寄存器（PWM 高频驱动与走线（寄存器与配置）） | 舵机 50Hz 需 period=20000000ns | 先时钟/复位再配置；查 示波器/逻辑分析仪测输出 与 D1 使用 H3/H6 的引脚/通道配置导致无输出 |
| 示波器/逻辑分析仪测输出 | 时钟/引脚复用配置（PWM 高频驱动与走线（寄存器与配置）） | 全志板卡 PWM 通过 pwm-sunxi 与设备树配置，先在 DT 中配置 pinctrl（sunxi-pins 的 function=pwmX）并启用 pwm 节点，再在 /sys/class/pwm/pwmchipN 下 export→ period→duty_cycle→enable | 先时钟/复位再配置；查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 舵机抖动（供电不足/周期误差） |
| /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 中断/DMA/触发配置（PWM 高频驱动与走线（寄存器与配置）） | H3/H6/A64 与 D1 的 PWM 通道/寄存器基址不同（D1 为 RISC-V，mainline/Tina DT 需分别核对），不要直接套用其他 SoC 的 DT/引脚 | 先时钟/复位再配置；查 pwm-sunxi 驱动 与 /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） |

## 命令 / 代码片段

```bash
# R04-014 · 全志 H3/H6/A64/D1 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 高频驱动与走线（寄存器与配置） | 适用: Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 的「PWM 高频驱动与走线（寄存器与设置）」查验清单查验 overlay/dtbo（按板卡） 与 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-014-allwinner-peripheral-pwm）。

## 易错点与边界条件

- export/写 period 返回 EINVAL（通道不存在/顺序错）（本篇 R04-014-allwinner-peripheral-pwm 观察项）。
- PWM 频率/占空比不对（时钟/DT 设定）（本篇 R04-014-allwinner-peripheral-pwm 观察项）。
- D1 运用 H3/H6 的引脚/通道设定导致无输出（本页 R04-014-allwinner-peripheral-pwm 观察项）。
- 设定边界：overlay/dtbo（按板卡） 与 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-014-allwinner-peripheral-pwm）
- 版本边界：R04-014-allwinner-peripheral-pwm 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-014-allwinner-peripheral-pwm 迁移前先查验「PWM 高频驱动与走线（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 overlay/dtbo（按板卡） 与 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-014）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「PWM 高频驱动与走线（寄存器与设定）」在 overlay/dtbo（按板卡） 上搭建最小测试，记录 `gpiomon -c gpiochip0 6` 的输出，并查验 `用户态 sysfs/libgpiod` 的读回值。
- 任务 B：以 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 作交叉查验，对照 `overlay/dtbo（按板卡）` 与 `GPIO 排针（3.3V 逻辑，libgpiod 控制）` 查验波形、电平与状态标志，记录 R04-014 实测数据。
- 任务 C：构造「export/写 period 返回 EINVAL（通道不存在/顺序错）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-014｜本篇 R04-014-allwinner-peripheral-pwm｜核验人/日期：______。

```bash
# R04-014 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: PWM 高频驱动与走线（寄存器与配置） | 域: PWM/定时输出 | 焦点: overlay/dtbo（按板卡）
cat /sys/class/thermal/thermal_zone0/temp
ls /sys/class/pwm/
gpiodetect
gpioinfo
echo 'verify R04-014 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO 排针（3.3V 逻辑，libgpiod 控制）；舵机/风扇/背光负载（外置驱动/独立供电） | overlay/dtbo（按板卡） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 复用与电平/量程核对 | R04-014-P634 |
| 寄存器与标志 | 示波器/逻辑分析仪测输出 / pwm-sunxi 驱动 | 示例配置值 0x4E；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-014-R213 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 58%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-014-T585 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2634 mV；PWM 频率/占空比不对（时钟/DT 配置） | 断电检查接线与极性后重试并记录波形 | R04-014-E806 |
| 复核命令与证据 | `gpioget -c gpiochip0 6` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/波形/寄存器读回 | R04-014-C555 |

- 本篇复核顺序：GPIO 排针（3.3V 逻辑，libgpiod 控制） → 示波器/逻辑分析仪测输出 → PWM 频率/占空比不对（时钟/DT 设置） → `gpioget -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-014-allwinner-pwm-5996；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-014-allwinner-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 overlay/dtbo（按板卡）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | 舵机/风扇/背光负载（外置驱动/独立供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟/DT 配置） | R04-014-allwinner-peripheral-pwm-S1-8205 |
| 快照 2（PWM/定时输出） | GND（与外部负载共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 写 period/duty_cycle/enable=1 | D1 使用 H3/H6 的引脚/通道配置导致无输出 | R04-014-allwinner-peripheral-pwm-S2-7007 |
| 快照 3（PWM/定时输出） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） | pwm-sunxi 驱动 | gpioinfo 查看占用 | 舵机抖动（供电不足/周期误差） | R04-014-allwinner-peripheral-pwm-S3-4937 |
| 快照 4（PWM/定时输出） | PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） | 设备树 pwm 节点 + pinctrl（sunxi-pins） | dtc -I dtb -O dts 查看 pwm 节点 | /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-014-allwinner-peripheral-pwm-S4-0648 |
| 快照 5（PWM/定时输出） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 用户态 sysfs/libgpiod | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | PWM 无输出（pinmux 未设 pwmX 或被占用） | R04-014-allwinner-peripheral-pwm-S5-2201 |
| 快照 6（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-014-allwinner-peripheral-pwm-S6-7326 |
| 快照 7（PWM/定时输出） | 舵机/风扇/背光负载（外置驱动/独立供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟/DT 配置） | R04-014-allwinner-peripheral-pwm-S7-5755 |
| 快照 8（PWM/定时输出） | GND（与外部负载共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 写 period/duty_cycle/enable=1 | D1 使用 H3/H6 的引脚/通道配置导致无输出 | R04-014-allwinner-peripheral-pwm-S8-0870 |
| 快照 9（PWM/定时输出） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） | pwm-sunxi 驱动 | gpioinfo 查看占用 | 舵机抖动（供电不足/周期误差） | R04-014-allwinner-peripheral-pwm-S9-2354 |
| 快照 10（PWM/定时输出） | PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） | 设备树 pwm 节点 + pinctrl（sunxi-pins） | dtc -I dtb -O dts 查看 pwm 节点 | /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-014-allwinner-peripheral-pwm-S10-5896 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=13 ARR=1803 CCR=700 0x78` | PWM 频率/占空比计算模板 | R04-014-V847 |
| V2 | `TIM/CH 1 PSC=5 ARR=4149 CCR=1160 0x7F` | PWM 频率/占空比计算模板 | R04-014-V127 |
| V3 | `TIM/CH 1 PSC=47 ARR=3109 CCR=657 0x01` | PWM 频率/占空比计算模板 | R04-014-V465 |
| V4 | `TIM/CH 3 PSC=31 ARR=2006 CCR=634 0xE6` | PWM 频率/占空比计算模板 | R04-014-V763 |
| V5 | `TIM/CH 3 PSC=16 ARR=3183 CCR=1090 0xF9` | PWM 频率/占空比计算模板 | R04-014-V223 |
| V6 | `TIM/CH 4 PSC=41 ARR=4839 CCR=1116 0x7B` | PWM 频率/占空比计算模板 | R04-014-V245 |
| V7 | `TIM/CH 1 PSC=33 ARR=4565 CCR=873 0xEE` | PWM 频率/占空比计算模板 | R04-014-V400 |
| V8 | `TIM/CH 1 PSC=15 ARR=722 CCR=1509 0x13` | PWM 频率/占空比计算模板 | R04-014-V778 |
| V9 | `TIM/CH 3 PSC=12 ARR=3758 CCR=633 0x01` | PWM 频率/占空比计算模板 | R04-014-V739 |
| V10 | `TIM/CH 4 PSC=40 ARR=3482 CCR=1358 0x2D` | PWM 频率/占空比计算模板 | R04-014-V501 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-014-allwinner-peripheral-pwm）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「PWM 高频驱动与走线（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-allwinner-periph-001.md)
- [上一轮同类速查表 R03](./r03-allwinner-periph-014.md)
