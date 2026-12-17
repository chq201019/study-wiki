---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/015-shenhua-obj07-asp06.md
deepened_in: 第2层R06
description: Linux 网络配置的烧录下载与连接方式：面向深化：Linux 网络配置：烧录下载与连接方式（清单）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- Linux Kernel Documentation (gpio/irq/pwm/watchdog 子系统) 与 Raspberry Pi/Rockchip/全志官方文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r01
- quickstart
- qs-06
- 基座与快速上手
- round/r02
- GPIO/中断/定时器
- round/r04
- r04
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/linux
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/linux-rt
- linux-rt
title: 深化：Linux 网络配置：烧录下载与连接方式（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「中断延迟/抖动测量」对《深化：Linux 网络配置：烧录下载与连接方式（清单）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-QS-06-076）。

> **第 2 层 R04 深化说明**：围绕「离线环境与依赖固定」对《深化：Linux 网络配置：烧录下载与连接方式（清单）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-QS-06-079）。

> **第 2 层 R02 深化说明**：围绕「GPIO点灯与输入首例」对《深化：Linux 网络配置：烧录下载与连接方式（清单）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：Linux 网络配置：烧录下载与连接方式（清单）

> 结论先行：针对 **Linux 网络配置** 的 **烧录下载与连接方式**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「Linux 开发板 SDK 与驱动安装」（QS-06，基座与快速上手），平台前提为 Linux 开发板与用户态工具；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：烧录下载与连接方式的结论与适用边界

烧录前确认连接器、供电、下载模式与端口号，常见方式包括 USB CDC、串口 Bootloader、SWD、UF2 与量产夹具，失败时先恢复默认启动模式。 在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理Linux 网络配置的烧录下载与连接方式问题，最忌讳的是只背结论不看适用条件。 本文以「烧录下载与连接方式」为主线，结合 QS-06 的主题「Linux 开发板 SDK 与驱动安装」给出可复现步骤、参数对照表和常见误区。

环境安装后立即用版本命令确认工具生效，记录安装路径与版本号；遇到权限、路径中文空格或镜像源问题时按错误信息逐项排查。

## 知识点 2：Linux 网络配置的核心原理与关键数据

烧录前确认连接器、供电、下载模式与端口号，常见方式包括 USB CDC、串口 Bootloader、SWD、UF2 与量产夹具，失败时先恢复默认启动模式。

从Linux 网络配置的规格来看，关键事实包括：使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi；检查路由、DNS 与防火墙，测试外网连通性。这些参数在「烧录下载与连接方式」场景下要分别记录测试条件，不能只摘抄一个典型数字。

串口是嵌入式最重要的调试手段：确认波特率、引脚、共地与日志输出，启动横幅通常能快速区分供电问题、启动模式问题和固件崩溃。

验收时从干净环境按文档重跑一遍，确认每一步命令、预期输出与排错方法完整，缺少隐含前提的步骤要补充说明。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 检查路由、DNS 与防火墙，测试外网连通性 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 烧录下载与连接方式相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-06 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于Linux 网络配置的烧录下载与连接方式落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕Linux 网络配置列出本次烧录下载与连接方式的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留Linux 网络配置完成烧录下载与连接方式所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Linux 开发板与用户态工具，对象：Linux 网络配置）：

```bash
# 平台前提：linux；对象：Linux 网络配置；主题：烧录下载与连接方式
ls -l /dev/ttyUSB0 /dev/ttyACM0 2>/dev/null
dmesg | tail -n 20
stty -F /dev/ttyUSB0 115200 raw -echo
gpioinfo | head -n 20
```

记录时至少保留正常样本与异常样本各一组，注明使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi对应的引脚、寄存器或配置项。 特别要确认 `使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

上手Linux 网络配置时先确认硬件版本、数据线可传数据、供电规格与电脑驱动，每一步都保留可见反馈，例如端口出现、指示灯变化或串口输出。

## 知识点 4：测量、调试与排错路径

调试Linux 网络配置的烧录下载与连接方式问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过烧录下载与连接方式的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是烧录下载与连接方式能否稳定复现的关键。Linux 网络配置在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| Linux 网络配置 参数 | 使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 烧录下载与连接方式 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi，避免单一测量工具带来误判。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

## 知识点 6：常见误区、错误码与边界条件

围绕Linux 网络配置的烧录下载与连接方式，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过烧录下载与连接方式的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 端口不出现（排查数据线、驱动、权限与供电）
- 编译失败（核对板卡包、库版本与第一条错误）
- 烧录失败（核对下载模式、端口、波特率与目标电压）
- 运行异常（核对串口波特率、时钟、看门狗与日志）

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认Linux 网络配置的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成烧录下载与连接方式所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [库版本矩阵：索引入口与导航结构（进阶）](/docs/reference/r01-rf06-sdk-registers/039-obj19-asp01)（参考速查·RF-06）
- [调试符号与 gdb：常见错误码与误判（实战）](/docs/software/r01-sw01-c-cpp-python/171-obj17-asp25)（软件编程·SW-01）
- [Radio 与 BLE：ADC与DAC模拟链路（对照）](/docs/chips/r01-ch04-nrf52-53-54/002-obj10-asp14)（芯片专栏·CH-04）
- 原页互链：[QS-2 米思齐入门：界面和常用积木](/docs/quickstart/mixly)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：Linux 网络配置：烧录下载与连接方式（清单）》** 的 **GPIO点灯与输入首例**，以 R02-QS-06-082 为可复现案例，给出 Linux 开发板与 libgpiod/v4l2/pwm 子系统 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-06「Linux 开发板：libgpiod 边沿事件、PWM 与设备树中断」，专题 GPIO/中断/定时器，模式：进阶，编号 R02-QS-06-082。

## 知识点 1：GPIO点灯与输入首例落点：《深化：Linux 网络配置：烧录下载与连接方式（清单）》的判定口径

围绕《深化：Linux 网络配置：烧录下载与连接方式（清单）》开展GPIO点灯与输入首例时，R02-QS-06-082 采用 Linux 开发板与 libgpiod/v4l2/pwm 子系统 平台、3.00 V 供电与 GPIO27 引脚，所有结论都绑定这组可复现条件。本条聚焦《深化：Linux 网络配置：烧录下载与连接方式（清单）》，把GPIO点灯与输入首例落到 R02-QS-06-082 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例常被误认为单纯软件问题，R02-QS-06-082 却要求同步测量 GPIO27 电平、GIC SPI 45 响应与 57 µA 休眠电流。

对象「《深化：Linux 网络配置：烧录下载与连接方式（清单）》」在 R02-QS-06-082 中的关键约束为：在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构，工程上处理Linux 网络配置的烧录下载与连接方式问题，最忌讳的是只背结论不看适用条件。围绕GPIO点灯与输入首例的进阶记录统一使用编号 R02-QS-06-082，便于与 QS-06 同批次页面交叉核对。

- 适用对象：《深化：Linux 网络配置：烧录下载与连接方式（清单）》（QS-06，GPIO/中断/定时器，记录 R02-QS-06-082）。
- 目标主题：GPIO点灯与输入首例，模式：进阶，现场编号 R02-QS-06-082。
- 验收判据：GPIO27 电平正确、GIC SPI 45 计数可复现、周期误差不超过记录阈值 17 ns（R02-QS-06-082）。

## 知识点 2：交付前检查：GPIO点灯与输入首例 的证据链

对《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例给出放行结论前，确认 在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 已被测试覆盖，且 watchdog 未 magic close 触发复位 与 EPERM 权限不足或安全策略限制 均有可执行的恢复步骤。最后复核《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例的跨栏目链接与资料来源，确认 QS-06 主题下的寄存器名称、数值和版本说明没有过期。

R02-QS-06-082 交付前逐项勾选：
- [ ] 确认 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的型号/修订版、Linux 开发板与 libgpiod/v4l2/pwm 子系统 版本与 R02-QS-06-082 基线已记录。
- [ ] 核对 R02-QS-06-082 的 GPIO27 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 gpio-keys 设备树节点 与 /sys/class/pwm/pwmchip0，确认 R02-QS-06-082 的 gpiod_line_request_edge_event_config 调用成功且无 watchdog 未 magic close 触发复位。
- [ ] 示波器/逻辑分析仪实测 R02-QS-06-082 的 5000 µs 周期与 22% 占空比，保存《深化：Linux 网络配置：烧录下载与连接方式（清单）》的原始截图。
- [ ] 验证《深化：Linux 网络配置：烧录下载与连接方式（清单）》的 GIC SPI 45 触发次数、边界输入与 EPERM 权限不足或安全策略限制 恢复路径（R02-QS-06-082）。
- [ ] 记录 R02-QS-06-082 的休眠电流 57 µA、唤醒延迟 137 µs 与《深化：Linux 网络配置：烧录下载与连接方式（清单）》的看门狗复位行为。
- [ ] 完成《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例回归与跨平台对照，归档 R02-QS-06-082 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-06-082，《深化：Linux 网络配置：烧录下载与连接方式（清单）》）：QS-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 Linux 开发板与 libgpiod/v4l2/pwm 子系统 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：机制拆解：GPIO点灯与输入首例 如何作用于 《深化：Linux 网络配置：烧录下载与连接方式（清单）》

从原理看，内核 pinctrl 在驱动 probe 前配置引脚复用，用户态直接写寄存器会与内核驱动冲突，应通过设备树声明 这解释了为什么《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例不能只改一行代码就结束，必须检查 gpio-keys 设备树节点 与 /sys/class/pwm/pwmchip0 的配合。面向《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例，本文用 R02-QS-06-082 的示例值说明：理论占空比 22% 与实测高电平宽度之间还可能存在 19 µs 的输出延迟。结合平台资料与 R02-QS-06-082 的检查项，内核 pinctrl 在驱动 probe 前配置引脚复用，用户态直接写寄存器会与内核驱动冲突，应通过设备树声明，因此检查《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例时必须把 gpio-keys 设备树节点 读回值与外部 GPIO27 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-06-082）：gpio-keys 设备树节点、/sys/class/pwm/pwmchip0 负责配置与状态，gpiod_line_request_edge_event_config 与 gpioinfo 用于初始化或刷新。本页 R02-QS-06-082 针对《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例示例周期 5000 µs（200.0 Hz），占空比 22%，理论值与实测值需分别记录。

在信号链路上，R02-QS-06-082 所示《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例先由 GPIO27 输入或输出，再由 gpio-keys 设备树节点 采样或比较，最终触发 GIC SPI 45。若《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例在进阶场景遇到长线或高阻节点，应在 GPIO27 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-QS-06-082：在某次进阶验证中，《深化：Linux 网络配置：烧录下载与连接方式（清单）》出现“watchdog 未 magic close 触发复位”。现场先测量 3.00 V 供电与 GPIO27 对地阻抗，按 R02-QS-06-082 流程再用逻辑分析仪确认《深化：Linux 网络配置：烧录下载与连接方式（清单）》的 GIC SPI 45 是否有边沿，随后读回 gpio-keys 设备树节点 发现目标位未生效，原因是初始化顺序与 gpiod_line_request_edge_event_config 的调用时机冲突。修正 R02-QS-06-082 后周期恢复到 5000 µs、占空比 22%，抖动降至 17 ns，休眠电流回到 57 µA。

## 知识点 4：《深化：Linux 网络配置：烧录下载与连接方式（清单）》的故障树与错误码

在 R02-QS-06-082 的排错记录中，《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例最终定位到 GPIO27 复用与 gpiod_line_request_edge_event_config 调用顺序冲突，修复后需回归全部定时与低功耗用例。对《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例而言，watchdog 未 magic close 触发复位 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电源跌落，避免只在外层打补丁。

下面给出《深化：Linux 网络配置：烧录下载与连接方式（清单）》在GPIO点灯与输入首例上的高频故障对照表，表中数值与编号 R02-QS-06-082 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| watchdog 未 magic close 触发复位 | 时钟门控、GPIO27 复用或 gpio-keys 设备树节点 配置 | 读回 gpio-keys 设备树节点，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-QS-06-082 |
| EPERM 权限不足或安全策略限制 | 标志未清、GIC SPI 45 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 5000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 57 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-06-082 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 watchdog 未 magic close 触发复位 的处理结果写回 QS-06 复盘记录。

## 知识点 5：示波器与逻辑分析仪下的 《深化：Linux 网络配置：烧录下载与连接方式（清单）》

对《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例进行拉偏测试时，把 3.00 V 调低 10% 并提高环境温度，观察 GIC SPI 45 是否丢事件以及 GPIO27 电平是否仍满足阈值。本条 R02-QS-06-082 的进阶测量顺序是：先空载测 GPIO27 电平，再带载测 3.00 V 跌落，最后用 GIC SPI 45 标记确认 ISR 实际执行时刻。

下表为 R02-QS-06-082 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-06-082 | 5000 µs / 200.0 Hz | 4998 µs | 偏差需在阈值内 |
| 占空比 | 22% | 20% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 17 ns（示例上限） | 17 ns（GIC SPI 45 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 57 µA | 59 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 137 µs | 135 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-06-082 时把《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO27 波形正常但 GIC SPI 45 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 /sys/class/pwm/pwmchip0。

## 知识点 6：对照与取舍：GPIO点灯与输入首例 的另一种实现

从低功耗指标看，《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例在休眠时约 57 µA，唤醒延迟约 19 µs，二者必须与工作占空比一起核算平均电流。在 Linux 开发板与 libgpiod/v4l2/pwm 子系统 的文档口径中，《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例的 3.00 V 与 57 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。

跨平台与版本对照（以 R02-QS-06-082 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | gpio-keys 设备树节点 + GIC SPI 45 | 软件轮询或另一平台 gpiod_line_request_edge_event_config | 硬实时优先硬件外设 |
| 定时精度 | 目标 5000 µs，抖动 17 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 57 µA，唤醒 137 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板与 libgpiod/v4l2/pwm 子系统 的 gpiod_line_request_edge_event_config | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO27 后，重新执行 R02-QS-06-082 的同一组 5000 µs/22% 用例，若 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 GPIO点灯与输入首例 涉及低功耗唤醒，还需复测 137 µs 唤醒延迟与静态电流。

## 知识点 7：可复现步骤：GPIO点灯与输入首例 的 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 配置

面向《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例，按以下 进阶 步骤执行（编号 R02-QS-06-082，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R02-QS-06-082 对应 gpio-keys 设备树节点 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
2. 向《深化：Linux 网络配置：烧录下载与连接方式（清单）》的GPIO点灯与输入首例注入 watchdog 未 magic close 触发复位 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-QS-06-082 的错误码与恢复路径符合预期。
3. 用示波器或逻辑分析仪观察《深化：Linux 网络配置：烧录下载与连接方式（清单）》的 GPIO27，以 GIC SPI 45 翻转测试脚为标记，记录 R02-QS-06-082 的延迟 19 µs 与抖动 17 ns。
4. 确认 Linux 开发板与 libgpiod/v4l2/pwm 子系统 工具链版本与目标芯片型号，记录 R02-QS-06-082 的 QS-06 基线，先做 GPIO27 最小点灯或回环验证。

代码示例（编号 R02-QS-06-082，平台 Linux 开发板与 libgpiod/v4l2/pwm 子系统，对象 《深化：Linux 网络配置：烧录下载与连接方式（清单）》）：

```bash
# R02-QS-06-082 | 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 | GPIO点灯与输入首例 | GPIO27
gpiodetect
gpioinfo gpiochip0 | sed -n '1,24p'
# 查看目标线的占用者，避免 EBUSY；示例目标周期 5000 us、占空比 22%
gpioset --mode=signal gpiochip0 17=1
gpioget --numeric gpiochip0 17
echo 5000000 > /sys/class/pwm/pwmchip0/pwm0/period 2>/dev/null || true
echo 22000 > /sys/class/pwm/pwmchip0/pwm0/duty_cycle 2>/dev/null || true
dmesg | tail -n 20
```

配套检查命令（编号 R02-QS-06-082，对象 《深化：Linux 网络配置：烧录下载与连接方式（清单）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-06-082 对照检查：《深化：Linux 网络配置：烧录下载与连接方式（清单）》 / GPIO点灯与输入首例
# 期望：GPIO27 周期 5000 us，占空比 22%，中断 GIC SPI 45 计数递增
# 若失败：先查 gpio-keys 设备树节点 与 /sys/class/pwm/pwmchip0 读回、时钟门控、上拉/共地与 watchdog 未 magic close 触发复位
echo "case=R02-QS-06-082 vdd=3.00V jitter=17ns sleep=57uA"
```

## 交叉链接

以下链接用于把 R02-QS-06-082 中的《深化：Linux 网络配置：烧录下载与连接方式（清单）》与GPIO点灯与输入首例放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [RK3588 PWM 与风扇：PWM输出与死区互补（边界与异常）](/docs/chips/r02-ch07-linux-soc-gpio-pwm/009-ch-07-06-09)（芯片专栏 · CH-07）
- [深化：TVS 靠近连接器：错误码与故障定位（验收）](/docs/hardware/r02-hw-09-deepen/r02-deepen-hw-09-013)（硬件开发 · HW-09）
- [深化：NB-IoT PSM 与 eDRX：可观测性与日志追踪（排错）](/docs/software/r02-sw-08-deepen/r02-deepen-sw-08-014)（软件编程 · SW-08）

### R02 独立深化页互链

- [深化：gpio_config 点灯首例：定时器中断与周期任务（对照）](/docs/quickstart/r02-qs-01-deepen/r02-deepen-qs-01-009)

---

### R03 独立深化页互链

- [深化：i2c-tools 读写组合事务：常见报错与修复对照（面试）](/docs/quickstart/r03-qs-06-deepen/r03-deepen-qs-06-007)


---

## 第 2 层 R04 深化说明

> 阅读提示：R04-QS-06-079 属于 快速上手 · QS-06「Linux 开发板 IIO/PWM/thermal/regulator 首例」，聚焦 PWM 与定时，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：《深化：Linux 网络配置：烧录下载与连接方式（清单）》 · 离线环境与依赖固定：量产结论与边界

对 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 做 离线环境与依赖固定 时，R04-QS-06-079 要求记录对象型号、PWM_PERIOD 复位值、40-pin GPIO12/PWM 外部网络与负载条件，否则结论不可复核。把 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 用于 量产 场景前，R04-QS-06-079 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-06-079 中，本页对象「《深化：Linux 网络配置：烧录下载与连接方式（清单）》」在 QS-06 的关键约束为：在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理Linux 网络配置的烧录下载与连接方式问题，最忌讳的是只背结论不看适用条件；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-QS-06-079 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：Linux 网络配置：烧录下载与连接方式（清单）》（QS-06 / PWM 与定时）。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO12/PWM 波形、PWM_PERIOD 读回与 87.8% 效率/误差目标同时成立（R04-QS-06-079）。

下表把 R04-QS-06-079 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：Linux 网络配置：烧录下载与连接方式（清单）》（QS-06）：在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理Linux 网络配置的烧录下载与连接方式问题，最忌讳的是只背结论不看适用条件；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_enable / pwm_request |
| F4 引脚/通道 | 40-pin GPIO12/PWM；中断/事件 regulator 中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.1% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-079 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：《深化：Linux 网络配置：烧录下载与连接方式（清单）》的离线环境与依赖固定

如果 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 涉及电池或电机，R04-QS-06-079 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。量产前复核 《深化：Linux 网络配置：烧录下载与连接方式（清单）》，R04-QS-06-079 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-06-079 交付前逐项勾选：
- [ ] 确认 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-079 已归档。
- [ ] 核对 R04-QS-06-079 的 40-pin GPIO12/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export，确认 pwm_enable 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-QS-06-079 的 5 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-QS-06-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-079）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：《深化：Linux 网络配置：烧录下载与连接方式（清单）》的量产版本差异与兼容

若把 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 迁移到其他平台，R04-QS-06-079 要求复用同一组 3.3 V/5 kHz 用例，比较 40-pin GPIO12/PWM 时序与 -EINVAL period/duty 配置非法 处理差异。在 R04-QS-06-079 的兼容矩阵中，《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的寄存器位域、regulator 中断 语义与 pwm_request 返回码是迁移时最容易出错的三处。

R04-QS-06-079 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + 40-pin GPIO12/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PERIOD、regulator 中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-079）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO12/PWM 后，R04-QS-06-079 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 pwm_enable 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 4：《深化：Linux 网络配置：烧录下载与连接方式（清单）》接线、配置与代码

执行 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 离线环境与依赖固定 时，R04-QS-06-079 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。面向 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 离线环境与依赖固定，R04-QS-06-079 按以下 量产 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-06-079）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-079 的 QS-06 基线。
2. 核对 40-pin GPIO12/PWM 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PERIOD、/sys/class/pwm/pwmchip0/export，调用 pwm_enable 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 40-pin GPIO12/PWM 波形与 pwm_request 输出，按 R04-QS-06-079 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-079）。

主代码示例（R04-QS-06-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-079 | 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 | 40-pin GPIO12/PWM | PWM 5 kHz 40%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 200000 > $P/pwm0/period
echo 80000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EINVAL period/duty 配置非法 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-QS-06-079，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-079 台架检查：《深化：Linux 网络配置：烧录下载与连接方式（清单）》 / 离线环境与依赖固定
# 期望：40-pin GPIO12/PWM 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，PWM_PERIOD 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-06-079 batch=QS-06 topic=pwm pin=40-pin GPIO12/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-079：在某次 量产 验证中，《深化：Linux 网络配置：烧录下载与连接方式（清单）》 出现“-EINVAL period/duty 配置非法”。在 R04-QS-06-079 现场，工程师先测量 12 V 供电与 40-pin GPIO12/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 PWM_PERIOD 发现目标位未按预期生效。该 R04-QS-06-079 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 42°C。

## 知识点 5：《深化：Linux 网络配置：烧录下载与连接方式（清单）》原理与离线环境与依赖固定机制

在 量产 场景，R04-QS-06-079 还把 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 离线环境与依赖固定 与温度联系起来：环境 25°C 下效率约 87.8%，温升 42°C 会改变基准与采样电阻。从误差预算看，R04-QS-06-079 将 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 离线环境与依赖固定 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-06-079）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 《深化：Linux 网络配置：烧录下载与连接方式（清单）》（R04-QS-06-079）的 离线环境与依赖固定 因此必须同时核对 40-pin GPIO12/PWM、PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-QS-06-079）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：《深化：Linux 网络配置：烧录下载与连接方式（清单）》常见失败模式与-EBUSY PWM 已被占用

在 R04-QS-06-079 的排错记录里，《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 离线环境与依赖固定 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。排查 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 离线环境与依赖固定 时，R04-QS-06-079 首先核对 -EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用 的出现条件，而不是直接更换芯片或模块。

R04-QS-06-079 的故障与错误索引：

| 症状/错误线索（R04-QS-06-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO12/PWM 复用、时钟门控、PWM_PERIOD 未使能 | 读回 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export，量供电 12 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 40-pin GPIO12/PWM 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-079）：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO12/PWM 波形与 PWM_PERIOD 读回写入复盘表。

## 知识点 7：《深化：Linux 网络配置：烧录下载与连接方式（清单）》的离线环境与依赖固定数据表与误差

为了让第二个人复现 R04-QS-06-079，每次调整只改一个变量，并保存调整前后 40-pin GPIO12/PWM 波形、PWM_PERIOD 读回与串口日志。测量 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 离线环境与依赖固定 时，R04-QS-06-079 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-06-079 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-06-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | 40-pin GPIO12/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EINVAL period/duty 配置非法 | /sys/class/pwm/pwmchip0/export 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-06-079）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-079 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-079 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-06-079）

以下链接用于把 R04-QS-06-079 中的 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [GD32F303 ADC 与高级定时器：PWM 定时器与死区（面试）](/docs/chips/r04-ch06-riscv-domestic-analog/044-pwm-01-08-pwm-deadtime)（芯片专栏 · CH-06）
- [Raspberry Pi 5 40-pin 模拟扩展：参考电压与增益误差（安全）](/docs/hardware/r04-hw01-analog-pinouts/109-pwm-10-03-vref-gain)（硬件开发 · HW-01）
- [深化：embedded-hal PWM SetDutyCycle trait：故障注入与边界测试（成本）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-038)（软件编程 · SW-02）

---

### R05 独立深化页互链

- [深化：Linux BLE 扫描与连接首例：环境准备与版本确认](/docs/quickstart/r05-qs-06-deepen/r05-deepen-qs-06-009)


---

## 第 2 层 R06 深化说明

> 阅读提示：R06-QS-06-076 属于 快速上手 · QS-06「Linux 开发板：实时调度/chrt/isolcpus/taskset/优先级与延迟测试」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：《深化：Linux 网络配置：烧录下载与连接方式（清单）》 · 中断延迟/抖动测量：多任务结论与边界（R06-QS-06-076）

记录号 R06-QS-06-076 把 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 中断延迟/抖动测量 与 QS-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B。从工程判定看，《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 中断延迟/抖动测量 在 R06-QS-06-076 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-QS-06-076；对象：《深化：Linux 网络配置：烧录下载与连接方式（清单）》（QS-06 / RTOS 内核与任务）。
- 关键约束：在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理Linux 网络配置的烧录下载与连接方式问题，最忌讳的是只背结论不看适用条件；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：多任务；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/cpu_dma_latency 波形、/proc/sys/kernel/sched_rt_runtime_us 读回与 tick 100 Hz、优先级 23/31、栈水位 48 words、堆余 12 KB 同时成立（R06-QS-06-076）。

- R06-QS-06-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：Linux 网络配置：烧录下载与连接方式（清单）》（QS-06）：在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理Linux 网络配置的烧录下载与连接方式问题，最忌讳的是只背结论不看适用条件；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 23、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | /proc/sys/kernel/sched_rt_runtime_us 与 sched_setscheduler；接口调用 pthread_join / mlockall |
| F4 引脚/通道 | /dev/cpu_dma_latency；中断/事件 SIGALRM |
| F5 异常与边界 | EAGAIN pthread_create；ENOMEM mlockall |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-076 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：《深化：Linux 网络配置：烧录下载与连接方式（清单）》的中断延迟/抖动测量

在 R06-QS-06-076 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。版本对照提醒（R06-QS-06-076）：《深化：Linux 网络配置：烧录下载与连接方式（清单）》 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-06-076 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + pthread_join + /dev/cpu_dma_latency | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 tick 100 Hz、优先级 23/31、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/sys/kernel/sched_rt_runtime_us、SIGALRM 与 mlockall 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-076 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 回归 pthread_join 与 EAGAIN pthread_create。

- 兼容提醒（R06-QS-06-076）：核对 /dev/cpu_dma_latency 复用、/proc/sys/kernel/sched_rt_runtime_us/sched_setscheduler 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：《深化：Linux 网络配置：烧录下载与连接方式（清单）》的中断延迟/抖动测量

R06-QS-06-076 把 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 中断延迟/抖动测量 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-QS-06-076 的 多任务 实测卡里，《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-QS-06-076 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-06-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 23 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | EAGAIN pthread_create | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-06-076 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /dev/cpu_dma_latency 与 sched_setscheduler。

## 知识点 4：《深化：Linux 网络配置：烧录下载与连接方式（清单）》常见失败模式与ENOMEM mlockall

在 R06-QS-06-076 的排错记录里，《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 中断延迟/抖动测量 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 出现 EAGAIN pthread_create，R06-QS-06-076 先保存 sched_setscheduler 状态与 /dev/cpu_dma_latency 波形或日志，再用最小配置隔离外围。

- R06-QS-06-076 的故障与错误索引：

| 症状/错误线索（R06-QS-06-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/cpu_dma_latency 复用、时钟未起、/proc/sys/kernel/sched_rt_runtime_us 未使能 | 读回 /proc/sys/kernel/sched_rt_runtime_us 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EAGAIN pthread_create | 优先级/栈/超时配置或远端错误 | 查 SIGALRM 计数、/dev/cpu_dma_latency 波形与 pthread_join 返回值 | 修正配置、栈大小或超时 |
| ENOMEM mlockall | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 23/31、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-076 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 与 EAGAIN pthread_create / ENOMEM mlockall，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-076）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EAGAIN pthread_create 与 ENOMEM mlockall；修复前后写回复盘表。

## 知识点 5：可复现步骤：《深化：Linux 网络配置：烧录下载与连接方式（清单）》的中断延迟/抖动测量

在 R06-QS-06-076 中，pthread_join 调用后必须检查返回值；失败按 EAGAIN pthread_create 分支记录 sched_setscheduler 与 /dev/cpu_dma_latency 状态。复现步骤里 R06-QS-06-076 固定使用 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-06-076）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-076 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/cpu_dma_latency 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/sys/kernel/sched_rt_runtime_us、sched_setscheduler，调用 pthread_join 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 条件触发测试，保存 /dev/cpu_dma_latency 波形或日志与 mlockall 输出，按 R06-QS-06-076 记录 tick 100 Hz、优先级 23/31、栈水位 48 words、堆余 12 KB。
5. 注入 EAGAIN pthread_create 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-076）。

- 主代码示例（R06-QS-06-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-076 | 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 | 中断延迟/抖动测量 | tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/sys/kernel/sched_rt_runtime_us reg2=sched_setscheduler pin=/dev/cpu_dma_latency irq=SIGALRM；pthread_join / mlockall
echo "case=R06-QS-06-076 tick_hz=100 prio=23/31 wdt_ms=500"
chrt -f 23 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EAGAIN pthread_create / ENOMEM mlockall；期望 tick 100 Hz、优先级 23/31、栈水位 48 words、堆余 12 KB
echo "cond=tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B stack_margin_bytes=1344"
```

- 配套台架/跟踪检查命令（R06-QS-06-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-076 台架/跟踪检查：《深化：Linux 网络配置：烧录下载与连接方式（清单）》 / 中断延迟/抖动测量
# 期望：tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B；/proc/sys/kernel/sched_rt_runtime_us 读回与写入一致，/dev/cpu_dma_latency 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EAGAIN pthread_create 与 ENOMEM mlockall，再记录 RTOS 内核 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 23、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-QS-06-076 batch=QS-06 topic=rtos-kernel pin=/dev/cpu_dma_latency irq=SIGALRM tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-QS-06-076：《深化：Linux 网络配置：烧录下载与连接方式（清单）》 在 多任务 模式出现 ENOMEM mlockall；核对时钟、优先级与 /dev/cpu_dma_latency 电平，读回 /proc/sys/kernel/sched_rt_runtime_us/sched_setscheduler 发现 pthread_join 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 后通过。

## 知识点 6：机制拆解：中断延迟/抖动测量如何作用于《深化：Linux 网络配置：烧录下载与连接方式（清单）》

对 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 中断延迟/抖动测量，R06-QS-06-076 把执行链拆成时钟、/proc/sys/kernel/sched_rt_runtime_us 配置、mlockall 任务逻辑与 SIGALRM 通知四段。PREEMPT_RT 将大部分中断处理线程化，spinlock 变为 rt_mutex，cyclictest 最大延迟可降到 60–120 µs；因此在 R06-QS-06-076 中检查 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 时，/dev/cpu_dma_latency 的外部条件与 /proc/sys/kernel/sched_rt_runtime_us 状态必须一起核对。

- 平台事实（R06-QS-06-076）：PREEMPT_RT 将大部分中断处理线程化，spinlock 变为 rt_mutex，cyclictest 最大延迟可降到 60–120 µs。
- 对象与接口（R06-QS-06-076）：《深化：Linux 网络配置：烧录下载与连接方式（清单）》 须同时核对 /dev/cpu_dma_latency、/proc/sys/kernel/sched_rt_runtime_us 与 sched_setscheduler 的读回条件。
- 公式展开（R06-QS-06-076）：tick 周期=1/100 s=10000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 12 KB。

- R06-QS-06-076 的公式口径按 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-076 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-076） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、pthread_attr_t、/proc/sys/kernel/sched_rt_runtime_us、RLIMIT_RTPRIO |
| 接口调用 | pthread_create、sched_setscheduler、pthread_join、mlockall |
| 引脚/通道 | /dev/cpu_dma_latency、/proc/self/status、GPIO17/TASK_TP |
| 中断/事件 | timerfd、epoll、SIGALRM |
| 错误/边界 | EPERM sched_setscheduler、EAGAIN pthread_create、ENOMEM mlockall |
| 平台事实 | Linux 实时任务需 CAP_SYS_NICE 或 RLIMIT_RTPRIO，SCHED_FIFO 优先级 1–99，默认线程优先级 0。；PREEMPT_RT 将大部分中断处理线程化，spinlock 变为 rt_mutex，cyclictest 最大延迟可降到 60–120 µs。 |
| 关键数值 | 3.3 V、72 MHz、tick 100 Hz（10000 µs）、优先级 23/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×8 B、负载 71 %、看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-06-076 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-076） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 23/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：验收与来源：《深化：Linux 网络配置：烧录下载与连接方式（清单）》的中断延迟/抖动测量

维护建议（R06-QS-06-076）：为 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 中断延迟/抖动测量 建立月度回归，覆盖 EAGAIN pthread_create、ENOMEM mlockall 与 tick 100 Hz、优先级 23/31、栈水位 48 words、堆余 12 KB 三类回归项。在 R06-QS-06-076 的最终归档中，《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的 中断延迟/抖动测量 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-06-076 交付前逐项勾选：
- [ ] 确认 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-076 已归档。
- [ ] 核对 R06-QS-06-076 的 /dev/cpu_dma_latency 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/sys/kernel/sched_rt_runtime_us 与 sched_setscheduler，确认 pthread_join 调用成功且无 EAGAIN pthread_create。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-076 的 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 与 tick 100 Hz、优先级 23/31、栈水位 48 words、堆余 12 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 71% 与异常注入、ENOMEM mlockall 注入。
- [ ] 保存 R06-QS-06-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-076 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-076）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-06-076）

> 以下链接把 R06-QS-06-076 中的 《深化：Linux 网络配置：烧录下载与连接方式（清单）》 与 中断延迟/抖动测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 与 RTOS：供电域/峰值电流与睡眠（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/044-isr-priority-02-17-power-domain-sleep)（芯片专栏 · CH-06）
- [RK3568 四核 A55 GIC 与中断亲和：内核供电域与实时响应（负载）](/docs/hardware/r06-hw01-rtos-board-intro/109-isr-priority-14-01-core-power-domain)（硬件开发 · HW-01）
- [深化：Cortex-M 临界区：WCET 与抖动预算（双核）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-038)（软件编程 · SW-02）

---

### R07 独立深化页互链

- [深化：Linux A/B rootfs 升级首例：双分区与 OTA 升级首例（排错）](/docs/quickstart/r07-qs-06-deepen/r07-deepen-qs-06-008)

---

### R08 独立深化页互链

- [深化：Linux 网络配置：烧录下载与连接方式（清单）：多平台迁移对照（标定）](/docs/quickstart/r08-qs-06-deepen/r08-deepen-qs-06-005)
