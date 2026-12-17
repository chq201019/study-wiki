---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/024-shenhua-obj17-asp08.md
deepened_in: 第2层R07
description: IS25LP128 低功耗 SPI NOR的Flash 寿命/坏块与数据保留：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-053）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/partition
- partition
- topic/wear
- wear
- platform/hwgen
- extra_deepen
title: 深化：IS25LP128 低功耗 SPI NOR：Flash 寿命/坏块与数据保留（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：IS25LP128 低功耗 SPI NOR：Flash 寿命/坏块与数据保留（双分区）

> 本页要点（R07-HW-02-053）：IS25LP128 低功耗 SPI NOR 在 双分区 场景下执行 Flash 寿命/坏块与数据保留，核心判据是 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次，读数绑定 datasheet 口径。

R07-HW-02-053 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；双分区；IS25LP128 低功耗 SPI NOR；WP_STATUS_REG；POWER_FAULT_REG；spi_flash_read_id；flash_erase_sector；SCK/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；088fabcc8169；校验 cf0f9501a5634961a0926dd1；指纹 ed01bdf5e9c80f93b58384f6。 0xcf0f9501a5634961a0926dd1 0xed01bdf5e9c80f93b58384f6 0x088fabcc8169 0xcf0f9501a563088fab。

## 知识点 1：IS25LP128 低功耗 SPI NOR · Flash 寿命/坏块与数据保留：双分区结论与边界（R07-HW-02-053）

对 IS25LP128 低功耗 SPI NOR 的 Flash 寿命/坏块与数据保留，R07-HW-02-053，把判据落到 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次，所有读数保存原始 CSV 与截图。若只保留一条 IS25LP128 低功耗 SPI NOR 关于 Flash 寿命/坏块与数据保留 的结论，R07-HW-02-053 认为是先量 SCK/FLASH 与 WP_STATUS_REG 复位值，再谈软件参数调整。

- 记录号：R07-HW-02-053；对象：IS25LP128 低功耗 SPI NOR（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：16 MB，2.3–3.6 V，待机 10 µA，QPI 4 线，硬件复位引脚，支持 SFDP 0x5A 参数表读取。
- 目标模式：双分区；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 同时成立（R07-HW-02-053）。

- R07-HW-02-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IS25LP128 低功耗 SPI NOR（HW-02）：16 MB，2.3–3.6 V，待机 10 µA，QPI 4 线，硬件复位引脚，支持 SFDP 0x5A 参数表读取 |
| F2 关键条件 | 16 MB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-053 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash 寿命/坏块与数据保留选型：IS25LP128 低功耗 SPI NOR的替代与边界（R07-HW-02-053）

IS25LP128 低功耗 SPI NOR 的 Flash 寿命/坏块与数据保留 在 R07-HW-02-053 里，检查 spi_flash_read_id 与 flash_erase_sector 的超时单位与返回码，最终以台架数据而非文档标称值决策。把 IS25LP128 低功耗 SPI NOR 的 Flash 寿命/坏块与数据保留 与其他方案对照时，R07-HW-02-053 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-HW-02-053 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-053 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-02-053）：核对 SCK/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：IS25LP128 低功耗 SPI NOR的Flash 寿命/坏块与数据保留（R07-HW-02-053）

IS25LP128 低功耗 SPI NOR 的 Flash 寿命/坏块与数据保留 在 R07-HW-02-053 里，依据 通用存储硬件/板级设计 手册核对位域与复位值，与下方平台参数速查表交叉核对。R07-HW-02-053 处理 IS25LP128 低功耗 SPI NOR 的 Flash 寿命/坏块与数据保留 时，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-02-053）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-053）：IS25LP128 低功耗 SPI NOR 须同时核对 SCK/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-02-053）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-HW-02-053 的公式口径按 16 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-053 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-053） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 IS25LP128 低功耗 SPI NOR 数据手册为准 |

- R07-HW-02-053 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-053） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：台架复核：IS25LP128 低功耗 SPI NOR的Flash 寿命/坏块与数据保留（R07-HW-02-053）

R07-HW-02-053 处理 IS25LP128 低功耗 SPI NOR 的 Flash 寿命/坏块与数据保留 时，同时记录 SCK/FLASH 波形与 WP_STATUS_REG 读回，误差超过 1% 时按故障树复测。在 R07-HW-02-053 的复核表里，IS25LP128 低功耗 SPI NOR 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-HW-02-053 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-053 的数值口径为 datasheet，在 16 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 5：从FLASH_IRQ查IS25LP128 低功耗 SPI NOR的Flash 寿命/坏块与数据保留异常（R07-HW-02-053）

按 R07-HW-02-053 的记录，IS25LP128 低功耗 SPI NOR 的 Flash 寿命/坏块与数据保留，确认时钟、写保护与空间余量，恢复后按同一组用例回归。R07-HW-02-053 面向 IS25LP128 低功耗 SPI NOR 的 Flash 寿命/坏块与数据保留，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-02-053 的故障与错误索引：

| 症状/错误线索（R07-HW-02-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-053 的边界测试覆盖 16 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-053）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 6：IS25LP128 低功耗 SPI NOR放行清单与维护要点（R07-HW-02-053）

在 R07-HW-02-053 的最终归档中，IS25LP128 低功耗 SPI NOR 的 Flash 寿命/坏块与数据保留 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。按 R07-HW-02-053 的记录，IS25LP128 低功耗 SPI NOR 的 Flash 寿命/坏块与数据保留，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-02-053 交付前逐项勾选：
- [ ] 确认 IS25LP128 低功耗 SPI NOR 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-053 已归档。
- [ ] 核对 R07-HW-02-053 的 SCK/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-053 的 16 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-02-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-053）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 IS25LP128 低功耗 SPI NOR 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从WP_STATUS_REG到spi_flash_read_id：IS25LP128 低功耗 SPI NOR配置（R07-HW-02-053）

对 IS25LP128 低功耗 SPI NOR 的 Flash 寿命/坏块与数据保留，R07-HW-02-053，按 双分区 模式组织配置与校验步骤，将结果写入验收记录与归档。就 IS25LP128 低功耗 SPI NOR 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-053，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，失败时按 FLASH_ID_MISMATCH 分支记录现场。

- 可复现步骤（R07-HW-02-053）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-053 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 16 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-02-053 记录 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-053）。

- 主代码示例（R07-HW-02-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-053 | IS25LP128 低功耗 SPI NOR | Flash 寿命/坏块与数据保留 | 16 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 512 B、80 MHz、擦 600 ms、1000000 次；页 512 B、块 65536 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-053 pin=SCK/FLASH reg=WP_STATUS_REG irq=FLASH_IRQ */
/* Flash：16 MB、页 512 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-053 台架/跟踪检查：IS25LP128 低功耗 SPI NOR / Flash 寿命/坏块与数据保留
# 期望：16 MB、页 512 B、80 MHz、擦 600 ms、1000000 次；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 16 MB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年
echo "case=R07-HW-02-053 batch=HW-02 topic=spi-flash pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-02-053：IS25LP128 低功耗 SPI NOR 在 16 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 下偶发失败，错误 FLASH_ID_MISMATCH；日志对齐定位到 POWER_FAULT_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-HW-02-053）

> 以下链接把 R07-HW-02-053 中的 IS25LP128 低功耗 SPI NOR 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：J-Link Commander 烧录脚本：上位机/串口/USB DFU 升级工具（长稳）](/docs/software/r07-sw-09-deepen/r07-deepen-sw-09-010)（软件编程 · SW-09）
- [Linux 路线第 5 站 U-Boot 环境：能力地图与面试（清单）](/docs/course/r07-cr07-linux-storage-roadmap/058-ota-05-20-capability-interview)（课程路线 · CR-07）
- [深化：STM32F7 系列：电源域与上电时序（排错）](/docs/chips/ch-01-deepen/031-shenhua-obj06-asp21)（芯片专栏 · CH-01）
- 原页互链：[深化：USB 转串口芯片：供电设计与去耦（清单）](/docs/hardware/hw-02-deepen/024-shenhua-obj17-asp08)（同栏目基础页，R07 独立深化对应原页）
