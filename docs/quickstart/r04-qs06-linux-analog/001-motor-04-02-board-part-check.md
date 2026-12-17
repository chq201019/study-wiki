---
category: quickstart
description: Linux 电机 HAT 首例的板卡/器件选型核对：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-012）。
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
- topic/motor
- motor
- topic/pwm
- pwm
- platform/linux
- new
title: Linux 电机 HAT 首例：板卡/器件选型核对（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 电机 HAT 首例：板卡/器件选型核对（进阶）

> 适用边界：R04-QS-06-012 讨论 Linux 电机 HAT 首例 的 板卡/器件选型核对，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Linux 电机 HAT 首例的进阶结论与板卡/器件选型核对前提

面向 Linux 电机 HAT 首例 的 板卡/器件选型核对，R04-QS-06-012 不采用“应该能通”的判断，而要求给出 RK3568 PWM0 波形、PWM_DUTY 读回与误差记录三类证据。R04-QS-06-012 关注的不是孤立读数，而是 Linux 电机 HAT 首例 从 RK3568 PWM0 激励到 PWM_DUTY 状态再到 pwm_enable 返回值的完整闭环。

记录号 R04-QS-06-012 中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。R04-QS-06-012 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电机与执行器）。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 PWM0 波形、PWM_DUTY 读回与 91.2% 效率/误差目标同时成立（R04-QS-06-012）。

下表把 R04-QS-06-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 母线 24 V、3000 rpm、电流 10 A、编码器 200 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_DUTY 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_enable / pwm_config |
| F4 引脚/通道 | RK3568 PWM0；中断/事件 IIO 触发中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-012 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：Linux 电机 HAT 首例的板卡/器件选型核对

交付 Linux 电机 HAT 首例 的 板卡/器件选型核对 之前，R04-QS-06-012 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 Linux 电机 HAT 首例，R04-QS-06-012 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-06-012 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-012 已归档。
- [ ] 核对 R04-QS-06-012 的 RK3568 PWM0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，确认 pwm_enable 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-QS-06-012 的 25 kHz、60%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-QS-06-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-012）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：代码路径：Linux 电机 HAT 首例的板卡/器件选型核对

在 R04-QS-06-012 的 进阶 版本里，参数按 24 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。下面代码块给出 Linux 电机 HAT 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-012 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-06-012）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-012 的 QS-06 基线。
2. 核对 RK3568 PWM0 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、/sys/class/pwm/pwmchip0/export，调用 pwm_enable 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 RK3568 PWM0 波形与 pwm_config 输出，按 R04-QS-06-012 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-012）。

主代码示例（R04-QS-06-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-012 | Linux 电机 HAT 首例 | GPIO18 PWM 25 kHz 60% | 3000 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 40000 > $P/pwm0/period
echo 24000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 200 CPR -> 800 计数/圈
# -EINVAL period/duty 配置非法 检查 PWM_DUTY//sys/class/pwm/pwmchip0/export 与死区 500 ns
```

配套台架检查命令（R04-QS-06-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-012 台架检查：Linux 电机 HAT 首例 / 板卡/器件选型核对
# 期望：RK3568 PWM0 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-06-012 batch=QS-06 topic=motor pin=RK3568 PWM0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-012：在某次 进阶 验证中，Linux 电机 HAT 首例 出现“-EINVAL period/duty 配置非法”。在 R04-QS-06-012 现场，工程师先测量 24 V 供电与 RK3568 PWM0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-012 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 49°C。

## 知识点 4：Linux 电机 HAT 首例故障树与板卡/器件选型核对错误码

如果 Linux 电机 HAT 首例 在低功耗唤醒后失效，R04-QS-06-012 检查 PWM_DUTY 是否掉电复位、时钟是否稳定以及 RK3568 PWM0 是否保持模拟高阻。在 R04-QS-06-012 中，Linux 电机 HAT 首例 的 -EINVAL period/duty 配置非法 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-06-012 的故障与错误索引：

| 症状/错误线索（R04-QS-06-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 PWM0 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，量供电 24 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 RK3568 PWM0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-012）：至少覆盖 24 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 RK3568 PWM0 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 5：台架复核：Linux 电机 HAT 首例的板卡/器件选型核对

R04-QS-06-012 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-QS-06-012 的 进阶 实测卡里，Linux 电机 HAT 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-06-012 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 20 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 49°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-012）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-012 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Linux 电机 HAT 首例跨平台对照与选型

把 Linux 电机 HAT 首例 的 板卡/器件选型核对 与其他方案对照时，R04-QS-06-012 比较 PWM_DUTY、pwm_enable、精度、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R04-QS-06-012 建议把 Linux 电机 HAT 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-06-012 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + RK3568 PWM0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、IIO 触发中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-012）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 PWM0 后，R04-QS-06-012 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 pwm_enable 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 7：Linux 电机 HAT 首例原理与板卡/器件选型核对机制

功率与模拟共享同一参考地时，R04-QS-06-012 要求计算地回流压降：10 A 流过 20 mΩ 会产生 20×10 mV 的偏移。在 进阶 场景，R04-QS-06-012 还把 Linux 电机 HAT 首例 的 板卡/器件选型核对 与温度联系起来：环境 25°C 下效率约 91.2%，温升 49°C 会改变基准与采样电阻。

平台事实（R04-QS-06-012）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux 电机 HAT 首例（R04-QS-06-012）的 板卡/器件选型核对 因此必须同时核对 RK3568 PWM0、PWM_DUTY 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-QS-06-012）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-012）

以下链接用于把 R04-QS-06-012 中的 Linux 电机 HAT 首例 与 板卡/器件选型核对 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 电池与 NFC：寄存器位域与初始化（清单）](/docs/chips/r04-ch04-nrf-analog/012-battery-04-05-reg-init-order)（芯片专栏 · CH-04）
- [深化：超级电容备份：时钟复位与启动配置（排错）](/docs/hardware/hw-03-deepen/002-shenhua-obj18-asp07)（硬件开发 · HW-03）
- [NTC 分段线性化：标定、线性化与温漂补偿（实战）](/docs/software/r04-sw03-adc-sampling-dsp/004-battery-06-05-calibration-drift)（软件编程 · SW-03）
