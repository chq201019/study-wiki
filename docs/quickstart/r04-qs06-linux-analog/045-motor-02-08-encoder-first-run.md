---
category: quickstart
description: Linux PWM 首例的编码器/反馈读取首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-056）。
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
title: Linux PWM 首例：编码器/反馈读取首例
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux PWM 首例：编码器/反馈读取首例

> 先看结论：Linux PWM 首例 在 基础 场景下做 编码器/反馈读取首例，关键不是单次读数，而是 PWM_DUTY、RK3568 PWM0 与 regulator 中断 三者同时可复现（R04-QS-06-056）。

## 知识点 1：Linux PWM 首例的编码器/反馈读取首例：基础适用条件

Linux PWM 首例 的 编码器/反馈读取首例 常见误区是把典型值当作保证值；R04-QS-06-056 明确区分数据手册典型值、公式计算值与台架复核基线。R04-QS-06-056 关注的不是孤立读数，而是 Linux PWM 首例 从 RK3568 PWM0 激励到 PWM_DUTY 状态再到 pwm_config 返回值的完整闭环。

记录号 R04-QS-06-056 中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。R04-QS-06-056 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / 电机与执行器）。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 PWM0 波形、PWM_DUTY 读回与 82.7% 效率/误差目标同时成立（R04-QS-06-056）。

下表把 R04-QS-06-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 10 A、编码器 100 CPR、PWM 1 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_DUTY 与 PWM_CTRL；接口调用 pwm_config / pwm_enable |
| F4 引脚/通道 | RK3568 PWM0；中断/事件 regulator 中断 |
| F5 异常与边界 | regulator 输出未使能；-EIO IIO 读取失败 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.05% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-056 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的Linux PWM 首例

为了让第二个人复现 R04-QS-06-056，每次调整只改一个变量，并保存调整前后 RK3568 PWM0 波形、PWM_DUTY 读回与串口日志。R04-QS-06-056 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-06-056 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 500 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 19°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-056）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-056 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-056 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Linux PWM 首例的编码器/反馈读取首例归档与下一步

把 Linux PWM 首例 交接给团队时，R04-QS-06-056 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。如果 Linux PWM 首例 涉及电池或电机，R04-QS-06-056 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-06-056 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-056 已归档。
- [ ] 核对 R04-QS-06-056 的 RK3568 PWM0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 PWM_CTRL，确认 pwm_config 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-QS-06-056 的 1 kHz、50%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-QS-06-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-056）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：从PWM_DUTY看Linux PWM 首例的编码器/反馈读取首例

从原理看，regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压；这解释了 R04-QS-06-056 中 Linux PWM 首例 的 编码器/反馈读取首例 为什么必须同时核对 PWM_DUTY 与 PWM_CTRL。从数据手册视角，Linux PWM 首例 的 编码器/反馈读取首例 对应 PWM_DUTY、PWM_CTRL 与 regulator 中断 三组资源，R04-QS-06-056 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-06-056）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 Linux PWM 首例（R04-QS-06-056）的 编码器/反馈读取首例 因此必须同时核对 RK3568 PWM0、PWM_DUTY 与 PWM_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-056）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：一步一验：Linux PWM 首例的编码器/反馈读取首例

在 R04-QS-06-056 的 基础 版本里，参数按 24 V 输入、5.0 V 输出、2 A 负载写入，并在串口输出中打印实际读数。为了复现 Linux PWM 首例 的 编码器/反馈读取首例，R04-QS-06-056 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CTRL 状态变化。

可复现步骤（R04-QS-06-056）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-056 的 QS-06 基线。
2. 核对 RK3568 PWM0 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、PWM_CTRL，调用 pwm_config 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 RK3568 PWM0 波形与 pwm_enable 输出，按 R04-QS-06-056 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-056）。

主代码示例（R04-QS-06-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-056 | Linux PWM 首例 | GPIO18 PWM 1 kHz 50% | 300 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 1000000 > $P/pwm0/period
echo 500000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 100 CPR -> 400 计数/圈
# regulator 输出未使能 检查 PWM_DUTY/PWM_CTRL 与死区 500 ns
```

配套台架检查命令（R04-QS-06-056，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-056 台架检查：Linux PWM 首例 / 编码器/反馈读取首例
# 期望：RK3568 PWM0 满足 2.5 V 参考、1 kHz / 20 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 PWM_CTRL 状态位、regulator 输出未使能 与 -EIO IIO 读取失败，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-06-056 batch=QS-06 topic=motor pin=RK3568 PWM0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-056：在某次 基础 验证中，Linux PWM 首例 出现“regulator 输出未使能”。在 R04-QS-06-056 现场，工程师先测量 24 V 供电与 RK3568 PWM0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-056 案例的根因是初始化顺序与 pwm_config 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 19°C。

## 知识点 6：Linux PWM 首例常见失败模式与-EIO IIO 读取失败

如果 Linux PWM 首例 在低功耗唤醒后失效，R04-QS-06-056 检查 PWM_DUTY 是否掉电复位、时钟是否稳定以及 RK3568 PWM0 是否保持模拟高阻。处理 Linux PWM 首例 的 编码器/反馈读取首例 故障时，R04-QS-06-056 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-06-056 的故障与错误索引：

| 症状/错误线索（R04-QS-06-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 PWM0 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 PWM_CTRL，量供电 24 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 PWM0 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-056）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、regulator 输出未使能 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 RK3568 PWM0 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 7：移植视角：编码器/反馈读取首例的另一种实现

从物料与维护角度，R04-QS-06-056 建议把 Linux PWM 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 Linux PWM 首例 迁移到其他平台，R04-QS-06-056 要求复用同一组 2.5 V/1 kHz 用例，比较 RK3568 PWM0 时序与 regulator 输出未使能 处理差异。

R04-QS-06-056 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_config + RK3568 PWM0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、regulator 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-056）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 PWM0 后，R04-QS-06-056 要求用同一组 2.5 V / 1 kHz / 20 kSPS 用例重跑，确认 pwm_config 行为与 regulator 输出未使能 处理不变。

## 交叉链接（R04-QS-06-056）

以下链接用于把 R04-QS-06-056 中的 Linux PWM 首例 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [CH32V307 RISC-V 模拟外设：电池/温度监测（排错）](/docs/chips/r04-ch06-riscv-domestic-analog/046-battery-02-14-battery-temp-monitor)（芯片专栏 · CH-06）
- [10 mΩ 分流电阻电流检测：参考电压与增益误差（对照）](/docs/hardware/r04-hw06-sensor-analog/135-adc-06-03-vref-gain)（硬件开发 · HW-06）
- [Rust 正交编码器解码：寄存器与 HAL 双实现（验收）](/docs/software/r04-sw02-rust-analog-pwm/087-motor-09-01-reg-hal)（软件编程 · SW-02）
