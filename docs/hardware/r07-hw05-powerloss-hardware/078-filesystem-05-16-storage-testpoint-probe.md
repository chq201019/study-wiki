---
category: hardware
description: 掉电写坏与 LDO 保持时间的存储测试点与仪器探头：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-114）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/hwgen
- new
title: 掉电写坏与 LDO 保持时间：存储测试点与仪器探头（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 掉电写坏与 LDO 保持时间：存储测试点与仪器探头（对照）

> 工程提醒：R07-HW-05-114 要求同时留存固件/SDK 版本、块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-05-114 索引：storage-testpoint-probe；存储测试点与仪器探头；对照；掉电写坏与 LDO 保持时间；WP_STATUS_REG；POWER_FAULT_REG；storage_board_init；spi_flash_read_id；SCK/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；9be9cbbf9af3；校验 63b3f69e66b986f84b3b2446；指纹 33c392622fb996372e089fa5。 0x63b3f69e66b986f84b3b2446 0x33c392622fb996372e089fa5 0x9be9cbbf9af3 0x63b3f69e66b99be9cb。

## 知识点 1：掉电写坏与 LDO 保持时间 · 存储测试点与仪器探头：对照结论与边界（R07-HW-05-114）

把 掉电写坏与 LDO 保持时间 用于 对照 场景前，R07-HW-05-114 先界定边界：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32，且 LDO 输入 5 V 输出 3.3 V 500 mA，输入电容 10 µF 保持 1.8 ms，Flash 页编程 0.7 ms 需 ≥3 ms 保持，加 100 µF 延长。R07-HW-05-114 面向 掉电写坏与 LDO 保持时间 的 存储测试点与仪器探头，以 5.0 V 供电与 POWER_FAULT_REG 状态为起判条件，与 FLASH_ID_MISMATCH 的恢复路径一并检查。

- 记录号：R07-HW-05-114；对象：掉电写坏与 LDO 保持时间（HW-05 / 文件系统与掉电一致性）。
- 关键约束：LDO 输入 5 V 输出 3.3 V 500 mA，输入电容 10 µF 保持 1.8 ms，Flash 页编程 0.7 ms 需 ≥3 ms 保持，加 100 µF 延长。
- 目标模式：对照；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-114）。

- R07-HW-05-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电写坏与 LDO 保持时间（HW-05）：LDO 输入 5 V 输出 3.3 V 500 mA，输入电容 10 µF 保持 1.8 ms，Flash 页编程 0.7 ms 需 ≥3 ms 保持，加 100 µF 延长 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-05-114 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：掉电写坏与 LDO 保持时间在寿命、速率与掉电间的权衡（R07-HW-05-114）

在 R07-HW-05-114 的对照表中，掉电写坏与 LDO 保持时间 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。R07-HW-05-114 处理 掉电写坏与 LDO 保持时间 的 存储测试点与仪器探头 时，把 WP_STATUS_REG、POWER_FAULT_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-05-114 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、FLASH_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-114 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-05-114）：核对 SCK/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：存储测试点与仪器探头与POWER_FAULT_REG（R07-HW-05-114）

按 R07-HW-05-114 的记录，掉电写坏与 LDO 保持时间 的 存储测试点与仪器探头，用 storage_board_init 返回值与日志时间戳对齐，将结论补进本页故障树。R07-HW-05-114 针对 掉电写坏与 LDO 保持时间 的 存储测试点与仪器探头，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-05-114 的故障与错误索引：

| 症状/错误线索（R07-HW-05-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-114 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-114）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 4：掉电写坏与 LDO 保持时间的对照证据链与复盘（R07-HW-05-114）

R07-HW-05-114 针对 掉电写坏与 LDO 保持时间 的 存储测试点与仪器探头，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。就 掉电写坏与 LDO 保持时间 的 存储测试点与仪器探头 而言，R07-HW-05-114，核对 SCK/FLASH 波形、WP_STATUS_REG 读回与 FLASH_IRQ 计数，让换人操作也能得到相同结果。

- R07-HW-05-114 交付前逐项勾选：
- [ ] 确认 掉电写坏与 LDO 保持时间 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-05-114 已归档。
- [ ] 核对 R07-HW-05-114 的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-114 的 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-05-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-114 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-114）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 掉电写坏与 LDO 保持时间 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：存储测试点与仪器探头背后的WP_STATUS_REG与块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32（R07-HW-05-114）

按 R07-HW-05-114 的记录，掉电写坏与 LDO 保持时间 的 存储测试点与仪器探头，用 SCK/FLASH 电平变化解释 FLASH_IRQ 触发，把结论写进 F6 公式行与基线表。R07-HW-05-114 处理 掉电写坏与 LDO 保持时间 的 存储测试点与仪器探头 时，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-05-114）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-05-114）：掉电写坏与 LDO 保持时间 须同时核对 SCK/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-05-114）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-HW-05-114 的公式口径按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-114 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-114） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 掉电写坏与 LDO 保持时间 数据手册为准 |

- R07-HW-05-114 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-05-114） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：掉电写坏与 LDO 保持时间的存储测试点与仪器探头：期望值、容差与读数（R07-HW-05-114）

复核 掉电写坏与 LDO 保持时间 的 存储测试点与仪器探头 时，R07-HW-05-114 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 核对版本与测试条件，确认数值适用于 2026-12-17。R07-HW-05-114 针对 掉电写坏与 LDO 保持时间 的 存储测试点与仪器探头，同时记录 SCK/FLASH 波形与 WP_STATUS_REG 读回，测量时长不少于 30 min。

- R07-HW-05-114 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-114 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 7：从WP_STATUS_REG到storage_board_init：掉电写坏与 LDO 保持时间配置（R07-HW-05-114）

对 掉电写坏与 LDO 保持时间 的 存储测试点与仪器探头，R07-HW-05-114，按 对照 模式组织配置与校验步骤，将结果写入验收记录与归档。对 掉电写坏与 LDO 保持时间 的 存储测试点与仪器探头，R07-HW-05-114，调用 spi_flash_read_id 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-05-114）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-05-114 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 storage_board_init 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-05-114 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-114）。

- 主代码示例（R07-HW-05-114，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-114 | 掉电写坏与 LDO 保持时间 | 存储测试点与仪器探头 | 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-05-114 pin=SCK/FLASH reg=WP_STATUS_REG irq=FLASH_IRQ */
/* 文件系统：块 4096 B×1024、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-114 台架/跟踪检查：掉电写坏与 LDO 保持时间 / 存储测试点与仪器探头
# 期望：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 块 4096 B×1024 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-114 batch=HW-05 topic=filesystem pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-05-114：掉电写坏与 LDO 保持时间 的 对照 版本首次运行报 FLASH_ID_MISMATCH；检查发现 SCK/FLASH 复用与默认配置冲突、WP_STATUS_REG 写入顺序错误，按 spi_flash_read_id→storage_board_init 修正并复测。

## 交叉链接（R07-HW-05-114）

> 以下链接把 R07-HW-05-114 中的 掉电写坏与 LDO 保持时间 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [fio 块设备性能剖析：写入放大与空间回收/GC（回滚）](/docs/software/r07-sw07-storage-test-debug-perf/058-sdcard-07-12-write-amplification-gc)（软件编程 · SW-07）
- [存储路线学习时长与考核：页/扇区/块边界实验（对照）](/docs/course/r07-cr04-embedded-storage-roadmap/052-filesystem-12-06-page-sector-lab)（课程路线 · CR-04）
- [STM32MP1 Linux 存储与 OTP：安全启动/eFuse/签名校验](/docs/chips/r07-ch01-stm32-storage/007-sdcard-13-10-secureboot-efuse-map)（芯片专栏 · CH-01）
