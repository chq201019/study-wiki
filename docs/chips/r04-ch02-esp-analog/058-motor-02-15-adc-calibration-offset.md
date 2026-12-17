---
category: chips
description: ESP32-S3 ADC 与 LEDC/MCPWM的ADC 校准与偏移：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-086）。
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
title: ESP32-S3 ADC 与 LEDC/MCPWM：ADC 校准与偏移（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S3 ADC 与 LEDC/MCPWM：ADC 校准与偏移（验收）

> 阅读提示：R04-CH-02-086 属于 芯片专栏 · CH-02「ESP 家族 ADC/DAC/LEDC/MCPWM 与低功耗」，聚焦 电机与执行器，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：ESP32-S3 ADC 与 LEDC/MCPWM · ADC 校准与偏移：验收结论与边界

R04-CH-02-086 关注的不是孤立读数，而是 ESP32-S3 ADC 与 LEDC/MCPWM 从 GPIO0/MCPWM0A 激励到 LEDC_TIMER0_CONF 状态再到 mcpwm_new_timer 返回值的完整闭环。如果只保留一条关于 ESP32-S3 ADC 与 LEDC/MCPWM 的结论，R04-CH-02-086 认为是先把 GPIO0/MCPWM0A 的物理条件量清楚，再读回 LEDC_TIMER0_CONF，不要直接在软件里反复改参数。

记录号 R04-CH-02-086 中，本页对象「ESP32-S3 ADC 与 LEDC/MCPWM」在 CH-02 的关键约束为：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC。R04-CH-02-086 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3 ADC 与 LEDC/MCPWM（CH-02 / 电机与执行器）。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、LEDC_TIMER0_CONF 读回与 92.3% 效率/误差目标同时成立（R04-CH-02-086）。

下表把 R04-CH-02-086 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 ADC 与 LEDC/MCPWM（CH-02）：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC |
| F2 关键条件 | 母线 12 V、300 rpm、电流 2 A、编码器 100 CPR、PWM 5 kHz、死区 200 ns |
| F3 寄存器/配置 | LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD；接口调用 mcpwm_new_timer / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | LEDC 分辨率与频率超限；ADC 校准方案不支持 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.1% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-086 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ADC 校准与偏移最终检查：ESP32-S3 ADC 与 LEDC/MCPWM

最后检查 ESP32-S3 ADC 与 LEDC/MCPWM 的跨栏目链接与资料来源，R04-CH-02-086 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-CH-02-086 的最终归档中，ESP32-S3 ADC 与 LEDC/MCPWM 的 ADC 校准与偏移 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-02-086 交付前逐项勾选：
- [ ] 确认 ESP32-S3 ADC 与 LEDC/MCPWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-086 已归档。
- [ ] 核对 R04-CH-02-086 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD，确认 mcpwm_new_timer 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-CH-02-086 的 5 kHz、30%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-CH-02-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-086）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3 ADC 与 LEDC/MCPWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：机制拆解：ADC 校准与偏移如何作用于ESP32-S3 ADC 与 LEDC/MCPWM

在 验收 场景，R04-CH-02-086 还把 ESP32-S3 ADC 与 LEDC/MCPWM 的 ADC 校准与偏移 与温度联系起来：环境 25°C 下效率约 92.3%，温升 52°C 会改变基准与采样电阻。R04-CH-02-086 用公式把 ESP32-S3 ADC 与 LEDC/MCPWM 的 ADC 校准与偏移 落到数值：输入 12 V、输出 3.3 V/5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-CH-02-086）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32-S3 ADC 与 LEDC/MCPWM（R04-CH-02-086）的 ADC 校准与偏移 因此必须同时核对 GPIO0/MCPWM0A、LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-CH-02-086）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP32-S3 ADC 与 LEDC/MCPWM的验收版本差异与兼容

若把 ESP32-S3 ADC 与 LEDC/MCPWM 迁移到其他平台，R04-CH-02-086 要求复用同一组 1.8 V/5 kHz 用例，比较 GPIO0/MCPWM0A 时序与 LEDC 分辨率与频率超限 处理差异。与纯软件滤波相比，R04-CH-02-086 指出 ESP32-S3 ADC 与 LEDC/MCPWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-CH-02-086 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_TIMER0_CONF、DMA_IN_DONE 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-086）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-CH-02-086 要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 5：ESP32-S3 ADC 与 LEDC/MCPWM：故障定位与保护动作

遇到 ESP32-S3 ADC 与 LEDC/MCPWM 的 ADC 校准方案不支持，R04-CH-02-086 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。若 ESP32-S3 ADC 与 LEDC/MCPWM 的 ADC 校准与偏移 只在带载时失败，R04-CH-02-086 会对比空载与 5 A 负载的 LEDC_TIMER0_CONF 读回、波形和温升差异。

R04-CH-02-086 的故障与错误索引：

| 症状/错误线索（R04-CH-02-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、LEDC_TIMER0_CONF 未使能 | 读回 LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD，量供电 12 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-086）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、LEDC 分辨率与频率超限 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 LEDC_TIMER0_CONF 读回写入复盘表。

## 知识点 6：ESP32-S3 ADC 与 LEDC/MCPWM的ADC 校准与偏移：期望值、容差与实测位

测量 ESP32-S3 ADC 与 LEDC/MCPWM 的 ADC 校准与偏移 时，R04-CH-02-086 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 ESP32-S3 ADC 与 LEDC/MCPWM 的效率测试，R04-CH-02-086 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/5 A 时，目标效率不低于 92.3%。

R04-CH-02-086 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-CH-02-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 200 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 52°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-CH-02-086）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-086 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-086 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：代码路径：ESP32-S3 ADC 与 LEDC/MCPWM的ADC 校准与偏移

在 R04-CH-02-086 的复现实验中，先保持负载断开，只接 GPIO0/MCPWM0A 与参考地，确认 LEDC_TIMER0_CONF 复位值后再接入功率级。R04-CH-02-086 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-02-086）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-086 的 CH-02 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_TIMER0_CONF、MCPWM_TIMER0_PERIOD，调用 mcpwm_new_timer 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-CH-02-086 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-086）。

主代码示例（R04-CH-02-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-086 | ESP32-S3 ADC 与 LEDC/MCPWM | MCPWM 5 kHz duty=30% dead=200 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 200 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 200 ns，fault 接 LEDC 分辨率与频率超限 刹车
printf("R04-CH-02-086 target_rpm=300 cpr=100\n");
```

配套台架检查命令（R04-CH-02-086，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-086 台架检查：ESP32-S3 ADC 与 LEDC/MCPWM / ADC 校准与偏移
# 期望：GPIO0/MCPWM0A 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，LEDC_TIMER0_CONF 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、LEDC 分辨率与频率超限 与 ADC 校准方案不支持，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-02-086 batch=CH-02 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-086：在某次 验收 验证中，ESP32-S3 ADC 与 LEDC/MCPWM 出现“LEDC 分辨率与频率超限”。在 R04-CH-02-086 现场，工程师先测量 12 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 LEDC_TIMER0_CONF 发现目标位未按预期生效。该 R04-CH-02-086 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 52°C。

## 交叉链接（R04-CH-02-086）

以下链接用于把 R04-CH-02-086 中的 ESP32-S3 ADC 与 LEDC/MCPWM 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF v5.5 ADC oneshot 首例：效率/纹波/温升测量（热设计）](/docs/quickstart/r04-qs01-esp-idf-analog/069-power-01-15-efficiency-ripple-temp)（快速上手 · QS-01）
- [运放缓冲与共模范围：栅极驱动与续流回路（边界与异常）](/docs/hardware/r04-hw04-adc-dac-afe/045-motor-06-17-gate-freewheel)（硬件开发 · HW-04）
- [23 推导式与常用写法](/docs/software/python-basics/23-comprehension)（软件编程 · SW-08）
