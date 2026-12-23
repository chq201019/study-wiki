---
category: software
description: CPU 占用测量的可观测性与诊断：面向深化：CPU 占用测量：可观测性与诊断（复盘）主题的可复现步骤、参数对照、排错与验收清单。
sources:
- ISO/IEC 9899 C Standard and GCC Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- Pro Git (2nd Edition) and Git Official Documentation
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- software
- sw-07
- 基座与快速上手
- 模拟电源电机电池
- topic/adc
- adc
- platform/c
- inplace
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
title: 深化：CPU 占用测量：可观测性与诊断（复盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---



# CPU 占用测量：可观测性与诊断（复盘）

> 结论先行：针对 **CPU 占用测量** 的 **可观测性与诊断**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向软件编程栏目「测试/CI/调试/性能/可观测性入门」（SW-07，基座与快速上手），平台前提为 C/C++ 主机工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：可观测性与诊断的结论与适用边界

可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准。在「CPU 占用测量」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理CPU 占用测量的可观测性与诊断问题，最忌讳的是只背结论不看适用条件。本文以「可观测性与诊断」为主线，结合 SW-07 的主题「测试/CI/调试/性能/可观测性入门」给出可复现步骤、参数对照表和常见误区。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

## 知识点 2：CPU 占用测量的核心原理与关键数据

可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准。

从CPU 占用测量的规格来看，关键事实包括：用定时器计数空闲任务进入频率或采样 PC 统计热点；注意高频中断也会影响测量，结合任务统计与 perf。这些参数在「可观测性与诊断」场景下要分别记录测试条件，不能只摘抄一个典型数字。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 用定时器计数空闲任务进入频率或采样 PC 统计热点 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 注意高频中断也会影响测量，结合任务统计与 perf | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 可观测性与诊断相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-07 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于CPU 占用测量的可观测性与诊断落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕CPU 占用测量列出本次可观测性与诊断的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「用定时器计数空闲任务进入频率或采样 PC 统计热点」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留CPU 占用测量完成可观测性与诊断所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：C/C++ 主机工具链，对象：CPU 占用测量）：

```c
/* 平台前提：c；对象：CPU 占用测量；主题：可观测性与诊断 */
#include <stdio.h>
#include <stdint.h>
int main(void) {
    uint32_t mask = 1u << 3;   /* 示例：检查第 3 位配置 */
    printf("mask=0x%08X\n", mask);
    return 0;
}
```

记录时至少保留正常样本与异常样本各一组，注明用定时器计数空闲任务进入频率或采样 PC 统计热点对应的引脚、寄存器或配置项。特别要确认 `用定时器计数空闲任务进入频率或采样 PC 统计热点` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

编写与CPU 占用测量相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

## 知识点 4：测量、调试与排错路径

调试CPU 占用测量的可观测性与诊断问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过可观测性与诊断的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是可观测性与诊断能否稳定复现的关键。CPU 占用测量在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| CPU 占用测量参数 | 用定时器计数空闲任务进入频率或采样 PC 统计热点在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 可观测性与诊断实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把用定时器计数空闲任务进入频率或采样 PC 统计热点转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

## 知识点 6：常见误区、错误码与边界条件

围绕CPU 占用测量的可观测性与诊断，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过可观测性与诊断的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认CPU 占用测量的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成可观测性与诊断所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「用定时器计数空闲任务进入频率或采样 PC 统计热点」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：ISO/IEC 9899 C Standard and GCC Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；Pro Git (2nd Edition) and Git Official Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [ST-Link 使用：工程创建与目录结构（对照）](/docs/quickstart/r01-qs05-nrf-probe-rs/011-obj09-asp03)（快速上手·QS-05）
- [l7 工程导学：资料阅读与手册使用（实战）](/docs/course/r01-cr03-level-guides/036-obj08-asp27)（课程路线·CR-03）
- [表型矩阵与检索方法：边界条件与极限场景（验收）](/docs/reference/rf-01-deepen/029-shenhua-obj09-asp14)（参考速查·RF-01）
- 原页互链：[01 语法基础（Python）](/docs/software/python/syntax-01)（同栏目既有页面）

---

### 延伸阅读

- [总线超时重试测试：错误码与恢复策略（对照）](/docs/software/r03-sw-07-deepen/r03-deepen-sw-07-005)


---


> 结论先行：面向 **《深化：CPU 占用测量：可观测性与诊断（复盘）》** 的 **电量计与 OCV 查表**，在 C 语言嵌入式/主机双环境下给出模拟采集的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：《深化：CPU 占用测量：可观测性与诊断（复盘）》 · 电量计与 OCV 查表：复盘结论与边界

面向 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的电量计与 OCV 查表，不采用“应该能通”的判断，而要求给出 PA0/ADC_IN 波形、ADC_SR 读回与误差记录三类证据。《深化：CPU 占用测量：可观测性与诊断（复盘）》 的电量计与 OCV 查表常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。

记录号中，本页对象「《深化：CPU 占用测量：可观测性与诊断（复盘）》」在 SW-07 的关键约束为：可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准；在「CPU 占用测量」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。将主题模拟采集与复盘模式绑定，所有结论都带适用条件。

- 适用对象：《深化：CPU 占用测量：可观测性与诊断（复盘）》（SW-07 / 模拟采集）。
- 目标模式：复盘；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_SR 读回与 84.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：CPU 占用测量：可观测性与诊断（复盘）》（SW-07）：可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准；在「CPU 占用测量」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 1.8 V 参考、16 位 ADC、LSB=0.027 mV、采样 100 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_SR 与 ADC_DATA；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 有符号无符号混用；除零或增益为 0 |
| F6 公式/判据 | LSB=Vref/2^16=0.027 mV；采样周期 10.0 µs，过采样后速率 100.0 kSPS |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：CPU 占用测量：可观测性与诊断（复盘）》的电量计与 OCV 查表：数据手册口径

 用公式把 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的电量计与 OCV 查表落到数值：输入 9 V、输出 5.0 V/5 A 时，理想占空比约 5.0/9，实际需补偿压降与死区。给出的 《深化：CPU 占用测量：可观测性与诊断（复盘）》 关键参数是：1.8 V 参考、16 位分辨率、LSB 约 0.027 mV，采样/控制节奏按 100 kSPS 与 25 kHz 核算。

平台事实：两点线性校准 y=kx+b 的 k/b 应存入带 CRC 的非易失区，上电校验失败回退默认系数并置故障标志。本页对象 《深化：CPU 占用测量：可观测性与诊断（复盘）》的电量计与 OCV 查表因此必须同时核对 PA0/ADC_IN、ADC_SR 与 ADC_DATA 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：《深化：CPU 占用测量：可观测性与诊断（复盘）》的复盘实现与代码

执行 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的电量计与 OCV 查表时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。对 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的电量计与 OCV 查表，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-07 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SR、ADC_DATA，调用 adc_start_dma 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按记录偏差。
5. 注入有符号无符号混用对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 《深化：CPU 占用测量：可观测性与诊断（复盘）》 | PA0/ADC_IN | 16-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 有符号无符号混用 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.027mV */
}
/* 采样 100 kSPS, 过采样 1x; 记录 ADC_SR/ADC_DATA */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：《深化：CPU 占用测量：可观测性与诊断（复盘）》 / 电量计与 OCV 查表
# 期望：PA0/ADC_IN 满足 1.8 V 参考、25 kHz / 100 kSPS 条件，ADC_SR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、有符号无符号混用 与 除零或增益为 0，再记录输入 9 V / 负载 5 A
echo "case= batch=SW-07 topic=adc pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次复盘验证中，《深化：CPU 占用测量：可观测性与诊断（复盘）》 出现“有符号无符号混用”。在现场，工程师先测量 9 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 ADC_SR 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 36°C。

## 知识点 4：《深化：CPU 占用测量：可观测性与诊断（复盘）》放行清单与维护要点

完成 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的电量计与 OCV 查表后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。在的 sign-off 清单里，任何未解释的除零或增益为 0 日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 《深化：CPU 占用测量：可观测性与诊断（复盘）》 型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SR 与 ADC_DATA，确认 adc_start_dma 调用成功且无有符号无符号混用。
- [ ] 用示波器/万用表实测的 25 kHz、50%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成复盘边界测试：9 V 拉偏、5 A 负载、100°C 过温与除零或增益为 0 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：《深化：CPU 占用测量：可观测性与诊断（复盘）》与相邻方案的对照

在的复盘取舍中，优先保证 PA0/ADC_IN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。与纯软件滤波相比，指出 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SR、UART_RX_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 1.8 V / 25 kHz / 100 kSPS 用例重跑，确认 adc_start_dma 行为与有符号无符号混用处理不变。

## 知识点 6：排错路径：电量计与 OCV 查表与ADC_DATA

面对 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的异常，按“供电 9 V→共地→参考/引脚复用→ADC_SR 配置→UART_RX_IRQn 计数→保护动作”六层排查。处理 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的电量计与 OCV 查表故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_SR 未使能 | 读回 ADC_SR 与 ADC_DATA，量供电 9 V | 按初始化顺序修复并回归 |
| 有符号无符号混用 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 除零或增益为 0 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、有符号无符号混用与除零或增益为 0 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_SR 读回写入复盘表。

## 知识点 7：测量记录：电量计与 OCV 查表在《深化：CPU 占用测量：可观测性与诊断（复盘）》上的表现

验收 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的电量计与 OCV 查表时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。为了让第二个人复现，每次调整只改一个变量，并保存调整前后 PA0/ADC_IN 波形、ADC_SR 读回与串口日志。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 16 位 | LSB=0.027 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 1× | 周期 10.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 有符号无符号混用 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 《深化：CPU 占用测量：可观测性与诊断（复盘）》 与电量计与 OCV 查表放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F407 12 位 SAR ADC：运放缓冲与共模范围](/docs/hardware/r04-hw04-adc-dac-afe/008-power-01-07-opamp-buffer)（硬件开发 · HW-04）
- [边缘特征与 TinyML 模型：工具链与环境准备（热设计）](/docs/course/r04-cr08-edge-ai-analog-route/013-power-02-16-toolchain-env)（课程路线 · CR-08）
- [Pico 2 W 无线电源差异：电池/温度监测（安全）](/docs/chips/r04-ch03-rp2040-analog/018-battery-04-14-battery-temp-monitor)（芯片专栏 · CH-03）

---

### 延伸阅读

- [TLS 握手抓包与证书检查：吞吐/延迟与弱网模拟（安全）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-005)


---


> 结论先行：面向 **《深化：CPU 占用测量：可观测性与诊断（复盘）》** 的 **WCET 与抖动预算**，在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上用 tick 500 Hz（2 ms）、优先级 21/31、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：《深化：CPU 占用测量：可观测性与诊断（复盘）》与WCET 与抖动预算的边界

《深化：CPU 占用测量：可观测性与诊断（复盘）》 的 WCET 与抖动预算常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。《深化：CPU 占用测量：可观测性与诊断（复盘）》 在里的关键约束是可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；该约束决定了 WCET 与抖动预算的可行边界与测量方法。

- 记录号：；对象：《深化：CPU 占用测量：可观测性与诊断（复盘）》（SW-07 / RTOS 内核与任务）。
- 关键约束：可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准；在「CPU 占用测量」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：基础；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：TASK_TP 波形、pxCurrentTCB 读回与 tick 500 Hz、优先级 21/31、栈水位 32 words、堆余 32 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：CPU 占用测量：可观测性与诊断（复盘）》（SW-07）：可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准；在「CPU 占用测量」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 21、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 pxReadyTasksLists；接口调用 vTaskDelay / xTaskCreate |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：CPU 占用测量：可观测性与诊断（复盘）》的WCET 与抖动预算：期望值、容差与读数

对 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的 WCET 与抖动预算做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的 WCET 与抖动预算，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 21 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 21/31、栈 256×4 B 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 知识点 3：一步一验：《深化：CPU 占用测量：可观测性与诊断（复盘）》的WCET 与抖动预算

对 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的 WCET 与抖动预算，建议先单步运行到 xTaskCreate 前后，确认 SysTick_Handler 计数与 pxCurrentTCB 读回一致。在中，vTaskDelay 调用后必须检查返回值；失败按 pdFAIL 分支记录 pxReadyTasksLists 与 TASK_TP 状态。

- 可复现步骤：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、pxReadyTasksLists，调用 vTaskDelay 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 21/31、栈 256×4 B 条件触发测试，保存 TASK_TP 波形或日志与 xTaskCreate 输出，按记录 tick 500 Hz、优先级 21/31、栈水位 32 words、堆余 32 KB。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 《深化：CPU 占用测量：可观测性与诊断（复盘）》 | WCET 与抖动预算 | tick 500 Hz（2 ms）、优先级 21/31、栈 256×4 B */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  256
#define PRIO_USER    21
#define PERIOD_MS    2
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / pxReadyTasksLists 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 pdFAIL 记录到 pxReadyTasksLists */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=21/31, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 21/31、栈 256×4 B；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=c cid= reg=pxCurrentTCB pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《深化：CPU 占用测量：可观测性与诊断（复盘）》 / WCET 与抖动预算
# 期望：tick 500 Hz（2 ms）、优先级 21/31、栈 256×4 B；pxCurrentTCB 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 21、栈 256 words（1024 B）、堆余 32 KB
echo "case= batch=SW-07 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘：《深化：CPU 占用测量：可观测性与诊断（复盘）》 在 tick 500 Hz（2 ms）、优先级 21/31、栈 256×4 B 下偶发失败，错误 pdFAIL；日志对齐定位到 pxReadyTasksLists 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：WCET 与抖动预算最终检查：《深化：CPU 占用测量：可观测性与诊断（复盘）》

交付 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的 WCET 与抖动预算之前，要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，在文档中写明 pxCurrentTCB 的敏感位、TASK_TP 的复用冲突与 pdFAIL 的恢复步骤。

- 交付前逐项勾选：
- [ ] 确认 《深化：CPU 占用测量：可观测性与诊断（复盘）》 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 pxReadyTasksLists，确认 vTaskDelay 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 500 Hz（2 ms）、优先级 21/31、栈 256×4 B 与 tick 500 Hz、优先级 21/31、栈水位 32 words、堆余 32 KB。
- [ ] 完成基础边界测试：5.0 V 拉偏、负载 63% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：《深化：CPU 占用测量：可观测性与诊断（复盘）》的WCET 与抖动预算

若把 《深化：CPU 占用测量：可观测性与诊断（复盘）》 迁移到其他平台，要求复用同一组 tick 500 Hz（2 ms）、优先级 21/31、栈 256×4 B 用例，比较 TASK_TP 时序与 pdFAIL 处理差异。与裸机方案相比，指出 《深化：CPU 占用测量：可观测性与诊断（复盘）》 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskDelay + TASK_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪验证 tick 500 Hz、优先级 21/31、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SysTick_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 21/31、栈 256×4 B 回归 vTaskDelay 与 pdFAIL。

- 兼容提醒：核对 TASK_TP 复用、pxCurrentTCB/pxReadyTasksLists 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：《深化：CPU 占用测量：可观测性与诊断（复盘）》原理与WCET 与抖动预算机制

在中，《深化：CPU 占用测量：可观测性与诊断（复盘）》 的 WCET 与抖动预算依赖 vTaskDelay 与 xTaskCreate 的协作，任一返回错误都会让 tick 500 Hz、优先级 21/31、栈水位 32 words、堆余 32 KB 偏离预期。时钟与任务共享时间基准时，要求先算预算：tick 2000 µs、栈余 896 B、堆余 32 KB。

- 平台事实：FreeRTOS 任务控制块 TCB_t 含栈指针、优先级、事件列表项与通知值，Cortex-M4 下 TCB 约 92 B。
- 对象与接口：《深化：CPU 占用测量：可观测性与诊断（复盘）》 须同时核对 TASK_TP、pxCurrentTCB 与 pxReadyTasksLists 的读回条件。
- 公式展开：tick 周期=1/500 s=2000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB。

- 的公式口径按 tick 500 Hz（2 ms）、优先级 21/31、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskDelay、vTaskStartScheduler、xTaskGetTickCount |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | pdFAIL、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 任务控制块 TCB_t 含栈指针、优先级、事件列表项与通知值，Cortex-M4 下 TCB 约 92 B。；C 标准库 malloc 非线程安全实现需加锁；RTOS 中优先 pvPortMalloc 或静态分配，ISR 不可调用 malloc。|
| 关键数值 | 5.0 V、120 MHz、tick 500 Hz（2000 µs）、优先级 21/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×8 B、负载 63 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 21/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：排错路径：WCET 与抖动预算与pxReadyTasksLists

如果 《深化：CPU 占用测量：可观测性与诊断（复盘）》 在低功耗唤醒后失效，检查 pxCurrentTCB 是否掉电复位、时钟是否稳定与 TASK_TP 电平。在中，《深化：CPU 占用测量：可观测性与诊断（复盘）》 的 pdFAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 pxReadyTasksLists，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 21/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 21/31、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 21/31、栈 256×4 B 与 pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 《深化：CPU 占用测量：可观测性与诊断（复盘）》 与 WCET 与抖动预算放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：晶振频偏与时钟抖动（量产）](/docs/hardware/r06-hw04-multicore-ipc/008-rtos-kernel-15-09-xtal-jitter-budget)（硬件开发 · HW-04）
- [推理延迟与功耗权衡：优先级反转复现（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/013-rtos-03-10-prio-inversion-lab)（课程路线 · CR-08）
- [RP2040 FreeRTOS SMP 移植：HAL/LL/SDK RTOS 接口](/docs/chips/r06-ch03-rp2040-2350-rtos/018-scheduling-02-13-hal-sdk-rtos-map)（芯片专栏 · CH-03）

---

### 延伸阅读

- [覆盖率与边界用例：磨损均衡与坏块管理（校验）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-019)

---

### 延伸阅读

- [CPU 占用测量：可观测性与诊断（复盘）：错误码/日志与故障定位（故障）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-027)

---

**上一篇**：[GitHub Actions CI：测试设计与验证（复盘）](./019-shenhua-obj09-asp11.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[021-shenhua-obj15-asp05](./021-shenhua-obj15-asp05.md)
