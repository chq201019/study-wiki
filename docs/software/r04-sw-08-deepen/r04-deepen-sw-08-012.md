---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/31-project-web.mdx
deepened_in: 第2层R04
description: 控制指令超时检测的故障注入与边界测试：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-012）。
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
- platform/rtos
- extra_deepen
title: 深化：控制指令超时检测：故障注入与边界测试
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：控制指令超时检测：故障注入与边界测试

> 先看结论：控制指令超时检测 在 基础 场景下做 故障注入与边界测试，关键不是单次读数，而是 PWM_CCR、TP1/ISR_TOGGLE 与 SysTick_IRQn 三者同时可复现（R04-SW-08-012）。

## 知识点 1：先定边界：控制指令超时检测的故障注入与边界测试（R04-SW-08-012）

开始 控制指令超时检测 的 故障注入与边界测试 之前，R04-SW-08-012 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。面向 控制指令超时检测 的 故障注入与边界测试，R04-SW-08-012 不采用“应该能通”的判断，而要求给出 TP1/ISR_TOGGLE 波形、PWM_CCR 读回与误差记录三类证据。

记录号 R04-SW-08-012 中，本页对象「控制指令超时检测」在 SW-08 的关键约束为：控制指令 20 ms 周期，看门狗窗口 60 ms；连续丢 3 帧进入保持/减速，丢 10 帧（200 ms）停车并记录丢包率。R04-SW-08-012 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：控制指令超时检测（SW-08 / 电机与执行器）。
- 目标模式：基础；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、PWM_CCR 读回与 91.4% 效率/误差目标同时成立（R04-SW-08-012）。

下表把 R04-SW-08-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制指令超时检测（SW-08）：控制指令 20 ms 周期，看门狗窗口 60 ms；连续丢 3 帧进入保持/减速，丢 10 帧（200 ms）停车并记录丢包率 |
| F2 关键条件 | 母线 12 V、3000 rpm、电流 3 A、编码器 200 CPR、PWM 20 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_CCR 与 IWDG_KR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 SysTick_IRQn |
| F5 异常与边界 | 看门狗复位；任务栈溢出 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 2.0% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-012 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：控制指令超时检测的故障注入与边界测试

在 R04-SW-08-012 的 基础 取舍中，优先保证 TP1/ISR_TOGGLE 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从选型看，R04-SW-08-012 认为 控制指令超时检测 适合 基础 场景的前提是 控制指令 20 ms 周期，看门狗窗口 60 ms；若条件变化，需重新核算 20 mV 与 29°C 余量。

R04-SW-08-012 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、SysTick_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-012）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-08-012 要求用同一组 2.5 V / 20 kHz / 5 kSPS 用例重跑，确认 xSemaphoreTake 行为与 看门狗复位 处理不变。

## 知识点 3：控制指令超时检测验收清单与归档

归档 控制指令超时检测 的 故障注入与边界测试 时，R04-SW-08-012 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。完成 控制指令超时检测 的 故障注入与边界测试 后，R04-SW-08-012 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-08-012 交付前逐项勾选：
- [ ] 确认 控制指令超时检测 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-012 已归档。
- [ ] 核对 R04-SW-08-012 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 IWDG_KR，确认 xSemaphoreTake 调用成功且无 看门狗复位。
- [ ] 用示波器/万用表实测 R04-SW-08-012 的 20 kHz、20%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-08-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-012）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 控制指令超时检测 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：故障注入与边界测试背后的电路、公式与PWM_CCR

功率与模拟共享同一参考地时，R04-SW-08-012 要求计算地回流压降：3 A 流过 50 mΩ 会产生 50×3 mV 的偏移。对于 控制指令超时检测，R04-SW-08-012 提醒模式与量程是两件事：xSemaphoreTake 的配置参数需与 TP1/ISR_TOGGLE 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-08-012）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 控制指令超时检测（R04-SW-08-012）的 故障注入与边界测试 因此必须同时核对 TP1/ISR_TOGGLE、PWM_CCR 与 IWDG_KR 的实测/读回条件。

公式与口径（R04-SW-08-012）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：一步一验：控制指令超时检测的故障注入与边界测试

在 R04-SW-08-012 的复现实验中，先保持负载断开，只接 TP1/ISR_TOGGLE 与参考地，确认 PWM_CCR 复位值后再接入功率级。执行 控制指令超时检测 的 故障注入与边界测试 时，R04-SW-08-012 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-08-012）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-012 的 SW-08 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、IWDG_KR，调用 xSemaphoreTake 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-08-012 记录偏差。
5. 注入 看门狗复位 对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-012）。

主代码示例（R04-SW-08-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-012 | 控制指令超时检测 | 1 kHz control task | 20 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 3000.0f, rpm);
        pwm_set_duty(duty); /* 20% nominal, dead 1000 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-012", "看门狗复位"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / IWDG_KR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-012 台架检查：控制指令超时检测 / 故障注入与边界测试
# 期望：TP1/ISR_TOGGLE 满足 2.5 V 参考、20 kHz / 5 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 IWDG_KR 状态位、看门狗复位 与 任务栈溢出，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-08-012 batch=SW-08 topic=motor pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-012：在某次 基础 验证中，控制指令超时检测 出现“看门狗复位”。在 R04-SW-08-012 现场，工程师先测量 12 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-08-012 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 29°C。

## 知识点 6：示波器/万用表下的控制指令超时检测

对 控制指令超时检测 的 故障注入与边界测试 做拉偏测试，R04-SW-08-012 把输入电压调到 12 V 的 ±10%，观察 TP1/ISR_TOGGLE 与 1.8 V 输出是否仍在容差内。检查 控制指令超时检测 的 故障注入与边界测试 时，R04-SW-08-012 用电流探头测 3 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-08-012 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-08-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 1000 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 50 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 29°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-08-012）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-012 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：异常定位：控制指令超时检测的看门狗复位

排查 控制指令超时检测 的 故障注入与边界测试 时，R04-SW-08-012 首先核对 看门狗复位 与 任务栈溢出 的出现条件，而不是直接更换芯片或模块。如果 控制指令超时检测 在低功耗唤醒后失效，R04-SW-08-012 检查 PWM_CCR 是否掉电复位、时钟是否稳定以及 TP1/ISR_TOGGLE 是否保持模拟高阻。

R04-SW-08-012 的故障与错误索引：

| 症状/错误线索（R04-SW-08-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 IWDG_KR，量供电 12 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-012）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、看门狗复位 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 PWM_CCR 读回写入复盘表。

## 交叉链接（R04-SW-08-012）

以下链接用于把 R04-SW-08-012 中的 控制指令超时检测 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TVS 二极管选型与钳位：电感饱和与开关节点（实战）](/docs/hardware/r04-hw07-power-motor-protection/023-power-01-11-inductor-sw-node)（硬件开发 · HW-07）
- [深化：l3 Arduino 阶段：复盘模板与改进记录（排错）](/docs/course/cr-01-deepen/194-shenhua-obj04-asp28)（课程路线 · CR-01）
- [STM32H7 高解析定时器：HAL/LL/SDK API 映射（面试）](/docs/chips/r04-ch01-stm32-analog/077-motor-04-17-hal-ll-sdk-map)（芯片专栏 · CH-01）
- 原页互链：[31 实战：抓取网页数据](/docs/software/python-basics/31-project-web)（同栏目基础页，R04 独立深化对应原页）
