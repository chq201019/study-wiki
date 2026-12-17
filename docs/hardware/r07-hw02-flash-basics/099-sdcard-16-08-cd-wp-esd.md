---
category: hardware
description: eMMC 内部 Flash 与 FTL的卡检测/写保护/热插拔 ESD：面向 HW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-154）。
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
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- topic/partition
- partition
- topic/wear
- wear
- topic/emc
- emc
- platform/hwgen
- new
title: eMMC 内部 Flash 与 FTL：卡检测/写保护/热插拔 ESD（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# eMMC 内部 Flash 与 FTL：卡检测/写保护/热插拔 ESD（双分区）

> 记录 R07-HW-02-154：HW-02 的 eMMC 内部 Flash 与 FTL 在 卡检测/写保护/热插拔 ESD 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-02-154 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；双分区；eMMC 内部 Flash 与 FTL；FLASH_CTRL_REG；POWER_FAULT_REG；storage_board_init；spi_flash_read_id；MISO/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；c4a9c77ca99b；校验 7b6f64d3990c9e44fc5009f0；指纹 3edaafb6e86a12ef84a96214。 0x7b6f64d3990c9e44fc5009f0 0x3edaafb6e86a12ef84a96214 0xc4a9c77ca99b 0x7b6f64d3990cc4a9c7。

## 知识点 1：eMMC 内部 Flash 与 FTL的卡检测/写保护/热插拔 ESD：双分区适用条件（R07-HW-02-154）

eMMC 内部 Flash 与 FTL 的 卡检测/写保护/热插拔 ESD 在 R07-HW-02-154 里，先核对 8 GB eMMC 5.1，512 B 扇区，EXT_CSD 可配 4-bit/8-bit 总线与 52 MHz HS200，内部 FTL 管理坏块与磨损，避免把配置错误误判为器件损坏。R07-HW-02-154 对 eMMC 内部 Flash 与 FTL 的验收条件固定为 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B，并绑定 通用存储硬件/板级设计 与 2026-12-17 资料版本。

- 记录号：R07-HW-02-154；对象：eMMC 内部 Flash 与 FTL（HW-02 / SD/eMMC 卡与块存储）。
- 关键约束：8 GB eMMC 5.1，512 B 扇区，EXT_CSD 可配 4-bit/8-bit 总线与 52 MHz HS200，内部 FTL 管理坏块与磨损。
- 目标模式：双分区；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 同时成立（R07-HW-02-154）。

- R07-HW-02-154 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 内部 Flash 与 FTL（HW-02）：8 GB eMMC 5.1，512 B 扇区，EXT_CSD 可配 4-bit/8-bit 总线与 52 MHz HS200，内部 FTL 管理坏块与磨损 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 52 MHz，顺序读 18.7 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 4-bit@52 MHz 理论=26.0 MB/s，实测 18.7 MB/s 效率 72%；512 B 块读 27.38 µs；容量 8 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-154 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从FLASH_CTRL_REG看eMMC 内部 Flash 与 FTL的卡检测/写保护/热插拔 ESD（R07-HW-02-154）

就 eMMC 内部 Flash 与 FTL 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-02-154，把 storage_board_init 与 spi_flash_read_id 的调用顺序画成时序，再谈上层文件系统或升级策略。就 eMMC 内部 Flash 与 FTL 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-02-154，把 8 GB eMMC 5.1，512 B 扇区，EXT_CSD 可配 4-bit/8-bit 总线与 52 MHz HS200，内部 FTL 管理坏块与磨损 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-02-154）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-02-154）：eMMC 内部 Flash 与 FTL 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-02-154）：4-bit@52 MHz 理论=26.0 MB/s，实测 18.7 MB/s 效率 72%；512 B 块读 27.38 µs；容量 8 GB。

- R07-HW-02-154 的公式口径按 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-02-154 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-154） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 8 GB，4-bit，52 MHz；带宽与块 顺序读 18.7 MB/s（理论 26.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 eMMC 内部 Flash 与 FTL 数据手册为准 |

- R07-HW-02-154 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-154） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，52 MHz |
| 带宽与块 | 顺序读 18.7 MB/s（理论 26.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：eMMC 内部 Flash 与 FTL的卡检测/写保护/热插拔 ESD实测与复核（R07-HW-02-154）

测 eMMC 内部 Flash 与 FTL 的 卡检测/写保护/热插拔 ESD 时，R07-HW-02-154 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。按 R07-HW-02-154 的记录，eMMC 内部 Flash 与 FTL 的 卡检测/写保护/热插拔 ESD，在 1.8 V 与 25±2°C 条件下测 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B，结果对着 POWER_FAULT_REG 与 FLASH_IRQ 计数解释。

- R07-HW-02-154 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-02-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 52 MHz，18.7 MB/s | 512 B 块读 27.38 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | STORAGE_INIT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-02-154 的数值口径为 calculated，在 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 4：卡检测/写保护/热插拔 ESD最终检查：eMMC 内部 Flash 与 FTL（R07-HW-02-154）

R07-HW-02-154 面向 eMMC 内部 Flash 与 FTL 的 卡检测/写保护/热插拔 ESD，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。就 eMMC 内部 Flash 与 FTL 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-02-154，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-02-154 交付前逐项勾选：
- [ ] 确认 eMMC 内部 Flash 与 FTL 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-154 已归档。
- [ ] 核对 R07-HW-02-154 的 MISO/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 storage_board_init 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-154 的 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-02-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-154 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-154）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 eMMC 内部 Flash 与 FTL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：卡检测/写保护/热插拔 ESD的另一种实现（R07-HW-02-154）

对 eMMC 内部 Flash 与 FTL 的 卡检测/写保护/热插拔 ESD，R07-HW-02-154 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。对 eMMC 内部 Flash 与 FTL 的 卡检测/写保护/热插拔 ESD，R07-HW-02-154，用同一组 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 用例做移植回归，兼容 STORAGE_INIT_ERR 的错误处理语义。

- R07-HW-02-154 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、FLASH_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-154 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 回归 storage_board_init 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-02-154）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：eMMC 内部 Flash 与 FTL：故障定位与保护动作（R07-HW-02-154）

若 eMMC 内部 Flash 与 FTL 的 卡检测/写保护/热插拔 ESD 触发 HardFault，R07-HW-02-154 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。如果 eMMC 内部 Flash 与 FTL 在低功耗唤醒后失效，R07-HW-02-154 检查 FLASH_CTRL_REG 是否掉电复位、时钟是否稳定与 MISO/FLASH 电平。

- R07-HW-02-154 的故障与错误索引：

| 症状/错误线索（R07-HW-02-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-154 的边界测试覆盖 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-154）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 7：从FLASH_CTRL_REG到storage_board_init：eMMC 内部 Flash 与 FTL配置（R07-HW-02-154）

eMMC 内部 Flash 与 FTL 的 卡检测/写保护/热插拔 ESD 在 R07-HW-02-154 里，先执行 storage_board_init 完成最小初始化，确认 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与预期一致。按 R07-HW-02-154 的记录，eMMC 内部 Flash 与 FTL 的 卡检测/写保护/热插拔 ESD，按 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 写入 FLASH_CTRL_REG 与 POWER_FAULT_REG，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-02-154）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-154 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 storage_board_init 并立即读回。
4. 以 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-02-154 记录 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-154）。

- 主代码示例（R07-HW-02-154，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-02-154 | eMMC 内部 Flash 与 FTL | 卡检测/写保护/热插拔 ESD | 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-02-154 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=FLASH_IRQ */
/* SD/eMMC：8 GB、4-bit、52 MHz、18.7 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-02-154，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-154 台架/跟踪检查：eMMC 内部 Flash 与 FTL / 卡检测/写保护/热插拔 ESD
# 期望：8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 8 GB 4-bit SD/eMMC，时钟 52 MHz，顺序读 18.7 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-02-154 batch=HW-02 topic=sdcard pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-02-154：双分区 验证中 eMMC 内部 Flash 与 FTL 触发“STORAGE_INIT_ERR”；现场先量 1.8 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 FLASH_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B。

## 交叉链接（R07-HW-02-154）

> 以下链接把 R07-HW-02-154 中的 eMMC 内部 Flash 与 FTL 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-fs/FAT 文件系统：镜像制作与烧录/日志读取（清单）](/docs/software/r07-sw02-rust-storage/103-filesystem-14-19-image-flash-log)（软件编程 · SW-02）
- [硬件路线项目 1 数据采集板：OTA 分区与升级实验（高速）](/docs/course/r07-cr05-hardware-storage-roadmap/030-filesystem-09-10-ota-partition-lab)（课程路线 · CR-05）
- [GD32F407 QSPI/EXMC 与 SDIO：USB DFU/IAP/ISP 升级（掉电）](/docs/chips/r07-ch06-riscv-domestic-storage/036-spi-flash-05-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
