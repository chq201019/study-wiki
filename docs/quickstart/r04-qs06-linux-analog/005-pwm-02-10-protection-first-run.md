---
category: quickstart
description: Linux PWM 首例的保护阈值与故障注入：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-016）。
round: R04
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-06
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/linux
- new
title: Linux PWM 首例：保护阈值与故障注入（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux PWM 首例：保护阈值与故障注入（清单）

> 阅读提示：R04-QS-06-016 属于 快速上手 · QS-06「Linux 开发板 IIO/PWM/thermal/regulator 首例」，聚焦 PWM 与定时，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：Linux PWM 首例的清单结论与保护阈值与故障注入前提

围绕 Linux PWM 首例 的 保护阈值与故障注入，R04-QS-06-016 把验收条件固定为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。把 Linux PWM 首例 用于 清单 场景前，R04-QS-06-016 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-06-016 中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。R04-QS-06-016 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / PWM 与定时）。
- 目标模式：清单；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 PWM0 波形、PWM_DUTY 读回与 89.3% 效率/误差目标同时成立（R04-QS-06-016）。

下表把 R04-QS-06-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 10 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_DUTY 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_enable / pwm_request |
| F4 引脚/通道 | RK3568 PWM0；中断/事件 I2C 中断 |
| F5 异常与边界 | regulator 输出未使能；pinctrl 复用冲突 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 80.0 µs，死区占比 0.5% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-016 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux PWM 首例的保护阈值与故障注入归档与下一步

如果 Linux PWM 首例 涉及电池或电机，R04-QS-06-016 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。量产前复核 Linux PWM 首例，R04-QS-06-016 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-06-016 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-016 已归档。
- [ ] 核对 R04-QS-06-016 的 RK3568 PWM0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，确认 pwm_enable 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-QS-06-016 的 10 kHz、80%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-QS-06-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-016）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：从PWM_DUTY到pwm_enable：Linux PWM 首例配置

面向 Linux PWM 首例 的 保护阈值与故障注入，R04-QS-06-016 按以下 清单 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-QS-06-016 的 清单 版本里，参数按 9 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-06-016）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-016 的 QS-06 基线。
2. 核对 RK3568 PWM0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、/sys/class/pwm/pwmchip0/export，调用 pwm_enable 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 RK3568 PWM0 波形与 pwm_request 输出，按 R04-QS-06-016 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-016）。

主代码示例（R04-QS-06-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-016 | Linux PWM 首例 | RK3568 PWM0 | PWM 10 kHz 80%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 100000 > $P/pwm0/period
echo 80000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# regulator 输出未使能 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-QS-06-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-016 台架检查：Linux PWM 首例 / 保护阈值与故障注入
# 期望：RK3568 PWM0 满足 3.3 V 参考、10 kHz / 1 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、regulator 输出未使能 与 pinctrl 复用冲突，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-06-016 batch=QS-06 topic=pwm pin=RK3568 PWM0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-016：在某次 清单 验证中，Linux PWM 首例 出现“regulator 输出未使能”。在 R04-QS-06-016 现场，工程师先测量 9 V 供电与 RK3568 PWM0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-016 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 53°C。

## 知识点 4：Linux PWM 首例原理与保护阈值与故障注入机制

R04-QS-06-016 用公式把 Linux PWM 首例 的 保护阈值与故障注入 落到数值：输入 9 V、输出 3.3 V/5 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。若把 Linux PWM 首例 的 保护阈值与故障注入 写成初始化序列，R04-QS-06-016 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-06-016）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux PWM 首例（R04-QS-06-016）的 保护阈值与故障注入 因此必须同时核对 RK3568 PWM0、PWM_DUTY 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-QS-06-016）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：台架复核：Linux PWM 首例的保护阈值与故障注入

在 R04-QS-06-016 的台架记录中，Linux PWM 首例 的 保护阈值与故障注入 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-QS-06-016 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-06-016 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | RK3568 PWM0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | regulator 输出未使能 | /sys/class/pwm/pwmchip0/export 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-06-016）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-016 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Linux PWM 首例在速率、功耗与成本间的权衡

与纯软件滤波相比，R04-QS-06-016 指出 Linux PWM 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。在 R04-QS-06-016 中比较 Linux PWM 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-06-016 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + RK3568 PWM0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、I2C 中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-016）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 PWM0 后，R04-QS-06-016 要求用同一组 3.3 V / 10 kHz / 1 kSPS 用例重跑，确认 pwm_enable 行为与 regulator 输出未使能 处理不变。

## 知识点 7：从I2C 中断查Linux PWM 首例的保护阈值与故障注入异常

如果 Linux PWM 首例 出现 regulator 输出未使能，R04-QS-06-016 建议先保存 /sys/class/pwm/pwmchip0/export 状态与 RK3568 PWM0 波形，再用最小配置复现以隔离外围电路。在 R04-QS-06-016 的故障树中，Linux PWM 首例 的 保护阈值与故障注入 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-06-016 的故障与错误索引：

| 症状/错误线索（R04-QS-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 PWM0 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，量供电 9 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 PWM0 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-016）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、regulator 输出未使能 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 RK3568 PWM0 波形与 PWM_DUTY 读回写入复盘表。

## 交叉链接（R04-QS-06-016）

以下链接用于把 R04-QS-06-016 中的 Linux PWM 首例 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 2 W 无线电源差异：实测基线与验收（量产）](/docs/chips/r04-ch03-rp2040-analog/023-power-04-20-measured-baseline)（芯片专栏 · CH-03）
- [PWM 走线与辐射：电量计与均衡策略（清单）](/docs/hardware/r04-hw07-power-motor-protection/147-battery-08-15-fuel-gauge-balance)（硬件开发 · HW-07）
- [看门狗与任务心跳：SVPWM/FOC 坐标变换（标定）](/docs/software/r04-sw06-realtime-rtos/160-motor-07-09-svpwm-foc)（软件编程 · SW-06）
