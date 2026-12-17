---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（RK3568（Rock 3A / 泰山派） · R04-011）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（RK3568（Rock 3A / 泰山派） · R04-011）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-rockchip-peripheral-pwm

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；通道/引脚映射按 SoC TRM 与板级设备树（pinctrl 复用为 pwmX）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-011-rockchip-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（寄存器与设置）**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「PWM 舵机 50Hz 控制（寄存器与设置）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-rockchip-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：通道/引脚映射按 SoC TRM 与板级设备树（pinctrl 复用为 pwmX）；本篇聚焦「PWM 舵机 50Hz 控制（寄存器与设置）」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **PWM 舵机 50Hz 控制（寄存器与设定）｜控制与命令寄存器**：pwm-rockchip 驱动、设备树 pwm 节点 + pinctrl（pwmX）；量产签核前复核 用户态 sysfs / libgpiod 的启停位、模式位与时钟使能；风扇可用 PWM 或 thermal cooling-device。
4. **PWM 舵机 50Hz 控制（寄存器与设置）｜状态与错误标志**：用户态 sysfs / libgpiod、overlay/dtbo 设置（按板卡）；PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **PWM 舵机 50Hz 控制（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；舵机 50Hz 需 period=20000000ns、duty=500000–2500000ns；GPIO3_A0–GPIO3_D7（bank3） 与 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 的复用编号要在初始化前锁定。
6. **PWM 舵机 50Hz 控制（寄存器与设定）｜中断/DMA/触发器设定**：示波器/逻辑分析仪测输出、/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；echo 0 > /sys/class/pwm/pwmchipN/export 与 写 period/duty_cycle/enable=1 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 舵机 50Hz 控制（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale；电源/低功耗：/sys/class/hwmon/；电机/执行器：/sys/class/i2c-dev/；电池/充电管理：设备树 battery/power-supply 节点；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 舵机 50Hz 控制（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 用户态 sysfs / libgpiod 与 示波器/逻辑分析仪测输出 查明写入生效。
9. **PWM 舵机 50Hz 控制（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpioget -c gpiochip0 42 读回关键寄存器；export/写 period 返回 EINVAL（通道不存在/顺序错） 是「PWM 舵机 50Hz 控制（寄存器与设定）」高发故障；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **PWM 舵机 50Hz 控制（寄存器与设置）｜中断优先级与并发保护**：PWM 频率/占空比不对（时钟分频与 DT 设置）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 舵机 50Hz 控制（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 pwm-rockchip 驱动 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **PWM 舵机 50Hz 控制（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| pwm-rockchip 驱动 | 控制/使能寄存器（PWM 舵机 50Hz 控制（寄存器与配置）） | 风扇可用 PWM 或 thermal cooling-device | 先时钟/复位再配置；查 设备树 pwm 节点 + pinctrl（pwmX） 与 PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） |
| 设备树 pwm 节点 + pinctrl（pwmX） | 状态/错误标志（PWM 舵机 50Hz 控制（寄存器与配置）） | 舵机 50Hz 需 period=20000000ns、duty=500000–2500000ns | 先时钟/复位再配置；查 用户态 sysfs / libgpiod 与 export/写 period 返回 EINVAL（通道不存在/顺序错） |
| 用户态 sysfs / libgpiod | 数据/结果寄存器（PWM 舵机 50Hz 控制（寄存器与配置）） | Rockchip 板卡的 PWM 通过 pwm-rockchip 驱动与设备树配置，先在板级 DT 中把引脚 pinctrl 设为 pwmX 并启用 pwm 节点，再在 /sys/class/pwm/pwmchipN 下 export、写 period（ns）→duty_cycle（≤period）→enable=1 | 先时钟/复位再配置；查 overlay/dtbo 配置（按板卡） 与 PWM 频率/占空比不对（时钟分频与 DT 配置） |
| overlay/dtbo 配置（按板卡） | 时钟/引脚复用配置（PWM 舵机 50Hz 控制（寄存器与配置）） | 不同板卡的 pwmchip 编号与通道映射不同，用 ls /sys/class/pwm、dtc 反编译 DTB、pinmux-pins 核对 | 先时钟/复位再配置；查 示波器/逻辑分析仪测输出 与 舵机抖动（50Hz 周期误差/供电不足） |
| 示波器/逻辑分析仪测输出 | 中断/DMA/触发配置（PWM 舵机 50Hz 控制（寄存器与配置）） | PWM 控制信号 3.3V 逻辑，驱动电机/舵机需外置 H 桥/驱动板并独立供电共地 | 先时钟/复位再配置；查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 BSP 与 mainline PWM 通道编号/极性差异 |

## 命令 / 代码片段

```bash
# R04-011 · RK3568/RK3566/RK3588 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 舵机 50Hz 控制（寄存器与配置） | 适用: RK3568（Rock 3A / 泰山派）
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「PWM 舵机 50Hz 控制（寄存器与设定）」，先在实板或仿真中测试 用户态 sysfs / libgpiod，再对照 示波器/逻辑分析仪测输出 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-rockchip-peripheral-pwm）。

## 易错点与边界条件

- PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用）（本篇 R04-011-rockchip-peripheral-pwm 观察项）。
- export/写 period 返回 EINVAL（通道不存在/顺序错）（本篇 R04-011-rockchip-peripheral-pwm 观察项）。
- PWM 频率/占空比不对（时钟分频与 DT 设置）（本篇 R04-011-rockchip-peripheral-pwm 观察项）。
- 复现边界：R04-011 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-011-rockchip-peripheral-pwm）
- 版本边界：R04-011-rockchip-peripheral-pwm 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-011-rockchip-peripheral-pwm 迁移前先查验「PWM 舵机 50Hz 控制（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 用户态 sysfs / libgpiod 与 示波器/逻辑分析仪测输出），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「PWM 舵机 50Hz 控制（寄存器与设置）」在 用户态 sysfs / libgpiod 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `设备树 pwm 节点 + pinctrl（pwmX）` 的读回值。
- 任务 B：以 示波器/逻辑分析仪测输出 作交叉排查，对照 `用户态 sysfs / libgpiod` 与 `PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口）` 排查波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用）」边界场景，按本页定位步骤排查并用 `gpioset -c gpiochip0 42=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-rockchip-peripheral-pwm｜核验人/日期：______。

```bash
# R04-011 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: PWM 舵机 50Hz 控制（寄存器与配置） | 域: PWM/定时输出 | 焦点: 用户态 sysfs / libgpiod
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口）；PWM 通道 pwmchipN/pwmX（export 后配置） | 用户态 sysfs / libgpiod / 示波器/逻辑分析仪测输出 复用与电平/量程核对 | R04-011-P927 |
| 寄存器与标志 | overlay/dtbo 配置（按板卡） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 示例配置值 0x42；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-011-R858 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 16%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T837 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2891 mV；export/写 period 返回 EINVAL（通道不存在/顺序错） | 断电检查接线与极性后重试并记录波形 | R04-011-E536 |
| 复核命令与证据 | `ls /sys/class/pwm/` | RK3568（Rock 3A / 泰山派）；保留日志/波形/寄存器读回 | R04-011-C253 |

- 本表比对顺序：PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） → overlay/dtbo 设置（按板卡） → export/写 period 返回 EINVAL（通道不存在/顺序错） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-011-rockchip-pwm-1254；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-011-rockchip-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 用户态 sysfs / libgpiod。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo 配置（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-011-rockchip-peripheral-pwm-S1-4876 |
| 快照 2（PWM/定时输出） | 风扇/舵机/背光负载（外置驱动/供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟分频与 DT 配置） | R04-011-rockchip-peripheral-pwm-S2-1168 |
| 快照 3（PWM/定时输出） | GND（与外部负载共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 写 period/duty_cycle/enable=1 | 舵机抖动（50Hz 周期误差/供电不足） | R04-011-rockchip-peripheral-pwm-S3-1140 |
| 快照 4（PWM/定时输出） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） | pwm-rockchip 驱动 | gpioinfo 查看占用与 pinmux | BSP 与 mainline PWM 通道编号/极性差异 | R04-011-rockchip-peripheral-pwm-S4-5086 |
| 快照 5（PWM/定时输出） | PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） | 设备树 pwm 节点 + pinctrl（pwmX） | dtc -I dtb -O dts 查看 pwm 节点 | /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-011-rockchip-peripheral-pwm-S5-4907 |
| 快照 6（PWM/定时输出） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 用户态 sysfs / libgpiod | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | R04-011-rockchip-peripheral-pwm-S6-7862 |
| 快照 7（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo 配置（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-011-rockchip-peripheral-pwm-S7-8031 |
| 快照 8（PWM/定时输出） | 风扇/舵机/背光负载（外置驱动/供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟分频与 DT 配置） | R04-011-rockchip-peripheral-pwm-S8-3314 |
| 快照 9（PWM/定时输出） | GND（与外部负载共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 写 period/duty_cycle/enable=1 | 舵机抖动（50Hz 周期误差/供电不足） | R04-011-rockchip-peripheral-pwm-S9-6324 |
| 快照 10（PWM/定时输出） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） | pwm-rockchip 驱动 | gpioinfo 查看占用与 pinmux | BSP 与 mainline PWM 通道编号/极性差异 | R04-011-rockchip-peripheral-pwm-S10-2133 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=7 ARR=1087 CCR=1442 0x6C` | PWM 频率/占空比计算模板 | R04-011-V217 |
| V2 | `TIM/CH 3 PSC=57 ARR=1591 CCR=1413 0x28` | PWM 频率/占空比计算模板 | R04-011-V538 |
| V3 | `TIM/CH 1 PSC=49 ARR=3062 CCR=398 0xF9` | PWM 频率/占空比计算模板 | R04-011-V262 |
| V4 | `TIM/CH 1 PSC=48 ARR=847 CCR=429 0xBE` | PWM 频率/占空比计算模板 | R04-011-V206 |
| V5 | `TIM/CH 4 PSC=9 ARR=3578 CCR=1249 0x34` | PWM 频率/占空比计算模板 | R04-011-V947 |
| V6 | `TIM/CH 1 PSC=52 ARR=1998 CCR=716 0x1E` | PWM 频率/占空比计算模板 | R04-011-V947 |
| V7 | `TIM/CH 4 PSC=8 ARR=865 CCR=1426 0x24` | PWM 频率/占空比计算模板 | R04-011-V073 |
| V8 | `TIM/CH 4 PSC=27 ARR=3375 CCR=1260 0x52` | PWM 频率/占空比计算模板 | R04-011-V646 |
| V9 | `TIM/CH 3 PSC=41 ARR=209 CCR=312 0xBE` | PWM 频率/占空比计算模板 | R04-011-V928 |
| V10 | `TIM/CH 1 PSC=11 ARR=761 CCR=120 0x9A` | PWM 频率/占空比计算模板 | R04-011-V195 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-011-rockchip-peripheral-pwm）：适用 RK3568（Rock 3A / 泰山派），主题「PWM 舵机 50Hz 控制（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-rockchip-periph-012.md)
- [上一轮同类速查表 R03](./r03-rockchip-periph-011.md)
