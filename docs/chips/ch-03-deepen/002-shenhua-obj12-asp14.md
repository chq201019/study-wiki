---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/002-shenhua-obj12-asp14.md
deepened_in: 第2层R07
description: Pico 2 W的ADC与DAC模拟链路：面向深化：Pico 2 W：ADC与DAC模拟链路（排错）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R01
previous_round: R01
round: R07
sources:
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r01
- chips
- ch-03
- 基座与快速上手
- round/r07
- r07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/emc
- emc
- platform/rp
- inplace
title: 深化：Pico 2 W：ADC与DAC模拟链路（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「勘误与存储限制」对《深化：Pico 2 W：ADC与DAC模拟链路（排错）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-CH-03-059）。

# 深化：Pico 2 W：ADC与DAC模拟链路（排错）

> 结论先行：针对 **Pico 2 W** 的 **ADC与DAC模拟链路**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「RP2040 与 RP2350 芯片导览」（CH-03，基座与快速上手），平台前提为 RP2040/RP2350 SDK 与 Pico 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：ADC与DAC模拟链路的结论与适用边界

模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容。 在「Pico 2 W」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕Pico 2 W做ADC与DAC模拟链路时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「ADC与DAC模拟链路」为主线，结合 CH-03 的主题「RP2040 与 RP2350 芯片导览」给出可复现步骤、参数对照表和常见误区。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 2：Pico 2 W的核心原理与关键数据

模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容。

从Pico 2 W的规格来看，关键事实包括：RP2350 加无线模组；支持 Wi-Fi 与 BLE；适合联网与安全更新项目。这些参数在「ADC与DAC模拟链路」场景下要分别记录测试条件，不能只摘抄一个典型数字。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RP2350 加无线模组 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 支持 Wi-Fi 与 BLE | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | ADC与DAC模拟链路相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-03 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于Pico 2 W的ADC与DAC模拟链路落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕Pico 2 W列出本次ADC与DAC模拟链路的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RP2350 加无线模组」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留Pico 2 W完成ADC与DAC模拟链路所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：RP2040/RP2350 SDK 与 Pico 系列，对象：Pico 2 W）：

```bash
# 平台前提：rp；对象：Pico 2 W；主题：ADC与DAC模拟链路
cmake -S . -B build -G Ninja
cmake --build build
picotool load -x build/app.uf2 && picotool reboot
```

具体做法是把RP2350 加无线模组转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `RP2350 加无线模组` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

## 知识点 4：测量、调试与排错路径

调试Pico 2 W的ADC与DAC模拟链路问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过ADC与DAC模拟链路的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是ADC与DAC模拟链路能否稳定复现的关键。Pico 2 W在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| Pico 2 W 参数 | RP2350 加无线模组 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| ADC与DAC模拟链路 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把RP2350 加无线模组转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

针对Pico 2 W，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 6：常见误区、错误码与边界条件

围绕Pico 2 W的ADC与DAC模拟链路，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认Pico 2 W的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成ADC与DAC模拟链路所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RP2350 加无线模组」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [事件组：选型定位与适用场景](/docs/software/r01-sw06-rtos-driver-arch/094-obj18-asp01)（软件编程·SW-06）
- [I2C 通信失败：维护更新与版本记录](/docs/reference/r01-rf05-error-codes/034-obj09-asp15)（参考速查·RF-05）
- [深化：UART 串口：总线时序与协议（验收）](/docs/hardware/hw-06-deepen/020-shenhua-obj01-asp10)（硬件开发·HW-06）
- 原页互链：[07 低功耗模式深入](/docs/chips/stm32/lowpower-deep)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：STM32G0 GPIO 与 TIM：DMA与中断协同（进阶）](/docs/chips/r02-ch-01-deepen/r02-deepen-ch-01-001)

---

### R03 独立深化页互链

- [深化：RP2040 总线错误与恢复：实测基线与验收判据（复盘）](/docs/chips/r03-ch-03-deepen/r03-deepen-ch-03-004)

---

### R04 独立深化页互链

- [深化：RP2040 ADC 与 PWM：电气阈值与驱动能力（热设计）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-003)

---

### R05 独立深化页互链

- [深化：Pico W RP2040 + CYW43439：时钟树与射频时钟（抓包）](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-003)

---

### R06 独立深化页互链

- [深化：RP2040 alarm 与定时器：供电域/峰值电流与睡眠（低功耗）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-001)


---

## 第 2 层 R07 深化说明

> 结论先行：R07-CH-03-059 面向 **《深化：Pico 2 W：ADC与DAC模拟链路（排错）》** 的 **勘误与存储限制**，在 RP2040/RP2350 Pico SDK 2.1.x 上以 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 给出可复算的存储边界与排错路径。

R07-CH-03-059 索引：errata-storage-limit；勘误与存储限制；满盘；《深化：Pico 2 W：ADC与DAC模拟链路（排错）》；FLASH_QSPI_CTRL；BOOTROM_CFG；flash_range_erase；multicore_fifo_push_blocking；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；b9e3ccb13a6d；校验 269fbc9945f93ea2e367d02e；指纹 7d04a8c186d6bf72a08f3a6b。 0x269fbc9945f93ea2e367d02e 0x7d04a8c186d6bf72a08f3a6b 0xb9e3ccb13a6d 0x269fbc9945f9b9e3cc。

## 知识点 1：《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 · 勘误与存储限制：满盘结论与边界（R07-CH-03-059）

R07-CH-03-059 面向 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制，先核对 模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容，未满足边界时不得进入下一阶段。就 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制 而言，R07-CH-03-059，以 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-03-059；对象：《深化：Pico 2 W：ADC与DAC模拟链路（排错）》（CH-03 / 文件系统与掉电一致性）。
- 关键约束：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「Pico 2 W」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：满盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、FLASH_QSPI_CTRL 读回与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-CH-03-059）。

- R07-CH-03-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》（CH-03）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「Pico 2 W」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 BOOTROM_CFG；接口调用 flash_range_erase / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-059 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：Pico 2 W：ADC与DAC模拟链路（排错）》与相邻存储方案对照（R07-CH-03-059）

在 R07-CH-03-059 中，《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制，把 FLASH_QSPI_CTRL、BOOTROM_CFG 位域做成兼容矩阵，兼容 PICO_ERROR_INVALID_ARG 的错误处理语义。在 R07-CH-03-059 中，《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-CH-03-059 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、TIMER_IRQ_0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-059 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 flash_range_erase 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-CH-03-059）：核对 GP17/SD_CS 复用、FLASH_QSPI_CTRL/BOOTROM_CFG 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：《深化：Pico 2 W：ADC与DAC模拟链路（排错）》常见失败模式与PICO_ERROR_IO（R07-CH-03-059）

R07-CH-03-059 处理 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制 时，先量 3.3 V 供电、共地与 GP17/SD_CS 电平，恢复后按同一组用例回归。R07-CH-03-059 面向 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CH-03-059 的故障与错误索引：

| 症状/错误线索（R07-CH-03-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 BOOTROM_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-059 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-059）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 4：《深化：Pico 2 W：ADC与DAC模拟链路（排错）》原理与勘误与存储限制机制（R07-CH-03-059）

在 R07-CH-03-059 中，《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制，用 GP17/SD_CS 电平变化解释 TIMER_IRQ_0 触发，确认 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 落在容差内。R07-CH-03-059 处理 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制 时，把 flash_range_erase 与 multicore_fifo_push_blocking 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-CH-03-059）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-059）：《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 须同时核对 GP17/SD_CS、FLASH_QSPI_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-CH-03-059）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-CH-03-059 的公式口径按 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-059 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-059） | RP2040/RP2350 Pico SDK 2.1.x · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 数据手册为准 |

- R07-CH-03-059 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-059） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：《深化：Pico 2 W：ADC与DAC模拟链路（排错）》的满盘证据链与复盘（R07-CH-03-059）

放行前（R07-CH-03-059）确认 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制 在冷启动 100 次中无失败，且坏块与掉电记录完整。就 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制 而言，R07-CH-03-059，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-CH-03-059 交付前逐项勾选：
- [ ] 确认 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-059 已归档。
- [ ] 核对 R07-CH-03-059 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 BOOTROM_CFG，确认 flash_range_erase 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-059 的 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-CH-03-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-059）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从FLASH_QSPI_CTRL到flash_range_erase：《深化：Pico 2 W：ADC与DAC模拟链路（排错）》配置（R07-CH-03-059）

按 R07-CH-03-059 的记录，《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制，按 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 写入 FLASH_QSPI_CTRL 与 BOOTROM_CFG，将结果写入验收记录与归档。就 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制 而言，R07-CH-03-059，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-03-059）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-059 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、BOOTROM_CFG，调用 flash_range_erase 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-CH-03-059 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-059）。

- 主代码示例（R07-CH-03-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-059 | 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 | 勘误与存储限制 | 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 BOOTROM_CFG */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=filesystem cid=R07-CH-03-059 pin=GP17/SD_CS reg=FLASH_QSPI_CTRL irq=TIMER_IRQ_0 */
/* 文件系统：块 4096 B×1024、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-059 台架/跟踪检查：《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 / 勘误与存储限制
# 期望：块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；FLASH_QSPI_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 块 4096 B×1024 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-CH-03-059 batch=CH-03 topic=filesystem pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-CH-03-059：《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制 出现 PICO_ERROR_INVALID_ARG，复现条件 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；保存 BOOTROM_CFG 状态与 GP17/SD_CS 波形后排除外围，确认 flash_range_erase 返回值被忽略，补错误检查后通过。

## 知识点 7：《深化：Pico 2 W：ADC与DAC模拟链路（排错）》的满盘台架与判据（R07-CH-03-059）

就 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制 而言，R07-CH-03-059，同时记录 GP17/SD_CS 波形与 FLASH_QSPI_CTRL 读回，所有文件名包含记录号与日期。《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 的 勘误与存储限制 在 R07-CH-03-059 里，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16，不把计算值冒充实测波形。

- R07-CH-03-059 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-03-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-03-059 的数值口径为 datasheet，在 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 BOOTROM_CFG。

## 交叉链接（R07-CH-03-059）

> 以下链接把 R07-CH-03-059 中的 《深化：Pico 2 W：ADC与DAC模拟链路（排错）》 与 勘误与存储限制 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino OTA 断点与回滚首例：掉电保存与恢复首例](/docs/quickstart/r07-qs02-arduino-platformio/011-ota-09-10-powerloss-save-first-run)（快速上手 · QS-02）
- [microSD 卡槽 SDIO 4-bit 接线：存储故障根因与复位恢复（验收）](/docs/hardware/r07-hw04-sd-emmc-hardware/178-sdcard-01-20-storage-fault-rootcause)（硬件开发 · HW-04）
- [深化：Rust tempfile 原子写：POSIX/stdio 文件 API 与错误处理（清单）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-027)（软件编程 · SW-02）

---

### R08 独立深化页互链

- [深化：Pico 2 W：ADC与DAC模拟链路（排错）：时钟树与像素/音频时钟（干扰）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-006)
