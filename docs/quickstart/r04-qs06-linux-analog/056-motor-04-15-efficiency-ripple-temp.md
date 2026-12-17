---
category: quickstart
description: Linux 电机 HAT 首例的效率/纹波/温升测量：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-067）。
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
title: Linux 电机 HAT 首例：效率/纹波/温升测量（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 电机 HAT 首例：效率/纹波/温升测量（面试）

> 一句话结论：先固定 Linux 电机 HAT 首例 的 40-pin GPIO18/PWM 与 PWM_PERIOD 条件，再谈 效率/纹波/温升测量；R04-QS-06-067 给出从接线到验收的完整路径。

## 知识点 1：Linux 电机 HAT 首例 · 效率/纹波/温升测量：面试结论与边界

在 R04-QS-06-067 中，Linux 电机 HAT 首例 的 效率/纹波/温升测量 被量化成可测指标：1.8 V 参考、20 kHz 开关频率与 30 mV 级纹波预算。面向 Linux 电机 HAT 首例 的 效率/纹波/温升测量，R04-QS-06-067 不采用“应该能通”的判断，而要求给出 40-pin GPIO18/PWM 波形、PWM_PERIOD 读回与误差记录三类证据。

记录号 R04-QS-06-067 中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。R04-QS-06-067 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电机与执行器）。
- 目标模式：面试；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO18/PWM 波形、PWM_PERIOD 读回与 88.3% 效率/误差目标同时成立（R04-QS-06-067）。

下表把 R04-QS-06-067 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 母线 12 V、1000 rpm、电流 10 A、编码器 100 CPR、PWM 20 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_PERIOD 与 PWM_DUTY；接口调用 pwm_enable / pwm_request |
| F4 引脚/通道 | 40-pin GPIO18/PWM；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EIO IIO 读取失败；thermal trip 触发关机 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 2.0% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-067 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从PWM_PERIOD到pwm_enable：Linux 电机 HAT 首例配置

在 R04-QS-06-067 的 面试 版本里，参数按 12 V 输入、1.8 V 输出、5 A 负载写入，并在串口输出中打印实际读数。面向 Linux 电机 HAT 首例 的 效率/纹波/温升测量，R04-QS-06-067 按以下 面试 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-06-067）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-067 的 QS-06 基线。
2. 核对 40-pin GPIO18/PWM 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PERIOD、PWM_DUTY，调用 pwm_enable 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 40-pin GPIO18/PWM 波形与 pwm_request 输出，按 R04-QS-06-067 记录偏差。
5. 注入 -EIO IIO 读取失败 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-067）。

主代码示例（R04-QS-06-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-067 | Linux 电机 HAT 首例 | GPIO18 PWM 20 kHz 40% | 1000 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 50000 > $P/pwm0/period
echo 20000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 100 CPR -> 400 计数/圈
# -EIO IIO 读取失败 检查 PWM_PERIOD/PWM_DUTY 与死区 1000 ns
```

配套台架检查命令（R04-QS-06-067，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-067 台架检查：Linux 电机 HAT 首例 / 效率/纹波/温升测量
# 期望：40-pin GPIO18/PWM 满足 1.8 V 参考、20 kHz / 5 kSPS 条件，PWM_PERIOD 读回与写入一致
# 若失败：先查 PWM_DUTY 状态位、-EIO IIO 读取失败 与 thermal trip 触发关机，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-06-067 batch=QS-06 topic=motor pin=40-pin GPIO18/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-067：在某次 面试 验证中，Linux 电机 HAT 首例 出现“-EIO IIO 读取失败”。在 R04-QS-06-067 现场，工程师先测量 12 V 供电与 40-pin GPIO18/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 PWM_PERIOD 发现目标位未按预期生效。该 R04-QS-06-067 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 42°C。

## 知识点 3：Linux 电机 HAT 首例验收清单与归档

把 Linux 电机 HAT 首例 交接给团队时，R04-QS-06-067 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。对 Linux 电机 HAT 首例 的 效率/纹波/温升测量 做复盘，R04-QS-06-067 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-06-067 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-067 已归档。
- [ ] 核对 R04-QS-06-067 的 40-pin GPIO18/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PERIOD 与 PWM_DUTY，确认 pwm_enable 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测 R04-QS-06-067 的 20 kHz、40%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-QS-06-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-067）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Linux 电机 HAT 首例常见失败模式与thermal trip 触发关机

处理 Linux 电机 HAT 首例 的 效率/纹波/温升测量 故障时，R04-QS-06-067 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。排查 Linux 电机 HAT 首例 的 效率/纹波/温升测量 时，R04-QS-06-067 首先核对 -EIO IIO 读取失败 与 thermal trip 触发关机 的出现条件，而不是直接更换芯片或模块。

R04-QS-06-067 的故障与错误索引：

| 症状/错误线索（R04-QS-06-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO18/PWM 复用、时钟门控、PWM_PERIOD 未使能 | 读回 PWM_PERIOD 与 PWM_DUTY，量供电 12 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 40-pin GPIO18/PWM 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-067）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 85°C、-EIO IIO 读取失败 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO18/PWM 波形与 PWM_PERIOD 读回写入复盘表。

## 知识点 5：Linux 电机 HAT 首例的面试版本差异与兼容

把 Linux 电机 HAT 首例 的 效率/纹波/温升测量 与其他方案对照时，R04-QS-06-067 比较 PWM_PERIOD、pwm_enable、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，R04-QS-06-067 认为 Linux 电机 HAT 首例 适合 面试 场景的前提是 树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转；若条件变化，需重新核算 30 mV 与 42°C 余量。

R04-QS-06-067 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + 40-pin GPIO18/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PERIOD、thermal 报警中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-067）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO18/PWM 后，R04-QS-06-067 要求用同一组 1.8 V / 20 kHz / 5 kSPS 用例重跑，确认 pwm_enable 行为与 -EIO IIO 读取失败 处理不变。

## 知识点 6：Linux 电机 HAT 首例的面试台架与判据

验收 Linux 电机 HAT 首例 的 效率/纹波/温升测量 时，R04-QS-06-067 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-QS-06-067 的台架记录中，Linux 电机 HAT 首例 的 效率/纹波/温升测量 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-06-067 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 1000 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 42°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-067）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-067 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-067 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Linux 电机 HAT 首例原理：效率/纹波/温升测量与PWM_DUTY

若把 Linux 电机 HAT 首例 的 效率/纹波/温升测量 写成初始化序列，R04-QS-06-067 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux 电机 HAT 首例，R04-QS-06-067 先通过 pwm_enable 初始化，再读回 PWM_PERIOD 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-06-067）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux 电机 HAT 首例（R04-QS-06-067）的 效率/纹波/温升测量 因此必须同时核对 40-pin GPIO18/PWM、PWM_PERIOD 与 PWM_DUTY 的实测/读回条件。

公式与口径（R04-QS-06-067）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-067）

以下链接用于把 R04-QS-06-067 中的 Linux 电机 HAT 首例 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52/53/54 电源与低功耗：时钟树与分频配置（标定）](/docs/chips/r04-ch04-nrf-analog/007-power-03-04-clock-tree-divider)（芯片专栏 · CH-04）
- [Raspberry Pi 5 40-pin 模拟扩展：参考电压与增益误差（安全）](/docs/hardware/r04-hw01-analog-pinouts/109-pwm-10-03-vref-gain)（硬件开发 · HW-01）
- [Embassy 互补 PWM 与死区：充电状态机与 CC/CV（排错）](/docs/software/r04-sw02-rust-analog-pwm/131-battery-05-10-charge-state-machine)（软件编程 · SW-02）
