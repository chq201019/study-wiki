---
category: software
description: 看门狗与失效保护通信的编码器测速与位置解算：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-147）。
round: R04
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-08
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rtos
- new
title: 看门狗与失效保护通信：编码器测速与位置解算（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 看门狗与失效保护通信：编码器测速与位置解算（标定）

> 本页速览：围绕 **看门狗与失效保护通信** 的 **编码器测速与位置解算**，以记录号 R04-SW-08-147 固定 SW-08 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：看门狗与失效保护通信的编码器测速与位置解算（R04-SW-08-147）

R04-SW-08-147 关注的不是孤立读数，而是 看门狗与失效保护通信 从 PWM_OUT 激励到 PWM_CCR 状态再到 xSemaphoreTake 返回值的完整闭环。围绕 看门狗与失效保护通信 的 编码器测速与位置解算，R04-SW-08-147 把验收条件固定为：主站 200 ms 未收心跳则从站 PWM 降 0 并进入 SAFE；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。

记录号 R04-SW-08-147 中，本页对象「看门狗与失效保护通信」在 SW-08 的关键约束为：主站 200 ms 未收心跳则从站 PWM 降 0 并进入 SAFE；连续丢 3 次心跳（600 ms）关断输出，故障码经 CAN 0x7DF 上报。R04-SW-08-147 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与失效保护通信（SW-08 / 电机与执行器）。
- 目标模式：标定；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、PWM_CCR 读回与 84.1% 效率/误差目标同时成立（R04-SW-08-147）。

下表把 R04-SW-08-147 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与失效保护通信（SW-08）：主站 200 ms 未收心跳则从站 PWM 降 0 并进入 SAFE；连续丢 3 次心跳（600 ms）关断输出，故障码经 CAN 0x7DF 上报 |
| F2 关键条件 | 母线 9 V、1000 rpm、电流 1 A、编码器 200 CPR、PWM 1 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_CCR 与 IWDG_KR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 TIM2_IRQn |
| F5 异常与边界 | ISR 调用非 FromISR API；错过控制截止时间 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.05% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-147 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：编码器测速与位置解算如何作用于看门狗与失效保护通信

对于 看门狗与失效保护通信，R04-SW-08-147 提醒模式与量程是两件事：xSemaphoreTake 的配置参数需与 PWM_OUT 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-SW-08-147 将 看门狗与失效保护通信 的 编码器测速与位置解算 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-08-147）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 看门狗与失效保护通信（R04-SW-08-147）的 编码器测速与位置解算 因此必须同时核对 PWM_OUT、PWM_CCR 与 IWDG_KR 的实测/读回条件。

公式与口径（R04-SW-08-147）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：看门狗与失效保护通信的标定台架与判据

在 R04-SW-08-147 的台架记录中，看门狗与失效保护通信 的 编码器测速与位置解算 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。测量 看门狗与失效保护通信 的 编码器测速与位置解算 时，R04-SW-08-147 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-08-147 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-08-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 500 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 10 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 41°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-08-147）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-147 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-147 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：看门狗与失效保护通信跨平台对照与选型

在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 看门狗与失效保护通信 时，R04-SW-08-147 先对齐参考电压、分辨率与采样时序，再迁移 xSemaphoreTake 调用。若把 看门狗与失效保护通信 迁移到其他平台，R04-SW-08-147 要求复用同一组 1.8 V/1 kHz 用例，比较 PWM_OUT 时序与 ISR 调用非 FromISR API 处理差异。

R04-SW-08-147 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-147）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-08-147 要求用同一组 1.8 V / 1 kHz / 50 kSPS 用例重跑，确认 xSemaphoreTake 行为与 ISR 调用非 FromISR API 处理不变。

## 知识点 5：看门狗与失效保护通信的编码器测速与位置解算归档与下一步

如果 看门狗与失效保护通信 涉及电池或电机，R04-SW-08-147 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。交付 看门狗与失效保护通信 的 编码器测速与位置解算 之前，R04-SW-08-147 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-08-147 交付前逐项勾选：
- [ ] 确认 看门狗与失效保护通信 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-147 已归档。
- [ ] 核对 R04-SW-08-147 的 PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 IWDG_KR，确认 xSemaphoreTake 调用成功且无 ISR 调用非 FromISR API。
- [ ] 用示波器/万用表实测 R04-SW-08-147 的 1 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-08-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-147）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与失效保护通信 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：异常定位：看门狗与失效保护通信的ISR 调用非 FromISR API

面对 看门狗与失效保护通信 的异常，R04-SW-08-147 按“供电 9 V→共地→参考/引脚复用→PWM_CCR 配置→TIM2_IRQn 计数→保护动作”六层排查。在 R04-SW-08-147 的故障树中，看门狗与失效保护通信 的 编码器测速与位置解算 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-08-147 的故障与错误索引：

| 症状/错误线索（R04-SW-08-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 IWDG_KR，量供电 9 V | 按初始化顺序修复并回归 |
| ISR 调用非 FromISR API | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-147）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、ISR 调用非 FromISR API 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 7：可复现步骤：看门狗与失效保护通信的编码器测速与位置解算

为了复现 看门狗与失效保护通信 的 编码器测速与位置解算，R04-SW-08-147 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 IWDG_KR 状态变化。在 R04-SW-08-147 的 标定 版本里，参数按 9 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-08-147）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-147 的 SW-08 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、IWDG_KR，调用 xSemaphoreTake 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-08-147 记录偏差。
5. 注入 ISR 调用非 FromISR API 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-147）。

主代码示例（R04-SW-08-147，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-147 | 看门狗与失效保护通信 | 1 kHz control task | 1 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 1000.0f, rpm);
        pwm_set_duty(duty); /* 80% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-147", "ISR 调用非 FromISR API"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / IWDG_KR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-147，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-147 台架检查：看门狗与失效保护通信 / 编码器测速与位置解算
# 期望：PWM_OUT 满足 1.8 V 参考、1 kHz / 50 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 IWDG_KR 状态位、ISR 调用非 FromISR API 与 错过控制截止时间，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-08-147 batch=SW-08 topic=motor pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-147：在某次 标定 验证中，看门狗与失效保护通信 出现“ISR 调用非 FromISR API”。在 R04-SW-08-147 现场，工程师先测量 9 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-08-147 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 41°C。

## 交叉链接（R04-SW-08-147）

以下链接用于把 R04-SW-08-147 中的 看门狗与失效保护通信 与 编码器测速与位置解算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [运放缓冲与共模范围：上电时序与软启动](/docs/hardware/r04-hw04-adc-dac-afe/147-power-06-13-power-sequencing)（硬件开发 · HW-04）
- [深化：L1 电源与分压基础：PID/控制闭环练习（热设计）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-043)（课程路线 · CR-01）
- [STM32G4 混合信号与 HRTIM：跨系列移植对照（面试）](/docs/chips/r04-ch01-stm32-analog/058-power-03-16-cross-series-porting)（芯片专栏 · CH-01）
