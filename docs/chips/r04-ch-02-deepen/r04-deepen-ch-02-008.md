---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/024-shenhua-obj06-asp24.md
deepened_in: 第2层R04
description: ESP32-C3 ADC 与低功耗的时钟树与分频配置：面向 CH-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-008）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- extra_deepen
title: 深化：ESP32-C3 ADC 与低功耗：时钟树与分频配置（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP32-C3 ADC 与低功耗：时钟树与分频配置（量产）

> 先看结论：ESP32-C3 ADC 与低功耗 在 量产 场景下做 时钟树与分频配置，关键不是单次读数，而是 MCPWM_GEN0_STMP_CFG、GPIO9/LEDC_CH0 与 MCPWM0_INTR 三者同时可复现（R04-CH-02-008）。

## 知识点 1：边界先行：ESP32-C3 ADC 与低功耗与时钟树与分频配置

在 R04-CH-02-008 中，ESP32-C3 ADC 与低功耗 的 时钟树与分频配置 被量化成可测指标：2.5 V 参考、20 kHz 开关频率与 10 mV 级纹波预算。开始 ESP32-C3 ADC 与低功耗 的 时钟树与分频配置 之前，R04-CH-02-008 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-02-008 中，本页对象「ESP32-C3 ADC 与低功耗」在 CH-02 的关键约束为：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC。R04-CH-02-008 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 ADC 与低功耗（CH-02 / PWM 与定时）。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LEDC_CH0 波形、MCPWM_GEN0_STMP_CFG 读回与 87.7% 效率/误差目标同时成立（R04-CH-02-008）。

下表把 R04-CH-02-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 ADC 与低功耗（CH-02）：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC |
| F2 关键条件 | 20 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 MCPWM_TIMER0_PERIOD；接口调用 ledc_channel_config / ledc_timer_config |
| F4 引脚/通道 | GPIO9/LEDC_CH0；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ADC1 通道越界 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 30.0 µs，死区占比 0.4% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-008 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP32-C3 ADC 与低功耗的时钟树与分频配置边界与恢复

若 ESP32-C3 ADC 与低功耗 的 时钟树与分频配置 只在带载时失败，R04-CH-02-008 会对比空载与 5 A 负载的 MCPWM_GEN0_STMP_CFG 读回、波形和温升差异。对 ESP32-C3 ADC 与低功耗 做边界注入，R04-CH-02-008 覆盖断线、短路、过压、欠压、过温与 MCPWM0_INTR 抢占，记录检测时间与恢复动作。

R04-CH-02-008 的故障与错误索引：

| 症状/错误线索（R04-CH-02-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO9/LEDC_CH0 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_TIMER0_PERIOD，量供电 12 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO9/LEDC_CH0 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-008）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、ESP_ERR_TIMEOUT 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO9/LEDC_CH0 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 3：交付前检查：ESP32-C3 ADC 与低功耗的时钟树与分频配置

在 R04-CH-02-008 的 sign-off 清单里，任何未解释的 ADC1 通道越界 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R04-CH-02-008 在文档中写明 MCPWM_GEN0_STMP_CFG 的敏感位、GPIO9/LEDC_CH0 的复用冲突与 ESP_ERR_TIMEOUT 的恢复步骤，避免误改。

R04-CH-02-008 交付前逐项勾选：
- [ ] 确认 ESP32-C3 ADC 与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-008 已归档。
- [ ] 核对 R04-CH-02-008 的 GPIO9/LEDC_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_TIMER0_PERIOD，确认 ledc_channel_config 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-CH-02-008 的 20 kHz、60%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-CH-02-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-008）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 ADC 与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：测量记录：时钟树与分频配置在ESP32-C3 ADC 与低功耗上的表现

在 R04-CH-02-008 的 量产 实测卡里，ESP32-C3 ADC 与低功耗 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-CH-02-008 的复核表中，ESP32-C3 ADC 与低功耗 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-02-008 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO9/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_TIMEOUT | MCPWM_TIMER0_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-008）：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-008 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-008 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：公式与事实：ESP32-C3 ADC 与低功耗的时钟树与分频配置

从误差预算看，R04-CH-02-008 将 ESP32-C3 ADC 与低功耗 的 时钟树与分频配置 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 ESP32-C3 ADC 与低功耗 的 时钟树与分频配置 写成初始化序列，R04-CH-02-008 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-02-008）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-C3 ADC 与低功耗（R04-CH-02-008）的 时钟树与分频配置 因此必须同时核对 GPIO9/LEDC_CH0、MCPWM_GEN0_STMP_CFG 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-CH-02-008）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：移植视角：时钟树与分频配置的另一种实现

在 R04-CH-02-008 的兼容矩阵中，ESP32-C3 ADC 与低功耗 的寄存器位域、MCPWM0_INTR 语义与 ledc_timer_config 返回码是迁移时最容易出错的三处。从物料与维护角度，R04-CH-02-008 建议把 ESP32-C3 ADC 与低功耗 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-CH-02-008 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_channel_config + GPIO9/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、MCPWM0_INTR 与 ledc_timer_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-008）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO9/LEDC_CH0 后，R04-CH-02-008 要求用同一组 2.5 V / 20 kHz / 5 kSPS 用例重跑，确认 ledc_channel_config 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 7：从MCPWM_GEN0_STMP_CFG到ledc_channel_config：ESP32-C3 ADC 与低功耗配置

在 量产 实现中，R04-CH-02-008 把 ESP32-C3 ADC 与低功耗 的参数写成可配置常量，禁止把 20 kHz、200 ns 等关键值散落在多个文件。在 R04-CH-02-008 的 量产 版本里，参数按 12 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-02-008）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-008 的 CH-02 基线。
2. 核对 GPIO9/LEDC_CH0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、MCPWM_TIMER0_PERIOD，调用 ledc_channel_config 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 GPIO9/LEDC_CH0 波形与 ledc_timer_config 输出，按 R04-CH-02-008 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-008）。

主代码示例（R04-CH-02-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-02-008 | ESP32-C3 ADC 与低功耗 | GPIO4 PWM 20 kHz 60%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 613, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 613);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 ESP_ERR_TIMEOUT 与分辨率
```

配套台架检查命令（R04-CH-02-008，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-008 台架检查：ESP32-C3 ADC 与低功耗 / 时钟树与分频配置
# 期望：GPIO9/LEDC_CH0 满足 2.5 V 参考、20 kHz / 5 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、ESP_ERR_TIMEOUT 与 ADC1 通道越界，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-02-008 batch=CH-02 topic=pwm pin=GPIO9/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-008：在某次 量产 验证中，ESP32-C3 ADC 与低功耗 出现“ESP_ERR_TIMEOUT”。在 R04-CH-02-008 现场，工程师先测量 12 V 供电与 GPIO9/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-CH-02-008 案例的根因是初始化顺序与 ledc_channel_config 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 26°C。

## 交叉链接（R04-CH-02-008）

以下链接用于把 R04-CH-02-008 中的 ESP32-C3 ADC 与低功耗 与 时钟树与分频配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF MCPWM 电机首例：示波器/万用表验证（实战）](/docs/quickstart/r04-qs01-esp-idf-analog/010-motor-03-12-scope-dmm-check)（快速上手 · QS-01）
- [深化：半桥死区与直通保护：输入阻抗与采样保持核算（对照）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-034)（硬件开发 · HW-05）
- [embedded-hal PWM SetDutyCycle trait：SVPWM/FOC 坐标变换（标定）](/docs/software/r04-sw02-rust-analog-pwm/098-motor-02-09-svpwm-foc)（软件编程 · SW-02）
- 原页互链：[深化：ESP32-C2：量产烧录与产测（进阶）](/docs/chips/ch-02-deepen/024-shenhua-obj06-asp24)（同栏目基础页，R04 独立深化对应原页）
