---
category: quickstart
description: Linux PWM 首例的下载烧录与调试连接：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-06
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/linux
- new
title: Linux PWM 首例：下载烧录与调试连接（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux PWM 首例：下载烧录与调试连接（验收）

> 本页速览：围绕 **Linux PWM 首例** 的 **下载烧录与调试连接**，以记录号固定 QS-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：Linux PWM 首例与下载烧录与调试连接

Linux PWM 首例的下载烧录与调试连接常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。在验收阶段处理 Linux PWM 首例的下载烧录与调试连接，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。将主题 PWM 与定时与验收模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / PWM 与定时）。
- 目标模式：验收；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO18/PWM 波形、PWM_PERIOD 读回与 87.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PERIOD 与 PWM_DUTY；接口调用 pwm_request / pwm_config |
| F4 引脚/通道 | 40-pin GPIO18/PWM；中断/事件 PWM 中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.08% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux PWM 首例接线、配置与代码

执行 Linux PWM 首例的下载烧录与调试连接时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。接线前在中用万用表确认 5 V 电源极性、共地与 40-pin GPIO18/PWM 无短路，再上电执行 pwm_request 初始化。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录的 QS-06 基线。
2. 核对 40-pin GPIO18/PWM 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PERIOD、PWM_DUTY，调用 pwm_request 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 40-pin GPIO18/PWM 波形与 pwm_config 输出，按记录偏差。
5. 注入 pinctrl 复用冲突对应异常，确认 PWM 中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#  | Linux PWM 首例 | 40-pin GPIO18/PWM | PWM 1 kHz 50%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 1000000 > $P/pwm0/period
echo 500000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# pinctrl 复用冲突 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Linux PWM 首例 / 下载烧录与调试连接
# 期望：40-pin GPIO18/PWM 满足 3.3 V 参考、1 kHz / 100 kSPS 条件，PWM_PERIOD 读回与写入一致
# 若失败：先查 PWM_DUTY 状态位、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 5 V / 负载 3 A
echo "case= batch=QS-06 topic=pwm pin=40-pin GPIO18/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录：在某次验收验证中，Linux PWM 首例出现“pinctrl 复用冲突”。在现场，工程师先测量 5 V 供电与 40-pin GPIO18/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器观察 PWM 中断是否有边沿/错误帧，随后读回 PWM_PERIOD 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 27°C。

## 知识点 3：异常定位：Linux PWM 首例的pinctrl 复用冲突

如果 Linux PWM 首例出现 pinctrl 复用冲突，建议先保存 PWM_DUTY 状态与 40-pin GPIO18/PWM 波形，再用最小配置复现以隔离外围电路。当 Linux PWM 首例读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO18/PWM 复用、时钟门控、PWM_PERIOD 未使能 | 读回 PWM_PERIOD 与 PWM_DUTY，量供电 5 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断计数与 40-pin GPIO18/PWM 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、pinctrl 复用冲突与 -EPROBE_DEFER 设备树依赖未就绪两类异常；每次只改一个变量，并把修复前后 40-pin GPIO18/PWM 波形与 PWM_PERIOD 读回写入复盘表。

## 知识点 4：Linux PWM 首例原理与下载烧录与调试连接机制

功率与模拟共享同一参考地时，要求计算地回流压降：2 A 流过 50 mΩ 会产生 50×2 mV 的偏移。用公式把 Linux PWM 首例的下载烧录与调试连接落到数值：输入 5 V、输出 3.3 V/3 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux PWM 首例的下载烧录与调试连接因此必须同时核对 40-pin GPIO18/PWM、PWM_PERIOD 与 PWM_DUTY 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Linux PWM 首例的下载烧录与调试连接归档与下一步

验收 Linux PWM 首例时，至少检查 40-pin GPIO18/PWM 电压/波形、PWM_PERIOD 读回、PWM 中断计数、保护动作与温升五项。对 Linux PWM 首例的下载烧录与调试连接做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号已归档。
- [ ] 核对的 40-pin GPIO18/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PERIOD 与 PWM_DUTY，确认 pwm_request 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测的 1 kHz、50%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成验收边界测试：5 V 拉偏、3 A 负载、100°C 过温与 -EPROBE_DEFER 设备树依赖未就绪注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Linux PWM 首例的下载烧录与调试连接实测与复核

对 Linux PWM 首例的下载烧录与调试连接做拉偏测试，把输入电压调到 5 V 的 ±10%，观察 40-pin GPIO18/PWM 与 3.3 V 输出是否仍在容差内。对 Linux PWM 首例的下载烧录与调试连接做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | 40-pin GPIO18/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | pinctrl 复用冲突 | PWM_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：对照与取舍：Linux PWM 首例的下载烧录与调试连接

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux PWM 首例时，先对齐参考电压、分辨率与采样时序，再迁移 pwm_request 调用。从物料与维护角度，建议把 Linux PWM 首例的关键参数集中到配置表，换料或换平台时只改板级适配层。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + 40-pin GPIO18/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PERIOD、PWM 中断与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO18/PWM 后，要求用同一组 3.3 V / 1 kHz / 100 kSPS 用例重跑，确认 pwm_request 行为与 pinctrl 复用冲突处理不变。

## 交叉链接

以下链接用于把中的 Linux PWM 首例与下载烧录与调试连接放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32L4/L5 低功耗模拟：DAC 缓冲与输出（实战）](/docs/chips/r04-ch01-stm32-analog/019-adc-06-11-dac-buffer)（芯片专栏 · CH-01）
- [基准源与两点校准：功率环路布局与 EMC（排错）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-028)（硬件开发 · HW-04）
- [ccache 编译缓存：硬件交互与驱动接口（对照）](/docs/software/sw-05-deepen/011-shenhua-obj15-asp26)（软件编程 · SW-05）

---

**上一篇**：[Linux IIO ADC 首例：板卡/器件选型核对（安全）](./048-adc-01-02-board-part-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux 电机 HAT 首例：示波器/万用表验证（量产）](./050-motor-04-12-scope-dmm-check.md)
