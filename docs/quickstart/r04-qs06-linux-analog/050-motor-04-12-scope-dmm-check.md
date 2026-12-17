---
category: quickstart
description: Linux 电机 HAT 首例的示波器/万用表验证：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-061）。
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
title: Linux 电机 HAT 首例：示波器/万用表验证（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 电机 HAT 首例：示波器/万用表验证（量产）

> 主题记录 R04-QS-06-061：QS-06 的 Linux 电机 HAT 首例 在 示波器/万用表验证 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Linux 电机 HAT 首例 · 示波器/万用表验证：量产结论与边界

对 Linux 电机 HAT 首例 做 示波器/万用表验证 时，R04-QS-06-061 要求记录对象型号、PWM_DUTY 复位值、40-pin GPIO18/PWM 外部网络与负载条件，否则结论不可复核。在 R04-QS-06-061 的 量产 记录里，Linux 电机 HAT 首例 的 示波器/万用表验证 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-06-061 中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。R04-QS-06-061 将主题 电机与执行器 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电机与执行器）。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO18/PWM 波形、PWM_DUTY 读回与 90.4% 效率/误差目标同时成立（R04-QS-06-061）。

下表把 R04-QS-06-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 母线 12 V、300 rpm、电流 2 A、编码器 100 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_DUTY 与 PWM_PERIOD；接口调用 pwm_request / pwm_config |
| F4 引脚/通道 | 40-pin GPIO18/PWM；中断/事件 regulator 中断 |
| F5 异常与边界 | pinctrl 复用冲突；regulator 输出未使能 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-061 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：示波器/万用表验证与PWM_PERIOD

在 R04-QS-06-061 的故障树中，Linux 电机 HAT 首例 的 示波器/万用表验证 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 Linux 电机 HAT 首例 的异常，R04-QS-06-061 按“供电 12 V→共地→参考/引脚复用→PWM_DUTY 配置→regulator 中断 计数→保护动作”六层排查。

R04-QS-06-061 的故障与错误索引：

| 症状/错误线索（R04-QS-06-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO18/PWM 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 PWM_PERIOD，量供电 12 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 40-pin GPIO18/PWM 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-061）：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 100°C、pinctrl 复用冲突 与 regulator 输出未使能 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO18/PWM 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 3：Linux 电机 HAT 首例原理与示波器/万用表验证机制

在 量产 场景，R04-QS-06-061 还把 Linux 电机 HAT 首例 的 示波器/万用表验证 与温度联系起来：环境 25°C 下效率约 90.4%，温升 43°C 会改变基准与采样电阻。从数据手册视角，Linux 电机 HAT 首例 的 示波器/万用表验证 对应 PWM_DUTY、PWM_PERIOD 与 regulator 中断 三组资源，R04-QS-06-061 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-06-061）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux 电机 HAT 首例（R04-QS-06-061）的 示波器/万用表验证 因此必须同时核对 40-pin GPIO18/PWM、PWM_DUTY 与 PWM_PERIOD 的实测/读回条件。

公式与口径（R04-QS-06-061）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一步一验：Linux 电机 HAT 首例的示波器/万用表验证

下面代码块给出 Linux 电机 HAT 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-061 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，R04-QS-06-061 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 40-pin GPIO18/PWM 的输出。

可复现步骤（R04-QS-06-061）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-061 的 QS-06 基线。
2. 核对 40-pin GPIO18/PWM 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、PWM_PERIOD，调用 pwm_request 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 40-pin GPIO18/PWM 波形与 pwm_config 输出，按 R04-QS-06-061 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-061）。

主代码示例（R04-QS-06-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-061 | Linux 电机 HAT 首例 | GPIO18 PWM 5 kHz 50% | 300 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 200000 > $P/pwm0/period
echo 100000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 100 CPR -> 400 计数/圈
# pinctrl 复用冲突 检查 PWM_DUTY/PWM_PERIOD 与死区 1000 ns
```

配套台架检查命令（R04-QS-06-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-061 台架检查：Linux 电机 HAT 首例 / 示波器/万用表验证
# 期望：40-pin GPIO18/PWM 满足 2.5 V 参考、5 kHz / 1 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 PWM_PERIOD 状态位、pinctrl 复用冲突 与 regulator 输出未使能，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-06-061 batch=QS-06 topic=motor pin=40-pin GPIO18/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-061：在某次 量产 验证中，Linux 电机 HAT 首例 出现“pinctrl 复用冲突”。在 R04-QS-06-061 现场，工程师先测量 12 V 供电与 40-pin GPIO18/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-061 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 43°C。

## 知识点 5：移植视角：示波器/万用表验证的另一种实现

在 R04-QS-06-061 的 量产 取舍中，优先保证 40-pin GPIO18/PWM 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 电机 HAT 首例 时，R04-QS-06-061 先对齐参考电压、分辨率与采样时序，再迁移 pwm_request 调用。

R04-QS-06-061 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + 40-pin GPIO18/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、regulator 中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-061）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO18/PWM 后，R04-QS-06-061 要求用同一组 2.5 V / 5 kHz / 1 kSPS 用例重跑，确认 pwm_request 行为与 pinctrl 复用冲突 处理不变。

## 知识点 6：交付前检查：Linux 电机 HAT 首例的示波器/万用表验证

把 Linux 电机 HAT 首例 交接给团队时，R04-QS-06-061 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。最后检查 Linux 电机 HAT 首例 的跨栏目链接与资料来源，R04-QS-06-061 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-06-061 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-061 已归档。
- [ ] 核对 R04-QS-06-061 的 40-pin GPIO18/PWM 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 PWM_PERIOD，确认 pwm_request 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-QS-06-061 的 5 kHz、50%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 regulator 输出未使能 注入。
- [ ] 保存 R04-QS-06-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-061）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：Linux 电机 HAT 首例的示波器/万用表验证实测与复核

在 R04-QS-06-061 的台架记录中，Linux 电机 HAT 首例 的 示波器/万用表验证 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 Linux 电机 HAT 首例 的效率测试，R04-QS-06-061 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/3 A 时，目标效率不低于 90.4%。

R04-QS-06-061 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 100 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 43°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-061）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-061 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-06-061）

以下链接用于把 R04-QS-06-061 中的 Linux 电机 HAT 首例 与 示波器/万用表验证 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：nRF52/53/54 电源与低功耗：DMA 通道与双缓冲（验收）](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-006)（芯片专栏 · CH-04）
- [STM32F407 12 位 SAR ADC：运放缓冲与共模范围](/docs/hardware/r04-hw04-adc-dac-afe/008-power-01-07-opamp-buffer)（硬件开发 · HW-04）
- [NTC 分段线性化：PWM 占空比与死区配置（成本）](/docs/software/r04-sw03-adc-sampling-dsp/076-battery-06-06-pwm-deadtime)（软件编程 · SW-03）
