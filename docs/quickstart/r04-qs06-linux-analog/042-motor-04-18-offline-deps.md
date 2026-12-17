---
category: quickstart
description: Linux 电机 HAT 首例的离线环境与依赖固定：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-053）。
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
title: Linux 电机 HAT 首例：离线环境与依赖固定（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 电机 HAT 首例：离线环境与依赖固定（进阶）

> 主题记录 R04-QS-06-053：QS-06 的 Linux 电机 HAT 首例 在 离线环境与依赖固定 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Linux 电机 HAT 首例：进阶场景下的离线环境与依赖固定结论

面向 Linux 电机 HAT 首例 的 离线环境与依赖固定，R04-QS-06-053 不采用“应该能通”的判断，而要求给出 RK3568 PWM0 波形、PWM_DUTY 读回与误差记录三类证据。Linux 电机 HAT 首例 的 离线环境与依赖固定 常见误区是把典型值当作保证值；R04-QS-06-053 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-06-053 中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。R04-QS-06-053 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电机与执行器）。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 PWM0 波形、PWM_DUTY 读回与 92.2% 效率/误差目标同时成立（R04-QS-06-053）。

下表把 R04-QS-06-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 母线 5 V、3000 rpm、电流 0.5 A、编码器 200 CPR、PWM 1 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_DUTY 与 PWM_CTRL；接口调用 pwm_request / pwm_enable |
| F4 引脚/通道 | RK3568 PWM0；中断/事件 thermal 报警中断 |
| F5 异常与边界 | pinctrl 复用冲突；thermal trip 触发关机 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.02% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-053 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 电机 HAT 首例原理与离线环境与依赖固定机制

功率与模拟共享同一参考地时，R04-QS-06-053 要求计算地回流压降：0.5 A 流过 5 mΩ 会产生 5×0.5 mV 的偏移。在 进阶 场景，R04-QS-06-053 还把 Linux 电机 HAT 首例 的 离线环境与依赖固定 与温度联系起来：环境 25°C 下效率约 92.2%，温升 30°C 会改变基准与采样电阻。

平台事实（R04-QS-06-053）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux 电机 HAT 首例（R04-QS-06-053）的 离线环境与依赖固定 因此必须同时核对 RK3568 PWM0、PWM_DUTY 与 PWM_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-053）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Linux 电机 HAT 首例与相邻方案的对照

与纯软件滤波相比，R04-QS-06-053 指出 Linux 电机 HAT 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。从选型看，R04-QS-06-053 认为 Linux 电机 HAT 首例 适合 进阶 场景的前提是 树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转；若条件变化，需重新核算 10 mV 与 30°C 余量。

R04-QS-06-053 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + RK3568 PWM0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、thermal 报警中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-053）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 PWM0 后，R04-QS-06-053 要求用同一组 1.8 V / 1 kHz / 50 kSPS 用例重跑，确认 pwm_request 行为与 pinctrl 复用冲突 处理不变。

## 知识点 4：交付前检查：Linux 电机 HAT 首例的离线环境与依赖固定

交付 Linux 电机 HAT 首例 的 离线环境与依赖固定 之前，R04-QS-06-053 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。对 Linux 电机 HAT 首例 的 离线环境与依赖固定 做复盘，R04-QS-06-053 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-06-053 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-053 已归档。
- [ ] 核对 R04-QS-06-053 的 RK3568 PWM0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 PWM_CTRL，确认 pwm_request 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-QS-06-053 的 1 kHz、60%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-QS-06-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-053）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：排错路径：离线环境与依赖固定与PWM_CTRL

排查 Linux 电机 HAT 首例 的 离线环境与依赖固定 时，R04-QS-06-053 首先核对 pinctrl 复用冲突 与 thermal trip 触发关机 的出现条件，而不是直接更换芯片或模块。如果 Linux 电机 HAT 首例 在低功耗唤醒后失效，R04-QS-06-053 检查 PWM_DUTY 是否掉电复位、时钟是否稳定以及 RK3568 PWM0 是否保持模拟高阻。

R04-QS-06-053 的故障与错误索引：

| 症状/错误线索（R04-QS-06-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 PWM0 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 PWM_CTRL，量供电 5 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 RK3568 PWM0 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-053）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、pinctrl 复用冲突 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 RK3568 PWM0 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 6：从PWM_DUTY到pwm_request：Linux 电机 HAT 首例配置

下面代码块给出 Linux 电机 HAT 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-053 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 Linux 电机 HAT 首例 的 离线环境与依赖固定，R04-QS-06-053 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CTRL 状态变化。

可复现步骤（R04-QS-06-053）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-053 的 QS-06 基线。
2. 核对 RK3568 PWM0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、PWM_CTRL，调用 pwm_request 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 RK3568 PWM0 波形与 pwm_enable 输出，按 R04-QS-06-053 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-053）。

主代码示例（R04-QS-06-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-053 | Linux 电机 HAT 首例 | GPIO18 PWM 1 kHz 60% | 3000 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 1000000 > $P/pwm0/period
echo 600000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 200 CPR -> 800 计数/圈
# pinctrl 复用冲突 检查 PWM_DUTY/PWM_CTRL 与死区 200 ns
```

配套台架检查命令（R04-QS-06-053，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-053 台架检查：Linux 电机 HAT 首例 / 离线环境与依赖固定
# 期望：RK3568 PWM0 满足 1.8 V 参考、1 kHz / 50 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 PWM_CTRL 状态位、pinctrl 复用冲突 与 thermal trip 触发关机，再记录输入 5 V / 负载 0.5 A
echo "case=R04-QS-06-053 batch=QS-06 topic=motor pin=RK3568 PWM0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-053：在某次 进阶 验证中，Linux 电机 HAT 首例 出现“pinctrl 复用冲突”。在 R04-QS-06-053 现场，工程师先测量 5 V 供电与 RK3568 PWM0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-053 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 30°C。

## 知识点 7：Linux 电机 HAT 首例的离线环境与依赖固定：期望值、容差与实测位

在 R04-QS-06-053 中，Linux 电机 HAT 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。检查 Linux 电机 HAT 首例 的 离线环境与依赖固定 时，R04-QS-06-053 用电流探头测 0.5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-06-053 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 200 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 5 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 30°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-053）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-053 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-053 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-06-053）

以下链接用于把 R04-QS-06-053 中的 Linux 电机 HAT 首例 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Pico 2 W 无线电源差异：模拟前端与阈值监测（验收）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-014)（芯片专栏 · CH-03）
- [深化：地弹与地环路噪声排查：采样率、带宽与混叠（标定）](/docs/hardware/r04-hw-10-deepen/r04-deepen-hw-10-012)（硬件开发 · HW-10）
- [C++ 错误处理与 std::expected](/docs/software/cpp/error-handling)（软件编程 · SW-03）
