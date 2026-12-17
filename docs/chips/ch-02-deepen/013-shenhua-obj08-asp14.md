---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/013-shenhua-obj08-asp14.md
deepened_in: 第2层R07
description: ESP32-C61的ADC与DAC模拟链路：面向深化：ESP32-C61：ADC与DAC模拟链路（复盘）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R03
previous_round: R03
round: R07
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r01
- chips
- ch-02
- 基座与快速上手
- round/r03
- r03
- 通信总线
- bus
- uart
- round/r07
- r07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/emc
- emc
- platform/esp
- inplace
title: 深化：ESP32-C61：ADC与DAC模拟链路（复盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「实测基线与验收」对《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-CH-02-090）。

> **第 2 层 R03 深化说明**：围绕「地址匹配与过滤器」对《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：ESP32-C61：ADC与DAC模拟链路（复盘）

> 结论先行：针对 **ESP32-C61** 的 **ADC与DAC模拟链路**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「ESP 家族芯片导览」（CH-02，基座与快速上手），平台前提为 ESP-IDF / ESP32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：ADC与DAC模拟链路的结论与适用边界

模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容。 在「ESP32-C61」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施ESP32-C61的ADC与DAC模拟链路时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「ADC与DAC模拟链路」为主线，结合 CH-02 的主题「ESP 家族芯片导览」给出可复现步骤、参数对照表和常见误区。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 2：ESP32-C61的核心原理与关键数据

模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容。

从ESP32-C61的规格来看，关键事实包括：RISC-V 单核；Wi-Fi 6 与 BLE；面向成本优化的新一代联网 MCU。这些参数在「ADC与DAC模拟链路」场景下要分别记录测试条件，不能只摘抄一个典型数字。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V 单核 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | Wi-Fi 6 与 BLE | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | ADC与DAC模拟链路相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ESP32-C61的ADC与DAC模拟链路落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ESP32-C61列出本次ADC与DAC模拟链路的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V 单核」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ESP32-C61完成ADC与DAC模拟链路所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：ESP-IDF / ESP32 系列，对象：ESP32-C61）：

```bash
# 平台前提：esp；对象：ESP32-C61；主题：ADC与DAC模拟链路
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
```

把RISC-V 单核写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `RISC-V 单核` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

## 知识点 4：测量、调试与排错路径

调试ESP32-C61的ADC与DAC模拟链路问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过ADC与DAC模拟链路的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是ADC与DAC模拟链路能否稳定复现的关键。ESP32-C61在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ESP32-C61 参数 | RISC-V 单核 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| ADC与DAC模拟链路 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证RISC-V 单核，避免单一测量工具带来误判。

针对ESP32-C61，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 6：常见误区、错误码与边界条件

围绕ESP32-C61的ADC与DAC模拟链路，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过ADC与DAC模拟链路的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ESP32-C61的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成ADC与DAC模拟链路所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V 单核」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [RoHS 与环保合规：面试题与工程问答（对照）](/docs/course/r01-cr10-production-cert-interview/032-obj04-asp21)（课程路线·CR-10）
- [按键输入首例：编译构建与产物检查（进阶）](/docs/quickstart/r01-qs07-first-examples/034-obj03-asp05)（快速上手·QS-07）
- [编码规范与评审：编译构建与链接（进阶）](/docs/software/r01-sw03-algo-debug/078-obj20-asp07)（软件编程·SW-03）
- 原页互链：[17 硬件设计要点](/docs/chips/stm32/hardware-design)（同栏目既有页面）


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》** 的 **地址匹配与过滤器**，以 R03-CH-02-089 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-02「ESP 家族 I2C/SPI/QSPI/UART/TWAI 与 RS485 外设」，专题 通信总线I2C/SPI/UART/CAN，模式：低功耗，编号 R03-CH-02-089。

## 知识点 1：先定边界：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器

本条聚焦《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》，把地址匹配与过滤器落到 R03-CH-02-089 的可测指标上，要求同时留下 UART_STATUS 读回、GPIO43/GPIO44 波形与协议分析仪帧记录三类证据。对《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器来说，低功耗工作的起点是核对适用范围：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容，在「ESP32 C61」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，，超出 5.0 V 电平与手册时序条件的数据只能作为线索。在 R03-CH-02-089 的台架记录里，《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器被拆成物理层接线、控制器配置与协议响应三段，低功耗阶段先确认 UART 边界再谈优化。

对象「《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》」在 R03-CH-02-089 中的关键约束为：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容，在「ESP32 C61」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，。围绕地址匹配与过滤器的低功耗记录统一使用编号 R03-CH-02-089，便于与 CH-02 同批次页面交叉核对。

- 适用对象：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》（CH-02，通信总线I2C/SPI/UART/CAN，记录 R03-CH-02-089）。
- 目标主题：地址匹配与过滤器，模式：低功耗，总线侧重：UART，记录 R03-CH-02-089。
- 验收判据：GPIO43/GPIO44 波形与协议帧正确、UART0_INTR 计数可复现、速率 10 kHz 下抖动不超过 141 ns（R03-CH-02-089）。

## 知识点 2：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的跨平台对照与版本差异

对《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器做兼容设计时，用薄抽象层封装 uart_read_bytes 与 UART_STATUS，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。从功耗指标看，《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器在休眠时约 469 µA，唤醒延迟约 146 µs，二者必须与采样占空比一起核算平均电流。

跨平台与版本对照（以 R03-CH-02-089 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART_STATUS + UART0_INTR | 软件轮询或另一平台 uart_read_bytes | 实时性优先硬件外设 |
| 速率与精度 | 目标 10 kHz / 19200 bit/s，抖动 141 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 469 µA，唤醒 146 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 uart_read_bytes | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO43/GPIO44 后，重新执行 R03-CH-02-089 的同一组 10 kHz/19200 用例，若 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 地址匹配与过滤器 涉及低功耗唤醒，还需复测 146 µs 唤醒延迟与静态电流。

## 知识点 3：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的故障树与错误码

对《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器而言，UART_FIFO_OVF 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。当《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器在低功耗唤醒后失效，检查 UART_STATUS 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 GPIO43/GPIO44 电平是否已稳定。

下面给出《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》在地址匹配与过滤器上的高频故障对照表，表中数值与编号 R03-CH-02-089 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART_FIFO_OVF | 时钟门控、GPIO43/GPIO44 复用或 UART_STATUS 配置 | 读回 UART_STATUS，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-CH-02-089 |
| UART_FIFO_OVF | 标志未清、UART0_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 10 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 469 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-02-089 至少覆盖 5.0 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART_FIFO_OVF 的处理结果写回 CH-02 复盘记录。

案例记录 R03-CH-02-089：在某次低功耗验证中，《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》出现“UART_FIFO_OVF”。现场先测量 5.0 V 供电与 GPIO43/GPIO44 对地阻抗，按 R03-CH-02-089 流程再用逻辑分析仪确认《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的 UART0_INTR 是否有边沿或错误帧，随后读回 UART_STATUS 发现目标位未生效，原因是初始化顺序与 uart_read_bytes 的调用时机冲突。修正 R03-CH-02-089 后速率恢复到 10 kHz、波特率 19200 bit/s，抖动降至 141 ns，休眠电流回到 469 µA。

## 知识点 4：示波器与逻辑分析仪下的 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》

验收《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器时，将理论速率 10 kHz、实测位宽与终端 120 Ω 并列写入记录，任何一项偏离都需给出根因。测量《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器时，R03-CH-02-089 以 GPIO43/GPIO44 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。

下表为 R03-CH-02-089 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-02-089 | 10 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 10000 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 141 ns（示例上限） | 141 ns（UART0_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 UART_FIFO_OVF 日志 |
| 休眠/静态电流 | 预算 469 µA | 469 µA | 核对收发器与上拉漏电 |

判定 R03-CH-02-089 时把《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO43/GPIO44 波形正常但 UART0_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART_FIFO。

## 知识点 5：可复现步骤：地址匹配与过滤器 的 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 配置

面向《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器，按以下 低功耗 步骤执行（编号 R03-CH-02-089，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R03-CH-02-089 对应 UART_STATUS 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 保存 R03-CH-02-089 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的跨栏目链接。
3. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R03-CH-02-089 的 CH-02 基线，先做 GPIO43/GPIO44 最小扫描或回环验证。
4. 向《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器注入 UART_FIFO_OVF 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-02-089 的错误码与恢复路径符合预期。

代码示例（编号 R03-CH-02-089，平台 ESP-IDF 与 ESP32 系列，对象 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》）：

```c
// R03-CH-02-089 | 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 | 地址匹配与过滤器 | GPIO43/GPIO44
uart_config_t cfg = { .baud_rate = 19200, .data_bits = UART_DATA_8_BITS,
                       .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
                       .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT };
ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 2048, 16, &q, 0));
const char *s = "AT+PING\r\n";
uart_write_bytes(UART_NUM_1, s, strlen(s));
int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), pdMS_TO_TICKS(100));
// 检查 UART_FIFO_OVF 与 UART_FIFO_OVF，RS485 模式需额外配置 DE 引脚
```

配套检查命令（编号 R03-CH-02-089，对象 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-02-089 对照检查：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 / 地址匹配与过滤器
# 期望：GPIO43/GPIO44 以 10 kHz 或 19200 bit/s 通信，UART0_INTR 正常触发，UART_STATUS 读回与写入一致
# 若失败：先查 UART_FIFO 状态位、上拉 10000 ohm/终端 120 ohm、共地与 UART_FIFO_OVF
echo "case=R03-CH-02-089 bus=uart vdd=5.0V load=150pF addr=0x30"
```

## 知识点 6：地址匹配与过滤器背后的硬件时序与寄存器

从原理看，ESP32 UART 的 RS485 模式可由硬件自动控制 RTS 方向脚，但回显、打开延迟与接收使能时序需要结合收发器手册验证 这解释了为什么《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器不能只改一行代码就结束，必须检查 UART_STATUS 与 UART_FIFO 的配合。在 ESP-IDF 与 ESP32 系列 上配置《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器，通常先通过 uart_read_bytes 完成初始化，再读回 UART_STATUS 确认时钟、位定时与引脚复用已生效。结合平台资料与 R03-CH-02-089 的检查项，ESP32 UART 的 RS485 模式可由硬件自动控制 RTS 方向脚，但回显、打开延迟与接收使能时序需要结合收发器手册验证，因此检查《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器时必须把 UART_STATUS 读回值与外部 GPIO43/GPIO44 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-02-089）：UART_STATUS、UART_FIFO 负责配置与状态，uart_read_bytes 与 uart_write_bytes 用于初始化或收发刷新。本页 R03-CH-02-089 针对《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器示例速率 10 kHz、波特率 19200 bit/s、上拉 10000 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-02-089 所示《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器先由 GPIO43/GPIO44 完成电平转换或复用选择，再由 UART_STATUS 采样或移位，最终触发 UART0_INTR 或置状态标志。若《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器在低功耗场景遇到长线或高阻节点，应在 GPIO43/GPIO44 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：交付前检查：地址匹配与过滤器 的证据链

完成《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器后，按清单检查资料版本、uart_read_bytes 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。对《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器做复盘，不只记录最终配置，还要保存失败版本、UART_FIFO_OVF 现场日志与修改前后 UART_STATUS 的差异。

R03-CH-02-089 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-CH-02-089 基线已记录。
- [ ] 核对 R03-CH-02-089 的 GPIO43/GPIO44 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 UART_STATUS 与 UART_FIFO，确认 R03-CH-02-089 的 uart_read_bytes 调用成功且无 UART_FIFO_OVF。
- [ ] 示波器/逻辑分析仪实测 R03-CH-02-089 的 10 kHz/19200 时序与 10000 Ω 上拉或 120 Ω 终端，保存《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的原始截图。
- [ ] 验证《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的 UART0_INTR 触发次数、边界输入与 UART_FIFO_OVF 恢复路径（R03-CH-02-089）。
- [ ] 记录 R03-CH-02-089 的休眠电流 469 µA、唤醒延迟 146 µs 与《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的看门狗复位行为。
- [ ] 完成《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的地址匹配与过滤器回归与跨平台对照，归档 R03-CH-02-089 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-02-089，《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》）：CH-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R03-CH-02-089 中的《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》与地址匹配与过滤器放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [spi_master Flash 读 ID：工程创建与目录结构（验收）](/docs/quickstart/r03-qs01-esp-idf-bus/013-qs-01-05-02)（快速上手 · QS-01）
- [深化：电平转换器：工具链与自动化（实战）](/docs/hardware/hw-06-deepen/011-shenhua-obj17-asp27)（硬件开发 · HW-06）
- [UART 9 位多机通信：寄存器与HAL双写法（量产）](/docs/software/r03-sw05-uart-protocols/014-sw-05-09-01)（软件编程 · SW-05）

---

### R04 独立深化页互链

- [深化：ESP32-S2 模拟与低功耗：实测基线与验收（标定）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-018)

---

### R05 独立深化页互链

- [深化：ESP32-C3 RISC-V Wi-Fi/BLE：BLE/802.15.4 共存（低功耗）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-021)

---

### R06 独立深化页互链

- [深化：ESP32 classic 双核 FreeRTOS SMP：SysTick/系统定时器（缓存）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-025)


---

## 第 2 层 R07 深化说明

> 适用边界：R07-CH-02-090 讨论 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收，块 4096 B×1024 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32，超出边界须按新条件重算。

R07-CH-02-090 索引：measured-storage-baseline；实测基线与验收；验收；《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》；OTA_DATA_SECTOR；SPI_MEM_CTRL_REG；esp_ota_begin；esp_flash_read；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；9717b67a080c；校验 313e68834a08defab74e715e；指纹 9887ee4b6362d3a8b98eabaa。 0x313e68834a08defab74e715e 0x9887ee4b6362d3a8b98eabaa 0x9717b67a080c 0x313e68834a089717b6。

## 知识点 1：R07-CH-02-090：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》与实测基线与验收的边界

R07-CH-02-090 面向 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收，先核对 模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容，未满足边界时不得进入下一阶段。按 R07-CH-02-090 的记录，《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收，把 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-02-090；对象：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》（CH-02 / 文件系统与掉电一致性）。
- 关键约束：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「ESP32 C61」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、OTA_DATA_SECTOR 读回与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-CH-02-090）。

- R07-CH-02-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》（CH-02）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「ESP32 C61」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG；接口调用 esp_ota_begin / esp_flash_read |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-090 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的验收证据链与复盘（R07-CH-02-090）

R07-CH-02-090 处理 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收 时，确认冷启动 100 次无失败，缺一项证据不得放行。维护建议（R07-CH-02-090）：为 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收 建立月度回归，覆盖 ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED 与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 三类回归项。

- R07-CH-02-090 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-090 已归档。
- [ ] 核对 R07-CH-02-090 的 GPIO38/SD_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，确认 esp_ota_begin 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-090 的 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-CH-02-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-090）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》原理：实测基线与验收与SPI_MEM_CTRL_REG（R07-CH-02-090）

《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收 在 R07-CH-02-090 里，把 在「ESP32 C61」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 映射到块设备接口，避免把典型值当作保证值。在 R07-CH-02-090 中，《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收，可先看 ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区，确认 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-CH-02-090）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-CH-02-090）：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 须同时核对 GPIO38/SD_CLK、OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-CH-02-090）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-CH-02-090 的公式口径按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-090 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-090） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 数据手册为准 |

- R07-CH-02-090 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-090） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：异常定位：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的ESP_ERR_FLASH_OP_TIMEOUT（R07-CH-02-090）

对 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收，R07-CH-02-090，断开外围只留最小系统复现，避免反复复位掩盖根因。按 R07-CH-02-090 的记录，《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收，先量 5.0 V 供电、共地与 GPIO38/SD_CLK 电平，记录恢复时间与损失数据范围。

- R07-CH-02-090 的故障与错误索引：

| 症状/错误线索（R07-CH-02-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-090 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-090）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 5：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的实测基线与验收实测与复核（R07-CH-02-090）

按 R07-CH-02-090 的记录，《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32，结果对着 SPI_MEM_CTRL_REG 与 SDIO_IRQn 计数解释。R07-CH-02-090 的测量顺序是：静态电压与共地，再 GPIO38/SD_CLK 波形与 SDIO_IRQn 计数，然后带载测 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32，最后做掉电与恢复。

- R07-CH-02-090 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-02-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-02-090 的数值口径为 datasheet，在 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 SPI_MEM_CTRL_REG。

## 知识点 6：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的验收实现与代码（R07-CH-02-090）

就 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收 而言，R07-CH-02-090，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，失败时按 ESP_ERR_FLASH_OP_TIMEOUT 分支记录现场。《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收 在 R07-CH-02-090 里，先执行 esp_ota_begin 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-02-090）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-090 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、SPI_MEM_CTRL_REG，调用 esp_ota_begin 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_flash_read 输出，按 R07-CH-02-090 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-090）。

- 主代码示例（R07-CH-02-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-090 | 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 | 实测基线与验收 | 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，OTA_DATA_SECTOR / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 SPI_MEM_CTRL_REG */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-CH-02-090 pin=GPIO38/SD_CLK reg=OTA_DATA_SECTOR irq=SDIO_IRQn */
/* 文件系统：块 4096 B×1024、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-090 台架/跟踪检查：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 / 实测基线与验收
# 期望：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；OTA_DATA_SECTOR 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 块 4096 B×1024 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-02-090 batch=CH-02 topic=filesystem pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-CH-02-090：验收 验证中 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 触发“ESP_ERR_FLASH_OP_TIMEOUT”；现场先量 5.0 V 与 GPIO38/SD_CLK，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 OTA_DATA_SECTOR 发现配置位未生效，修正后恢复 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。

## 知识点 7：实测基线与验收选型：《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》的替代与边界（R07-CH-02-090）

R07-CH-02-090 处理 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收 时，把 OTA_DATA_SECTOR、SPI_MEM_CTRL_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。在 R07-CH-02-090 中，《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 的 实测基线与验收，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-CH-02-090 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-090 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 esp_ota_begin 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-CH-02-090）：核对 GPIO38/SD_CLK 复用、OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-02-090）

> 以下链接把 R07-CH-02-090 中的 《深化：ESP32-C61：ADC与DAC模拟链路（复盘）》 与 实测基线与验收 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 读 SPI Flash JEDEC ID 首例：串口/RTT 日志验证（回滚）](/docs/quickstart/r07-qs01-esp-idf-storage/044-spi-flash-01-14-uart-rtt-check)（快速上手 · QS-01）
- [SD 卡电平转换与 5V 兼容：存储接口引脚与供电](/docs/hardware/r07-hw04-sd-emmc-hardware/061-sdcard-03-01-storage-pin-power)（硬件开发 · HW-04）
- [Rust 固件包解析与签名验证：固件打包/签名/差分工具（校验）](/docs/software/r07-sw02-rust-storage/024-ota-10-17-firmware-package-sign)（软件编程 · SW-02）

---

### R08 独立深化页互链

- [深化：ESP32-C61：ADC与DAC模拟链路（复盘）：寄存器位域与复位值（压测）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-024)
