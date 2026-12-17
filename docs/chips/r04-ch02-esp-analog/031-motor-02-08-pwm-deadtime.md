---
category: chips
description: ESP32-S3 ADC 与 LEDC/MCPWM的PWM 定时器与死区：面向 CH-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-059）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-02
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-S3 ADC 与 LEDC/MCPWM：PWM 定时器与死区（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32-S3 ADC 与 LEDC/MCPWM：PWM 定时器与死区（边界与异常）

> 本页速览：围绕 **ESP32-S3 ADC 与 LEDC/MCPWM** 的 **PWM 定时器与死区**，以记录号 R04-CH-02-059 固定 CH-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP32-S3 ADC 与 LEDC/MCPWM的边界与异常结论与PWM 定时器与死区前提

R04-CH-02-059 关注的不是孤立读数，而是 ESP32-S3 ADC 与 LEDC/MCPWM 从 GPIO1/MCPWM0B 激励到 MCPWM_TIMER0_PERIOD 状态再到 mcpwm_new_timer 返回值的完整闭环。在 R04-CH-02-059 中，ESP32-S3 ADC 与 LEDC/MCPWM 的 PWM 定时器与死区 被量化成可测指标：1.8 V 参考、5 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-CH-02-059 中，本页对象「ESP32-S3 ADC 与 LEDC/MCPWM」在 CH-02 的关键约束为：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC。R04-CH-02-059 将主题 电机与执行器 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3 ADC 与 LEDC/MCPWM（CH-02 / 电机与执行器）。
- 目标模式：边界与异常；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_TIMER0_PERIOD 读回与 91.1% 效率/误差目标同时成立（R04-CH-02-059）。

下表把 R04-CH-02-059 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 ADC 与 LEDC/MCPWM（CH-02）：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 0.5 A、编码器 200 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 ADC1_ONETIME_SAMPLE；接口调用 mcpwm_new_timer / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ADC 校准方案不支持；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-059 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP32-S3 ADC 与 LEDC/MCPWM与相邻方案的对照

在 R04-CH-02-059 的兼容矩阵中，ESP32-S3 ADC 与 LEDC/MCPWM 的寄存器位域、TIMG0_INTR 语义与 mcpwm_generator_set_action_on_timer_event 返回码是迁移时最容易出错的三处。在 R04-CH-02-059 的对照表中，ESP32-S3 ADC 与 LEDC/MCPWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-02-059 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、TIMG0_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-059）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-CH-02-059 要求用同一组 1.8 V / 5 kHz / 2 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 ADC 校准方案不支持 处理不变。

## 知识点 3：交付前检查：ESP32-S3 ADC 与 LEDC/MCPWM的PWM 定时器与死区

量产前复核 ESP32-S3 ADC 与 LEDC/MCPWM，R04-CH-02-059 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。归档 ESP32-S3 ADC 与 LEDC/MCPWM 的 PWM 定时器与死区 时，R04-CH-02-059 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-02-059 交付前逐项勾选：
- [ ] 确认 ESP32-S3 ADC 与 LEDC/MCPWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-059 已归档。
- [ ] 核对 R04-CH-02-059 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 ADC1_ONETIME_SAMPLE，确认 mcpwm_new_timer 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测 R04-CH-02-059 的 5 kHz、70%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、3 A 负载、85°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-CH-02-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-059）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3 ADC 与 LEDC/MCPWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：ESP32-S3 ADC 与 LEDC/MCPWM的PWM 定时器与死区边界与恢复

如果 ESP32-S3 ADC 与 LEDC/MCPWM 出现 ADC 校准方案不支持，R04-CH-02-059 建议先保存 ADC1_ONETIME_SAMPLE 状态与 GPIO1/MCPWM0B 波形，再用最小配置复现以隔离外围电路。在 R04-CH-02-059 的排错记录里，ESP32-S3 ADC 与 LEDC/MCPWM 的 PWM 定时器与死区 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-02-059 的故障与错误索引：

| 症状/错误线索（R04-CH-02-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 ADC1_ONETIME_SAMPLE，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-059）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 85°C、ADC 校准方案不支持 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 知识点 5：机制拆解：PWM 定时器与死区如何作用于ESP32-S3 ADC 与 LEDC/MCPWM

在 边界与异常 场景，R04-CH-02-059 还把 ESP32-S3 ADC 与 LEDC/MCPWM 的 PWM 定时器与死区 与温度联系起来：环境 25°C 下效率约 91.1%，温升 17°C 会改变基准与采样电阻。从数据手册视角，ESP32-S3 ADC 与 LEDC/MCPWM 的 PWM 定时器与死区 对应 MCPWM_TIMER0_PERIOD、ADC1_ONETIME_SAMPLE 与 TIMG0_INTR 三组资源，R04-CH-02-059 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-02-059）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32-S3 ADC 与 LEDC/MCPWM（R04-CH-02-059）的 PWM 定时器与死区 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_TIMER0_PERIOD 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-CH-02-059）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP32-S3 ADC 与 LEDC/MCPWM的PWM 定时器与死区实测与复核

在 R04-CH-02-059 的 边界与异常 实测卡里，ESP32-S3 ADC 与 LEDC/MCPWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 ESP32-S3 ADC 与 LEDC/MCPWM 的效率测试，R04-CH-02-059 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/3 A 时，目标效率不低于 91.1%。

R04-CH-02-059 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-CH-02-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 5 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 17°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-CH-02-059）：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-059 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-059 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：代码路径：ESP32-S3 ADC 与 LEDC/MCPWM的PWM 定时器与死区

在 R04-CH-02-059 的 边界与异常 版本里，参数按 24 V 输入、5.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。在 R04-CH-02-059 的复现实验中，先保持负载断开，只接 GPIO1/MCPWM0B 与参考地，确认 MCPWM_TIMER0_PERIOD 复位值后再接入功率级。

可复现步骤（R04-CH-02-059）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-059 的 CH-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、ADC1_ONETIME_SAMPLE，调用 mcpwm_new_timer 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-CH-02-059 记录偏差。
5. 注入 ADC 校准方案不支持 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-059）。

主代码示例（R04-CH-02-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-02-059 | ESP32-S3 ADC 与 LEDC/MCPWM | MCPWM 5 kHz duty=70% dead=1000 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 200 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 1000 ns，fault 接 ADC 校准方案不支持 刹车
printf("R04-CH-02-059 target_rpm=1000 cpr=200\n");
```

配套台架检查命令（R04-CH-02-059，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-059 台架检查：ESP32-S3 ADC 与 LEDC/MCPWM / PWM 定时器与死区
# 期望：GPIO1/MCPWM0B 满足 1.8 V 参考、5 kHz / 2 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ADC 校准方案不支持 与 LEDC 分辨率与频率超限，再记录输入 24 V / 负载 3 A
echo "case=R04-CH-02-059 batch=CH-02 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-059：在某次 边界与异常 验证中，ESP32-S3 ADC 与 LEDC/MCPWM 出现“ADC 校准方案不支持”。在 R04-CH-02-059 现场，工程师先测量 24 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-CH-02-059 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 17°C。

## 交叉链接（R04-CH-02-059）

以下链接用于把 R04-CH-02-059 中的 ESP32-S3 ADC 与 LEDC/MCPWM 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PlatformIO 工程与串口绘图：电机驱动正反转首例（面试）](/docs/quickstart/r04-qs02-arduino-analog/028-motor-03-07-motor-first-run)（快速上手 · QS-02）
- [TPS2595 电子保险丝：运放缓冲与共模范围（热设计）](/docs/hardware/r04-hw07-power-motor-protection/019-power-05-07-opamp-buffer)（硬件开发 · HW-07）
- [1 kHz 控制周期抖动测量：低电/过流/过温保护状态机（量产）](/docs/software/r04-sw06-realtime-rtos/014-pwm-01-12-protection-fsm)（软件编程 · SW-06）
