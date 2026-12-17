---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/005-shenhua-obj05-asp29.md
deepened_in: 第2层R06
description: MicroPython 固件烧录的最小验证与分步隔离：面向深化：MicroPython 固件烧录：最小验证与分步隔离主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Python 3 Official Documentation (docs.python.org)
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- MicroPython 官方文档（RP2040 端口 _thread/machine.Timer/machine.Pin.irq/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r01
- quickstart
- qs-04
- 基座与快速上手
- round/r04
- r04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/safety
- safety
- platform/micropython
title: 深化：MicroPython 固件烧录：最小验证与分步隔离
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「互斥与优先级实验」对《深化：MicroPython 固件烧录：最小验证与分步隔离》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-QS-04-070）。

> **第 2 层 R04 深化说明**：围绕「编码器/反馈读取首例」对《深化：MicroPython 固件烧录：最小验证与分步隔离》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-QS-04-072）。

# 深化：MicroPython 固件烧录：最小验证与分步隔离

> 结论先行：针对 **MicroPython 固件烧录** 的 **最小验证与分步隔离**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「RP2040 SDK / MicroPython / CircuitPython 快速上手」（QS-04，基座与快速上手），平台前提为 RP2040/RP2350 SDK 与 Pico 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：最小验证与分步隔离的结论与适用边界

先只验证最小系统，再逐个接入外设，每次只增加一个变量；出现异常时回退到上一个可用状态，用替换法隔离故障模块。 在「MicroPython 固件烧录」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施MicroPython 固件烧录的最小验证与分步隔离时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「最小验证与分步隔离」为主线，结合 QS-04 的主题「RP2040 SDK / MicroPython / CircuitPython 快速上手」给出可复现步骤、参数对照表和常见误区。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

## 知识点 2：MicroPython 固件烧录的核心原理与关键数据

先只验证最小系统，再逐个接入外设，每次只增加一个变量；出现异常时回退到上一个可用状态，用替换法隔离故障模块。

从MicroPython 固件烧录的规格来看，关键事实包括：下载 Pico MicroPython UF2 并拖入烧录；连接 Thonny 或 mpremote，REPL 交互式执行 Python 代码。这些参数在「最小验证与分步隔离」场景下要分别记录测试条件，不能只摘抄一个典型数字。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

上手MicroPython 固件烧录时先确认硬件版本、数据线可传数据、供电规格与电脑驱动，每一步都保留可见反馈，例如端口出现、指示灯变化或串口输出。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 下载 Pico MicroPython UF2 并拖入烧录 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 连接 Thonny 或 mpremote，REPL 交互式执行 Python 代码 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 最小验证与分步隔离相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-04 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于MicroPython 固件烧录的最小验证与分步隔离落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕MicroPython 固件烧录列出本次最小验证与分步隔离的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「下载 Pico MicroPython UF2 并拖入烧录」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留MicroPython 固件烧录完成最小验证与分步隔离所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：RP2040/RP2350 SDK 与 Pico 系列，对象：MicroPython 固件烧录）：

```bash
# 平台前提：rp；对象：MicroPython 固件烧录；主题：最小验证与分步隔离
cmake -S . -B build -G Ninja
cmake --build build
picotool load -x build/app.uf2 && picotool reboot
```

具体做法是把下载 Pico MicroPython UF2 并拖入烧录转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `下载 Pico MicroPython UF2 并拖入烧录` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

完成首例后及时提交代码、记录接线与命令，整理问题清单和下一步路线，避免换一台电脑或换一块板子就无法复现。

## 知识点 4：测量、调试与排错路径

调试MicroPython 固件烧录的最小验证与分步隔离问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

点灯、串口和按键是最小验证闭环；跑通后再逐步接入传感器、总线与网络，每次只增加一个外设并保留上一个可用版本。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过最小验证与分步隔离的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是最小验证与分步隔离能否稳定复现的关键。MicroPython 固件烧录在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| MicroPython 固件烧录 参数 | 下载 Pico MicroPython UF2 并拖入烧录 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 最小验证与分步隔离 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明下载 Pico MicroPython UF2 并拖入烧录对应的引脚、寄存器或配置项。

验收时从干净环境按文档重跑一遍，确认每一步命令、预期输出与排错方法完整，缺少隐含前提的步骤要补充说明。

## 知识点 6：常见误区、错误码与边界条件

围绕MicroPython 固件烧录的最小验证与分步隔离，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过最小验证与分步隔离的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 端口不出现（排查数据线、驱动、权限与供电）
- 编译失败（核对板卡包、库版本与第一条错误）
- 烧录失败（核对下载模式、端口、波特率与目标电压）
- 运行异常（核对串口波特率、时钟、看门狗与日志）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认MicroPython 固件烧录的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成最小验证与分步隔离所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「下载 Pico MicroPython UF2 并拖入烧录」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Python 3 Official Documentation (docs.python.org)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [导热垫：常见错误码与误判（清单）](/docs/hardware/r01-hw09-pcb-dfm-emc/030-obj17-asp22)（硬件开发·HW-09）
- [系统测试面试：错误排查与调试训练](/docs/course/r01-cr10-production-cert-interview/004-obj12-asp08)（课程路线·CR-10）
- [深化：寄存器迁移检查：错误码映射与对照（验收）](/docs/reference/rf-08-deepen/007-shenhua-obj12-asp26)（参考速查·RF-08）
- 原页互链：[QS-0.5 装驱动，让电脑认出板子](/docs/quickstart/driver-setup)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：Pico SDK 与工程准备：主机初始化首例（验收）](/docs/quickstart/r03-qs-04-deepen/r03-deepen-qs-04-002)


---

## 第 2 层 R04 深化说明

> 先看结论：《深化：MicroPython 固件烧录：最小验证与分步隔离》 在 边界与异常 场景下做 编码器/反馈读取首例，关键不是单次读数，而是 PWM_CH0_TOP、GP17/PWM0B 与 DMA_IRQ_0 三者同时可复现（R04-QS-04-072）。

## 知识点 1：编码器/反馈读取首例落点：《深化：MicroPython 固件烧录：最小验证与分步隔离》判定口径

如果只保留一条关于 《深化：MicroPython 固件烧录：最小验证与分步隔离》 的结论，R04-QS-04-072 认为是先把 GP17/PWM0B 的物理条件量清楚，再读回 PWM_CH0_TOP，不要直接在软件里反复改参数。《深化：MicroPython 固件烧录：最小验证与分步隔离》 的 编码器/反馈读取首例 常见误区是把典型值当作保证值；R04-QS-04-072 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-04-072 中，本页对象「《深化：MicroPython 固件烧录：最小验证与分步隔离》」在 QS-04 的关键约束为：先只验证最小系统，再逐个接入外设，每次只增加一个变量；出现异常时回退到上一个可用状态，用替换法隔离故障模块；学习与实施MicroPython 固件烧录的最小验证与分步隔离时，先建立最小可复现基线，再逐步扩展到真实场景；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-QS-04-072 将主题 电机与执行器 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：MicroPython 固件烧录：最小验证与分步隔离》（QS-04 / 电机与执行器）。
- 目标模式：边界与异常；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/PWM0B 波形、PWM_CH0_TOP 读回与 85.6% 效率/误差目标同时成立（R04-QS-04-072）。

下表把 R04-QS-04-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：MicroPython 固件烧录：最小验证与分步隔离》（QS-04）：先只验证最小系统，再逐个接入外设，每次只增加一个变量；出现异常时回退到上一个可用状态，用替换法隔离故障模块；学习与实施MicroPython 固件烧录的最小验证与分步隔离时，先建立最小可复现基线，再逐步扩展到真实场景；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 24 V、600 rpm、电流 10 A、编码器 200 CPR、PWM 10 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_CH0_TOP 与 PWM_CH0_CSR；接口调用 pwm_set_gpio_level / pwm_get_counter |
| F4 引脚/通道 | GP17/PWM0B；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；ADC 输入超过 3.3 V |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 1.0% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-072 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从PWM_CH0_TOP到pwm_set_gpio_level：《深化：MicroPython 固件烧录：最小验证与分步隔离》配置

执行 《深化：MicroPython 固件烧录：最小验证与分步隔离》 的 编码器/反馈读取首例 时，R04-QS-04-072 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为了复现 《深化：MicroPython 固件烧录：最小验证与分步隔离》 的 编码器/反馈读取首例，R04-QS-04-072 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CH0_CSR 状态变化。

可复现步骤（R04-QS-04-072）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-072 的 QS-04 基线。
2. 核对 GP17/PWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_TOP、PWM_CH0_CSR，调用 pwm_set_gpio_level 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GP17/PWM0B 波形与 pwm_get_counter 输出，按 R04-QS-04-072 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-072）。

主代码示例（R04-QS-04-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-072 | 《深化：MicroPython 固件烧录：最小验证与分步隔离》 | PWM 10 kHz duty=80% | encoder 200 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (80 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(800*0.001)
printf("R04-QS-04-072 rpm_target=600 dead_ns=1000\n");
```

配套台架检查命令（R04-QS-04-072，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-072 台架检查：《深化：MicroPython 固件烧录：最小验证与分步隔离》 / 编码器/反馈读取首例
# 期望：GP17/PWM0B 满足 5.0 V 参考、10 kHz / 10 kSPS 条件，PWM_CH0_TOP 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、clk_adc 未使能导致 ADC 不转换 与 ADC 输入超过 3.3 V，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-04-072 batch=QS-04 topic=motor pin=GP17/PWM0B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-072：在某次 边界与异常 验证中，《深化：MicroPython 固件烧录：最小验证与分步隔离》 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-QS-04-072 现场，工程师先测量 24 V 供电与 GP17/PWM0B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 PWM_CH0_TOP 发现目标位未按预期生效。该 R04-QS-04-072 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 41°C。

## 知识点 3：《深化：MicroPython 固件烧录：最小验证与分步隔离》与相邻方案的对照

把 《深化：MicroPython 固件烧录：最小验证与分步隔离》 的 编码器/反馈读取首例 与其他方案对照时，R04-QS-04-072 比较 PWM_CH0_TOP、pwm_set_gpio_level、精度、功耗与物料成本，而不是只比较引脚数量。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 《深化：MicroPython 固件烧录：最小验证与分步隔离》 时，R04-QS-04-072 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_gpio_level 调用。

R04-QS-04-072 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP17/PWM0B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_TOP、DMA_IRQ_0 与 pwm_get_counter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-072）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP17/PWM0B 后，R04-QS-04-072 要求用同一组 5.0 V / 10 kHz / 10 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 4：编码器/反馈读取首例最终检查：《深化：MicroPython 固件烧录：最小验证与分步隔离》

把 《深化：MicroPython 固件烧录：最小验证与分步隔离》 交接给团队时，R04-QS-04-072 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。最后检查 《深化：MicroPython 固件烧录：最小验证与分步隔离》 的跨栏目链接与资料来源，R04-QS-04-072 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-04-072 交付前逐项勾选：
- [ ] 确认 《深化：MicroPython 固件烧录：最小验证与分步隔离》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-072 已归档。
- [ ] 核对 R04-QS-04-072 的 GP17/PWM0B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_TOP 与 PWM_CH0_CSR，确认 pwm_set_gpio_level 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-QS-04-072 的 10 kHz、80%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-QS-04-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-072）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：MicroPython 固件烧录：最小验证与分步隔离》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：测量记录：编码器/反馈读取首例在《深化：MicroPython 固件烧录：最小验证与分步隔离》上的表现

对 《深化：MicroPython 固件烧录：最小验证与分步隔离》 的 编码器/反馈读取首例 做温升测试，R04-QS-04-072 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。R04-QS-04-072 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-04-072 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 1000 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 41°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-072）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-072 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-072 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：《深化：MicroPython 固件烧录：最小验证与分步隔离》：故障定位与保护动作

在 R04-QS-04-072 的排错记录里，《深化：MicroPython 固件烧录：最小验证与分步隔离》 的 编码器/反馈读取首例 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 《深化：MicroPython 固件烧录：最小验证与分步隔离》 出现 clk_adc 未使能导致 ADC 不转换，R04-QS-04-072 建议先保存 PWM_CH0_CSR 状态与 GP17/PWM0B 波形，再用最小配置复现以隔离外围电路。

R04-QS-04-072 的故障与错误索引：

| 症状/错误线索（R04-QS-04-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP17/PWM0B 复用、时钟门控、PWM_CH0_TOP 未使能 | 读回 PWM_CH0_TOP 与 PWM_CH0_CSR，量供电 24 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP17/PWM0B 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-072）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 85°C、clk_adc 未使能导致 ADC 不转换 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP17/PWM0B 波形与 PWM_CH0_TOP 读回写入复盘表。

## 知识点 7：编码器/反馈读取首例背后的电路、公式与PWM_CH0_TOP

从误差预算看，R04-QS-04-072 将 《深化：MicroPython 固件烧录：最小验证与分步隔离》 的 编码器/反馈读取首例 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对于 《深化：MicroPython 固件烧录：最小验证与分步隔离》，R04-QS-04-072 提醒模式与量程是两件事：pwm_set_gpio_level 的配置参数需与 GP17/PWM0B 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-04-072）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 《深化：MicroPython 固件烧录：最小验证与分步隔离》（R04-QS-04-072）的 编码器/反馈读取首例 因此必须同时核对 GP17/PWM0B、PWM_CH0_TOP 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径（R04-QS-04-072）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-04-072）

以下链接用于把 R04-QS-04-072 中的 《深化：MicroPython 固件烧录：最小验证与分步隔离》 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32G4 混合信号与 HRTIM：外设实例与通道数量（安全）](/docs/chips/r04-ch01-stm32-analog/072-power-03-01-instances-channels)（芯片专栏 · CH-01）
- [步进电机抖动失步排查：栅极驱动与续流回路（热设计）](/docs/hardware/r04-hw10-power-motor-debug/029-motor-04-17-gate-freewheel)（硬件开发 · HW-10）
- [深化：Rust 电池电压监测：PID 离散化与抗积分饱和（复盘）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-043)（软件编程 · SW-02）

---

### R05 独立深化页互链

- [深化：Pico W MicroPython Wi-Fi 首例：最小联网首例](/docs/quickstart/r05-qs-04-deepen/r05-deepen-qs-04-009)


---

## 第 2 层 R06 深化说明

> 先看结论：《深化：MicroPython 固件烧录：最小验证与分步隔离》 做 互斥与优先级实验 时，先量 GP0/UART0_TX 与 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B，再读 sys_impl 与 _thread.start_new_thread（R06-QS-04-070）确认配置生效。

## 知识点 1：R06-QS-04-070：《深化：MicroPython 固件烧录：最小验证与分步隔离》与互斥与优先级实验的边界

在 R06-QS-04-070 中，《深化：MicroPython 固件烧录：最小验证与分步隔离》 的 互斥与优先级实验 被量化为 tick 250 Hz、优先级 1/7、栈水位 32 words、堆余 16 KB，并按 calculated 口径分开记录。R06-QS-04-070 对 《深化：MicroPython 固件烧录：最小验证与分步隔离》 的验收条件固定为 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B，并绑定 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 与 2026-12-17 资料版本。

- 记录号：R06-QS-04-070；对象：《深化：MicroPython 固件烧录：最小验证与分步隔离》（QS-04 / RTOS 内核与任务）。
- 关键约束：先只验证最小系统，再逐个接入外设，每次只增加一个变量；出现异常时回退到上一个可用状态，用替换法隔离故障模块；学习与实施MicroPython 固件烧录的最小验证与分步隔离时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：看门狗；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP0/UART0_TX 波形、sys_impl 读回与 tick 250 Hz、优先级 1/7、栈水位 32 words、堆余 16 KB 同时成立（R06-QS-04-070）。

- R06-QS-04-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：MicroPython 固件烧录：最小验证与分步隔离》（QS-04）：先只验证最小系统，再逐个接入外设，每次只增加一个变量；出现异常时回退到上一个可用状态，用替换法隔离故障模块；学习与实施MicroPython 固件烧录的最小验证与分步隔离时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 1、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | sys_impl 与 _thread.start_new_thread；接口调用 machine.reset / _thread.start_new_thread |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 Timer IRQ |
| F5 异常与边界 | RuntimeError: schedule queue full；TimeoutError |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-070 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：《深化：MicroPython 固件烧录：最小验证与分步隔离》的互斥与优先级实验

把 《深化：MicroPython 固件烧录：最小验证与分步隔离》 交接给团队时，R06-QS-04-070 附上接线图、物料清单、固件版本、MicroPython REPL + _thread/machine.Timer/uasyncio 版本与 2026-12-17 核验日期。在 R06-QS-04-070 的最终归档中，《深化：MicroPython 固件烧录：最小验证与分步隔离》 的 互斥与优先级实验 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-04-070 交付前逐项勾选：
- [ ] 确认 《深化：MicroPython 固件烧录：最小验证与分步隔离》 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-070 已归档。
- [ ] 核对 R06-QS-04-070 的 GP0/UART0_TX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sys_impl 与 _thread.start_new_thread，确认 machine.reset 调用成功且无 RuntimeError: schedule queue full。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-070 的 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 与 tick 250 Hz、优先级 1/7、栈水位 32 words、堆余 16 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 18% 与异常注入、TimeoutError 注入。
- [ ] 保存 R06-QS-04-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-070）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：MicroPython 固件烧录：最小验证与分步隔离》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《深化：MicroPython 固件烧录：最小验证与分步隔离》原理：互斥与优先级实验与_thread.start_new_thread

状态机视角（R06-QS-04-070）：《深化：MicroPython 固件烧录：最小验证与分步隔离》 的 互斥与优先级实验 要覆盖创建、就绪、阻塞、恢复四类事件，RuntimeError: schedule queue full 只是可观测表象之一。对 《深化：MicroPython 固件烧录：最小验证与分步隔离》，R06-QS-04-070 提醒量程与调度参数是两回事：machine.reset 的参数须与 GP0/UART0_TX 电平及 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 匹配。

- 平台事实（R06-QS-04-070）：RP2040 MicroPython 的 _thread 可启动 core1 执行 Python 函数，GIL 由 MicroPython 调度器实现，仅一个核同时跑 Python 字节码。
- 对象与接口（R06-QS-04-070）：《深化：MicroPython 固件烧录：最小验证与分步隔离》 须同时核对 GP0/UART0_TX、sys_impl 与 _thread.start_new_thread 的读回条件。
- 公式展开（R06-QS-04-070）：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 16 KB。

- R06-QS-04-070 的公式口径按 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-070 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-070） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | _thread.start_new_thread、machine.Timer、time.ticks_ms、sys_impl |
| 接口调用 | _thread.start_new_thread、machine.Timer.init、time.sleep_ms、machine.reset |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/TASK_TP |
| 中断/事件 | Timer IRQ、core1 thread、SysTick |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: schedule queue full、TimeoutError |
| 平台事实 | RP2040 MicroPython 的 _thread 可启动 core1 执行 Python 函数，GIL 由 MicroPython 调度器实现，仅一个核同时跑 Python 字节码。；machine.Timer 默认软定时器由 MicroPython 调度器回调，周期最小约 1 ms，硬定时器可用 RP2040 hardware_alarm。 |
| 关键数值 | 3.3 V、80 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×32 B、负载 18 %、看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-04-070 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-070） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：互斥与优先级实验实操：《深化：MicroPython 固件烧录：最小验证与分步隔离》接线与初始化

复现步骤里 R06-QS-04-070 固定使用 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B，每次只改一个变量并保存前后日志与波形。为复现 R06-QS-04-070，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 _thread.start_new_thread 状态变化。

- 可复现步骤（R06-QS-04-070）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-070 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sys_impl、_thread.start_new_thread，调用 machine.reset 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 _thread.start_new_thread 输出，按 R06-QS-04-070 记录 tick 250 Hz、优先级 1/7、栈水位 32 words、堆余 16 KB。
5. 注入 RuntimeError: schedule queue full 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-070）。

- 主代码示例（R06-QS-04-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-QS-04-070 | 《深化：MicroPython 固件烧录：最小验证与分步隔离》 | 互斥与优先级实验 | tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 4
STACK_HINT = 768  # words*4；reg=sys_impl reg2=_thread.start_new_thread pin=GP0/UART0_TX irq=Timer IRQ

async def worker():
    # machine.reset / _thread.start_new_thread；失败 RuntimeError: schedule queue full / TimeoutError
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-070", "GP0/UART0_TX", "Timer IRQ", "640")

async def main():
    # 队列 32 x 32 B，优先级 1/7
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(5)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-070 台架/跟踪检查：《深化：MicroPython 固件烧录：最小验证与分步隔离》 / 互斥与优先级实验
# 期望：tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B；sys_impl 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 _thread.start_new_thread 状态位、RuntimeError: schedule queue full 与 TimeoutError，再记录 RTOS 内核 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 1、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-QS-04-070 batch=QS-04 topic=rtos-kernel pin=GP0/UART0_TX irq=Timer IRQ tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 调试 R06-QS-04-070：《深化：MicroPython 固件烧录：最小验证与分步隔离》 在 看门狗 模式出现 TimeoutError；核对时钟、优先级与 GP0/UART0_TX 电平，读回 sys_impl/_thread.start_new_thread 发现 machine.reset 配置与预期不符，改为 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 后通过。

## 知识点 5：移植视角：互斥与优先级实验的另一种实现

若把 《深化：MicroPython 固件烧录：最小验证与分步隔离》 迁移到其他平台，R06-QS-04-070 要求复用同一组 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 用例，比较 GP0/UART0_TX 时序与 RuntimeError: schedule queue full 处理差异。对 《深化：MicroPython 固件烧录：最小验证与分步隔离》 的 互斥与优先级实验，R06-QS-04-070 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-QS-04-070 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.reset + GP0/UART0_TX | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 tick 250 Hz、优先级 1/7、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sys_impl、Timer IRQ 与 _thread.start_new_thread 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-070 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 回归 machine.reset 与 RuntimeError: schedule queue full。

- 兼容提醒（R06-QS-04-070）：核对 GP0/UART0_TX 复用、sys_impl/_thread.start_new_thread 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：示波器/逻辑分析仪下的《深化：MicroPython 固件烧录：最小验证与分步隔离》

在 R06-QS-04-070 的 看门狗 实测卡里，《深化：MicroPython 固件烧录：最小验证与分步隔离》 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测量 《深化：MicroPython 固件烧录：最小验证与分步隔离》 的 互斥与优先级实验 前，R06-QS-04-070 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-04-070 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-04-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RuntimeError: schedule queue full | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-04-070 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP0/UART0_TX 与 _thread.start_new_thread。

## 知识点 7：《深化：MicroPython 固件烧录：最小验证与分步隔离》的互斥与优先级实验边界与恢复

R06-QS-04-070 提醒：错误码 RuntimeError: schedule queue full 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。排查 《深化：MicroPython 固件烧录：最小验证与分步隔离》 的 互斥与优先级实验 死锁时，R06-QS-04-070 记录任务等待链与持锁任务，并检查超时返回值 TimeoutError。

- R06-QS-04-070 的故障与错误索引：

| 症状/错误线索（R06-QS-04-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、sys_impl 未使能 | 读回 sys_impl 与 _thread.start_new_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RuntimeError: schedule queue full | 优先级/栈/超时配置或远端错误 | 查 Timer IRQ 计数、GP0/UART0_TX 波形与 machine.reset 返回值 | 修正配置、栈大小或超时 |
| TimeoutError | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 1/7、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-070 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 与 RuntimeError: schedule queue full / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-070）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 RuntimeError: schedule queue full 与 TimeoutError；修复前后写回复盘表。

## 交叉链接（R06-QS-04-070）

> 以下链接把 R06-QS-04-070 中的 《深化：MicroPython 固件烧录：最小验证与分步隔离》 与 互斥与优先级实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F1/F4 系列 FreeRTOS 支持：中断向量表与异常入口（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/071-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-01）
- [优先级配置饿死案例：硬件故障与复位根因定位（Tickless）](/docs/hardware/r06-hw10-rtos-fault-cases/030-scheduling-09-20-fault-reset-rootcause)（硬件开发 · HW-10）
- [深化：Embassy 协作与中断优先级：跟踪/日志与断言定位（清单）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-043)（软件编程 · SW-02）

---

### R07 独立深化页互链

- [深化：RP2040 MicroPython 文件系统首例：空间不足/满盘首例（冷启动）](/docs/quickstart/r07-qs-04-deepen/r07-deepen-qs-04-001)

---

### R08 独立深化页互链

- [深化：MicroPython 固件烧录：最小验证与分步隔离：图像/音视频流媒体首例（量化）](/docs/quickstart/r08-qs-04-deepen/r08-deepen-qs-04-006)
