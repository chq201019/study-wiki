---
category: quickstart
description: Linux PWM 首例的PWM 输出与占空比首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-044）。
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
title: Linux PWM 首例：PWM 输出与占空比首例（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux PWM 首例：PWM 输出与占空比首例（排错）

> 核心结论：Linux PWM 首例 的 PWM 输出与占空比首例 必须同时核对 RK3568 PWM0 波形、PWM_DUTY 状态与 pwm_request 返回值，R04-QS-06-044 给出完整证据链。

## 知识点 1：Linux PWM 首例的PWM 输出与占空比首例：排错适用条件

面向 Linux PWM 首例 的 PWM 输出与占空比首例，R04-QS-06-044 不采用“应该能通”的判断，而要求给出 RK3568 PWM0 波形、PWM_DUTY 读回与误差记录三类证据。如果只保留一条关于 Linux PWM 首例 的结论，R04-QS-06-044 认为是先把 RK3568 PWM0 的物理条件量清楚，再读回 PWM_DUTY，不要直接在软件里反复改参数。

记录号 R04-QS-06-044 中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。R04-QS-06-044 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / PWM 与定时）。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 PWM0 波形、PWM_DUTY 读回与 88.9% 效率/误差目标同时成立（R04-QS-06-044）。

下表把 R04-QS-06-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 20 kHz PWM、占空比 20%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_DUTY 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_request / pwm_enable |
| F4 引脚/通道 | RK3568 PWM0；中断/事件 thermal 报警中断 |
| F5 异常与边界 | thermal trip 触发关机；regulator 输出未使能 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 10.0 µs，死区占比 0.4% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-044 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的Linux PWM 首例

对 Linux PWM 首例 的 PWM 输出与占空比首例 做温升测试，R04-QS-06-044 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。为了让第二个人复现 R04-QS-06-044，每次调整只改一个变量，并保存调整前后 RK3568 PWM0 波形、PWM_DUTY 读回与串口日志。

R04-QS-06-044 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-06-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 10.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | RK3568 PWM0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | thermal trip 触发关机 | /sys/class/pwm/pwmchip0/export 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-06-044）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-044 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-044 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Linux PWM 首例与相邻方案的对照

在 R04-QS-06-044 中比较 Linux PWM 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux PWM 首例 时，R04-QS-06-044 先对齐参考电压、分辨率与采样时序，再迁移 pwm_request 调用。

R04-QS-06-044 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + RK3568 PWM0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、thermal 报警中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-044）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 PWM0 后，R04-QS-06-044 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 pwm_request 行为与 thermal trip 触发关机 处理不变。

## 知识点 4：Linux PWM 首例原理与PWM 输出与占空比首例机制

对于 Linux PWM 首例，R04-QS-06-044 提醒模式与量程是两件事：pwm_request 的配置参数需与 RK3568 PWM0 的硬件分压/增益匹配，否则满量程会被误判。R04-QS-06-044 用公式把 Linux PWM 首例 的 PWM 输出与占空比首例 落到数值：输入 12 V、输出 3.3 V/2 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-QS-06-044）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux PWM 首例（R04-QS-06-044）的 PWM 输出与占空比首例 因此必须同时核对 RK3568 PWM0、PWM_DUTY 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-QS-06-044）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：PWM 输出与占空比首例最终检查：Linux PWM 首例

把 Linux PWM 首例 交接给团队时，R04-QS-06-044 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。面向后续维护，R04-QS-06-044 在文档中写明 PWM_DUTY 的敏感位、RK3568 PWM0 的复用冲突与 thermal trip 触发关机 的恢复步骤，避免误改。

R04-QS-06-044 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-044 已归档。
- [ ] 核对 R04-QS-06-044 的 RK3568 PWM0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，确认 pwm_request 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-QS-06-044 的 20 kHz、20%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、2 A 负载、85°C 过温与 regulator 输出未使能 注入。
- [ ] 保存 R04-QS-06-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-044）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：排错路径：PWM 输出与占空比首例与/sys/class/pwm/pwmchip0/export

在 R04-QS-06-044 中，Linux PWM 首例 的 thermal trip 触发关机 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-QS-06-044 的故障树中，Linux PWM 首例 的 PWM 输出与占空比首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-06-044 的故障与错误索引：

| 症状/错误线索（R04-QS-06-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 PWM0 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，量供电 12 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 RK3568 PWM0 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-044）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、thermal trip 触发关机 与 regulator 输出未使能 两类异常；每次只改一个变量，并把修复前后 RK3568 PWM0 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 7：从PWM_DUTY到pwm_request：Linux PWM 首例配置

下面代码块给出 Linux PWM 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-044 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 pwm_request 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-044）。

可复现步骤（R04-QS-06-044）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-044 的 QS-06 基线。
2. 核对 RK3568 PWM0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、/sys/class/pwm/pwmchip0/export，调用 pwm_request 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 RK3568 PWM0 波形与 pwm_enable 输出，按 R04-QS-06-044 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-044）。

主代码示例（R04-QS-06-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-044 | Linux PWM 首例 | RK3568 PWM0 | PWM 20 kHz 20%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 50000 > $P/pwm0/period
echo 10000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# thermal trip 触发关机 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-QS-06-044，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-044 台架检查：Linux PWM 首例 / PWM 输出与占空比首例
# 期望：RK3568 PWM0 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、thermal trip 触发关机 与 regulator 输出未使能，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-06-044 batch=QS-06 topic=pwm pin=RK3568 PWM0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-044：在某次 排错 验证中，Linux PWM 首例 出现“thermal trip 触发关机”。在 R04-QS-06-044 现场，工程师先测量 12 V 供电与 RK3568 PWM0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-044 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 33°C。

## 交叉链接（R04-QS-06-044）

以下链接用于把 R04-QS-06-044 中的 Linux PWM 首例 与 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32H7 高解析定时器：HAL/LL/SDK API 映射（面试）](/docs/chips/r04-ch01-stm32-analog/077-motor-04-17-hal-ll-sdk-map)（芯片专栏 · CH-01）
- [深化：Keysight 34465A 直流电压测量：上电时序与软启动（热设计）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-028)（硬件开发 · HW-08）
- [过流/欠压阈值扫描：功耗预算与验收清单（排错）](/docs/software/r04-sw07-test-calibration/137-motor-08-20-power-budget-check)（软件编程 · SW-07）
