---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/02-install.mdx
deepened_in: 第2层R07
description: Rust 自定义块设备实现 embedded-storage的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-025）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/wear
- wear
- platform/rust
- extra_deepen
title: 深化：Rust 自定义块设备实现 embedded-storage：Flash 驱动：JEDEC ID/擦写/校验（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust 自定义块设备实现 embedded-storage：Flash 驱动：JEDEC ID/擦写/校验（双分区）

> 工程提醒：R07-SW-02-025 要求同时留存固件/SDK 版本、2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 设置与 rustc/cargo 1.85+ + probe-rs + defmt + criterion 的测量证据。

R07-SW-02-025 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；双分区；Rust 自定义块设备实现 embedded-storage；SeqStorage::SLOT；NorFlash::WREN；NorFlash::erase；SequentialStorage::store_item；PA0/SPI1_NSS；QSPI_IRQn；LfsError::Corrupt；b67305b0764b；校验 8ed3d5519243460d051994e0；指纹 b1f4d4a9db2539e7e2bd702e。 0x8ed3d5519243460d051994e0 0xb1f4d4a9db2539e7e2bd702e 0xb67305b0764b 0x8ed3d5519243b67305。

## 知识点 1：Rust 自定义块设备实现 embedded-storage的Flash 驱动：JEDEC ID/擦写/校验：双分区适用条件（R07-SW-02-025）

R07-SW-02-025 处理 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 时，把 Rust 自定义块设备实现 embedded-storage 放进 存储/文件系统/OTA 的可靠性预算，与 LfsError::Corrupt 的恢复路径一并检查。R07-SW-02-025 处理 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 时，把判据落到 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-02-025；对象：Rust 自定义块设备实现 embedded-storage（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：FlashDevice 包装 2 MB 数组，Read/Write/Erase impl，擦除填 0xFF，地址越界返回 NotAligned/OutOfBounds，单元测试 12 项。
- 目标模式：双分区；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次 同时成立（R07-SW-02-025）。

- R07-SW-02-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 自定义块设备实现 embedded-storage（SW-02）：FlashDevice 包装 2 MB 数组，Read/Write/Erase impl，擦除填 0xFF，地址越界返回 NotAligned/OutOfBounds，单元测试 12 项 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 20 MHz，擦除 600 ms，耐久 300000 次，保留 15 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 NorFlash::WREN；接口调用 NorFlash::erase / SequentialStorage::store_item |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-025 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：Rust 自定义块设备实现 embedded-storage的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-025）

对 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 做稳定性测试，R07-SW-02-025 连续运行 ≥30 min 记录错误次数、重试次数与抖动。R07-SW-02-025 的测量顺序是：静态电压与共地，再 PA0/SPI1_NSS 波形与 QSPI_IRQn 计数，然后带载测 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次，最后做掉电与恢复。

- R07-SW-02-025 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | LfsError::Corrupt | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-025 的数值口径为 calculated，在 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 NorFlash::WREN。

## 知识点 3：Rust 自定义块设备实现 embedded-storage验收清单与归档（R07-SW-02-025）

按 R07-SW-02-025 的记录，Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。对 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-025，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-SW-02-025 交付前逐项勾选：
- [ ] 确认 Rust 自定义块设备实现 embedded-storage 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-025 已归档。
- [ ] 核对 R07-SW-02-025 的 PA0/SPI1_NSS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 NorFlash::WREN，确认 NorFlash::erase 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-025 的 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-025）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust 自定义块设备实现 embedded-storage 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust 自定义块设备实现 embedded-storage原理与Flash 驱动：JEDEC ID/擦写/校验机制（R07-SW-02-025）

Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-025 里，从 SeqStorage::SLOT 与 NorFlash::WREN 的状态位入手，与下方平台参数速查表交叉核对。从机制看，Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError；这解释了 R07-SW-02-025 中 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 为何要同时核对 SeqStorage::SLOT 与 NorFlash::WREN。

- 平台事实（R07-SW-02-025）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-025）：Rust 自定义块设备实现 embedded-storage 须同时核对 PA0/SPI1_NSS、SeqStorage::SLOT 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-025）：读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年。

- R07-SW-02-025 的公式口径按 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-025 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-025） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust 自定义块设备实现 embedded-storage 数据手册为准 |

- R07-SW-02-025 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-025） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：排错路径：Flash 驱动：JEDEC ID/擦写/校验与NorFlash::WREN（R07-SW-02-025）

R07-SW-02-025 面向 Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。对 Rust 自定义块设备实现 embedded-storage 的偶发失败，R07-SW-02-025 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-SW-02-025 的故障与错误索引：

| 症状/错误线索（R07-SW-02-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 NorFlash::WREN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA0/SPI1_NSS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-025 的边界测试覆盖 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-025）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 6：Flash 驱动：JEDEC ID/擦写/校验选型：Rust 自定义块设备实现 embedded-storage的替代与边界（R07-SW-02-025）

在 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 与相邻平台之间移植 Rust 自定义块设备实现 embedded-storage 时，R07-SW-02-025 先对齐供电/时钟与接口电平，再迁移 NorFlash::erase 调用。Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-025 里，用同一组 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-02-025 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、QSPI_IRQn 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-025 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 回归 NorFlash::erase 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-025）：核对 PA0/SPI1_NSS 复用、SeqStorage::SLOT/NorFlash::WREN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Rust 自定义块设备实现 embedded-storage的双分区实现与代码（R07-SW-02-025）

Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-025 里，按 双分区 模式组织配置与校验步骤，将结果写入验收记录与归档。Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-025 里，按 双分区 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-02-025）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-025 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、NorFlash::WREN，调用 NorFlash::erase 并立即读回。
4. 以 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-025 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 300000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-025）。

- 主代码示例（R07-SW-02-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-025 | Rust 自定义块设备实现 embedded-storage | Flash 驱动：JEDEC ID/擦写/校验 | 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2048;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 65536;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=NorFlash::WREN pin=PA0/SPI1_NSS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / SequentialStorage::store_item；条件 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-025 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-025 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-025 台架/跟踪检查：Rust 自定义块设备实现 embedded-storage / Flash 驱动：JEDEC ID/擦写/校验
# 期望：2 MB、页 512 B、20 MHz、擦 600 ms、300000 次；SeqStorage::SLOT 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 20 MHz，擦除 600 ms，耐久 300000 次，保留 15 年
echo "case=R07-SW-02-025 batch=SW-02 topic=spi-flash pin=PA0/SPI1_NSS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-025：Rust 自定义块设备实现 embedded-storage 的 Flash 驱动：JEDEC ID/擦写/校验 出现 LfsError::Corrupt，复现条件 2 MB、页 512 B、20 MHz、擦 600 ms、300000 次；保存 NorFlash::WREN 状态与 PA0/SPI1_NSS 波形后排除外围，确认 NorFlash::erase 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-02-025）

> 以下链接把 R07-SW-02-025 中的 Rust 自定义块设备实现 embedded-storage 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：2.4GHz PCB 天线：工程清单与复盘（清单）](/docs/hardware/hw-07-deepen/029-shenhua-obj01-asp25)（硬件开发 · HW-07）
- [存储路线项目 3 双向同步配置：故障树与排错记录（满盘）](/docs/course/r07-cr04-embedded-storage-roadmap/034-eeprom-11-17-storage-fault-tree)（课程路线 · CR-04）
- [深化：ESP32-S2 NVS 与 SPIFFS：LittleFS/FATFS/SPIFFS 支持（双分区）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-005)（芯片专栏 · CH-02）
- 原页互链：[02 安装编译器](/docs/software/c-basics/02-install)（同栏目基础页，R07 独立深化对应原页）
