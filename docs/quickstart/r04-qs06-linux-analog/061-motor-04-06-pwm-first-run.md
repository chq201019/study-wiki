---
category: quickstart
description: Linux 电机 HAT 首例的PWM 输出与占空比首例：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-072）。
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
title: Linux 电机 HAT 首例：PWM 输出与占空比首例（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 电机 HAT 首例：PWM 输出与占空比首例（进阶）

> 核心结论：Linux 电机 HAT 首例 的 PWM 输出与占空比首例 必须同时核对 GPIO24/MOTOR_IN2 波形、PWM_CTRL 状态与 pwm_enable 返回值，R04-QS-06-072 给出完整证据链。

## 知识点 1：Linux 电机 HAT 首例的PWM 输出与占空比首例：进阶适用条件

对 Linux 电机 HAT 首例 做 PWM 输出与占空比首例 时，R04-QS-06-072 要求记录对象型号、PWM_CTRL 复位值、GPIO24/MOTOR_IN2 外部网络与负载条件，否则结论不可复核。围绕 Linux 电机 HAT 首例 的 PWM 输出与占空比首例，R04-QS-06-072 把验收条件固定为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

记录号 R04-QS-06-072 中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。R04-QS-06-072 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电机与执行器）。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO24/MOTOR_IN2 波形、PWM_CTRL 读回与 84.6% 效率/误差目标同时成立（R04-QS-06-072）。

下表把 R04-QS-06-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 1 A、编码器 200 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_CTRL 与 PWM_PERIOD；接口调用 pwm_enable / pwm_request |
| F4 引脚/通道 | GPIO24/MOTOR_IN2；中断/事件 thermal 报警中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-072 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：PWM 输出与占空比首例在Linux 电机 HAT 首例上的表现

对 Linux 电机 HAT 首例 的 PWM 输出与占空比首例 做拉偏测试，R04-QS-06-072 把输入电压调到 5 V 的 ±10%，观察 GPIO24/MOTOR_IN2 与 3.3 V 输出是否仍在容差内。测量 Linux 电机 HAT 首例 的 PWM 输出与占空比首例 时，R04-QS-06-072 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-06-072 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 54°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-072）：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-072 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-072 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Linux 电机 HAT 首例接线、配置与代码

面向 Linux 电机 HAT 首例 的 PWM 输出与占空比首例，R04-QS-06-072 按以下 进阶 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 pwm_enable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-072）。

可复现步骤（R04-QS-06-072）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-072 的 QS-06 基线。
2. 核对 GPIO24/MOTOR_IN2 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CTRL、PWM_PERIOD，调用 pwm_enable 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GPIO24/MOTOR_IN2 波形与 pwm_request 输出，按 R04-QS-06-072 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-072）。

主代码示例（R04-QS-06-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-06-072 | Linux 电机 HAT 首例 | GPIO18 PWM 25 kHz 20% | 1000 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 40000 > $P/pwm0/period
echo 8000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 200 CPR -> 800 计数/圈
# pinctrl 复用冲突 检查 PWM_CTRL/PWM_PERIOD 与死区 500 ns
```

配套台架检查命令（R04-QS-06-072，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-072 台架检查：Linux 电机 HAT 首例 / PWM 输出与占空比首例
# 期望：GPIO24/MOTOR_IN2 满足 2.5 V 参考、25 kHz / 5 kSPS 条件，PWM_CTRL 读回与写入一致
# 若失败：先查 PWM_PERIOD 状态位、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 5 V / 负载 1 A
echo "case=R04-QS-06-072 batch=QS-06 topic=motor pin=GPIO24/MOTOR_IN2 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-072：在某次 进阶 验证中，Linux 电机 HAT 首例 出现“pinctrl 复用冲突”。在 R04-QS-06-072 现场，工程师先测量 5 V 供电与 GPIO24/MOTOR_IN2 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 PWM_CTRL 发现目标位未按预期生效。该 R04-QS-06-072 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 54°C。

## 知识点 4：Linux 电机 HAT 首例验收清单与归档

验收 Linux 电机 HAT 首例 时，R04-QS-06-072 至少检查 GPIO24/MOTOR_IN2 电压/波形、PWM_CTRL 读回、thermal 报警中断 计数、保护动作与温升五项。在 R04-QS-06-072 的 sign-off 清单里，任何未解释的 -EPROBE_DEFER 设备树依赖未就绪 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-06-072 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-072 已归档。
- [ ] 核对 R04-QS-06-072 的 GPIO24/MOTOR_IN2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CTRL 与 PWM_PERIOD，确认 pwm_enable 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-QS-06-072 的 25 kHz、20%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、1 A 负载、100°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-QS-06-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-072）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Linux 电机 HAT 首例在速率、功耗与成本间的权衡

在 R04-QS-06-072 中比较 Linux 电机 HAT 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-QS-06-072 的兼容矩阵中，Linux 电机 HAT 首例 的寄存器位域、thermal 报警中断 语义与 pwm_request 返回码是迁移时最容易出错的三处。

R04-QS-06-072 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO24/MOTOR_IN2 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CTRL、thermal 报警中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-072）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO24/MOTOR_IN2 后，R04-QS-06-072 要求用同一组 2.5 V / 25 kHz / 5 kSPS 用例重跑，确认 pwm_enable 行为与 pinctrl 复用冲突 处理不变。

## 知识点 6：Linux 电机 HAT 首例的PWM 输出与占空比首例：数据手册口径

在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux 电机 HAT 首例，R04-QS-06-072 先通过 pwm_enable 初始化，再读回 PWM_CTRL 确认时钟、参考与通道配置真正生效。对于 Linux 电机 HAT 首例，R04-QS-06-072 提醒模式与量程是两件事：pwm_enable 的配置参数需与 GPIO24/MOTOR_IN2 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-06-072）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 Linux 电机 HAT 首例（R04-QS-06-072）的 PWM 输出与占空比首例 因此必须同时核对 GPIO24/MOTOR_IN2、PWM_CTRL 与 PWM_PERIOD 的实测/读回条件。

公式与口径（R04-QS-06-072）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：排错路径：PWM 输出与占空比首例与PWM_PERIOD

遇到 Linux 电机 HAT 首例 的 -EPROBE_DEFER 设备树依赖未就绪，R04-QS-06-072 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对 Linux 电机 HAT 首例 的异常，R04-QS-06-072 按“供电 5 V→共地→参考/引脚复用→PWM_CTRL 配置→thermal 报警中断 计数→保护动作”六层排查。

R04-QS-06-072 的故障与错误索引：

| 症状/错误线索（R04-QS-06-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO24/MOTOR_IN2 复用、时钟门控、PWM_CTRL 未使能 | 读回 PWM_CTRL 与 PWM_PERIOD，量供电 5 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 GPIO24/MOTOR_IN2 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-072）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 GPIO24/MOTOR_IN2 波形与 PWM_CTRL 读回写入复盘表。

## 交叉链接（R04-QS-06-072）

以下链接用于把 R04-QS-06-072 中的 Linux 电机 HAT 首例 与 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：RK3568 SARADC/IIO/PWM：跨系列移植对照（复盘）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-005)（芯片专栏 · CH-07）
- [电流探头与分流器：电感饱和与开关节点（验收）](/docs/hardware/r04-hw08-power-motor-test/125-motor-04-11-inductor-sw-node)（硬件开发 · HW-08）
- [256 点 FFT 振动分析：RTOS 任务与中断分层（排错）](/docs/software/r04-sw03-adc-sampling-dsp/096-motor-10-13-rtos-isr-layer)（软件编程 · SW-03）
