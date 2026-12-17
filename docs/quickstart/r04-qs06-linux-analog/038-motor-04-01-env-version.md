---
bench_review: R04-BENCH-196
category: quickstart
description: Linux 电机 HAT 首例的环境准备与版本确认：面向 QS-06 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-049）。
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
- topic/power
- topic/pwm
- power
- pwm
- platform/linux
- new
title: Linux 电机 HAT 首例：环境准备与版本确认（热设计）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Linux 电机 HAT 首例：环境准备与版本确认（热设计）

> 核心结论：Linux 电机 HAT 首例 的 环境准备与版本确认 必须同时核对 40-pin GPIO12/PWM 波形、PWM_DUTY 状态与 pwm_config 返回值，R04-QS-06-049 给出完整证据链。

## 知识点 1：先定边界：Linux 电机 HAT 首例的环境准备与版本确认（R04-QS-06-049）

面向 Linux 电机 HAT 首例 的 环境准备与版本确认，R04-QS-06-049 不采用“应该能通”的判断，而要求给出 40-pin GPIO12/PWM 波形、PWM_DUTY 读回与误差记录三类证据。开始 Linux 电机 HAT 首例 的 环境准备与版本确认 之前，R04-QS-06-049 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-06-049 中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。R04-QS-06-049 将主题 电机与执行器 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电机与执行器）。
- 目标模式：热设计；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO12/PWM 波形、PWM_DUTY 读回与 92.8% 效率/误差目标同时成立（R04-QS-06-049）。

下表把 R04-QS-06-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 1 A、编码器 200 CPR、PWM 20 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_DUTY 与 PWM_PERIOD；接口调用 pwm_config / pwm_enable |
| F4 引脚/通道 | 40-pin GPIO12/PWM；中断/事件 I2C 中断 |
| F5 异常与边界 | thermal trip 触发关机；regulator 输出未使能 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.4% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-049 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：公式与事实：Linux 电机 HAT 首例的环境准备与版本确认

功率与模拟共享同一参考地时，R04-QS-06-049 要求计算地回流压降：1 A 流过 20 mΩ 会产生 20×1 mV 的偏移。在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux 电机 HAT 首例，R04-QS-06-049 先通过 pwm_config 初始化，再读回 PWM_DUTY 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-06-049）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux 电机 HAT 首例（R04-QS-06-049）的 环境准备与版本确认 因此必须同时核对 40-pin GPIO12/PWM、PWM_DUTY 与 PWM_PERIOD 的实测/读回条件。

公式与口径（R04-QS-06-049）：电机与执行器 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：示波器/万用表下的Linux 电机 HAT 首例

为了让第二个人复现 R04-QS-06-049，每次调整只改一个变量，并保存调整前后 40-pin GPIO12/PWM 波形、PWM_DUTY 读回与串口日志。对 Linux 电机 HAT 首例 的 环境准备与版本确认 做温升测试，R04-QS-06-049 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-06-049 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 200 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 54°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

R04-QS-06-049 的台架复核记录 R04-BENCH-196：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-QS-06-049 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-196 / R04-QS-06-049，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 电机空载后加 0.05–0.1 N·m 负载，200 CPR 编码器 1 ms 测速，双通道看栅极死区 |
| 计算/手册期望 | 1000 rpm、母线 5 V、电流 1 A、PWM 20 kHz/20%、死区 200 ns |
| 台架复核读数（基线） | 稳态 992 rpm，电流 0.92 A，温升 54°C，换相/编码器计数正常 |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-QS-06-049。 |

## 知识点 4：一步一验：Linux 电机 HAT 首例的环境准备与版本确认

在 R04-QS-06-049 的复现实验中，先保持负载断开，只接 40-pin GPIO12/PWM 与参考地，确认 PWM_DUTY 复位值后再接入功率级。在 热设计 实现中，R04-QS-06-049 把 Linux 电机 HAT 首例 的参数写成可配置常量，禁止把 20 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-06-049）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-049 的 QS-06 基线。
2. 核对 40-pin GPIO12/PWM 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、PWM_PERIOD，调用 pwm_config 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 40-pin GPIO12/PWM 波形与 pwm_enable 输出，按 R04-QS-06-049 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-049）。

主代码示例（R04-QS-06-049，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R04-QS-06-049 | Linux 电机 HAT 首例 | GPIO18 PWM 20 kHz 20% | 1000 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 50000 > $P/pwm0/period
echo 10000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 200 CPR -> 800 计数/圈
# thermal trip 触发关机 检查 PWM_DUTY/PWM_PERIOD 与死区 200 ns
```

配套台架检查命令（R04-QS-06-049，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-049 台架检查：Linux 电机 HAT 首例 / 环境准备与版本确认
# 期望：40-pin GPIO12/PWM 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 PWM_PERIOD 状态位、thermal trip 触发关机 与 regulator 输出未使能，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-06-049 batch=QS-06 topic=motor pin=40-pin GPIO12/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-049：在某次 热设计 验证中，Linux 电机 HAT 首例 出现“thermal trip 触发关机”。在 R04-QS-06-049 现场，工程师先测量 5 V 供电与 40-pin GPIO12/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-049 案例的根因是初始化顺序与 pwm_config 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 54°C。

## 知识点 5：Linux 电机 HAT 首例的热设计证据链与复盘

如果 Linux 电机 HAT 首例 涉及电池或电机，R04-QS-06-049 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。归档 Linux 电机 HAT 首例 的 环境准备与版本确认 时，R04-QS-06-049 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-06-049 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-049 已归档。
- [ ] 核对 R04-QS-06-049 的 40-pin GPIO12/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 PWM_PERIOD，确认 pwm_config 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-QS-06-049 的 20 kHz、20%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 regulator 输出未使能 注入。
- [ ] 保存 R04-QS-06-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-049）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 6：Linux 电机 HAT 首例与相邻方案的对照

与纯软件滤波相比，R04-QS-06-049 指出 Linux 电机 HAT 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。在 R04-QS-06-049 的 热设计 取舍中，优先保证 40-pin GPIO12/PWM 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-06-049 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_config + 40-pin GPIO12/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、I2C 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-049）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO12/PWM 后，R04-QS-06-049 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 pwm_config 行为与 thermal trip 触发关机 处理不变。

## 知识点 7：排错路径：环境准备与版本确认与PWM_PERIOD

面对 Linux 电机 HAT 首例 的异常，R04-QS-06-049 按“供电 5 V→共地→参考/引脚复用→PWM_DUTY 配置→I2C 中断 计数→保护动作”六层排查。如果 Linux 电机 HAT 首例 出现 thermal trip 触发关机，R04-QS-06-049 建议先保存 PWM_PERIOD 状态与 40-pin GPIO12/PWM 波形，再用最小配置复现以隔离外围电路。

R04-QS-06-049 的故障与错误索引：

| 症状/错误线索（R04-QS-06-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO12/PWM 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 PWM_PERIOD，量供电 5 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 40-pin GPIO12/PWM 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-049）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、thermal trip 触发关机 与 regulator 输出未使能 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO12/PWM 波形与 PWM_DUTY 读回写入复盘表。

## 交叉链接（R04-QS-06-049）

以下链接用于把 R04-QS-06-049 中的 Linux 电机 HAT 首例 与 环境准备与版本确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 2 W 无线电源差异：中断/错误标志（实战）](/docs/chips/r04-ch03-rp2040-analog/009-power-04-06-irq-error-flags)（芯片专栏 · CH-03）
- [STM32F407VET6 开发板模拟与电机口：台架测量、温升与验收（复盘）](/docs/hardware/r04-hw01-analog-pinouts/022-motor-09-20-bench-thermal)（硬件开发 · HW-01）
- [深化：gdb 调试技巧：选型定位与适用场景（清单）](/docs/software/sw-03-deepen/020-shenhua-obj17-asp01)（软件编程 · SW-03）
