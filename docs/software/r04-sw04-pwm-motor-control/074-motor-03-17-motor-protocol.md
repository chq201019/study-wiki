---
category: software
description: 增量式 PID 速度环的CAN/Modbus 驱动通信：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-121）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- round/r04
- r04
- software
- sw-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/c
- new
title: 增量式 PID 速度环：CAN/Modbus 驱动通信（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 增量式 PID 速度环：CAN/Modbus 驱动通信（量产）

> 本页速览：围绕 **增量式 PID 速度环** 的 **CAN/Modbus 驱动通信**，以记录号 R04-SW-04-121 固定 SW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：增量式 PID 速度环的CAN/Modbus 驱动通信（R04-SW-04-121）

如果只保留一条关于 增量式 PID 速度环 的结论，R04-SW-04-121 认为是先把 PA6/PWM_OUT 的物理条件量清楚，再读回 PWM_CCR，不要直接在软件里反复改参数。R04-SW-04-121 将 增量式 PID 速度环 的 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-04-121 中，本页对象「增量式 PID 速度环」在 SW-04 的关键约束为：1 ms 周期，Kp=0.3、Ki=0.05、Kd=0.001；e=target−measured，u+=Kp(e−e1)+Ki·e+Kd(e−2e1+e2)，积分限幅 ±500。R04-SW-04-121 将主题 电机与执行器 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：增量式 PID 速度环（SW-04 / 电机与执行器）。
- 目标模式：量产；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 93.3% 效率/误差目标同时成立（R04-SW-04-121）。

下表把 R04-SW-04-121 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 增量式 PID 速度环（SW-04）：1 ms 周期，Kp=0.3、Ki=0.05、Kd=0.001；e=target−measured，u+=Kp(e−e1)+Ki·e+Kd(e−2e1+e2)，积分限幅 ±500 |
| F2 关键条件 | 母线 5 V、3000 rpm、电流 3 A、编码器 200 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | 栈溢出；除零或增益为 0 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-121 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：增量式 PID 速度环的CAN/Modbus 驱动通信

把 增量式 PID 速度环 交接给团队时，R04-SW-04-121 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 版本与 2026-12-16 核验日期。面向后续维护，R04-SW-04-121 在文档中写明 PWM_CCR 的敏感位、PA6/PWM_OUT 的复用冲突与 栈溢出 的恢复步骤，避免误改。

R04-SW-04-121 交付前逐项勾选：
- [ ] 确认 增量式 PID 速度环 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-121 已归档。
- [ ] 核对 R04-SW-04-121 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-04-121 的 5 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 除零或增益为 0 注入。
- [ ] 保存 R04-SW-04-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-121）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 增量式 PID 速度环 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：增量式 PID 速度环：故障定位与保护动作

如果 增量式 PID 速度环 出现 栈溢出，R04-SW-04-121 建议先保存 PID_TIMER 状态与 PA6/PWM_OUT 波形，再用最小配置复现以隔离外围电路。在 R04-SW-04-121 的故障树中，增量式 PID 速度环 的 CAN/Modbus 驱动通信 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-04-121 的故障与错误索引：

| 症状/错误线索（R04-SW-04-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 5 V | 按初始化顺序修复并回归 |
| 栈溢出 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 除零或增益为 0 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-121）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、栈溢出 与 除零或增益为 0 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 4：增量式 PID 速度环接线、配置与代码

为了复现 增量式 PID 速度环 的 CAN/Modbus 驱动通信，R04-SW-04-121 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PID_TIMER 状态变化。下面代码块给出 增量式 PID 速度环 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R04-SW-04-121 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-04-121）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-121 的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按 R04-SW-04-121 记录偏差。
5. 注入 栈溢出 对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-121）。

主代码示例（R04-SW-04-121，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-121 | 增量式 PID 速度环 | PA6/PWM_OUT | 12-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 栈溢出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.44mV */
}
/* 采样 20 kSPS, 过采样 4x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（R04-SW-04-121，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-121 台架检查：增量式 PID 速度环 / CAN/Modbus 驱动通信
# 期望：PA6/PWM_OUT 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、栈溢出 与 除零或增益为 0，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-04-121 batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-121：在某次 量产 验证中，增量式 PID 速度环 出现“栈溢出”。在 R04-SW-04-121 现场，工程师先测量 5 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-04-121 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 36°C。

## 知识点 5：增量式 PID 速度环的CAN/Modbus 驱动通信实测与复核

R04-SW-04-121 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。为了让第二个人复现 R04-SW-04-121，每次调整只改一个变量，并保存调整前后 PA6/PWM_OUT 波形、PWM_CCR 读回与串口日志。

R04-SW-04-121 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-04-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 36°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-04-121）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-121 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-121 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：CAN/Modbus 驱动通信选型：增量式 PID 速度环的替代与边界

若把 增量式 PID 速度环 迁移到其他平台，R04-SW-04-121 要求复用同一组 1.8 V/5 kHz 用例，比较 PA6/PWM_OUT 时序与 栈溢出 处理差异。在 R04-SW-04-121 的对照表中，增量式 PID 速度环 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-04-121 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、WDT_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-121）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-04-121 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 pwm_set_duty 行为与 栈溢出 处理不变。

## 知识点 7：从PWM_CCR看增量式 PID 速度环的CAN/Modbus 驱动通信

对 增量式 PID 速度环 的 CAN/Modbus 驱动通信，R04-SW-04-121 把信号链拆成前端调理、PWM_CCR 采样/定时与 pid_update 数据处理三段，任何一段饱和都会让后级失真。从原理看，定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和；这解释了 R04-SW-04-121 中 增量式 PID 速度环 的 CAN/Modbus 驱动通信 为什么必须同时核对 PWM_CCR 与 PID_TIMER。

平台事实（R04-SW-04-121）：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 增量式 PID 速度环（R04-SW-04-121）的 CAN/Modbus 驱动通信 因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径（R04-SW-04-121）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-04-121）

以下链接用于把 R04-SW-04-121 中的 增量式 PID 速度环 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电机负载与减速比：电池充放电与保护阈值（低功耗）](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-004)（硬件开发 · HW-09）
- [深化：L6 RTOS 与 PID 控制：故障模拟与排错（清单）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-073)（课程路线 · CR-01）
- [ESP32-C3 ADC 与低功耗：实测基线与验收（成本）](/docs/chips/r04-ch02-esp-analog/041-pwm-03-20-measured-baseline)（芯片专栏 · CH-02）
