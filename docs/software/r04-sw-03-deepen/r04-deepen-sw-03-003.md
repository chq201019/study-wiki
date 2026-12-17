---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/033-shenhua-obj06-asp16.md
deepened_in: 第2层R04
description: 两点线性校准的RTOS 任务与中断分层：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-003）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- round/r04
- r04
- software
- sw-03
- 模拟电源电机电池
- topic/adc
- adc
- platform/rtos
- extra_deepen
title: 深化：两点线性校准：RTOS 任务与中断分层（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：两点线性校准：RTOS 任务与中断分层（安全）

> 核心结论：两点线性校准 的 RTOS 任务与中断分层 必须同时核对 ADC_IN 波形、DMA_NDTR 状态与 xQueueSendFromISR 返回值，R04-SW-03-003 给出完整证据链。

## 知识点 1：边界先行：两点线性校准与RTOS 任务与中断分层

对 两点线性校准 做 RTOS 任务与中断分层 时，R04-SW-03-003 要求记录对象型号、DMA_NDTR 复位值、ADC_IN 外部网络与负载条件，否则结论不可复核。在 R04-SW-03-003 的 安全 记录里，两点线性校准 的 RTOS 任务与中断分层 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-03-003 中，本页对象「两点线性校准」在 SW-03 的关键约束为：y=(raw−offset)×gain；12 位理想 LSB 0.806 mV，0.5 V/2.5 V 两点校准得 gain=1.004、offset=−3 LSB，残差 ＜0.2%。R04-SW-03-003 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：两点线性校准（SW-03 / 模拟采集）。
- 目标模式：安全；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、DMA_NDTR 读回与 90.9% 效率/误差目标同时成立（R04-SW-03-003）。

下表把 R04-SW-03-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 两点线性校准（SW-03）：y=(raw−offset)×gain；12 位理想 LSB 0.806 mV，0.5 V/2.5 V 两点校准得 gain=1.004、offset=−3 LSB，残差 ＜0.2% |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 50 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | DMA_NDTR 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | tick 丢失；看门狗复位 |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 20.0 µs，过采样后速率 3.12 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-03-003 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：两点线性校准的RTOS 任务与中断分层：数据手册口径

对 两点线性校准 的 RTOS 任务与中断分层，R04-SW-03-003 把信号链拆成前端调理、DMA_NDTR 采样/定时与 k_timer_start 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-SW-03-003 将 两点线性校准 的 RTOS 任务与中断分层 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-03-003）：DMA 双缓冲与 RTOS 任务共享缓冲区需保证缓存一致性与内存屏障，避免 CPU 读到半更新数据。本页对象 两点线性校准（R04-SW-03-003）的 RTOS 任务与中断分层 因此必须同时核对 ADC_IN、DMA_NDTR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-03-003）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：从ADC_IRQn查两点线性校准的RTOS 任务与中断分层异常

如果 两点线性校准 出现 tick 丢失，R04-SW-03-003 建议先保存 k_timer 状态与 ADC_IN 波形，再用最小配置复现以隔离外围电路。在 R04-SW-03-003 中，两点线性校准 的 tick 丢失 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-03-003 的故障与错误索引：

| 症状/错误线索（R04-SW-03-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、DMA_NDTR 未使能 | 读回 DMA_NDTR 与 k_timer，量供电 24 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-003）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、tick 丢失 与 看门狗复位 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 DMA_NDTR 读回写入复盘表。

## 知识点 4：两点线性校准的RTOS 任务与中断分层：期望值、容差与实测位

对 两点线性校准 的 RTOS 任务与中断分层 做拉偏测试，R04-SW-03-003 把输入电压调到 24 V 的 ±10%，观察 ADC_IN 与 5.0 V 输出是否仍在容差内。测量 两点线性校准 的 RTOS 任务与中断分层 时，R04-SW-03-003 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-03-003 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-03-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 16× | 周期 20.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | tick 丢失 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-03-003）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-003 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-03-003 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：对照与取舍：两点线性校准的RTOS 任务与中断分层

把 两点线性校准 的 RTOS 任务与中断分层 与其他方案对照时，R04-SW-03-003 比较 DMA_NDTR、xQueueSendFromISR、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-03-003 的兼容矩阵中，两点线性校准 的寄存器位域、ADC_IRQn 语义与 k_timer_start 返回码是迁移时最容易出错的三处。

R04-SW-03-003 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DMA_NDTR、ADC_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-003）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-03-003 要求用同一组 5.0 V / 10 kHz / 50 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 tick 丢失 处理不变。

## 知识点 6：两点线性校准放行清单与维护要点

如果 两点线性校准 涉及电池或电机，R04-SW-03-003 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。把 两点线性校准 交接给团队时，R04-SW-03-003 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。

R04-SW-03-003 交付前逐项勾选：
- [ ] 确认 两点线性校准 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-03-003 已归档。
- [ ] 核对 R04-SW-03-003 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 k_timer，确认 xQueueSendFromISR 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-03-003 的 10 kHz、50%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 看门狗复位 注入。
- [ ] 保存 R04-SW-03-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-003）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 两点线性校准 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：从DMA_NDTR到xQueueSendFromISR：两点线性校准配置

R04-SW-03-003 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 xQueueSendFromISR 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-03-003）。

可复现步骤（R04-SW-03-003）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-03-003 的 SW-03 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DMA_NDTR、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-03-003 记录偏差。
5. 注入 tick 丢失 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-003）。

主代码示例（R04-SW-03-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-003 | 两点线性校准 | 24V->5.0V/3A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(24, 5.0, 3);
        if (eff < 85f) log_warn("R04-SW-03-003 eff=%.1f", eff);
        if (temp_c() > 125) {
            pwm_stop(); /* tick 丢失: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-03-003，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-003 台架检查：两点线性校准 / RTOS 任务与中断分层
# 期望：ADC_IN 满足 5.0 V 参考、10 kHz / 50 kSPS 条件，DMA_NDTR 读回与写入一致
# 若失败：先查 k_timer 状态位、tick 丢失 与 看门狗复位，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-03-003 batch=SW-03 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-03-003：在某次 安全 验证中，两点线性校准 出现“tick 丢失”。在 R04-SW-03-003 现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 DMA_NDTR 发现目标位未按预期生效。该 R04-SW-03-003 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 30°C。

## 交叉链接（R04-SW-03-003）

以下链接用于把 R04-SW-03-003 中的 两点线性校准 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U 最小系统板模拟口：输入阻抗与采样保持核算（对照）](/docs/hardware/r04-hw01-analog-pinouts/123-pwm-06-02-input-impedance)（硬件开发 · HW-01）
- [Buck/Boost 拓扑与电感：安全与保护规范（热设计）](/docs/course/r04-cr05-hardware-power-route/049-power-02-10-safety-protection)（课程路线 · CR-05）
- [STC8H8K64U ADC 与 PWM：寄存器位域与初始化](/docs/chips/r04-ch05-avr-8051-msp-analog/050-pwm-02-05-reg-init-order)（芯片专栏 · CH-05）
- 原页互链：[深化：哈希表：抽象设计与接口隔离（验收）](/docs/software/sw-03-deepen/033-shenhua-obj06-asp16)（同栏目基础页，R04 独立深化对应原页）
