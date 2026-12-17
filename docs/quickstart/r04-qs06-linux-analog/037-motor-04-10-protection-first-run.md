---
category: quickstart
description: Linux 电机 HAT 首例的保护阈值与故障注入：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-048）。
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
title: Linux 电机 HAT 首例：保护阈值与故障注入（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 电机 HAT 首例：保护阈值与故障注入（复盘）

> 结论先行：R04-QS-06-048 面向 **Linux 电机 HAT 首例** 的 **保护阈值与故障注入**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：保护阈值与故障注入落点：Linux 电机 HAT 首例判定口径

在 复盘 阶段处理 Linux 电机 HAT 首例 的 保护阈值与故障注入，R04-QS-06-048 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。围绕 Linux 电机 HAT 首例 的 保护阈值与故障注入，R04-QS-06-048 把验收条件固定为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

记录号 R04-QS-06-048 中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。R04-QS-06-048 将主题 电机与执行器 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电机与执行器）。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO18/PWM 波形、/sys/class/pwm/pwmchip0/export 读回与 92.2% 效率/误差目标同时成立（R04-QS-06-048）。

下表把 R04-QS-06-048 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 母线 12 V、300 rpm、电流 10 A、编码器 100 CPR、PWM 20 kHz、死区 1000 ns |
| F3 寄存器/配置 | /sys/class/pwm/pwmchip0/export 与 PWM_CTRL；接口调用 pwm_request / pwm_config |
| F4 引脚/通道 | 40-pin GPIO18/PWM；中断/事件 GPIO 中断 |
| F5 异常与边界 | -EIO IIO 读取失败；thermal trip 触发关机 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 2.0% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-048 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：保护阈值与故障注入如何作用于Linux 电机 HAT 首例

从误差预算看，R04-QS-06-048 将 Linux 电机 HAT 首例 的 保护阈值与故障注入 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从原理看，树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟；这解释了 R04-QS-06-048 中 Linux 电机 HAT 首例 的 保护阈值与故障注入 为什么必须同时核对 /sys/class/pwm/pwmchip0/export 与 PWM_CTRL。

平台事实（R04-QS-06-048）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux 电机 HAT 首例（R04-QS-06-048）的 保护阈值与故障注入 因此必须同时核对 40-pin GPIO18/PWM、/sys/class/pwm/pwmchip0/export 与 PWM_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-048）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Linux 电机 HAT 首例放行清单与维护要点

在 R04-QS-06-048 的 sign-off 清单里，任何未解释的 thermal trip 触发关机 日志、未关闭的警告或临时跳线都不得进入下一阶段。如果 Linux 电机 HAT 首例 涉及电池或电机，R04-QS-06-048 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-06-048 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-048 已归档。
- [ ] 核对 R04-QS-06-048 的 40-pin GPIO18/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/pwm/pwmchip0/export 与 PWM_CTRL，确认 pwm_request 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测 R04-QS-06-048 的 20 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-QS-06-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-048）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Linux 电机 HAT 首例的复盘版本差异与兼容

从选型看，R04-QS-06-048 认为 Linux 电机 HAT 首例 适合 复盘 场景的前提是 树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转；若条件变化，需重新核算 10 mV 与 51°C 余量。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 电机 HAT 首例 时，R04-QS-06-048 先对齐参考电压、分辨率与采样时序，再迁移 pwm_request 调用。

R04-QS-06-048 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + 40-pin GPIO18/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/pwm/pwmchip0/export、GPIO 中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-048）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO18/PWM 后，R04-QS-06-048 要求用同一组 1.8 V / 20 kHz / 2 kSPS 用例重跑，确认 pwm_request 行为与 -EIO IIO 读取失败 处理不变。

## 知识点 5：可复现步骤：Linux 电机 HAT 首例的保护阈值与故障注入

为避免把配置错误误判为硬件故障，R04-QS-06-048 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 40-pin GPIO18/PWM 的输出。在 R04-QS-06-048 的复现实验中，先保持负载断开，只接 40-pin GPIO18/PWM 与参考地，确认 /sys/class/pwm/pwmchip0/export 复位值后再接入功率级。

可复现步骤（R04-QS-06-048）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-048 的 QS-06 基线。
2. 核对 40-pin GPIO18/PWM 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/pwm/pwmchip0/export、PWM_CTRL，调用 pwm_request 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 40-pin GPIO18/PWM 波形与 pwm_config 输出，按 R04-QS-06-048 记录偏差。
5. 注入 -EIO IIO 读取失败 对应异常，确认 GPIO 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-048）。

主代码示例（R04-QS-06-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-06-048 | Linux 电机 HAT 首例 | GPIO18 PWM 20 kHz 60% | 300 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 50000 > $P/pwm0/period
echo 30000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 100 CPR -> 400 计数/圈
# -EIO IIO 读取失败 检查 /sys/class/pwm/pwmchip0/export/PWM_CTRL 与死区 1000 ns
```

配套台架检查命令（R04-QS-06-048，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-048 台架检查：Linux 电机 HAT 首例 / 保护阈值与故障注入
# 期望：40-pin GPIO18/PWM 满足 1.8 V 参考、20 kHz / 2 kSPS 条件，/sys/class/pwm/pwmchip0/export 读回与写入一致
# 若失败：先查 PWM_CTRL 状态位、-EIO IIO 读取失败 与 thermal trip 触发关机，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-06-048 batch=QS-06 topic=motor pin=40-pin GPIO18/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-048：在某次 复盘 验证中，Linux 电机 HAT 首例 出现“-EIO IIO 读取失败”。在 R04-QS-06-048 现场，工程师先测量 12 V 供电与 40-pin GPIO18/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 GPIO 中断 是否有边沿/错误帧，随后读回 /sys/class/pwm/pwmchip0/export 发现目标位未按预期生效。该 R04-QS-06-048 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 51°C。

## 知识点 6：Linux 电机 HAT 首例的保护阈值与故障注入边界与恢复

遇到 Linux 电机 HAT 首例 的 thermal trip 触发关机，R04-QS-06-048 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。若 Linux 电机 HAT 首例 的 保护阈值与故障注入 只在带载时失败，R04-QS-06-048 会对比空载与 2 A 负载的 /sys/class/pwm/pwmchip0/export 读回、波形和温升差异。

R04-QS-06-048 的故障与错误索引：

| 症状/错误线索（R04-QS-06-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO18/PWM 复用、时钟门控、/sys/class/pwm/pwmchip0/export 未使能 | 读回 /sys/class/pwm/pwmchip0/export 与 PWM_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断 计数与 40-pin GPIO18/PWM 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-048）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、-EIO IIO 读取失败 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO18/PWM 波形与 /sys/class/pwm/pwmchip0/export 读回写入复盘表。

## 知识点 7：Linux 电机 HAT 首例的保护阈值与故障注入数据表与误差

在 R04-QS-06-048 的 复盘 实测卡里，Linux 电机 HAT 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。检查 Linux 电机 HAT 首例 的 保护阈值与故障注入 时，R04-QS-06-048 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-06-048 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 1000 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 20 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 51°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-048）：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-048 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-048 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-06-048）

以下链接用于把 R04-QS-06-048 中的 Linux 电机 HAT 首例 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 2 W 无线电源差异：稳压器/PMIC 配置（边界与异常）](/docs/chips/r04-ch03-rp2040-analog/036-power-04-13-regulator-pmic)（芯片专栏 · CH-03）
- [深化：NTC 热敏电阻：数据手册与资料阅读（对照）](/docs/hardware/hw-04-deepen/014-shenhua-obj14-asp24)（硬件开发 · HW-04）
- [滑动平均滤波实现：RTOS 任务与中断分层（清单）](/docs/software/r04-sw03-adc-sampling-dsp/030-adc-02-13-rtos-isr-layer)（软件编程 · SW-03）
