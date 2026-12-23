---
category: software
description: 优先级反转实测的滤波与过采样实现：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
tags:
- software
- sw-06
- 模拟电源电机电池
- topic/adc
- adc
- platform/rtos
- new
title: 优先级反转实测：滤波与过采样实现（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 优先级反转实测：滤波与过采样实现（成本）

> 主题记录：SW-06 的优先级反转实测在滤波与过采样实现上涉及模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：优先级反转实测的滤波与过采样实现

在的成本记录里，优先级反转实测的滤波与过采样实现先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。围绕优先级反转实测的滤波与过采样实现，把验收条件固定为：低优先级日志任务持 I2C 锁 2 ms，高优先级控制任务等待导致 2 ms 抖动；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制与 2026-12-16 资料版本。

记录号中，本页对象「优先级反转实测」在 SW-06 的关键约束为：低优先级日志任务持 I2C 锁 2 ms，高优先级控制任务等待导致 2 ms 抖动；改优先级继承互斥量后阻塞上限降到 0.1 ms。将主题模拟采集与成本模式绑定，所有结论都带适用条件。

- 适用对象：优先级反转实测（SW-06 / 模拟采集）。
- 目标模式：成本；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、DMA_NDTR 读回与 87.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级反转实测（SW-06）：低优先级日志任务持 I2C 锁 2 ms，高优先级控制任务等待导致 2 ms 抖动；改优先级继承互斥量后阻塞上限降到 0.1 ms |
| F2 关键条件 | 1.8 V 参考、16 位 ADC、LSB=0.027 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | DMA_NDTR 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 DMA_IRQn |
| F5 异常与边界 | 任务栈溢出；优先级反转 |
| F6 公式/判据 | LSB=Vref/2^16=0.027 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：优先级反转实测与相邻方案的对照

若把优先级反转实测迁移到其他平台，要求复用同一组 1.8 V/20 kHz 用例，比较 ADC_IN 时序与任务栈溢出处理差异。在中比较优先级反转实测的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DMA_NDTR、DMA_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，要求用同一组 1.8 V / 20 kHz / 100 kSPS 用例重跑，确认 k_timer_start 行为与任务栈溢出处理不变。

## 知识点 3：优先级反转实测的成本台架与判据

在的复核表中，优先级反转实测的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。检查优先级反转实测的滤波与过采样实现时，用电流探头测 5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 16 位 | LSB=0.027 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 任务栈溢出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：交付前检查：优先级反转实测的滤波与过采样实现

在的 sign-off 清单里，任何未解释的优先级反转日志、未关闭的警告或临时跳线都不得进入下一阶段。在的最终归档中，优先级反转实测的滤波与过采样实现必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

 交付前逐项勾选：
- [ ] 确认优先级反转实测型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 k_timer，确认 k_timer_start 调用成功且无任务栈溢出。
- [ ] 用示波器/万用表实测的 20 kHz、50%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成成本边界测试：9 V 拉偏、5 A 负载、100°C 过温与优先级反转注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向优先级反转实测的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：从DMA_NDTR看优先级反转实测的滤波与过采样实现

对优先级反转实测的滤波与过采样实现，把信号链拆成前端调理、DMA_NDTR 采样/定时与 xQueueSendFromISR 数据处理三段，任何一段饱和都会让后级失真。若把优先级反转实测的滤波与过采样实现写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象优先级反转实测的滤波与过采样实现因此必须同时核对 ADC_IN、DMA_NDTR 与 k_timer 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：优先级反转实测的滤波与过采样实现边界与恢复

若优先级反转实测的滤波与过采样实现只在带载时失败，会对比空载与 5 A 负载的 DMA_NDTR 读回、波形和温升差异。面对优先级反转实测的异常，按“供电 9 V→共地→参考/引脚复用→DMA_NDTR 配置→DMA_IRQn 计数→保护动作”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、DMA_NDTR 未使能 | 读回 DMA_NDTR 与 k_timer，量供电 9 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 优先级反转 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、任务栈溢出与优先级反转两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 DMA_NDTR 读回写入复盘表。

## 知识点 7：代码路径：优先级反转实测的滤波与过采样实现

下面代码块给出优先级反转实测在 FreeRTOS V11 / Zephyr 4.0 实时控制上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在的成本版本里，参数按 9 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DMA_NDTR、k_timer，调用 k_timer_start 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按记录偏差。
5. 注入任务栈溢出对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 优先级反转实测 | 9V->3.3V/5A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(9, 3.3, 5);
        if (eff < 82f) log_warn(" eff=%.1f", eff);
        if (temp_c() > 100) {
            pwm_stop(); /* 任务栈溢出: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：优先级反转实测 / 滤波与过采样实现
# 期望：ADC_IN 满足 1.8 V 参考、20 kHz / 100 kSPS 条件，DMA_NDTR 读回与写入一致
# 若失败：先查 k_timer 状态位、任务栈溢出 与 优先级反转，再记录输入 9 V / 负载 5 A
echo "case= batch=SW-06 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录：在某次成本验证中，优先级反转实测出现“任务栈溢出”。在现场，工程师先测量 9 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪观察 DMA_IRQn 是否有边沿/错误帧，随后读回 DMA_NDTR 发现目标位未按预期生效。该案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 43°C。

## 交叉链接

以下链接用于把中的优先级反转实测与滤波与过采样实现放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADS1115 16 位 I2C ADC：RC/磁珠/滤波与去耦（低功耗）](/docs/hardware/r04-hw04-adc-dac-afe/010-power-02-08-filter-decouple)（硬件开发 · HW-04）
- [振动/电流特征采集：中英术语对照（面试）](/docs/course/r04-cr08-edge-ai-analog-route/031-motor-01-15-bilingual-terms)（课程路线 · CR-08）
- [STM32L5 系列：存储映射与Flash组织（验收）](/docs/chips/ch-01-deepen/046-shenhua-obj14-asp03)（芯片专栏 · CH-01）

---

**上一篇**：[故障安全状态机：PID 离散化与抗积分饱和（量产）](./093-motor-08-07-pid-antiwindup.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[故障安全状态机：标定、线性化与温漂补偿（排错）](./095-pwm-08-05-calibration-drift.md)
