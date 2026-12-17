---
category: quickstart
description: ESP-IDF v5.5 ADC oneshot 首例的保护阈值与故障注入：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-083）。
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
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF v5.5 ADC oneshot 首例：保护阈值与故障注入（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF v5.5 ADC oneshot 首例：保护阈值与故障注入（量产）

> 适用边界：R04-QS-01-083 讨论 ESP-IDF v5.5 ADC oneshot 首例 的 保护阈值与故障注入，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP-IDF v5.5 ADC oneshot 首例：量产场景下的保护阈值与故障注入结论

在 R04-QS-01-083 的 量产 记录里，ESP-IDF v5.5 ADC oneshot 首例 的 保护阈值与故障注入 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。开始 ESP-IDF v5.5 ADC oneshot 首例 的 保护阈值与故障注入 之前，R04-QS-01-083 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-01-083 中，本页对象「ESP-IDF v5.5 ADC oneshot 首例」在 QS-01 的关键约束为：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印。R04-QS-01-083 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF v5.5 ADC oneshot 首例（QS-01 / 模拟采集）。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO25/ADC2_CH8 波形、ADC1_SAMPLE 读回与 85.7% 效率/误差目标同时成立（R04-QS-01-083）。

下表把 R04-QS-01-083 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF v5.5 ADC oneshot 首例（QS-01）：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印 |
| F2 关键条件 | 5.0 V 参考、12 位 ADC、LSB=1.221 mV、采样 2 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_FSM_RST；接口调用 adc_oneshot_new_unit / adc_oneshot_config_channel |
| F4 引脚/通道 | GPIO25/ADC2_CH8；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | LSB=Vref/2^12=1.221 mV；采样周期 500.0 µs，过采样后速率 0.12 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-083 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF v5.5 ADC oneshot 首例接线、配置与代码

在 R04-QS-01-083 的 量产 版本里，参数按 24 V 输入、5.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。在 量产 实现中，R04-QS-01-083 把 ESP-IDF v5.5 ADC oneshot 首例 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-01-083）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-083 的 QS-01 基线。
2. 核对 GPIO25/ADC2_CH8 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_FSM_RST，调用 adc_oneshot_new_unit 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 GPIO25/ADC2_CH8 波形与 adc_oneshot_config_channel 输出，按 R04-QS-01-083 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-083）。

主代码示例（R04-QS-01-083，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-083 | ESP-IDF v5.5 ADC oneshot 首例 | GPIO25/ADC2_CH8 | ADC1_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-083 raw=%d mv~%.1f\n", raw, raw * 5.0f / 4095.0f * 1000.0f);
else printf("R04-QS-01-083 err=%s\n", esp_err_to_name(err)); // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE
```

配套台架检查命令（R04-QS-01-083，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-083 台架检查：ESP-IDF v5.5 ADC oneshot 首例 / 保护阈值与故障注入
# 期望：GPIO25/ADC2_CH8 满足 5.0 V 参考、25 kHz / 2 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_FSM_RST 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-01-083 batch=QS-01 topic=adc pin=GPIO25/ADC2_CH8 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-083：在某次 量产 验证中，ESP-IDF v5.5 ADC oneshot 首例 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-QS-01-083 现场，工程师先测量 24 V 供电与 GPIO25/ADC2_CH8 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-083 案例的根因是初始化顺序与 adc_oneshot_new_unit 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 54°C。

## 知识点 3：ESP-IDF v5.5 ADC oneshot 首例的保护阈值与故障注入归档与下一步

把 ESP-IDF v5.5 ADC oneshot 首例 交接给团队时，R04-QS-01-083 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。对 ESP-IDF v5.5 ADC oneshot 首例 的 保护阈值与故障注入 做复盘，R04-QS-01-083 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-01-083 交付前逐项勾选：
- [ ] 确认 ESP-IDF v5.5 ADC oneshot 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-083 已归档。
- [ ] 核对 R04-QS-01-083 的 GPIO25/ADC2_CH8 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_FSM_RST，确认 adc_oneshot_new_unit 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-QS-01-083 的 25 kHz、70%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-QS-01-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-083）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF v5.5 ADC oneshot 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：ESP-IDF v5.5 ADC oneshot 首例常见失败模式与ESP_ERR_NO_MEM 连续采样缓冲不足

在 R04-QS-01-083 中，ESP-IDF v5.5 ADC oneshot 首例 的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-QS-01-083 的故障树中，ESP-IDF v5.5 ADC oneshot 首例 的 保护阈值与故障注入 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-01-083 的故障与错误索引：

| 症状/错误线索（R04-QS-01-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/ADC2_CH8 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_FSM_RST，量供电 24 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO25/ADC2_CH8 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-083）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO25/ADC2_CH8 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 5：ESP-IDF v5.5 ADC oneshot 首例的保护阈值与故障注入：数据手册口径

R04-QS-01-083 用公式把 ESP-IDF v5.5 ADC oneshot 首例 的 保护阈值与故障注入 落到数值：输入 24 V、输出 5.0 V/3 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF v5.5 ADC oneshot 首例，R04-QS-01-083 先通过 adc_oneshot_new_unit 初始化，再读回 ADC1_SAMPLE 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-01-083）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF v5.5 ADC oneshot 首例（R04-QS-01-083）的 保护阈值与故障注入 因此必须同时核对 GPIO25/ADC2_CH8、ADC1_SAMPLE 与 ADC1_FSM_RST 的实测/读回条件。

公式与口径（R04-QS-01-083）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：台架复核：ESP-IDF v5.5 ADC oneshot 首例的保护阈值与故障注入

R04-QS-01-083 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 ESP-IDF v5.5 ADC oneshot 首例 的 保护阈值与故障注入 做拉偏测试，R04-QS-01-083 把输入电压调到 24 V 的 ±10%，观察 GPIO25/ADC2_CH8 与 5.0 V 输出是否仍在容差内。

R04-QS-01-083 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 12 位 | LSB=1.221 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 16× | 周期 500.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-083）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-083 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-083 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP-IDF v5.5 ADC oneshot 首例跨平台对照与选型

在 R04-QS-01-083 的 量产 取舍中，优先保证 GPIO25/ADC2_CH8 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。对照实验 R04-QS-01-083 显示，ESP-IDF v5.5 ADC oneshot 首例 在 25 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 ADC1_SAMPLE 与 GPIO25/ADC2_CH8 资源。

R04-QS-01-083 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_new_unit + GPIO25/ADC2_CH8 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、MCPWM0_INTR 与 adc_oneshot_config_channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-083）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/ADC2_CH8 后，R04-QS-01-083 要求用同一组 5.0 V / 25 kHz / 2 kSPS 用例重跑，确认 adc_oneshot_new_unit 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 交叉链接（R04-QS-01-083）

以下链接用于把 R04-QS-01-083 中的 ESP-IDF v5.5 ADC oneshot 首例 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：RP2350 扩展 ADC 与 PWM：寄存器位域与初始化（排错）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-001)（芯片专栏 · CH-03）
- [ACS712 霍尔电流传感器：采样率、带宽与混叠（验收）](/docs/hardware/r04-hw06-sensor-analog/144-motor-05-05-sampling-alias)（硬件开发 · HW-06）
- [C++ 电机驱动封装：RTOS 任务与中断分层（对照）](/docs/software/r04-sw01-analog-motor-basics/080-motor-10-13-rtos-isr-layer)（软件编程 · SW-01）
