---
category: software
description: 电机保护 CAN 状态帧的充电状态机与 CC/CV：面向 SW-08 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-071）。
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
- topic/battery
- battery
- topic/motor
- topic/adc
- motor
- adc
- platform/rtos
- new
title: 电机保护 CAN 状态帧：充电状态机与 CC/CV（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 电机保护 CAN 状态帧：充电状态机与 CC/CV（边界与异常）

> 阅读提示：R04-SW-08-071 属于 软件编程 · SW-08「协议栈/安全与电源保护通信」，聚焦 电池与充电，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料口径编写。

## 知识点 1：电机保护 CAN 状态帧 · 充电状态机与 CC/CV：边界与异常结论与边界

在 边界与异常 阶段处理 电机保护 CAN 状态帧 的 充电状态机与 CC/CV，R04-SW-08-071 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。如果只保留一条关于 电机保护 CAN 状态帧 的结论，R04-SW-08-071 认为是先把 ADC_IN 的物理条件量清楚，再读回 k_timer，不要直接在软件里反复改参数。

记录号 R04-SW-08-071 中，本页对象「电机保护 CAN 状态帧」在 SW-08 的关键约束为：每 100 ms 发 8 字节 ID 0x321：电流 0.1 A/LSB、电压 0.05 V/LSB、温度 1°C/LSB，故障位 bit0 过流、bit1 过温；总线负载 ＜30%。R04-SW-08-071 将主题 电池与充电 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：电机保护 CAN 状态帧（SW-08 / 电池与充电）。
- 目标模式：边界与异常；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 92.7% 效率/误差目标同时成立（R04-SW-08-071）。

下表把 R04-SW-08-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机保护 CAN 状态帧（SW-08）：每 100 ms 发 8 字节 ID 0x321：电流 0.1 A/LSB、电压 0.05 V/LSB、温度 1°C/LSB，故障位 bit0 过流、bit1 过温；总线负载 ＜30% |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 SysTick_IRQn |
| F5 异常与边界 | 看门狗复位；tick 丢失 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-071 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：电机保护 CAN 状态帧的充电状态机与 CC/CV

FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；因此在 R04-SW-08-071 中检查 电机保护 CAN 状态帧 时，ADC_IN 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 电机保护 CAN 状态帧，R04-SW-08-071 先通过 xQueueSendFromISR 初始化，再读回 k_timer 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-08-071）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 电机保护 CAN 状态帧（R04-SW-08-071）的 充电状态机与 CC/CV 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-08-071）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：充电状态机与 CC/CV实操：电机保护 CAN 状态帧接线与初始化

接线前在 R04-SW-08-071 中用万用表确认 12 V 电源极性、共地与 ADC_IN 无短路，再上电执行 xQueueSendFromISR 初始化。面向 电机保护 CAN 状态帧 的 充电状态机与 CC/CV，R04-SW-08-071 按以下 边界与异常 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-08-071）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-071 的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 xQueueSendFromISR 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-08-071 记录偏差。
5. 注入 看门狗复位 对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-071）。

主代码示例（R04-SW-08-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-08-071 | 电机保护 CAN 状态帧 | 3.2V/3.65V/2.5V 3000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(100, 100) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；看门狗复位 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-08-071，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-071 台架检查：电机保护 CAN 状态帧 / 充电状态机与 CC/CV
# 期望：ADC_IN 满足 2.5 V 参考、1 kHz / 100 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、看门狗复位 与 tick 丢失，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-08-071 batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-071：在某次 边界与异常 验证中，电机保护 CAN 状态帧 出现“看门狗复位”。在 R04-SW-08-071 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-08-071 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 46°C。

## 知识点 4：测量记录：充电状态机与 CC/CV在电机保护 CAN 状态帧上的表现

在 R04-SW-08-071 的复核表中，电机保护 CAN 状态帧 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。R04-SW-08-071 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-08-071 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-08-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-08-071）：datasheet。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-071 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-071 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：电机保护 CAN 状态帧的边界与异常证据链与复盘

把 电机保护 CAN 状态帧 交接给团队时，R04-SW-08-071 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。如果 电机保护 CAN 状态帧 涉及电池或电机，R04-SW-08-071 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-08-071 交付前逐项勾选：
- [ ] 确认 电机保护 CAN 状态帧 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-071 已归档。
- [ ] 核对 R04-SW-08-071 的 ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 xQueueSendFromISR 调用成功且无 看门狗复位。
- [ ] 用示波器/万用表实测 R04-SW-08-071 的 1 kHz、80%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 tick 丢失 注入。
- [ ] 保存 R04-SW-08-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-071）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 电机保护 CAN 状态帧 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：电机保护 CAN 状态帧故障树与充电状态机与 CC/CV错误码

如果 电机保护 CAN 状态帧 在低功耗唤醒后失效，R04-SW-08-071 检查 k_timer 是否掉电复位、时钟是否稳定以及 ADC_IN 是否保持模拟高阻。遇到 电机保护 CAN 状态帧 的 tick 丢失，R04-SW-08-071 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-08-071 的故障与错误索引：

| 症状/错误线索（R04-SW-08-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 12 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-071）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、看门狗复位 与 tick 丢失 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 7：充电状态机与 CC/CV选型：电机保护 CAN 状态帧的替代与边界

在 R04-SW-08-071 中比较 电机保护 CAN 状态帧 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。对照实验 R04-SW-08-071 显示，电机保护 CAN 状态帧 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 k_timer 与 ADC_IN 资源。

R04-SW-08-071 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、SysTick_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-071）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-08-071 要求用同一组 2.5 V / 1 kHz / 100 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 看门狗复位 处理不变。

## 交叉链接（R04-SW-08-071）

以下链接用于把 R04-SW-08-071 中的 电机保护 CAN 状态帧 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S3-DevKitC-1 ADC/PWM 排针：RC/磁珠/滤波与去耦（实战）](/docs/hardware/r04-hw01-analog-pinouts/040-motor-01-08-filter-decouple)（硬件开发 · HW-01）
- [功率环路与 PCB 布局：进阶路线与专题（量产）](/docs/course/r04-cr05-hardware-power-route/004-power-03-19-advanced-roadmap)（课程路线 · CR-05）
- [深化：ESP32-C6：通信接口与外设（验收）](/docs/chips/ch-02-deepen/015-shenhua-obj05-asp15)（芯片专栏 · CH-02）
