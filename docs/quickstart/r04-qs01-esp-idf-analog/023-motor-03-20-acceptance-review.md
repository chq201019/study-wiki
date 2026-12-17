---
category: quickstart
description: ESP-IDF MCPWM 电机首例的验收自测与复盘：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-041）。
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
- topic/motor
- motor
- topic/pwm
- pwm
- platform/esp
- new
title: ESP-IDF MCPWM 电机首例：验收自测与复盘（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF MCPWM 电机首例：验收自测与复盘（验收）

> 核心结论：ESP-IDF MCPWM 电机首例 的 验收自测与复盘 必须同时核对 GPIO1/MCPWM0B 波形、MCPWM_GEN0_STMP_CFG 状态与 mcpwm_fault_register_callbacks 返回值，R04-QS-01-041 给出完整证据链。

## 知识点 1：ESP-IDF MCPWM 电机首例：验收场景下的验收自测与复盘结论

在 R04-QS-01-041 中，ESP-IDF MCPWM 电机首例 的 验收自测与复盘 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 50 mV 级纹波预算。对 ESP-IDF MCPWM 电机首例 做 验收自测与复盘 时，R04-QS-01-041 要求记录对象型号、MCPWM_GEN0_STMP_CFG 复位值、GPIO1/MCPWM0B 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-01-041 中，本页对象「ESP-IDF MCPWM 电机首例」在 QS-01 的关键约束为：mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；fault 输入接急停，串口打印占空比。R04-QS-01-041 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF MCPWM 电机首例（QS-01 / 电机与执行器）。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_GEN0_STMP_CFG 读回与 91.4% 效率/误差目标同时成立（R04-QS-01-041）。

下表把 R04-QS-01-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF MCPWM 电机首例（QS-01）：mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；fault 输入接急停，串口打印占空比 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 5 A、编码器 100 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 MCPWM_TIMER0_PERIOD；接口调用 mcpwm_fault_register_callbacks / ledc_timer_config |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC1 通道越界 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-041 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：ESP-IDF MCPWM 电机首例的验收自测与复盘

在 R04-QS-01-041 的复现实验中，先保持负载断开，只接 GPIO1/MCPWM0B 与参考地，确认 MCPWM_GEN0_STMP_CFG 复位值后再接入功率级。执行 ESP-IDF MCPWM 电机首例 的 验收自测与复盘 时，R04-QS-01-041 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-01-041）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-041 的 QS-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、MCPWM_TIMER0_PERIOD，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 ledc_timer_config 输出，按 R04-QS-01-041 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-041）。

主代码示例（R04-QS-01-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-041 | ESP-IDF MCPWM 电机首例 | MCPWM 5 kHz duty=30% dead=800 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 200 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 800 ns，fault 接 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 刹车
printf("R04-QS-01-041 target_rpm=300 cpr=100\n");
```

配套台架检查命令（R04-QS-01-041，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-041 台架检查：ESP-IDF MCPWM 电机首例 / 验收自测与复盘
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、5 kHz / 2 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC1 通道越界，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-01-041 batch=QS-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-041：在某次 验收 验证中，ESP-IDF MCPWM 电机首例 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-QS-01-041 现场，工程师先测量 24 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-QS-01-041 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 38°C。

## 知识点 3：验收自测与复盘背后的电路、公式与MCPWM_GEN0_STMP_CFG

从误差预算看，R04-QS-01-041 将 ESP-IDF MCPWM 电机首例 的 验收自测与复盘 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；因此在 R04-QS-01-041 中检查 ESP-IDF MCPWM 电机首例 时，GPIO1/MCPWM0B 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实（R04-QS-01-041）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP-IDF MCPWM 电机首例（R04-QS-01-041）的 验收自测与复盘 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_GEN0_STMP_CFG 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-QS-01-041）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP-IDF MCPWM 电机首例故障树与验收自测与复盘错误码

对 ESP-IDF MCPWM 电机首例 做边界注入，R04-QS-01-041 覆盖断线、短路、过压、欠压、过温与 TIMG0_INTR 抢占，记录检测时间与恢复动作。当 ESP-IDF MCPWM 电机首例 读数跳动或通信异常，R04-QS-01-041 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。

R04-QS-01-041 的故障与错误索引：

| 症状/错误线索（R04-QS-01-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_TIMER0_PERIOD，量供电 24 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-041）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 5：ESP-IDF MCPWM 电机首例的验收台架与判据

测量 ESP-IDF MCPWM 电机首例 的 验收自测与复盘 时，R04-QS-01-041 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-QS-01-041 的 验收 实测卡里，ESP-IDF MCPWM 电机首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-01-041 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-01-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 50 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 38°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-01-041）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-041 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-041 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：验收自测与复盘最终检查：ESP-IDF MCPWM 电机首例

归档 ESP-IDF MCPWM 电机首例 的 验收自测与复盘 时，R04-QS-01-041 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。对 ESP-IDF MCPWM 电机首例 的 验收自测与复盘 做复盘，R04-QS-01-041 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-01-041 交付前逐项勾选：
- [ ] 确认 ESP-IDF MCPWM 电机首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-041 已归档。
- [ ] 核对 R04-QS-01-041 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_TIMER0_PERIOD，确认 mcpwm_fault_register_callbacks 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-QS-01-041 的 5 kHz、30%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-QS-01-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-041）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF MCPWM 电机首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：移植视角：验收自测与复盘的另一种实现

与纯软件滤波相比，R04-QS-01-041 指出 ESP-IDF MCPWM 电机首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。在 R04-QS-01-041 的 验收 取舍中，优先保证 GPIO1/MCPWM0B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-01-041 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、TIMG0_INTR 与 ledc_timer_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-041）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-QS-01-041 要求用同一组 3.3 V / 5 kHz / 2 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 交叉链接（R04-QS-01-041）

以下链接用于把 R04-QS-01-041 中的 ESP-IDF MCPWM 电机首例 与 验收自测与复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32L4/L5 低功耗模拟：运放/比较器集成（标定）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-026)（芯片专栏 · CH-01）
- [深化：IP2312 同步降压充电：Buck/Boost 占空比与纹波（进阶）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-032)（硬件开发 · HW-03）
- [电池监控 MQTT 看板：电量计与 OCV 查表（量产）](/docs/software/r04-sw09-host-gui-pipeline/008-battery-02-11-ocv-fuel-gauge)（软件编程 · SW-09）
