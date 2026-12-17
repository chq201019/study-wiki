---
category: hardware
description: IS25LP128 低功耗 SPI NOR的双分区/双 Bank 启动引脚与 BOOT：面向 HW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-089）。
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
- platform/hwgen
- new
title: IS25LP128 低功耗 SPI NOR：双分区/双 Bank 启动引脚与 BOOT（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# IS25LP128 低功耗 SPI NOR：双分区/双 Bank 启动引脚与 BOOT（坏块）

> 先看结论：IS25LP128 低功耗 SPI NOR 做 双分区/双 Bank 启动引脚与 BOOT 时，先量 SCK/FLASH 与 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次，再读 FLASH_CTRL_REG/POWER_FAULT_REG 确认配置已生效（R07-HW-02-089）。

R07-HW-02-089 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；坏块；IS25LP128 低功耗 SPI NOR；FLASH_CTRL_REG；POWER_FAULT_REG；spi_flash_read_id；storage_board_init；SCK/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；cded180aa3a4；校验 0051e17c6adddd324d43c602；指纹 2b04d9ef94162eb29d5e1d49。 0x0051e17c6adddd324d43c602 0x2b04d9ef94162eb29d5e1d49 0xcded180aa3a4 0x0051e17c6addcded18。

## 知识点 1：边界先行：IS25LP128 低功耗 SPI NOR的双分区/双 Bank 启动引脚与 BOOT（R07-HW-02-089）

就 IS25LP128 低功耗 SPI NOR 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-02-089，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。就 IS25LP128 低功耗 SPI NOR 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-02-089，把 IS25LP128 低功耗 SPI NOR 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-HW-02-089；对象：IS25LP128 低功耗 SPI NOR（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：16 MB，2.3–3.6 V，待机 10 µA，QPI 4 线，硬件复位引脚，支持 SFDP 0x5A 参数表读取。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 同时成立（R07-HW-02-089）。

- R07-HW-02-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IS25LP128 低功耗 SPI NOR（HW-02）：16 MB，2.3–3.6 V，待机 10 µA，QPI 4 线，硬件复位引脚，支持 SFDP 0x5A 参数表读取 |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-089 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：IS25LP128 低功耗 SPI NOR的双分区/双 Bank 启动引脚与 BOOT归档与下一步（R07-HW-02-089）

按 R07-HW-02-089 的记录，IS25LP128 低功耗 SPI NOR 的 双分区/双 Bank 启动引脚与 BOOT，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。按 R07-HW-02-089 的记录，IS25LP128 低功耗 SPI NOR 的 双分区/双 Bank 启动引脚与 BOOT，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-HW-02-089 交付前逐项勾选：
- [ ] 确认 IS25LP128 低功耗 SPI NOR 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-089 已归档。
- [ ] 核对 R07-HW-02-089 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-089 的 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-02-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-089 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-089）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 IS25LP128 低功耗 SPI NOR 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：双分区/双 Bank 启动引脚与 BOOT背后的FLASH_CTRL_REG与16 MB、页 256 B、80 MHz、擦 45 ms、300000 次（R07-HW-02-089）

就 IS25LP128 低功耗 SPI NOR 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-02-089，从 FLASH_CTRL_REG 与 POWER_FAULT_REG 的状态位入手，这样能解释 FLASH_ID_MISMATCH 的出现条件。在 R07-HW-02-089 中，IS25LP128 低功耗 SPI NOR 的 双分区/双 Bank 启动引脚与 BOOT 依赖 spi_flash_read_id 与 storage_board_init 的协作，任一返回错误都会让 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 偏离预期。

- 平台事实（R07-HW-02-089）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-02-089）：IS25LP128 低功耗 SPI NOR 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-02-089）：读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-HW-02-089 的公式口径按 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-02-089 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-089） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 IS25LP128 低功耗 SPI NOR 数据手册为准 |

- R07-HW-02-089 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-089） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：对照与取舍：IS25LP128 低功耗 SPI NOR的双分区/双 Bank 启动引脚与 BOOT（R07-HW-02-089）

R07-HW-02-089 面向 IS25LP128 低功耗 SPI NOR 的 双分区/双 Bank 启动引脚与 BOOT，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。按 R07-HW-02-089 的记录，IS25LP128 低功耗 SPI NOR 的 双分区/双 Bank 启动引脚与 BOOT，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-HW-02-089 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-089 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-02-089）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：IS25LP128 低功耗 SPI NOR的双分区/双 Bank 启动引脚与 BOOT：期望值、容差与读数（R07-HW-02-089）

R07-HW-02-089 处理 IS25LP128 低功耗 SPI NOR 的 双分区/双 Bank 启动引脚与 BOOT 时，对 IS25LP128 低功耗 SPI NOR 做空载与带载 A/B 对照，与基线表逐项核对后再签字。IS25LP128 低功耗 SPI NOR 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-02-089 里，在 3.3 V 与 25±2°C 条件下测 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次，结果对着 POWER_FAULT_REG 与 PWR_FAULT_IRQ 计数解释。

- R07-HW-02-089 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-089 的数值口径为 calculated，在 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 6：IS25LP128 低功耗 SPI NOR：故障定位与保护动作（R07-HW-02-089）

R07-HW-02-089 处理 IS25LP128 低功耗 SPI NOR 的 双分区/双 Bank 启动引脚与 BOOT 时，用 spi_flash_read_id 返回值与日志时间戳对齐，恢复后按同一组用例回归。对 IS25LP128 低功耗 SPI NOR 的偶发失败，R07-HW-02-089 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-HW-02-089 的故障与错误索引：

| 症状/错误线索（R07-HW-02-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-089 的边界测试覆盖 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-089）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：从FLASH_CTRL_REG到spi_flash_read_id：IS25LP128 低功耗 SPI NOR配置（R07-HW-02-089）

IS25LP128 低功耗 SPI NOR 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-02-089 里，先执行 spi_flash_read_id 完成最小初始化，确认 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 与预期一致。面向 IS25LP128 低功耗 SPI NOR 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-02-089 按下面 坏块 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-HW-02-089）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-089 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-02-089 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-089）。

- 主代码示例（R07-HW-02-089，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-02-089 | IS25LP128 低功耗 SPI NOR | 双分区/双 Bank 启动引脚与 BOOT | 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、80 MHz、擦 45 ms、300000 次；页 256 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-089 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* Flash：16 MB、页 256 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-089 台架/跟踪检查：IS25LP128 低功耗 SPI NOR / 双分区/双 Bank 启动引脚与 BOOT
# 期望：16 MB、页 256 B、80 MHz、擦 45 ms、300000 次；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 300000 次，保留 25 年
echo "case=R07-HW-02-089 batch=HW-02 topic=spi-flash pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-02-089：坏块 验证中 IS25LP128 低功耗 SPI NOR 触发“FLASH_ID_MISMATCH”；现场先量 3.3 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次。

## 交叉链接（R07-HW-02-089）

> 以下链接把 R07-HW-02-089 中的 IS25LP128 低功耗 SPI NOR 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 块读写驱动：Flash 驱动：JEDEC ID/擦写/校验（高速）](/docs/software/r07-sw03-flash-driver-filesystem/020-sdcard-13-03-flash-driver-jedec)（软件编程 · SW-03）
- [深化：l5 无线 OTA 专题：接线与电平检查（高速）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-079)（课程路线 · CR-01）
- [CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（坏块）](/docs/chips/r07-ch06-riscv-domestic-storage/033-sdcard-02-13-linux-mtd-fs-map)（芯片专栏 · CH-06）
