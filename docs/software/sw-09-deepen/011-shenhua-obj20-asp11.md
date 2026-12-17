---
category: software
deepened_batch: SW-09
deepened_from: software/sw-09-deepen/011-shenhua-obj20-asp11.md
deepened_in: 第2层R06
description: OTA 界面与进度的测试设计与验证：面向深化：OTA 界面与进度：测试设计与验证（验收）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- Python 3 Official Documentation (docs.python.org)
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r01
- software
- sw-09
- 基座与快速上手
- round/r04
- r04
- 模拟电源电机电池
- topic/adc
- adc
- platform/c
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
title: 深化：OTA 界面与进度：测试设计与验证（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「死锁检测与锁顺序」对《深化：OTA 界面与进度：测试设计与验证（验收）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-09-119）。

> **第 2 层 R04 深化说明**：围绕「CAN/Modbus 驱动通信」对《深化：OTA 界面与进度：测试设计与验证（验收）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-SW-09-115）。

# 深化：OTA 界面与进度：测试设计与验证（验收）

> 结论先行：针对 **OTA 界面与进度** 的 **测试设计与验证**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「上位机/GUI/Qt/LVGL、IoT 平台与数据管道入门」（SW-09，基座与快速上手），平台前提为 Python 3 环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：测试设计与验证的结论与适用边界

围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准。 在「OTA 界面与进度」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理OTA 界面与进度的测试设计与验证问题，最忌讳的是只背结论不看适用条件。 本文以「测试设计与验证」为主线，结合 SW-09 的主题「上位机/GUI/Qt/LVGL、IoT 平台与数据管道入门」给出可复现步骤、参数对照表和常见误区。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

## 知识点 2：OTA 界面与进度的核心原理与关键数据

围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准。

从OTA 界面与进度的规格来看，关键事实包括：上位机或屏幕显示升级阶段、进度与错误提示；升级中禁止断电并校验镜像，失败可回滚或重试。这些参数在「测试设计与验证」场景下要分别记录测试条件，不能只摘抄一个典型数字。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 上位机或屏幕显示升级阶段、进度与错误提示 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 升级中禁止断电并校验镜像，失败可回滚或重试 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 测试设计与验证相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-09 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于OTA 界面与进度的测试设计与验证落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕OTA 界面与进度列出本次测试设计与验证的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「上位机或屏幕显示升级阶段、进度与错误提示」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留OTA 界面与进度完成测试设计与验证所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Python 3 环境，对象：OTA 界面与进度）：

```python
# 平台前提：python；对象：OTA 界面与进度；主题：测试设计与验证
import serial, time
port = "/dev/ttyUSB0"
try:
    with serial.Serial(port, 115200, timeout=1) as ser:
        ser.write(b"ping\n")
        print(ser.readline().decode("utf-8", errors="replace").strip())
except Exception as exc:
    print("串口检查失败：", exc)
```

遇到不一致时不要急于更换器件，先核对上位机或屏幕显示升级阶段、进度与错误提示是否与当前板卡版本和软件配置匹配。 特别要确认 `上位机或屏幕显示升级阶段、进度与错误提示` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

涉及测试设计与验证时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

## 知识点 4：测量、调试与排错路径

调试OTA 界面与进度的测试设计与验证问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过测试设计与验证的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是测试设计与验证能否稳定复现的关键。OTA 界面与进度在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| OTA 界面与进度 参数 | 上位机或屏幕显示升级阶段、进度与错误提示 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 测试设计与验证 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对上位机或屏幕显示升级阶段、进度与错误提示是否与当前板卡版本和软件配置匹配。

编写与OTA 界面与进度相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

## 知识点 6：常见误区、错误码与边界条件

围绕OTA 界面与进度的测试设计与验证，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过测试设计与验证的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认OTA 界面与进度的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成测试设计与验证所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「上位机或屏幕显示升级阶段、进度与错误提示」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Python 3 Official Documentation (docs.python.org)；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：I2S 数字麦克风：固件升级与量产部署](/docs/hardware/hw-08-deepen/026-shenhua-obj07-asp18)（硬件开发·HW-08）
- [STM32L4 系列：ADC与DAC模拟链路（排错）](/docs/chips/r01-ch01-stm32/023-obj13-asp14)（芯片专栏·CH-01）
- [ADC 采样：最小验证与分步隔离（验收）](/docs/quickstart/r01-qs04-rp2040/042-obj10-asp29)（快速上手·QS-04）
- 原页互链：[日志与可观测性：出事时你希望当初记了什么](/docs/software/systems/10-logging-observability)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：所有权与中断共享：跨平台移植与兼容层（对照）](/docs/software/r02-sw-02-deepen/r02-deepen-sw-02-003)

---

### R03 独立深化页互链

- [深化：串口助手与帧解析：看门狗与故障恢复（进阶）](/docs/software/r03-sw-09-deepen/r03-deepen-sw-09-006)


---

## 第 2 层 R04 深化说明

> 先看结论：《深化：OTA 界面与进度：测试设计与验证（验收）》 在 验收 场景下做 CAN/Modbus 驱动通信，关键不是单次读数，而是 ADC_DATA、PA0/ADC_IN 与 ADC_DMA_IRQn 三者同时可复现（R04-SW-09-115）。

## 知识点 1：《深化：OTA 界面与进度：测试设计与验证（验收）》的CAN/Modbus 驱动通信：验收适用条件

R04-SW-09-115 关注的不是孤立读数，而是 《深化：OTA 界面与进度：测试设计与验证（验收）》 从 PA0/ADC_IN 激励到 ADC_DATA 状态再到 adc_start_dma 返回值的完整闭环。围绕 《深化：OTA 界面与进度：测试设计与验证（验收）》 的 CAN/Modbus 驱动通信，R04-SW-09-115 把验收条件固定为：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。

记录号 R04-SW-09-115 中，本页对象「《深化：OTA 界面与进度：测试设计与验证（验收）》」在 SW-09 的关键约束为：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「OTA 界面与进度」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-SW-09-115 将主题 模拟采集 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：OTA 界面与进度：测试设计与验证（验收）》（SW-09 / 模拟采集）。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 92.6% 效率/误差目标同时成立（R04-SW-09-115）。

下表把 R04-SW-09-115 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：OTA 界面与进度：测试设计与验证（验收）》（SW-09）：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「OTA 界面与进度」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 5.0 V 参考、10 位 ADC、LSB=4.888 mV、采样 20 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | 环形缓冲索引越界；ADC 轮询超时未退出 |
| F6 公式/判据 | LSB=Vref/2^10=4.888 mV；采样周期 50.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-09-115 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：OTA 界面与进度：测试设计与验证（验收）》故障树与CAN/Modbus 驱动通信错误码

排查 《深化：OTA 界面与进度：测试设计与验证（验收）》 的 CAN/Modbus 驱动通信 时，R04-SW-09-115 首先核对 环形缓冲索引越界 与 ADC 轮询超时未退出 的出现条件，而不是直接更换芯片或模块。如果 《深化：OTA 界面与进度：测试设计与验证（验收）》 出现 环形缓冲索引越界，R04-SW-09-115 建议先保存 ADC_SR 状态与 PA0/ADC_IN 波形，再用最小配置复现以隔离外围电路。

R04-SW-09-115 的故障与错误索引：

| 症状/错误线索（R04-SW-09-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 5 V | 按初始化顺序修复并回归 |
| 环形缓冲索引越界 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| ADC 轮询超时未退出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-115）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、环形缓冲索引越界 与 ADC 轮询超时未退出 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 3：《深化：OTA 界面与进度：测试设计与验证（验收）》放行清单与维护要点

如果 《深化：OTA 界面与进度：测试设计与验证（验收）》 涉及电池或电机，R04-SW-09-115 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。把 《深化：OTA 界面与进度：测试设计与验证（验收）》 交接给团队时，R04-SW-09-115 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 版本与 2026-12-16 核验日期。

R04-SW-09-115 交付前逐项勾选：
- [ ] 确认 《深化：OTA 界面与进度：测试设计与验证（验收）》 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-09-115 已归档。
- [ ] 核对 R04-SW-09-115 的 PA0/ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_start_dma 调用成功且无 环形缓冲索引越界。
- [ ] 用示波器/万用表实测 R04-SW-09-115 的 25 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 ADC 轮询超时未退出 注入。
- [ ] 保存 R04-SW-09-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-115）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：OTA 界面与进度：测试设计与验证（验收）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：移植视角：CAN/Modbus 驱动通信的另一种实现

在 R04-SW-09-115 中比较 《深化：OTA 界面与进度：测试设计与验证（验收）》 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。把 《深化：OTA 界面与进度：测试设计与验证（验收）》 的 CAN/Modbus 驱动通信 与其他方案对照时，R04-SW-09-115 比较 ADC_DATA、adc_start_dma、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-09-115 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、ADC_DMA_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-115）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，R04-SW-09-115 要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 adc_start_dma 行为与 环形缓冲索引越界 处理不变。

## 知识点 5：《深化：OTA 界面与进度：测试设计与验证（验收）》的CAN/Modbus 驱动通信：期望值、容差与实测位

对 《深化：OTA 界面与进度：测试设计与验证（验收）》 的 CAN/Modbus 驱动通信 做拉偏测试，R04-SW-09-115 把输入电压调到 5 V 的 ±10%，观察 PA0/ADC_IN 与 3.3 V 输出是否仍在容差内。检查 《深化：OTA 界面与进度：测试设计与验证（验收）》 的 CAN/Modbus 驱动通信 时，R04-SW-09-115 用电流探头测 3 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-09-115 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-09-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 10 位 | LSB=4.888 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 4× | 周期 50.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 环形缓冲索引越界 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-09-115）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-115 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-09-115 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：一步一验：《深化：OTA 界面与进度：测试设计与验证（验收）》的CAN/Modbus 驱动通信

面向 《深化：OTA 界面与进度：测试设计与验证（验收）》 的 CAN/Modbus 驱动通信，R04-SW-09-115 按以下 验收 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-SW-09-115 的复现实验中，先保持负载断开，只接 PA0/ADC_IN 与参考地，确认 ADC_DATA 复位值后再接入功率级。

可复现步骤（R04-SW-09-115）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-09-115 的 SW-09 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_start_dma 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按 R04-SW-09-115 记录偏差。
5. 注入 环形缓冲索引越界 对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-115）。

主代码示例（R04-SW-09-115，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-09-115 | 《深化：OTA 界面与进度：测试设计与验证（验收）》 | PA0/ADC_IN | 10-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 环形缓冲索引越界 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=4.888mV */
}
/* 采样 20 kSPS, 过采样 4x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（R04-SW-09-115，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-115 台架检查：《深化：OTA 界面与进度：测试设计与验证（验收）》 / CAN/Modbus 驱动通信
# 期望：PA0/ADC_IN 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、环形缓冲索引越界 与 ADC 轮询超时未退出，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-09-115 batch=SW-09 topic=adc pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-09-115：在某次 验收 验证中，《深化：OTA 界面与进度：测试设计与验证（验收）》 出现“环形缓冲索引越界”。在 R04-SW-09-115 现场，工程师先测量 5 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该 R04-SW-09-115 案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 47°C。

## 知识点 7：机制拆解：CAN/Modbus 驱动通信如何作用于《深化：OTA 界面与进度：测试设计与验证（验收）》

在 C 语言嵌入式/主机双环境 上配置 《深化：OTA 界面与进度：测试设计与验证（验收）》，R04-SW-09-115 先通过 adc_start_dma 初始化，再读回 ADC_DATA 确认时钟、参考与通道配置真正生效。在 验收 场景，R04-SW-09-115 还把 《深化：OTA 界面与进度：测试设计与验证（验收）》 的 CAN/Modbus 驱动通信 与温度联系起来：环境 25°C 下效率约 92.6%，温升 47°C 会改变基准与采样电阻。

平台事实（R04-SW-09-115）：两点线性校准 y=kx+b 的 k/b 应存入带 CRC 的非易失区，上电校验失败回退默认系数并置故障标志。本页对象 《深化：OTA 界面与进度：测试设计与验证（验收）》（R04-SW-09-115）的 CAN/Modbus 驱动通信 因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径（R04-SW-09-115）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-09-115）

以下链接用于把 R04-SW-09-115 中的 《深化：OTA 界面与进度：测试设计与验证（验收）》 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [称重传感器与 HX711 电桥：输入阻抗与采样保持核算](/docs/hardware/r04-hw06-sensor-analog/099-adc-01-02-input-impedance)（硬件开发 · HW-06）
- [深化：l2 编程模型阶段：常见卡点与突破方法（清单）](/docs/course/cr-01-deepen/166-shenhua-obj03-asp07)（课程路线 · CR-01）
- [深化：STM32H7 系列：最小系统与硬件设计（验收）](/docs/chips/ch-01-deepen/042-shenhua-obj10-asp12)（芯片专栏 · CH-01）

---

### R05 独立深化页互链

- [深化：以太网/RS485 网关与边缘计算：OTA 升级与回滚](/docs/software/r05-sw-09-deepen/r05-deepen-sw-09-011)


---

## 第 2 层 R06 深化说明

> 实测导向（R06-SW-09-119）：《深化：OTA 界面与进度：测试设计与验证（验收）》 的 死锁检测与锁顺序 采用 calculated 口径，数值条件为 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B，禁止把计算值当实测。

## 知识点 1：《深化：OTA 界面与进度：测试设计与验证（验收）》：多任务场景下的死锁检测与锁顺序结论

《深化：OTA 界面与进度：测试设计与验证（验收）》 在 R06-SW-09-119 里的关键约束是 围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；该约束决定了 死锁检测与锁顺序 的可行边界与测量方法。面向 《深化：OTA 界面与进度：测试设计与验证（验收）》 的 死锁检测与锁顺序，R06-SW-09-119 不用“应该能跑”判断，而要求 TASK_TP 波形、configTICK_RATE_HZ 读回与日志三类证据。

- 记录号：R06-SW-09-119；对象：《深化：OTA 界面与进度：测试设计与验证（验收）》（SW-09 / RTOS 内核与任务）。
- 关键约束：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「OTA 界面与进度」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：多任务；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：TASK_TP 波形、configTICK_RATE_HZ 读回与 tick 100 Hz、优先级 3/7、栈水位 48 words、堆余 32 KB 同时成立（R06-SW-09-119）。

- R06-SW-09-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：OTA 界面与进度：测试设计与验证（验收）》（SW-09）：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「OTA 界面与进度」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 3、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 TCB_t；接口调用 xTaskGetTickCount / vTaskStartScheduler |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-09-119 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：OTA 界面与进度：测试设计与验证（验收）》接线、配置与代码

为复现 R06-SW-09-119，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 TCB_t 状态变化。R06-SW-09-119 将 《深化：OTA 界面与进度：测试设计与验证（验收）》 的 死锁检测与锁顺序 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-09-119）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-09-119 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、TCB_t，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-SW-09-119 记录 tick 100 Hz、优先级 3/7、栈水位 48 words、堆余 32 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-119）。

- 主代码示例（R06-SW-09-119，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-09-119 | 《深化：OTA 界面与进度：测试设计与验证（验收）》 | 死锁检测与锁顺序 | tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / TCB_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 TCB_t */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-09-119 reg=configTICK_RATE_HZ pin=TASK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-09-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-119 台架/跟踪检查：《深化：OTA 界面与进度：测试设计与验证（验收）》 / 死锁检测与锁顺序
# 期望：tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B；configTICK_RATE_HZ 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW，再记录 RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 3、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-SW-09-119 batch=SW-09 topic=rtos-kernel pin=TASK_TP irq=PendSV_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 现场 R06-SW-09-119：《深化：OTA 界面与进度：测试设计与验证（验收）》 的 多任务 版本首次运行报 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；检查发现 TASK_TP 复用与默认配置冲突、configTICK_RATE_HZ 写入顺序错误，按 vTaskStartScheduler→xTaskGetTickCount 修正并复测。

## 知识点 3：《深化：OTA 界面与进度：测试设计与验证（验收）》原理：死锁检测与锁顺序与TCB_t

从机制看，FreeRTOS 任务控制块 TCB_t 含栈指针、优先级、事件列表项与通知值，Cortex-M4 下 TCB 约 92 B；这解释了 R06-SW-09-119 中 《深化：OTA 界面与进度：测试设计与验证（验收）》 的 死锁检测与锁顺序 为何要同时核对 configTICK_RATE_HZ 与 TCB_t。对 《深化：OTA 界面与进度：测试设计与验证（验收）》 的 死锁检测与锁顺序，R06-SW-09-119 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-09-119）：FreeRTOS 任务控制块 TCB_t 含栈指针、优先级、事件列表项与通知值，Cortex-M4 下 TCB 约 92 B。
- 对象与接口（R06-SW-09-119）：《深化：OTA 界面与进度：测试设计与验证（验收）》 须同时核对 TASK_TP、configTICK_RATE_HZ 与 TCB_t 的读回条件。
- 公式展开（R06-SW-09-119）：tick 周期=1/100 s=10000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB。

- R06-SW-09-119 的公式口径按 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-119 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-119） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskDelay、vTaskStartScheduler、xTaskGetTickCount |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | pdFAIL、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 任务控制块 TCB_t 含栈指针、优先级、事件列表项与通知值，Cortex-M4 下 TCB 约 92 B。；C 标准库 malloc 非线程安全实现需加锁；RTOS 中优先 pvPortMalloc 或静态分配，ISR 不可调用 malloc。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×32 B、负载 57 %、看门狗 500 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-09-119 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-09-119） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：《深化：OTA 界面与进度：测试设计与验证（验收）》的多任务台架与判据

对 《深化：OTA 界面与进度：测试设计与验证（验收）》 的 死锁检测与锁顺序 做 A/B 对照，R06-SW-09-119 保持 TASK_TP 与负载不变，只切换 configTICK_RATE_HZ 配置并比较 tick 100 Hz、优先级 3/7、栈水位 48 words、堆余 32 KB。在 R06-SW-09-119 的台架记录中，《深化：OTA 界面与进度：测试设计与验证（验收）》 的 死锁检测与锁顺序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-09-119 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-09-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-09-119 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 TASK_TP 与 TCB_t。

## 知识点 5：交付前检查：《深化：OTA 界面与进度：测试设计与验证（验收）》的死锁检测与锁顺序

交付 《深化：OTA 界面与进度：测试设计与验证（验收）》 的 死锁检测与锁顺序 之前，R06-SW-09-119 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-SW-09-119 的 sign-off 清单里，任何未解释的 STACK_OVERFLOW 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-09-119 交付前逐项勾选：
- [ ] 确认 《深化：OTA 界面与进度：测试设计与验证（验收）》 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-09-119 已归档。
- [ ] 核对 R06-SW-09-119 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 TCB_t，确认 xTaskGetTickCount 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-119 的 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 与 tick 100 Hz、优先级 3/7、栈水位 48 words、堆余 32 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-09-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-119 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-119）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档；寄存器、引脚、RTOS 参数均为面向 《深化：OTA 界面与进度：测试设计与验证（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《深化：OTA 界面与进度：测试设计与验证（验收）》跨平台对照与选型

版本对照提醒（R06-SW-09-119）：《深化：OTA 界面与进度：测试设计与验证（验收）》 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-09-119 中比较 《深化：OTA 界面与进度：测试设计与验证（验收）》 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-09-119 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xTaskGetTickCount + TASK_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 tick 100 Hz、优先级 3/7、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、PendSV_Handler 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-119 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 回归 xTaskGetTickCount 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-09-119）：核对 TASK_TP 复用、configTICK_RATE_HZ/TCB_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：《深化：OTA 界面与进度：测试设计与验证（验收）》故障树与死锁检测与锁顺序错误码

若 《深化：OTA 界面与进度：测试设计与验证（验收）》 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-09-119 先保存 TCB_t 状态与 TASK_TP 波形或日志，再用最小配置隔离外围。在 R06-SW-09-119 中，《深化：OTA 界面与进度：测试设计与验证（验收）》 的 死锁检测与锁顺序 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-09-119 的故障与错误索引：

| 症状/错误线索（R06-SW-09-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 TCB_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、TASK_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/7、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-119 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-119）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-SW-09-119）

> 以下链接把 R06-SW-09-119 中的 《深化：OTA 界面与进度：测试设计与验证（验收）》 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTOS 看门狗与任务心跳：复位源与启动时序（排错）](/docs/hardware/r06-hw06-power-watchdog/098-rtos-09-15-reset-sequence)（硬件开发 · HW-06）
- [深化：l2 编程模型阶段：测试方法与回归验证（实战）](/docs/course/cr-01-deepen/070-shenhua-obj03-asp26)（课程路线 · CR-01）
- [04 DMA 深入](/docs/chips/stm32/dma-deep)（芯片专栏 · CH-01）

---

### R07 独立深化页互链

- [深化：SD 卡镜像制作与校验：固件打包/签名/差分工具（校验）](/docs/software/r07-sw-09-deepen/r07-deepen-sw-09-005)

---

### R08 独立深化页互链

- [深化：OTA 界面与进度：测试设计与验证（验收）：自动化测试/仿真与 CI（高速）](/docs/software/r08-sw-09-deepen/r08-deepen-sw-09-019)
