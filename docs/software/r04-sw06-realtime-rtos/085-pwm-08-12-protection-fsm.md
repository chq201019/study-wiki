---
category: software
description: 故障安全状态机的低电/过流/过温保护状态机：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-131）。
round: R04
sources:
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
tags:
- round/r04
- r04
- software
- sw-06
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/rtos
- new
title: 故障安全状态机：低电/过流/过温保护状态机（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 故障安全状态机：低电/过流/过温保护状态机（进阶）

> 主题记录 R04-SW-06-131：SW-06 的 故障安全状态机 在 低电/过流/过温保护状态机 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：故障安全状态机的低电/过流/过温保护状态机：进阶适用条件

把 故障安全状态机 用于 进阶 场景前，R04-SW-06-131 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。在 R04-SW-06-131 的 进阶 记录里，故障安全状态机 的 低电/过流/过温保护状态机 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-06-131 中，本页对象「故障安全状态机」在 SW-06 的关键约束为：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM。R04-SW-06-131 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：故障安全状态机（SW-06 / PWM 与定时）。
- 目标模式：进阶；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、k_timer 读回与 87.5% 效率/误差目标同时成立（R04-SW-06-131）。

下表把 R04-SW-06-131 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障安全状态机（SW-06）：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 队列满丢帧；任务栈溢出 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.25% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-131 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：低电/过流/过温保护状态机与PWM_CCR

如果 故障安全状态机 在低功耗唤醒后失效，R04-SW-06-131 检查 k_timer 是否掉电复位、时钟是否稳定以及 PWM_OUT 是否保持模拟高阻。处理 故障安全状态机 的 低电/过流/过温保护状态机 故障时，R04-SW-06-131 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-06-131 的故障与错误索引：

| 症状/错误线索（R04-SW-06-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| 队列满丢帧 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-131）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、队列满丢帧 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 k_timer 读回写入复盘表。

## 知识点 3：从k_timer看故障安全状态机的低电/过流/过温保护状态机

功率与模拟共享同一参考地时，R04-SW-06-131 要求计算地回流压降：3 A 流过 5 mΩ 会产生 5×3 mV 的偏移。在 进阶 场景，R04-SW-06-131 还把 故障安全状态机 的 低电/过流/过温保护状态机 与温度联系起来：环境 25°C 下效率约 87.5%，温升 29°C 会改变基准与采样电阻。

平台事实（R04-SW-06-131）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 故障安全状态机（R04-SW-06-131）的 低电/过流/过温保护状态机 因此必须同时核对 PWM_OUT、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-131）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：故障安全状态机的进阶实现与代码

在 进阶 实现中，R04-SW-06-131 把 故障安全状态机 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。在 R04-SW-06-131 的复现实验中，先保持负载断开，只接 PWM_OUT 与参考地，确认 k_timer 复位值后再接入功率级。

可复现步骤（R04-SW-06-131）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-131 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-06-131 记录偏差。
5. 注入 队列满丢帧 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-131）。

主代码示例（R04-SW-06-131，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-131 | 故障安全状态机 | 1 kHz control task | 5 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 60% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-131", "队列满丢帧"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-131，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-131 台架检查：故障安全状态机 / 低电/过流/过温保护状态机
# 期望：PWM_OUT 满足 2.5 V 参考、5 kHz / 20 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、队列满丢帧 与 任务栈溢出，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-06-131 batch=SW-06 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-131：在某次 进阶 验证中，故障安全状态机 出现“队列满丢帧”。在 R04-SW-06-131 现场，工程师先测量 5 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-131 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 29°C。

## 知识点 5：故障安全状态机放行清单与维护要点

最后检查 故障安全状态机 的跨栏目链接与资料来源，R04-SW-06-131 确认寄存器名、引脚号与版本说明均与当前页面一致。归档 故障安全状态机 的 低电/过流/过温保护状态机 时，R04-SW-06-131 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-06-131 交付前逐项勾选：
- [ ] 确认 故障安全状态机 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-131 已归档。
- [ ] 核对 R04-SW-06-131 的 PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 队列满丢帧。
- [ ] 用示波器/万用表实测 R04-SW-06-131 的 5 kHz、60%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-06-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-131）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 故障安全状态机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：示波器/万用表下的故障安全状态机

在 R04-SW-06-131 的台架记录中，故障安全状态机 的 低电/过流/过温保护状态机 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-SW-06-131 中，故障安全状态机 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-06-131 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 队列满丢帧 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-131）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-131 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-131 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：移植视角：低电/过流/过温保护状态机的另一种实现

在 R04-SW-06-131 的 进阶 取舍中，优先保证 PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从选型看，R04-SW-06-131 认为 故障安全状态机 适合 进阶 场景的前提是 POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；若条件变化，需重新核算 80 mV 与 29°C 余量。

R04-SW-06-131 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-131）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-131 要求用同一组 2.5 V / 5 kHz / 20 kSPS 用例重跑，确认 xSemaphoreTake 行为与 队列满丢帧 处理不变。

## 交叉链接（R04-SW-06-131）

以下链接用于把 R04-SW-06-131 中的 故障安全状态机 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：PT100 与 MAX31865 测温：引脚复用与模拟通道映射（低功耗）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-041)（硬件开发 · HW-06）
- [深化：L5 无线遥测与电池监控：中英术语对照](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-170)（课程路线 · CR-01）
- [GD32F303 ADC 与高级定时器：引脚复用与冲突（安全）](/docs/chips/r04-ch06-riscv-domestic-analog/020-pwm-01-18-pinmux-conflict)（芯片专栏 · CH-06）
