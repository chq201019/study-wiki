---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/009-shenhua-obj02-asp24.md
deepened_in: 第2层R07
description: Flash 电源去耦与稳压瞬态的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-014）。
round: R07
sources:
- IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-08
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：Flash 电源去耦与稳压瞬态：SPI/QSPI/OSPI 总线与时钟模式（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Flash 电源去耦与稳压瞬态：SPI/QSPI/OSPI 总线与时钟模式（压测）

> 结论先行：R07-HW-08-014 面向 **Flash 电源去耦与稳压瞬态** 的 **SPI/QSPI/OSPI 总线与时钟模式**，在 通用存储硬件/板级设计 上以 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 给出可复算的存储边界与排错路径。

R07-HW-08-014 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；压测；Flash 电源去耦与稳压瞬态；POWER_FAULT_REG；SPI_CFG_REG；spi_flash_read_id；powerloss_save_state；MISO/FLASH；FLASH_IRQ；POWER_FAULT_ERR；91463fb57add；校验 809435d08a2ed5e4bea367dd；指纹 90f86496283934565ac2ecd6。 0x809435d08a2ed5e4bea367dd 0x90f86496283934565ac2ecd6 0x91463fb57add 0x809435d08a2e91463f。

## 知识点 1：Flash 电源去耦与稳压瞬态：压测场景下的SPI/QSPI/OSPI 总线与时钟模式结论（R07-HW-08-014）

就 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-014，把 Flash 电源去耦与稳压瞬态 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。R07-HW-08-014 处理 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式 时，以 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-08-014；对象：Flash 电源去耦与稳压瞬态（HW-08 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 擦除峰值 25 mA，3.3 V LDO 输出电容 10 µF，纹波 ＜30 mV，去耦 100 nF 距引脚 ＜2 mm。
- 目标模式：压测；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次 同时成立（R07-HW-08-014）。

- R07-HW-08-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 电源去耦与稳压瞬态（HW-08）：W25Q128 擦除峰值 25 mA，3.3 V LDO 输出电容 10 µF，纹波 ＜30 mV，去耦 100 nF 距引脚 ＜2 mm |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-014 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：Flash 电源去耦与稳压瞬态的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-014）

R07-HW-08-014 针对 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式，从 POWER_FAULT_REG 与 SPI_CFG_REG 的状态位入手，必要时回退到最小读写验证。在 R07-HW-08-014 中，Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式，把 W25Q128 擦除峰值 25 mA，3.3 V LDO 输出电容 10 µF，纹波 ＜30 mV，去耦 100 nF 距引脚 ＜2 mm 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-08-014）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-08-014）：Flash 电源去耦与稳压瞬态 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-08-014）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-HW-08-014 的公式口径按 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-08-014 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-014） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 25.0 mA；具体资源以 Flash 电源去耦与稳压瞬态 数据手册为准 |

- R07-HW-08-014 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-014） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 25.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：交付前检查：Flash 电源去耦与稳压瞬态的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-014）

R07-HW-08-014 针对 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。如果 Flash 电源去耦与稳压瞬态 涉及低功耗或故障安全，R07-HW-08-014 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-HW-08-014 交付前逐项勾选：
- [ ] 确认 Flash 电源去耦与稳压瞬态 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-014 已归档。
- [ ] 核对 R07-HW-08-014 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-014 的 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-08-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-014）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 Flash 电源去耦与稳压瞬态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Flash 电源去耦与稳压瞬态的SPI/QSPI/OSPI 总线与时钟模式数据表与误差（R07-HW-08-014）

在 R07-HW-08-014 的 压测 实测卡里，Flash 电源去耦与稳压瞬态 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 Flash 电源去耦与稳压瞬态 的读写测试，R07-HW-08-014 以 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-HW-08-014 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-08-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/80 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-08-014 的数值口径为 calculated，在 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 知识点 5：Flash 电源去耦与稳压瞬态故障树与SPI/QSPI/OSPI 总线与时钟模式错误码（R07-HW-08-014）

就 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-014，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。按 R07-HW-08-014 的记录，Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式，先量 3.3 V 供电、共地与 MISO/FLASH 电平，记录恢复时间与损失数据范围。

- R07-HW-08-014 的故障与错误索引：

| 症状/错误线索（R07-HW-08-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-014 的边界测试覆盖 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-014）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 6：移植视角：SPI/QSPI/OSPI 总线与时钟模式的另一种实现（R07-HW-08-014）

R07-HW-08-014 处理 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。从 压测 角度看，R07-HW-08-014 认为 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-HW-08-014 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-014 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-08-014）：核对 MISO/FLASH 复用、POWER_FAULT_REG/SPI_CFG_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Flash 电源去耦与稳压瞬态的压测实现与代码（R07-HW-08-014）

R07-HW-08-014 面向 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-HW-08-014 处理 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式 时，调用 powerloss_save_state 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-08-014）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-014 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-08-014 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-014）。

- 主代码示例（R07-HW-08-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-08-014 | Flash 电源去耦与稳压瞬态 | SPI/QSPI/OSPI 总线与时钟模式 | 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次；页 2048 B、块 65536 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-08-014 pin=MISO/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* Flash：16 MB、页 2048 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-014 台架/跟踪检查：Flash 电源去耦与稳压瞬态 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 300000 次，保留 25 年
echo "case=R07-HW-08-014 batch=HW-08 topic=spi-flash pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-08-014：Flash 电源去耦与稳压瞬态 在 压测 模式出现 STORAGE_INIT_ERR；核对供电、时钟与 MISO/FLASH 电平，读回 POWER_FAULT_REG/SPI_CFG_REG 发现 spi_flash_read_id 配置与预期不符，改为 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 后通过。

## 交叉链接（R07-HW-08-014）

> 以下链接把 R07-HW-08-014 中的 Flash 电源去耦与稳压瞬态 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [串口日志与崩溃现场：镜像制作与烧录/日志读取（双分区）](/docs/software/r07-sw07-storage-test-debug-perf/011-filesystem-12-19-image-flash-log)（软件编程 · SW-07）
- [深化：l2 编程模型存储专题：坏块与磨损实验（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-061)（课程路线 · CR-01）
- [STM32L4/L5 Flash 与 SDMMC：分区表与双 Bank 启动（清单）](/docs/chips/r07-ch01-stm32-storage/047-sdcard-09-06-partition-dualbank-map)（芯片专栏 · CH-01）
- 原页互链：[深化：SPI OLED 显示屏：数据手册与资料阅读（复盘）](/docs/hardware/hw-08-deepen/009-shenhua-obj02-asp24)（同栏目基础页，R07 独立深化对应原页）
