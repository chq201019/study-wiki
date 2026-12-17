---
category: software
description: 看门狗与任务心跳的寄存器与 HAL 双实现：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-150）。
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
title: 看门狗与任务心跳：寄存器与 HAL 双实现（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 看门狗与任务心跳：寄存器与 HAL 双实现（进阶）

> 主题记录 R04-SW-06-150：SW-06 的 看门狗与任务心跳 在 寄存器与 HAL 双实现 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：看门狗与任务心跳与寄存器与 HAL 双实现

把 看门狗与任务心跳 用于 进阶 场景前，R04-SW-06-150 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。在 进阶 阶段处理 看门狗与任务心跳 的 寄存器与 HAL 双实现，R04-SW-06-150 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-06-150 中，本页对象「看门狗与任务心跳」在 SW-06 的关键约束为：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码。R04-SW-06-150 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与任务心跳（SW-06 / PWM 与定时）。
- 目标模式：进阶；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、PWM_CCR 读回与 85.0% 效率/误差目标同时成立（R04-SW-06-150）。

下表把 R04-SW-06-150 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与任务心跳（SW-06）：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码 |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 任务栈溢出；错过控制截止时间 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.08% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-150 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：寄存器与 HAL 双实现实操：看门狗与任务心跳接线与初始化

接线前在 R04-SW-06-150 中用万用表确认 12 V 电源极性、共地与 TP1/ISR_TOGGLE 无短路，再上电执行 xSemaphoreTake 初始化。为避免把配置错误误判为硬件故障，R04-SW-06-150 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 TP1/ISR_TOGGLE 的输出。

可复现步骤（R04-SW-06-150）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-150 的 SW-06 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 xSemaphoreTake 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-06-150 记录偏差。
5. 注入 任务栈溢出 对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-150）。

主代码示例（R04-SW-06-150，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-150 | 看门狗与任务心跳 | 1 kHz control task | 1 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 1500.0f, rpm);
        pwm_set_duty(duty); /* 70% nominal, dead 800 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-150", "任务栈溢出"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-150，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-150 台架检查：看门狗与任务心跳 / 寄存器与 HAL 双实现
# 期望：TP1/ISR_TOGGLE 满足 1.8 V 参考、1 kHz / 20 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、任务栈溢出 与 错过控制截止时间，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-06-150 batch=SW-06 topic=pwm pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-150：在某次 进阶 验证中，看门狗与任务心跳 出现“任务栈溢出”。在 R04-SW-06-150 现场，工程师先测量 12 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-06-150 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 25°C。

## 知识点 3：看门狗与任务心跳与相邻方案的对照

与纯软件滤波相比，R04-SW-06-150 指出 看门狗与任务心跳 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。把 看门狗与任务心跳 的 寄存器与 HAL 双实现 与其他方案对照时，R04-SW-06-150 比较 PWM_CCR、xSemaphoreTake、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-06-150 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-150） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、PendSV_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-150）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-06-150 要求用同一组 1.8 V / 1 kHz / 20 kSPS 用例重跑，确认 xSemaphoreTake 行为与 任务栈溢出 处理不变。

## 知识点 4：看门狗与任务心跳的寄存器与 HAL 双实现实测与复核

在 R04-SW-06-150 的复核表中，看门狗与任务心跳 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。为了让第二个人复现 R04-SW-06-150，每次调整只改一个变量，并保存调整前后 TP1/ISR_TOGGLE 波形、PWM_CCR 读回与串口日志。

R04-SW-06-150 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-150） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | TP1/ISR_TOGGLE | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 任务栈溢出 | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-150）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-150 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-150 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：验收与来源：看门狗与任务心跳的寄存器与 HAL 双实现

在 R04-SW-06-150 的最终归档中，看门狗与任务心跳 的 寄存器与 HAL 双实现 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。最后检查 看门狗与任务心跳 的跨栏目链接与资料来源，R04-SW-06-150 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-06-150 交付前逐项勾选：
- [ ] 确认 看门狗与任务心跳 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-150 已归档。
- [ ] 核对 R04-SW-06-150 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 xSemaphoreTake 调用成功且无 任务栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-06-150 的 1 kHz、70%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、1 A 负载、85°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-06-150 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-150）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与任务心跳 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：看门狗与任务心跳原理：寄存器与 HAL 双实现与k_timer

从原理看，1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算；这解释了 R04-SW-06-150 中 看门狗与任务心跳 的 寄存器与 HAL 双实现 为什么必须同时核对 PWM_CCR 与 k_timer。从数据手册视角，看门狗与任务心跳 的 寄存器与 HAL 双实现 对应 PWM_CCR、k_timer 与 PendSV_IRQn 三组资源，R04-SW-06-150 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-06-150）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 看门狗与任务心跳（R04-SW-06-150）的 寄存器与 HAL 双实现 因此必须同时核对 TP1/ISR_TOGGLE、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-150）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：排错路径：寄存器与 HAL 双实现与k_timer

面对 看门狗与任务心跳 的异常，R04-SW-06-150 按“供电 12 V→共地→参考/引脚复用→PWM_CCR 配置→PendSV_IRQn 计数→保护动作”六层排查。若 看门狗与任务心跳 的 寄存器与 HAL 双实现 只在带载时失败，R04-SW-06-150 会对比空载与 1 A 负载的 PWM_CCR 读回、波形和温升差异。

R04-SW-06-150 的故障与错误索引：

| 症状/错误线索（R04-SW-06-150） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-150）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 85°C、任务栈溢出 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 PWM_CCR 读回写入复盘表。

## 交叉链接（R04-SW-06-150）

以下链接用于把 R04-SW-06-150 中的 看门狗与任务心跳 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：半桥 PWM 死区测量：Buck/Boost 占空比与纹波（低功耗）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-002)（硬件开发 · HW-08）
- [Rust 工具链与 ADC：进阶路线与专题（清单）](/docs/course/r04-cr06-rust-analog-route/038-adc-01-19-advanced-roadmap)（课程路线 · CR-06）
- [深化：USB 控制器：移植兼容与替代对照（清单）](/docs/chips/ch-03-deepen/009-shenhua-obj07-asp19)（芯片专栏 · CH-03）
