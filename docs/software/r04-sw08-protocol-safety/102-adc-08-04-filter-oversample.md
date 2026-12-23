---
category: software
description: 控制指令超时检测的滤波与过采样实现：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- software
- sw-08
- 模拟电源电机电池
- topic/adc
- adc
- platform/rtos
- new
title: 控制指令超时检测：滤波与过采样实现（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 控制指令超时检测：滤波与过采样实现（排错）

> 主题记录：SW-08 的控制指令超时检测在滤波与过采样实现上涉及模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：控制指令超时检测的滤波与过采样实现：排错适用条件

面向控制指令超时检测的滤波与过采样实现，不采用“应该能通”的判断，而要求给出 ADC_IN 波形、k_timer 读回与误差记录三类证据。把控制指令超时检测用于排错场景前，先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「控制指令超时检测」在 SW-08 的关键约束为：控制指令 20 ms 周期，看门狗窗口 60 ms；连续丢 3 帧进入保持/减速，丢 10 帧（200 ms）停车并记录丢包率。将主题模拟采集与排错模式绑定，所有结论都带适用条件。

- 适用对象：控制指令超时检测（SW-08 / 模拟采集）。
- 目标模式：排错；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 82.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制指令超时检测（SW-08）：控制指令 20 ms 周期，看门狗窗口 60 ms；连续丢 3 帧进入保持/减速，丢 10 帧（200 ms）停车并记录丢包率 |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 5 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | k_timer 与 DMA_NDTR；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 看门狗复位；tick 丢失 |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 200.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：滤波与过采样实现如何作用于控制指令超时检测

1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算；因此在中检查控制指令超时检测时，ADC_IN 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。给出的控制指令超时检测关键参数是：2.5 V 参考、14 位分辨率、LSB 约 0.153 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。

平台事实：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象控制指令超时检测的滤波与过采样实现因此必须同时核对 ADC_IN、k_timer 与 DMA_NDTR 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：代码路径：控制指令超时检测的滤波与过采样实现

在的复现实验中，先保持负载断开，只接 ADC_IN 与参考地，确认 k_timer 复位值后再接入功率级。为避免把配置错误误判为硬件故障，先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪检查时钟、复位与引脚复用，再观察 ADC_IN 的输出。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、DMA_NDTR，调用 xQueueSendFromISR 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按记录偏差。
5. 注入看门狗复位对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 控制指令超时检测 | 24V->5.0V/1A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(24, 5.0, 1);
        if (eff < 77f) log_warn(" eff=%.1f", eff);
        if (temp_c() > 125) {
            pwm_stop(); /* 看门狗复位: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：控制指令超时检测 / 滤波与过采样实现
# 期望：ADC_IN 满足 2.5 V 参考、1 kHz / 5 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 DMA_NDTR 状态位、看门狗复位 与 tick 丢失，再记录输入 24 V / 负载 1 A
echo "case= batch=SW-08 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录：在某次排错验证中，控制指令超时检测出现“看门狗复位”。在现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 22°C。

## 知识点 4：交付前检查：控制指令超时检测的滤波与过采样实现

归档控制指令超时检测的滤波与过采样实现时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把控制指令超时检测交接给团队时，附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪版本与 2026-12-16 核验日期。

 交付前逐项勾选：
- [ ] 确认控制指令超时检测型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 DMA_NDTR，确认 xQueueSendFromISR 调用成功且无看门狗复位。
- [ ] 用示波器/万用表实测的 1 kHz、30%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成排错边界测试：24 V 拉偏、1 A 负载、125°C 过温与 tick 丢失注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向控制指令超时检测的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：测量记录：滤波与过采样实现在控制指令超时检测上的表现

在的排错实测卡里，控制指令超时检测的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在的台架记录中，控制指令超时检测的滤波与过采样实现同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 1× | 周期 200.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 看门狗复位 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：异常定位：控制指令超时检测的看门狗复位

在中，控制指令超时检测的看门狗复位通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到控制指令超时检测的 tick 丢失，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 DMA_NDTR，量供电 24 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、看门狗复位与 tick 丢失两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 7：控制指令超时检测与相邻方案的对照

在的对照表中，控制指令超时检测的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 FreeRTOS V11 / Zephyr 4.0 实时控制与相邻平台之间移植控制指令超时检测时，先对齐参考电压、分辨率与采样时序，再迁移 xQueueSendFromISR 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、PendSV_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，要求用同一组 2.5 V / 1 kHz / 5 kSPS 用例重跑，确认 xQueueSendFromISR 行为与看门狗复位处理不变。

## 交叉链接

以下链接用于把中的控制指令超时检测与滤波与过采样实现放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 走线与辐射：分压/分流与功耗核算（清单）](/docs/hardware/r04-hw07-power-motor-protection/071-motor-08-06-divider-shunt)（硬件开发 · HW-07）
- [IIO 用户态采集与安全：工具链与环境准备（验收）](/docs/course/r04-cr07-linux-iio-route/049-adc-04-16-toolchain-env)（课程路线 · CR-07）
- [STM32H7 高解析定时器：实测基线与验收（热设计）](/docs/chips/r04-ch01-stm32-analog/037-motor-04-20-measured-baseline)（芯片专栏 · CH-01）

---

**上一篇**：[电机保护 CAN 状态帧：功耗预算与验收清单（成本）](./101-motor-03-20-power-budget-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CANopen 电机节点：PID 离散化与抗积分饱和（面试）](./103-motor-02-07-pid-antiwindup.md)
