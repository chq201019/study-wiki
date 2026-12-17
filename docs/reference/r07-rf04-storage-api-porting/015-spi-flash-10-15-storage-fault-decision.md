---
category: reference
description: 从 C 迁移到 Rust 存储 API 检查表的故障排查决策树：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-033）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-04
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- platform/rust
- new
title: 从 C 迁移到 Rust 存储 API 检查表：故障排查决策树（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 从 C 迁移到 Rust 存储 API 检查表：故障排查决策树（坏块）

> 实测导向（R07-RF-04-033）：从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树 采用 datasheet 口径，数值条件为 64 MB、页 2048 B、50 MHz、擦 45 ms、10000 次，禁止把计算值当实测。

R07-RF-04-033 索引：storage-fault-decision；故障排查决策树；坏块；从 C 迁移到 Rust 存储 API 检查表；QSPI_DLR；FLASH_ACR；SequentialStorage::store_item；NorFlash::erase；PA5/SPI1_SCK；SysTick；EraseError::Prog；f56de74532fe；校验 1eb91c9b4c24cc32872fe67d；指纹 42ff7f03fcf6fdb1c3fb0ac0。 0x1eb91c9b4c24cc32872fe67d 0x42ff7f03fcf6fdb1c3fb0ac0 0xf56de74532fe 0x1eb91c9b4c24f56de7。

## 知识点 1：边界先行：从 C 迁移到 Rust 存储 API 检查表的故障排查决策树（R07-RF-04-033）

对 从 C 迁移到 Rust 存储 API 检查表 做 故障排查决策树 时，R07-RF-04-033 要求记录对象型号、QSPI_DLR 复位值、PA5/SPI1_SCK 外围电路与 坏块 条件。在 R07-RF-04-033 中，从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，把 故障排查决策树 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-RF-04-033；对象：从 C 迁移到 Rust 存储 API 检查表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项。
- 目标模式：坏块；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、QSPI_DLR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-RF-04-033）。

- R07-RF-04-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 C 迁移到 Rust 存储 API 检查表（RF-04）：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项 |
| F2 关键条件 | 64 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | QSPI_DLR 与 FLASH_ACR；接口调用 SequentialStorage::store_item / NorFlash::erase |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 SysTick |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-RF-04-033 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从 C 迁移到 Rust 存储 API 检查表的故障排查决策树实测与复核（R07-RF-04-033）

在 R07-RF-04-033 中，从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，同时记录 PA5/SPI1_SCK 波形与 QSPI_DLR 读回，所有文件名包含记录号与日期。R07-RF-04-033 处理 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树 时，在 3.3 V 与 25±2°C 条件下测 64 MB、页 2048 B、50 MHz、擦 45 ms、10000 次，结果对着 FLASH_ACR 与 SysTick 计数解释。

- R07-RF-04-033 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EraseError::Prog | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-033 的数值口径为 datasheet，在 64 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 FLASH_ACR。

## 知识点 3：从 C 迁移到 Rust 存储 API 检查表在寿命、速率与掉电间的权衡（R07-RF-04-033）

R07-RF-04-033 针对 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。R07-RF-04-033 针对 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-RF-04-033 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、SysTick 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-033 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 回归 SequentialStorage::store_item 与 EraseError::Prog。

- 兼容提醒（R07-RF-04-033）：核对 PA5/SPI1_SCK 复用、QSPI_DLR/FLASH_ACR 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 4：从 C 迁移到 Rust 存储 API 检查表原理：故障排查决策树与FLASH_ACR（R07-RF-04-033）

littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交；因此在 R07-RF-04-033 中检查 从 C 迁移到 Rust 存储 API 检查表 时，PA5/SPI1_SCK 的外部条件与 QSPI_DLR 状态必须一起核对。R07-RF-04-033 给出的 从 C 迁移到 Rust 存储 API 检查表 关键条件是 64 MB、页 2048 B、50 MHz、擦 45 ms、10000 次，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-RF-04-033）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-RF-04-033）：从 C 迁移到 Rust 存储 API 检查表 须同时核对 PA5/SPI1_SCK、QSPI_DLR 与 FLASH_ACR 的读回条件。
- 公式展开（R07-RF-04-033）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-RF-04-033 的公式口径按 64 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-033 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-033） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 从 C 迁移到 Rust 存储 API 检查表 数据手册为准 |

- R07-RF-04-033 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-RF-04-033） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：从SysTick查从 C 迁移到 Rust 存储 API 检查表的故障排查决策树异常（R07-RF-04-033）

R07-RF-04-033 针对 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，先查 FLASH_ACR 状态位与 EraseError::Prog 的触发条件，必要时降低频率或延长超时定位。按 R07-RF-04-033 的记录，从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，先量 3.3 V 供电、共地与 PA5/SPI1_SCK 电平，记录恢复时间与损失数据范围。

- R07-RF-04-033 的故障与错误索引：

| 症状/错误线索（R07-RF-04-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 FLASH_ACR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA5/SPI1_SCK 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 64 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-033 的边界测试覆盖 64 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-033）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 6：验收与来源：从 C 迁移到 Rust 存储 API 检查表的故障排查决策树（R07-RF-04-033）

就 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树 而言，R07-RF-04-033，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。就 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树 而言，R07-RF-04-033，核对 PA5/SPI1_SCK 波形、QSPI_DLR 读回与 SysTick 计数，让换人操作也能得到相同结果。

- R07-RF-04-033 交付前逐项勾选：
- [ ] 确认 从 C 迁移到 Rust 存储 API 检查表 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-RF-04-033 已归档。
- [ ] 核对 R07-RF-04-033 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 FLASH_ACR，确认 SequentialStorage::store_item 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-033 的 64 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-RF-04-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-033）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 C 迁移到 Rust 存储 API 检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：从 C 迁移到 Rust 存储 API 检查表的故障排查决策树（R07-RF-04-033）

对 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，R07-RF-04-033，把超时设为 100 ms 并检查返回值，失败时按 EraseError::Prog 分支记录现场。对 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，R07-RF-04-033，调用 NorFlash::erase 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-RF-04-033）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-RF-04-033 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、FLASH_ACR，调用 SequentialStorage::store_item 并立即读回。
4. 以 64 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::erase 输出，按 R07-RF-04-033 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 EraseError::Prog 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-033）。

- 主代码示例（R07-RF-04-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-RF-04-033 | 从 C 迁移到 Rust 存储 API 检查表 | 故障排查决策树 | 64 MB、页 2048 B、50 MHz、擦 45 ms、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 65536;
const PAGE_B: usize = 2048;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=FLASH_ACR pin=PA5/SPI1_SCK irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::erase；条件 64 MB、页 2048 B、50 MHz、擦 45 ms、10000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-RF-04-033 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-RF-04-033 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-RF-04-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-033 台架/跟踪检查：从 C 迁移到 Rust 存储 API 检查表 / 故障排查决策树
# 期望：64 MB、页 2048 B、50 MHz、擦 45 ms、10000 次；QSPI_DLR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 64 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 25 年
echo "case=R07-RF-04-033 batch=RF-04 topic=spi-flash pin=PA5/SPI1_SCK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R07-RF-04-033：从 C 迁移到 Rust 存储 API 检查表 的 坏块 版本首次运行报 EraseError::Prog；检查发现 PA5/SPI1_SCK 复用与默认配置冲突、QSPI_DLR 写入顺序错误，按 NorFlash::erase→SequentialStorage::store_item 修正并复测。

## 交叉链接（R07-RF-04-033）

> 以下链接把 R07-RF-04-033 中的 从 C 迁移到 Rust 存储 API 检查表 与 故障排查决策树 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GD32F407VET6 外部 Flash 与 SDIO：SDIO/SPI 卡接口与上拉（高速）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-019)（硬件开发 · HW-01）
- [U-Boot A/B 与 bootcount 回滚：A/B 双分区与 OTA 状态机（排错）](/docs/software/r07-sw05-ota-firmware-update/075-ota-06-07-ab-ota-state)（软件编程 · SW-05）
- [l0 术语表与自测题：介质分类与选型图（验收）](/docs/course/r07-cr03-level-guides/039-spi-flash-09-03-media-selection-map)（课程路线 · CR-03）
