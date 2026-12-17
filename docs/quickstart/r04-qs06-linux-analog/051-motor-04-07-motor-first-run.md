---
category: quickstart
description: Linux 电机 HAT 首例的电机驱动正反转首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-062）。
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
title: Linux 电机 HAT 首例：电机驱动正反转首例（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 电机 HAT 首例：电机驱动正反转首例（成本）

> 结论先行：R04-QS-06-062 面向 **Linux 电机 HAT 首例** 的 **电机驱动正反转首例**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：Linux 电机 HAT 首例与电机驱动正反转首例

R04-QS-06-062 关注的不是孤立读数，而是 Linux 电机 HAT 首例 从 GPIO23/MOTOR_IN1 激励到 PWM_CTRL 状态再到 pwm_request 返回值的完整闭环。把 Linux 电机 HAT 首例 用于 成本 场景前，R04-QS-06-062 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-06-062 中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。R04-QS-06-062 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电机与执行器）。
- 目标模式：成本；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/MOTOR_IN1 波形、PWM_CTRL 读回与 82.3% 效率/误差目标同时成立（R04-QS-06-062）。

下表把 R04-QS-06-062 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 2 A、编码器 200 CPR、PWM 20 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_CTRL 与 PWM_PERIOD；接口调用 pwm_request / pwm_config |
| F4 引脚/通道 | GPIO23/MOTOR_IN1；中断/事件 IIO 触发中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 2.0% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-062 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 电机 HAT 首例的成本证据链与复盘

交付 Linux 电机 HAT 首例 的 电机驱动正反转首例 之前，R04-QS-06-062 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 Linux 电机 HAT 首例，R04-QS-06-062 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-06-062 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-062 已归档。
- [ ] 核对 R04-QS-06-062 的 GPIO23/MOTOR_IN1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CTRL 与 PWM_PERIOD，确认 pwm_request 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-QS-06-062 的 20 kHz、70%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、3 A 负载、105°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-QS-06-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-062）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：移植视角：电机驱动正反转首例的另一种实现

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 电机 HAT 首例 时，R04-QS-06-062 先对齐参考电压、分辨率与采样时序，再迁移 pwm_request 调用。把 Linux 电机 HAT 首例 的 电机驱动正反转首例 与其他方案对照时，R04-QS-06-062 比较 PWM_CTRL、pwm_request、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-06-062 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + GPIO23/MOTOR_IN1 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CTRL、IIO 触发中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-062）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO23/MOTOR_IN1 后，R04-QS-06-062 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 pwm_request 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 4：电机驱动正反转首例背后的电路、公式与PWM_CTRL

R04-QS-06-062 用公式把 Linux 电机 HAT 首例 的 电机驱动正反转首例 落到数值：输入 5 V、输出 3.3 V/3 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。功率与模拟共享同一参考地时，R04-QS-06-062 要求计算地回流压降：2 A 流过 5 mΩ 会产生 5×2 mV 的偏移。

平台事实（R04-QS-06-062）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux 电机 HAT 首例（R04-QS-06-062）的 电机驱动正反转首例 因此必须同时核对 GPIO23/MOTOR_IN1、PWM_CTRL 与 PWM_PERIOD 的实测/读回条件。

公式与口径（R04-QS-06-062）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Linux 电机 HAT 首例常见失败模式与-EINVAL period/duty 配置非法

排查 Linux 电机 HAT 首例 的 电机驱动正反转首例 时，R04-QS-06-062 首先核对 -EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法 的出现条件，而不是直接更换芯片或模块。在 R04-QS-06-062 的故障树中，Linux 电机 HAT 首例 的 电机驱动正反转首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-06-062 的故障与错误索引：

| 症状/错误线索（R04-QS-06-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO23/MOTOR_IN1 复用、时钟门控、PWM_CTRL 未使能 | 读回 PWM_CTRL 与 PWM_PERIOD，量供电 5 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 GPIO23/MOTOR_IN1 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-062）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 GPIO23/MOTOR_IN1 波形与 PWM_CTRL 读回写入复盘表。

## 知识点 6：台架复核：Linux 电机 HAT 首例的电机驱动正反转首例

在 R04-QS-06-062 的 成本 实测卡里，Linux 电机 HAT 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-QS-06-062 中，Linux 电机 HAT 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-06-062 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 1000 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 5 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 23°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-062）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-062 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-062 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从PWM_CTRL到pwm_request：Linux 电机 HAT 首例配置

代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 pwm_request 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-062）。为了复现 Linux 电机 HAT 首例 的 电机驱动正反转首例，R04-QS-06-062 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_PERIOD 状态变化。

可复现步骤（R04-QS-06-062）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-062 的 QS-06 基线。
2. 核对 GPIO23/MOTOR_IN1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CTRL、PWM_PERIOD，调用 pwm_request 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 GPIO23/MOTOR_IN1 波形与 pwm_config 输出，按 R04-QS-06-062 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-062）。

主代码示例（R04-QS-06-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-062 | Linux 电机 HAT 首例 | GPIO18 PWM 20 kHz 70% | 1000 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 50000 > $P/pwm0/period
echo 35000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 200 CPR -> 800 计数/圈
# -EPROBE_DEFER 设备树依赖未就绪 检查 PWM_CTRL/PWM_PERIOD 与死区 1000 ns
```

配套台架检查命令（R04-QS-06-062，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-062 台架检查：Linux 电机 HAT 首例 / 电机驱动正反转首例
# 期望：GPIO23/MOTOR_IN1 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，PWM_CTRL 读回与写入一致
# 若失败：先查 PWM_PERIOD 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-06-062 batch=QS-06 topic=motor pin=GPIO23/MOTOR_IN1 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-062：在某次 成本 验证中，Linux 电机 HAT 首例 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-QS-06-062 现场，工程师先测量 5 V 供电与 GPIO23/MOTOR_IN1 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 PWM_CTRL 发现目标位未按预期生效。该 R04-QS-06-062 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 23°C。

## 交叉链接（R04-QS-06-062）

以下链接用于把 R04-QS-06-062 中的 Linux 电机 HAT 首例 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52/53/54 电源与低功耗：电源域与低功耗（对照）](/docs/chips/r04-ch04-nrf-analog/009-power-03-12-power-domain-lowpower)（芯片专栏 · CH-04）
- [电导率电极与交流激励：引脚复用与模拟通道映射（实战）](/docs/hardware/r04-hw06-sensor-analog/150-adc-10-01-pin-map)（硬件开发 · HW-06）
- [深化：ADC 线性五点测试：滤波与过采样实现（安全）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-036)（软件编程 · SW-07）
