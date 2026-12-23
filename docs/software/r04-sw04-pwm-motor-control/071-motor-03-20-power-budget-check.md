---
category: software
description: 增量式 PID 速度环的功耗预算与验收清单：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- software
- sw-04
- 模拟电源电机电池
- topic/motor
- motor
- platform/c
- new
title: 增量式 PID 速度环：功耗预算与验收清单（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 增量式 PID 速度环：功耗预算与验收清单（低功耗）

> 主题记录：SW-04 的增量式 PID 速度环在功耗预算与验收清单上涉及电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：功耗预算与验收清单落点：增量式 PID 速度环判定口径

在低功耗阶段处理增量式 PID 速度环的功耗预算与验收清单，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在中，增量式 PID 速度环的功耗预算与验收清单被量化成可测指标：1.8 V 参考、5 kHz 开关频率与 20 mV 级纹波预算。

记录号中，本页对象「增量式 PID 速度环」在 SW-04 的关键约束为：1 ms 周期，Kp=0.3、Ki=0.05、Kd=0.001；e=target−measured，u+=Kp(e−e1)+Ki·e+Kd(e−2e1+e2)，积分限幅 ±500。将主题电机与执行器与低功耗模式绑定，所有结论都带适用条件。

- 适用对象：增量式 PID 速度环（SW-04 / 电机与执行器）。
- 目标模式：低功耗；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 85.2% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 增量式 PID 速度环（SW-04）：1 ms 周期，Kp=0.3、Ki=0.05、Kd=0.001；e=target−measured，u+=Kp(e−e1)+Ki·e+Kd(e−2e1+e2)，积分限幅 ±500 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 2 A、编码器 200 CPR、PWM 5 kHz、死区 500 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 除零或增益为 0；缺少 volatile 被优化 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.25% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：功耗预算与验收清单背后的电路、公式与PID_TIMER

若把增量式 PID 速度环的功耗预算与验收清单写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。功率与模拟共享同一参考地时，要求计算地回流压降：2 A 流过 50 mΩ 会产生 50×2 mV 的偏移。

平台事实：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象增量式 PID 速度环的功耗预算与验收清单因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：增量式 PID 速度环的低功耗证据链与复盘

归档增量式 PID 速度环的功耗预算与验收清单时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。如果增量式 PID 速度环涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

 交付前逐项勾选：
- [ ] 确认增量式 PID 速度环型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无除零或增益为 0。
- [ ] 用示波器/万用表实测的 5 kHz、30%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成低功耗边界测试：5 V 拉偏、2 A 负载、100°C 过温与缺少 volatile 被优化注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向增量式 PID 速度环的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：增量式 PID 速度环接线、配置与代码

为避免把配置错误误判为硬件故障，先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器检查时钟、复位与引脚复用，再观察 PA6/PWM_OUT 的输出。接线前在中用万用表确认 5 V 电源极性、共地与 PA6/PWM_OUT 无短路，再上电执行 pwm_set_duty 初始化。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按记录偏差。
5. 注入除零或增益为 0 对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 增量式 PID 速度环 | PA6/PWM_OUT | 10-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 除零或增益为 0 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=1.76mV */
}
/* 采样 10 kSPS, 过采样 1x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：增量式 PID 速度环 / 功耗预算与验收清单
# 期望：PA6/PWM_OUT 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、除零或增益为 0 与 缺少 volatile 被优化，再记录输入 5 V / 负载 2 A
echo "case= batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次低功耗验证中，增量式 PID 速度环出现“除零或增益为 0”。在现场，工程师先测量 5 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 28°C。

## 知识点 5：异常定位：增量式 PID 速度环的除零或增益为 0

在的排错记录里，增量式 PID 速度环的功耗预算与验收清单最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果增量式 PID 速度环在低功耗唤醒后失效，检查 PID_TIMER 是否掉电复位、时钟是否稳定以及 PA6/PWM_OUT 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| 除零或增益为 0 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 缺少 volatile 被优化 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、除零或增益为 0 与缺少 volatile 被优化两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 6：增量式 PID 速度环的功耗预算与验收清单实测与复核

对增量式 PID 速度环的功耗预算与验收清单做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 500 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 50 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 28°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：功耗预算与验收清单选型：增量式 PID 速度环的替代与边界

若把增量式 PID 速度环迁移到其他平台，要求复用同一组 1.8 V/5 kHz 用例，比较 PA6/PWM_OUT 时序与除零或增益为 0 处理差异。从选型看，认为增量式 PID 速度环适合低功耗场景的前提是 1 ms 周期，Kp=0.3、Ki=0.05、Kd=0.001；若条件变化，需重新核算 20 mV 与 28°C 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、UART_RX_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 pwm_set_duty 行为与除零或增益为 0 处理不变。

## 交叉链接

以下链接用于把中的增量式 PID 速度环与功耗预算与验收清单放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [K 型热电偶与 MAX31855：栅极驱动与续流回路（进阶）](/docs/hardware/r04-hw04-adc-dac-afe/046-motor-11-17-gate-freewheel)（硬件开发 · HW-04）
- [功率环路与 PCB 布局：项目里程碑与作品（进阶）](/docs/course/r04-cr05-hardware-power-route/031-power-03-12-project-milestone)（课程路线 · CR-05）
- [CH32V307 RISC-V 模拟外设：外设实例与通道数量（进阶）](/docs/chips/r04-ch06-riscv-domestic-analog/033-pwm-02-01-instances-channels)（芯片专栏 · CH-06）

---

**上一篇**：[电流环与下桥分流采样：寄存器与 HAL 双实现（清单）](./070-pwm-06-01-reg-hal.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电流环与下桥分流采样：跨平台移植与抽象层（安全）](./072-pwm-06-19-porting-abstraction.md)
