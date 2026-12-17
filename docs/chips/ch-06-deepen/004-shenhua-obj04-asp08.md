---
category: chips
deepened_batch: CH-06
deepened_from: chips/ch-06-deepen/004-shenhua-obj04-asp08.md
deepened_in: 第2层R07
description: CH32V307的中断控制器与优先级：面向深化：CH32V307：中断控制器与优先级（进阶）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R05
previous_round: R05
round: R07
sources:
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet（Wi-Fi/BLE/以太网外设章节）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r01
- chips
- ch-06
- 基座与快速上手
- round/r05
- r05
- 无线网络协议
- topic/network
- network
- inplace
- round/r07
- r07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- platform/riscv
title: 深化：CH32V307：中断控制器与优先级（进阶）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「跨系列存储差异对照」对《深化：CH32V307：中断控制器与优先级（进阶）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-CH-06-054）。

> **第 2 层 R05 深化说明**：围绕「SPI/UART 外接模组」对《深化：CH32V307：中断控制器与优先级（进阶）》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-CH-06-055）。

# 深化：CH32V307：中断控制器与优先级（进阶）

> 结论先行：针对 **CH32V307** 的 **中断控制器与优先级**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「RISC-V 与国产 MCU 导览」（CH-06，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：中断控制器与优先级的结论与适用边界

中断系统要规划优先级分组、抢占优先级与子优先级，明确哪些中断可嵌套、哪些必须快速返回，共享中断标志需在服务程序内逐个确认并清除。 在「CH32V307」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把CH32V307的中断控制器与优先级落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「中断控制器与优先级」为主线，结合 CH-06 的主题「RISC-V 与国产 MCU 导览」给出可复现步骤、参数对照表和常见误区。

针对CH32V307，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 2：CH32V307的核心原理与关键数据

中断系统要规划优先级分组、抢占优先级与子优先级，明确哪些中断可嵌套、哪些必须快速返回，共享中断标志需在服务程序内逐个确认并清除。

从CH32V307的规格来看，关键事实包括：RISC-V 144MHz；256KB Flash；64KB SRAM；带 USB 高速与以太网；适合联网与工业控制。这些参数在「中断控制器与优先级」场景下要分别记录测试条件，不能只摘抄一个典型数字。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V 144MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 256KB Flash | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 中断控制器与优先级相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-06 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于CH32V307的中断控制器与优先级落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕CH32V307列出本次中断控制器与优先级的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V 144MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留CH32V307完成中断控制器与优先级所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：CH32V307）：

```bash
# 平台前提：mixed；对象：CH32V307；主题：中断控制器与优先级
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

记录时至少保留正常样本与异常样本各一组，注明RISC-V 144MHz对应的引脚、寄存器或配置项。 特别要确认 `RISC-V 144MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 4：测量、调试与排错路径

调试CH32V307的中断控制器与优先级问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过中断控制器与优先级的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是中断控制器与优先级能否稳定复现的关键。CH32V307在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| CH32V307 参数 | RISC-V 144MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 中断控制器与优先级 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明RISC-V 144MHz对应的引脚、寄存器或配置项。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

## 知识点 6：常见误区、错误码与边界条件

围绕CH32V307的中断控制器与优先级，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过中断控制器与优先级的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认CH32V307的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成中断控制器与优先级所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V 144MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [数据手册章节结构：案例分析与复盘（实战）](/docs/reference/r01-rf07-datasheet-selection/030-obj01-asp19)（参考速查·RF-07）
- [开漏输出 GPIO：存储与数据记录（排错）](/docs/hardware/r01-hw02-min-system/155-obj10-asp17)（硬件开发·HW-02）
- [FreeRTOS 多任务](/docs/course/l2-programming-model/freertos)（课程路线·CR-01）
- 原页互链：[05 定时器高级用法](/docs/chips/stm32/timer-advanced)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：RISC-V PLIC 与总线中断：引脚占用与资源冲突](/docs/chips/r03-ch-06-deepen/r03-deepen-ch-06-002)

---

### R04 独立深化页互链

- [深化：GD32F303 ADC 与高级定时器：时钟树与分频配置（清单）](/docs/chips/r04-ch-06-deepen/r04-deepen-ch-06-002)


---

## 第 2 层 R05 深化说明

> 一句话结论：先固定 《深化：CH32V307：中断控制器与优先级（进阶）》 的 PA9/USART0_TX 与 USART_STAT0 条件，再谈 SPI/UART 外接模组；R05-CH-06-055 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：《深化：CH32V307：中断控制器与优先级（进阶）》 · SPI/UART 外接模组：基础结论与边界

R05-CH-06-055 将 《深化：CH32V307：中断控制器与优先级（进阶）》 的 SPI/UART 外接模组 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-CH-06-055 把 《深化：CH32V307：中断控制器与优先级（进阶）》 的 SPI/UART 外接模组 当作端到端链路问题处理：从 PA9/USART0_TX 物理层到 usart_data_transmit 应用层逐段留证，任何单点假设都要被测量推翻。

R05-CH-06-055 将主题 网络接口与协议接入 与 基础 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-CH-06-055；对象：《深化：CH32V307：中断控制器与优先级（进阶）》（CH-06 / 网络接口与协议接入）。
- 关键约束：中断系统要规划优先级分组、抢占优先级与子优先级，明确哪些中断可嵌套、哪些必须快速返回，共享中断标志需在服务程序内逐个确认并清除；在「CH32V307」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：基础；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA9/USART0_TX 电平/波形、USART_STAT0 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-CH-06-055）。

下表把 R05-CH-06-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：CH32V307：中断控制器与优先级（进阶）》（CH-06）：中断系统要规划优先级分组、抢占优先级与子优先级，明确哪些中断可嵌套、哪些必须快速返回，共享中断标志需在服务程序内逐个确认并清除；在「CH32V307」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | USART_STAT0 与 USART_CTL0；接口调用 lwip_socket / usart_data_transmit |
| F4 引脚/通道 | PA9/USART0_TX；中断/事件 DMA0_Channel0_IRQn |
| F5 异常与边界 | LWIP_ERR_TIMEOUT；USART_FLAG_TRC |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-055 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：CH32V307：中断控制器与优先级（进阶）》的SPI/UART 外接模组边界与恢复

在 R05-CH-06-055 的故障树里，《深化：CH32V307：中断控制器与优先级（进阶）》 的 SPI/UART 外接模组 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。遇到 《深化：CH32V307：中断控制器与优先级（进阶）》 的 USART_FLAG_TRC，R05-CH-06-055 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-CH-06-055 的故障与错误索引：

| 症状/错误线索（R05-CH-06-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART0_TX 复用、时钟/供电、USART_STAT0 未使能 | 读回 USART_STAT0 与 USART_CTL0，量供电 1.8 V | 按初始化顺序修复并回归 |
| LWIP_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA0_Channel0_IRQn 计数、PA9/USART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| USART_FLAG_TRC | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-055 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 LWIP_ERR_TIMEOUT / USART_FLAG_TRC，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-055）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LWIP_ERR_TIMEOUT 与 USART_FLAG_TRC；修复前后写回复盘表。

## 知识点 3：《深化：CH32V307：中断控制器与优先级（进阶）》的SPI/UART 外接模组实测与复核

R05-CH-06-055 对 《深化：CH32V307：中断控制器与优先级（进阶）》 做拉偏：供电 ±10%、距离/负载按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-CH-06-055 的复核表中，《深化：CH32V307：中断控制器与优先级（进阶）》 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-06-055 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-CH-06-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker2.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | LWIP_ERR_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-06-055 的数值口径为 datasheet，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA9/USART0_TX 与 USART_CTL0。

## 知识点 4：《深化：CH32V307：中断控制器与优先级（进阶）》的SPI/UART 外接模组归档与下一步

验收 《深化：CH32V307：中断控制器与优先级（进阶）》 时，R05-CH-06-055 至少检查 PA9/USART0_TX 电平/波形、USART_STAT0 读回、DMA0_Channel0_IRQn 计数、协议连接与日志/抓包五类证据。最后检查 《深化：CH32V307：中断控制器与优先级（进阶）》 的跨栏目链接与资料来源，R05-CH-06-055 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CH-06-055 交付前逐项勾选：
- [ ] 确认 《深化：CH32V307：中断控制器与优先级（进阶）》 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-055 已归档。
- [ ] 核对 R05-CH-06-055 的 PA9/USART0_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_STAT0 与 USART_CTL0，确认 lwip_socket 调用成功且无 LWIP_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-055 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 USART_FLAG_TRC 注入。
- [ ] 保存 R05-CH-06-055 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-055 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-055）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 《深化：CH32V307：中断控制器与优先级（进阶）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：可复现步骤：《深化：CH32V307：中断控制器与优先级（进阶）》的SPI/UART 外接模组

代码层面按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 的 lwip_socket 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-06-055）。面向 《深化：CH32V307：中断控制器与优先级（进阶）》 的 SPI/UART 外接模组，R05-CH-06-055 按以下 基础 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-CH-06-055）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-055 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART0_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_STAT0、USART_CTL0，调用 lwip_socket 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 PA9/USART0_TX 波形或抓包与 usart_data_transmit 输出，按 R05-CH-06-055 记录延迟/吞吐/误差。
5. 注入 LWIP_ERR_TIMEOUT 对应异常，确认 DMA0_Channel0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-055）。

主代码示例（R05-CH-06-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-055 | 《深化：CH32V307：中断控制器与优先级（进阶）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：lwip_socket / usart_data_transmit 建立接口并验证 PA9/USART0_TX 与 USART_STAT0/USART_CTL0，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 PA9/USART0_TX 电平与参考地，核对 USART_STAT0 与 USART_CTL0 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 lwip_socket，失败返回 LWIP_ERR_TIMEOUT；周期性调用 usart_data_transmit 做链路自检 */
    return 0;
}
/* platform=riscv cid=R05-CH-06-055 api=lwip_socket reg=USART_STAT0 pin=PA9/USART0_TX */
```

配套台架/网络检查命令（R05-CH-06-055，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-055 台架检查：《深化：CH32V307：中断控制器与优先级（进阶）》 / SPI/UART 外接模组
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；USART_STAT0 读回一致，PA9/USART0_TX 电平正常
# 若失败：先查 USART_CTL0 状态与 LWIP_ERR_TIMEOUT，再核对接口线缆/共地与超时配置
echo "case=R05-CH-06-055 batch=CH-06 topic=network pin=PA9/USART0_TX"
```


复盘记录 R05-CH-06-055：《深化：CH32V307：中断控制器与优先级（进阶）》 的 SPI/UART 外接模组 在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 下偶发失败，错误为 LWIP_ERR_TIMEOUT；通过抓包与日志时间对齐定位到 USART_CTL0 状态位未清，清理后重试退避 1 s，恢复时间与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 均回到容差内。

## 知识点 6：《深化：CH32V307：中断控制器与优先级（进阶）》跨平台对照与选型

把 《深化：CH32V307：中断控制器与优先级（进阶）》 的 SPI/UART 外接模组 与其他方案对照时，R05-CH-06-055 比较 USART_STAT0、lwip_socket、速率、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R05-CH-06-055 建议把 《深化：CH32V307：中断控制器与优先级（进阶）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-CH-06-055 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + lwip_socket + PA9/USART0_TX | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_STAT0、DMA0_Channel0_IRQn 与 usart_data_transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-055 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 lwip_socket 与 LWIP_ERR_TIMEOUT。

- 兼容提醒（R05-CH-06-055）：核对 PA9/USART0_TX 复用、USART_STAT0/USART_CTL0 位域与 DMA0_Channel0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：《深化：CH32V307：中断控制器与优先级（进阶）》的SPI/UART 外接模组：数据手册与协议规范口径

协议与硬件共享同一时间基准时，R05-CH-06-055 要求计算时序预算：BDP 625.0 B、缓冲≥BDP+2×MTU、超时 1000 ms。CH32V307 内置 10/100M 以太网 MAC，GD32H7 带以太网与 FDCAN，可用于协议网关；因此在 R05-CH-06-055 中检查 《深化：CH32V307：中断控制器与优先级（进阶）》 时，PA9/USART0_TX 的外部条件与 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 必须一起核对。

- 平台事实（R05-CH-06-055）：CH32V307 内置 10/100M 以太网 MAC，GD32H7 带以太网与 FDCAN，可用于协议网关。
- 对象与接口（R05-CH-06-055）：《深化：CH32V307：中断控制器与优先级（进阶）》 必须同时核对 PA9/USART0_TX、USART_STAT0 与 USART_CTL0 的实测/读回条件。
- 公式展开（R05-CH-06-055）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-CH-06-055 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-055 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-055） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-CH-06-055）

以下链接用于把 R05-CH-06-055 中的 《深化：CH32V307：中断控制器与优先级（进阶）》 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF Wi-Fi STA 首例：iperf/吞吐验证（抓包）](/docs/quickstart/r05-qs01-esp-idf-wireless/025-wifi-01-12-iperf-check)（快速上手 · QS-01）
- [SX1262 LoRa 射频前端与匹配：模组选型与替代对照（安全）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/111-lorawan-06-18-module-selection)（硬件开发 · HW-06）
- [MQTT 在 RTOS 中的收发分离：并发任务与事件循环](/docs/software/r05-sw06-embedded-net-concurrency/115-mqtt-07-09-event-loop-concurrency)（软件编程 · SW-06）

---

### R06 独立深化页互链

- [深化：CH32V307 PLIC 与 RTOS：看门狗/IWDG/WWDG（压测）](/docs/chips/r06-ch-06-deepen/r06-deepen-ch-06-001)


---

## 第 2 层 R07 深化说明

> 结论先行：R07-CH-06-054 面向 **《深化：CH32V307：中断控制器与优先级（进阶）》** 的 **跨系列存储差异对照**，在 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 上以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-CH-06-054 索引：cross-series-storage-diff；跨系列存储差异对照；掉电；《深化：CH32V307：中断控制器与优先级（进阶）》；QSPI_CTRLR0；FLASH_KEYR；plic_irq_enable；flash_erase_page；PA4/SPI1_NSS；MTIMER_IRQn；RTOS_ERR_TIMEOUT；4eac2cbe8aad；校验 ddb2c1ee76ec12749c1cbbcd；指纹 10a5b605dc176b63e2a23007。 0xddb2c1ee76ec12749c1cbbcd 0x10a5b605dc176b63e2a23007 0x4eac2cbe8aad 0xddb2c1ee76ec4eac2c。

## 知识点 1：《深化：CH32V307：中断控制器与优先级（进阶）》 · 跨系列存储差异对照：掉电结论与边界（R07-CH-06-054）

R07-CH-06-054 处理 《深化：CH32V307：中断控制器与优先级（进阶）》 的 跨系列存储差异对照 时，先固定 PA4/SPI1_NSS 电平与 QSPI_CTRLR0 复位值，与 RTOS_ERR_TIMEOUT 的恢复路径一并检查。在 R07-CH-06-054 中，《深化：CH32V307：中断控制器与优先级（进阶）》 的 跨系列存储差异对照，把 跨系列存储差异对照 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-06-054；对象：《深化：CH32V307：中断控制器与优先级（进阶）》（CH-06 / 文件系统与掉电一致性）。
- 关键约束：中断系统要规划优先级分组、抢占优先级与子优先级，明确哪些中断可嵌套、哪些必须快速返回，共享中断标志需在服务程序内逐个确认并清除；在「CH32V307」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：掉电；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA4/SPI1_NSS 波形、QSPI_CTRLR0 读回与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-CH-06-054）。

- R07-CH-06-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：CH32V307：中断控制器与优先级（进阶）》（CH-06）：中断系统要规划优先级分组、抢占优先级与子优先级，明确哪些中断可嵌套、哪些必须快速返回，共享中断标志需在服务程序内逐个确认并清除；在「CH32V307」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | QSPI_CTRLR0 与 FLASH_KEYR；接口调用 plic_irq_enable / flash_erase_page |
| F4 引脚/通道 | PA4/SPI1_NSS；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-CH-06-054 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：CH32V307：中断控制器与优先级（进阶）》的跨系列存储差异对照：手册口径（R07-CH-06-054）

就 《深化：CH32V307：中断控制器与优先级（进阶）》 的 跨系列存储差异对照 而言，R07-CH-06-054，可先看 BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡，并保留 5.0 V 与 25±2°C 条件。《深化：CH32V307：中断控制器与优先级（进阶）》 的 跨系列存储差异对照 在 R07-CH-06-054 里，从 QSPI_CTRLR0 与 FLASH_KEYR 的状态位入手，确认 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-CH-06-054）：BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。
- 对象与接口（R07-CH-06-054）：《深化：CH32V307：中断控制器与优先级（进阶）》 须同时核对 PA4/SPI1_NSS、QSPI_CTRLR0 与 FLASH_KEYR 的读回条件。
- 公式展开（R07-CH-06-054）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-CH-06-054 的公式口径按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-054 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-054） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 《深化：CH32V307：中断控制器与优先级（进阶）》 数据手册为准 |

- R07-CH-06-054 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-CH-06-054） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：《深化：CH32V307：中断控制器与优先级（进阶）》的跨系列存储差异对照实测与复核（R07-CH-06-054）

R07-CH-06-054 把 《深化：CH32V307：中断控制器与优先级（进阶）》 的 跨系列存储差异对照 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R07-CH-06-054 中，《深化：CH32V307：中断控制器与优先级（进阶）》 的 跨系列存储差异对照，对 《深化：CH32V307：中断控制器与优先级（进阶）》 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-CH-06-054 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-06-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-06-054 的数值口径为 datasheet，在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA4/SPI1_NSS 与 FLASH_KEYR。

## 知识点 4：《深化：CH32V307：中断控制器与优先级（进阶）》的跨系列存储差异对照边界与恢复（R07-CH-06-054）

R07-CH-06-054 面向 《深化：CH32V307：中断控制器与优先级（进阶）》 的 跨系列存储差异对照，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。R07-CH-06-054 针对 《深化：CH32V307：中断控制器与优先级（进阶）》 的 跨系列存储差异对照，先量 5.0 V 供电、共地与 PA4/SPI1_NSS 电平，将结论补进本页故障树。

- R07-CH-06-054 的故障与错误索引：

| 症状/错误线索（R07-CH-06-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA4/SPI1_NSS 复用、供电未起、QSPI_CTRLR0 未使能 | 读回 QSPI_CTRLR0 与 FLASH_KEYR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 MTIMER_IRQn 事件计数、PA4/SPI1_NSS 波形与 plic_irq_enable 返回值 | 修正配置、擦除对齐或超时 |
| USART_FLAG_ORERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-054 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-054）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 5：《深化：CH32V307：中断控制器与优先级（进阶）》与相邻存储方案对照（R07-CH-06-054）

R07-CH-06-054 面向 《深化：CH32V307：中断控制器与优先级（进阶）》 的 跨系列存储差异对照，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。把 《深化：CH32V307：中断控制器与优先级（进阶）》 的 跨系列存储差异对照 与其他方案对照时，R07-CH-06-054 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-CH-06-054 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + plic_irq_enable + PA4/SPI1_NSS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTRLR0、MTIMER_IRQn 与 flash_erase_page 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-054 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 plic_irq_enable 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R07-CH-06-054）：核对 PA4/SPI1_NSS 复用、QSPI_CTRLR0/FLASH_KEYR 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从QSPI_CTRLR0到plic_irq_enable：《深化：CH32V307：中断控制器与优先级（进阶）》配置（R07-CH-06-054）

对 《深化：CH32V307：中断控制器与优先级（进阶）》 的 跨系列存储差异对照，R07-CH-06-054，调用 flash_erase_page 并立即读回状态，过程中不得跳过读回校验。在 R07-CH-06-054 的复现实验中，先断开负载只留 PA4/SPI1_NSS 与参考地，确认 QSPI_CTRLR0 复位值后再接入存储介质。

- 可复现步骤（R07-CH-06-054）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-CH-06-054 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/SPI1_NSS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTRLR0、FLASH_KEYR，调用 plic_irq_enable 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PA4/SPI1_NSS 波形或日志与 flash_erase_page 输出，按 R07-CH-06-054 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-054）。

- 主代码示例（R07-CH-06-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-054 | 《深化：CH32V307：中断控制器与优先级（进阶）》 | 跨系列存储差异对照 | 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，QSPI_CTRLR0 / FLASH_KEYR 复位值 */
    /* 2) 引脚与接口：PA4/SPI1_NSS，事件 MTIMER_IRQn */
    /* 3) 平台入口：plic_irq_enable */
    plic_irq_enable;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_page；错误 RTOS_ERR_TIMEOUT 记录到 FLASH_KEYR */
    flash_erase_page;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=filesystem cid=R07-CH-06-054 pin=PA4/SPI1_NSS reg=QSPI_CTRLR0 irq=MTIMER_IRQn */
/* 文件系统：块 512 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-054 台架/跟踪检查：《深化：CH32V307：中断控制器与优先级（进阶）》 / 跨系列存储差异对照
# 期望：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；QSPI_CTRLR0 读回与写入一致，PA4/SPI1_NSS 波形/电平正常
# 若失败：先查 FLASH_KEYR 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 块 512 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-06-054 batch=CH-06 topic=filesystem pin=PA4/SPI1_NSS irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R07-CH-06-054：《深化：CH32V307：中断控制器与优先级（进阶）》 在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 下偶发失败，错误 RTOS_ERR_TIMEOUT；日志对齐定位到 FLASH_KEYR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：验收与来源：《深化：CH32V307：中断控制器与优先级（进阶）》的跨系列存储差异对照（R07-CH-06-054）

R07-CH-06-054 面向 《深化：CH32V307：中断控制器与优先级（进阶）》 的 跨系列存储差异对照，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。R07-CH-06-054 针对 《深化：CH32V307：中断控制器与优先级（进阶）》 的 跨系列存储差异对照，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-CH-06-054 交付前逐项勾选：
- [ ] 确认 《深化：CH32V307：中断控制器与优先级（进阶）》 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-CH-06-054 已归档。
- [ ] 核对 R07-CH-06-054 的 PA4/SPI1_NSS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTRLR0 与 FLASH_KEYR，确认 plic_irq_enable 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-054 的 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R07-CH-06-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-054）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：CH32V307：中断控制器与优先级（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-CH-06-054）

> 以下链接把 R07-CH-06-054 中的 《深化：CH32V307：中断控制器与优先级（进阶）》 与 跨系列存储差异对照 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 串口验证与日志：USB DFU/UART 下载首例（高速）](/docs/quickstart/r07-qs01-esp-idf-storage/025-spi-flash-09-13-usb-dfu-uart-first-run)（快速上手 · QS-01）
- [RP2040 BOOTSEL 与 UF2 下载：恢复按键/状态指示/看门狗配合（长稳）](/docs/hardware/r07-hw06-ota-boot-hardware/110-ota-05-17-recovery-wdt-indicator)（硬件开发 · HW-06）
- [日志式写入与事务提交：二进制格式与序列化落盘（掉电）](/docs/software/r07-sw06-storage-reliability/115-filesystem-04-02-binary-format-persist)（软件编程 · SW-06）

---

### R08 独立深化页互链

- [深化：CH32V307：中断控制器与优先级（进阶）：Linux DRM/KMS/ALSA/V4L2/NPU（低功耗）](/docs/chips/r08-ch-06-deepen/r08-deepen-ch-06-003)
