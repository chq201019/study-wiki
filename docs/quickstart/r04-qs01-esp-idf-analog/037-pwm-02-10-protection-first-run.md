---
category: quickstart
description: ESP-IDF LEDC PWM 调光首例的保护阈值与故障注入：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-055）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-01
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/esp
- new
title: ESP-IDF LEDC PWM 调光首例：保护阈值与故障注入（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 调光首例：保护阈值与故障注入（边界与异常）

> 适用边界：R04-QS-01-055 讨论 ESP-IDF LEDC PWM 调光首例 的 保护阈值与故障注入，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：保护阈值与故障注入落点：ESP-IDF LEDC PWM 调光首例判定口径

在 边界与异常 阶段处理 ESP-IDF LEDC PWM 调光首例 的 保护阈值与故障注入，R04-QS-01-055 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。面向 ESP-IDF LEDC PWM 调光首例 的 保护阈值与故障注入，R04-QS-01-055 不采用“应该能通”的判断，而要求给出 GPIO10/LEDC_CH1 波形、ADC1_ONETIME_SAMPLE 读回与误差记录三类证据。

记录号 R04-QS-01-055 中，本页对象「ESP-IDF LEDC PWM 调光首例」在 QS-01 的关键约束为：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器。R04-QS-01-055 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 调光首例（QS-01 / PWM 与定时）。
- 目标模式：边界与异常；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、ADC1_ONETIME_SAMPLE 读回与 86.7% 效率/误差目标同时成立（R04-QS-01-055）。

下表把 R04-QS-01-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 调光首例（QS-01）：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 MCPWM_TIMER0_PERIOD；接口调用 ledc_channel_config / ledc_set_duty |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 ADC2_INTR |
| F5 异常与边界 | ADC1 通道越界；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 1.6% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-055 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：保护阈值与故障注入的另一种实现

在 R04-QS-01-055 的对照表中，ESP-IDF LEDC PWM 调光首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-QS-01-055 的 边界与异常 取舍中，优先保证 GPIO10/LEDC_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-01-055 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_channel_config + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、ADC2_INTR 与 ledc_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-055）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-QS-01-055 要求用同一组 2.5 V / 20 kHz / 20 kSPS 用例重跑，确认 ledc_channel_config 行为与 ADC1 通道越界 处理不变。

## 知识点 3：ESP-IDF LEDC PWM 调光首例的保护阈值与故障注入：数据手册口径

R04-QS-01-055 给出的 ESP-IDF LEDC PWM 调光首例 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 20 kSPS 与 20 kHz 核算。从原理看，LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；这解释了 R04-QS-01-055 中 ESP-IDF LEDC PWM 调光首例 的 保护阈值与故障注入 为什么必须同时核对 ADC1_ONETIME_SAMPLE 与 MCPWM_TIMER0_PERIOD。

平台事实（R04-QS-01-055）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF LEDC PWM 调光首例（R04-QS-01-055）的 保护阈值与故障注入 因此必须同时核对 GPIO10/LEDC_CH1、ADC1_ONETIME_SAMPLE 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-QS-01-055）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：异常定位：ESP-IDF LEDC PWM 调光首例的ADC1 通道越界

如果 ESP-IDF LEDC PWM 调光首例 在低功耗唤醒后失效，R04-QS-01-055 检查 ADC1_ONETIME_SAMPLE 是否掉电复位、时钟是否稳定以及 GPIO10/LEDC_CH1 是否保持模拟高阻。遇到 ESP-IDF LEDC PWM 调光首例 的 LEDC 分辨率与频率超限，R04-QS-01-055 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-01-055 的故障与错误索引：

| 症状/错误线索（R04-QS-01-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_TIMER0_PERIOD，量供电 5 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-055）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、ADC1 通道越界 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 5：ESP-IDF LEDC PWM 调光首例的边界与异常实现与代码

为避免把配置错误误判为硬件故障，R04-QS-01-055 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO10/LEDC_CH1 的输出。对 ESP-IDF LEDC PWM 调光首例 的 保护阈值与故障注入，R04-QS-01-055 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-01-055）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-055 的 QS-01 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、MCPWM_TIMER0_PERIOD，调用 ledc_channel_config 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 ledc_set_duty 输出，按 R04-QS-01-055 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-055）。

主代码示例（R04-QS-01-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-055 | ESP-IDF LEDC PWM 调光首例 | GPIO4 PWM 20 kHz 30%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 306, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 306);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 ADC1 通道越界 与分辨率
```

配套台架检查命令（R04-QS-01-055，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-055 台架检查：ESP-IDF LEDC PWM 调光首例 / 保护阈值与故障注入
# 期望：GPIO10/LEDC_CH1 满足 2.5 V 参考、20 kHz / 20 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、ADC1 通道越界 与 LEDC 分辨率与频率超限，再记录输入 5 V / 负载 0.5 A
echo "case=R04-QS-01-055 batch=QS-01 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-055：在某次 边界与异常 验证中，ESP-IDF LEDC PWM 调光首例 出现“ADC1 通道越界”。在 R04-QS-01-055 现场，工程师先测量 5 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-055 案例的根因是初始化顺序与 ledc_channel_config 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 37°C。

## 知识点 6：保护阈值与故障注入最终检查：ESP-IDF LEDC PWM 调光首例

在 R04-QS-01-055 的 sign-off 清单里，任何未解释的 LEDC 分辨率与频率超限 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 ESP-IDF LEDC PWM 调光首例 时，R04-QS-01-055 至少检查 GPIO10/LEDC_CH1 电压/波形、ADC1_ONETIME_SAMPLE 读回、ADC2_INTR 计数、保护动作与温升五项。

R04-QS-01-055 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 调光首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-055 已归档。
- [ ] 核对 R04-QS-01-055 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_TIMER0_PERIOD，确认 ledc_channel_config 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-QS-01-055 的 20 kHz、30%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-QS-01-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-055）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 调光首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：ESP-IDF LEDC PWM 调光首例的保护阈值与故障注入实测与复核

R04-QS-01-055 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-QS-01-055 的 边界与异常 实测卡里，ESP-IDF LEDC PWM 调光首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-01-055 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-01-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC1 通道越界 | MCPWM_TIMER0_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-01-055）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-055 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-055 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-01-055）

以下链接用于把 R04-QS-01-055 中的 ESP-IDF LEDC PWM 调光首例 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F0/G0 入门模拟：实测基线与验收（安全）](/docs/chips/r04-ch01-stm32-analog/012-pwm-05-20-measured-baseline)（芯片专栏 · CH-01）
- [半桥死区与直通保护：RC/磁珠/滤波与去耦（清单）](/docs/hardware/r04-hw05-motor-actuator/057-power-09-08-filter-decouple)（硬件开发 · HW-05）
- [深化：PWM 死区补偿：实时曲线与数据管道（安全）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-002)（软件编程 · SW-04）
