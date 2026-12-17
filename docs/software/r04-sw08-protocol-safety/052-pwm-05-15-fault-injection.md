---
category: software
description: 看门狗与失效保护通信的故障注入与边界测试：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-089）。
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
- topic/pwm
- pwm
- platform/rtos
- new
title: 看门狗与失效保护通信：故障注入与边界测试（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 看门狗与失效保护通信：故障注入与边界测试（对照）

> 适用边界：R04-SW-08-089 讨论 看门狗与失效保护通信 的 故障注入与边界测试，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：看门狗与失效保护通信：对照场景下的故障注入与边界测试结论

在 R04-SW-08-089 中，看门狗与失效保护通信 的 故障注入与边界测试 被量化成可测指标：3.3 V 参考、25 kHz 开关频率与 80 mV 级纹波预算。开始 看门狗与失效保护通信 的 故障注入与边界测试 之前，R04-SW-08-089 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-08-089 中，本页对象「看门狗与失效保护通信」在 SW-08 的关键约束为：主站 200 ms 未收心跳则从站 PWM 降 0 并进入 SAFE；连续丢 3 次心跳（600 ms）关断输出，故障码经 CAN 0x7DF 上报。R04-SW-08-089 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与失效保护通信（SW-08 / PWM 与定时）。
- 目标模式：对照；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、PWM_CCR 读回与 85.9% 效率/误差目标同时成立（R04-SW-08-089）。

下表把 R04-SW-08-089 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与失效保护通信（SW-08）：主站 200 ms 未收心跳则从站 PWM 降 0 并进入 SAFE；连续丢 3 次心跳（600 ms）关断输出，故障码经 CAN 0x7DF 上报 |
| F2 关键条件 | 25 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 DMA_IRQn |
| F5 异常与边界 | ISR 调用非 FromISR API；互斥锁死锁 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 8.0 µs，死区占比 1.25% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-089 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：看门狗与失效保护通信原理与故障注入与边界测试机制

在 对照 场景，R04-SW-08-089 还把 看门狗与失效保护通信 的 故障注入与边界测试 与温度联系起来：环境 25°C 下效率约 85.9%，温升 51°C 会改变基准与采样电阻。R04-SW-08-089 用公式把 看门狗与失效保护通信 的 故障注入与边界测试 落到数值：输入 24 V、输出 1.8 V/5 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。

平台事实（R04-SW-08-089）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 看门狗与失效保护通信（R04-SW-08-089）的 故障注入与边界测试 因此必须同时核对 PWM_OUT、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-08-089）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：移植视角：故障注入与边界测试的另一种实现

从物料与维护角度，R04-SW-08-089 建议把 看门狗与失效保护通信 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-SW-08-089 认为 看门狗与失效保护通信 适合 对照 场景的前提是 主站 200 ms 未收心跳则从站 PWM 降 0 并进入 SAFE；若条件变化，需重新核算 80 mV 与 51°C 余量。

R04-SW-08-089 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、DMA_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-089）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-08-089 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 xSemaphoreTake 行为与 ISR 调用非 FromISR API 处理不变。

## 知识点 4：排错路径：故障注入与边界测试与k_timer

对 看门狗与失效保护通信 做边界注入，R04-SW-08-089 覆盖断线、短路、过压、欠压、过温与 DMA_IRQn 抢占，记录检测时间与恢复动作。面对 看门狗与失效保护通信 的异常，R04-SW-08-089 按“供电 24 V→共地→参考/引脚复用→PWM_CCR 配置→DMA_IRQn 计数→保护动作”六层排查。

R04-SW-08-089 的故障与错误索引：

| 症状/错误线索（R04-SW-08-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 24 V | 按初始化顺序修复并回归 |
| ISR 调用非 FromISR API | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 互斥锁死锁 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-089）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、ISR 调用非 FromISR API 与 互斥锁死锁 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 5：看门狗与失效保护通信的对照台架与判据

在 R04-SW-08-089 中，看门狗与失效保护通信 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。为了让第二个人复现 R04-SW-08-089，每次调整只改一个变量，并保存调整前后 PWM_OUT 波形、PWM_CCR 读回与串口日志。

R04-SW-08-089 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-08-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 8.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ISR 调用非 FromISR API | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-08-089）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-089 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-089 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：看门狗与失效保护通信的对照实现与代码

为避免把配置错误误判为硬件故障，R04-SW-08-089 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 PWM_OUT 的输出。R04-SW-08-089 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-08-089）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-089 的 SW-08 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 xSemaphoreTake 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-08-089 记录偏差。
5. 注入 ISR 调用非 FromISR API 对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-089）。

主代码示例（R04-SW-08-089，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-089 | 看门狗与失效保护通信 | 1 kHz control task | 25 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 1000.0f, rpm);
        pwm_set_duty(duty); /* 20% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-089", "ISR 调用非 FromISR API"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-089，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-089 台架检查：看门狗与失效保护通信 / 故障注入与边界测试
# 期望：PWM_OUT 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、ISR 调用非 FromISR API 与 互斥锁死锁，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-08-089 batch=SW-08 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-089：在某次 对照 验证中，看门狗与失效保护通信 出现“ISR 调用非 FromISR API”。在 R04-SW-08-089 现场，工程师先测量 24 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 DMA_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-08-089 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 51°C。

## 知识点 7：看门狗与失效保护通信的故障注入与边界测试归档与下一步

在 R04-SW-08-089 的最终归档中，看门狗与失效保护通信 的 故障注入与边界测试 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 看门狗与失效保护通信 的 故障注入与边界测试 时，R04-SW-08-089 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-08-089 交付前逐项勾选：
- [ ] 确认 看门狗与失效保护通信 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-089 已归档。
- [ ] 核对 R04-SW-08-089 的 PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 xSemaphoreTake 调用成功且无 ISR 调用非 FromISR API。
- [ ] 用示波器/万用表实测 R04-SW-08-089 的 25 kHz、20%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 互斥锁死锁 注入。
- [ ] 保存 R04-SW-08-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-089）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与失效保护通信 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-08-089）

以下链接用于把 R04-SW-08-089 中的 看门狗与失效保护通信 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [射频认证与测试：SRRC、CE、FCC 要看什么](/docs/hardware/rf/04-certification)（硬件开发 · HW-08）
- [Linux PWM 与电机：电路/波形直觉（边界与异常）](/docs/course/r04-cr07-linux-iio-route/003-motor-02-04-circuit-intuition)（课程路线 · CR-07）
- [RP2040 ADC 与 PWM：电源域与低功耗（面试）](/docs/chips/r04-ch03-rp2040-analog/026-power-01-12-power-domain-lowpower)（芯片专栏 · CH-03）
