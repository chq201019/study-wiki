---
category: software
description: Rust embedded-fs/FAT 文件系统的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-145）。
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
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rust
- new
title: Rust embedded-fs/FAT 文件系统：Flash 驱动：JEDEC ID/擦写/校验（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embedded-fs/FAT 文件系统：Flash 驱动：JEDEC ID/擦写/校验（双分区）

> 记录 R07-SW-02-145：SW-02 的 Rust embedded-fs/FAT 文件系统 在 Flash 驱动：JEDEC ID/擦写/校验 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-02-145 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；双分区；Rust embedded-fs/FAT 文件系统；QSPI_DLR；NorFlash::WREN；NorFlash::write；Filesystem::mount；PA0/SPI1_NSS；DMA1_Channel1_IRQn；EraseError::Prog；c72d529f7a69；校验 65d19b0001bc749ec8337f2e；指纹 cbd380e77c8208aff480fc55。 0x65d19b0001bc749ec8337f2e 0xcbd380e77c8208aff480fc55 0xc72d529f7a69 0x65d19b0001bcc72d52。

## 知识点 1：Rust embedded-fs/FAT 文件系统的Flash 驱动：JEDEC ID/擦写/校验：双分区适用条件（R07-SW-02-145）

R07-SW-02-145 针对 Rust embedded-fs/FAT 文件系统 的 Flash 驱动：JEDEC ID/擦写/校验，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 容量 0.25 MB、fsync 1.5 ms、掉电 500 次。Rust embedded-fs/FAT 文件系统 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-145 里，把判据落到 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-02-145；对象：Rust embedded-fs/FAT 文件系统（SW-02 / 文件系统与掉电一致性）。
- 关键约束：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复。
- 目标模式：双分区；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、QSPI_DLR 读回与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-02-145）。

- R07-SW-02-145 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-fs/FAT 文件系统（SW-02）：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复 |
| F2 关键条件 | 块 4096 B×64 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | QSPI_DLR 与 NorFlash::WREN；接口调用 NorFlash::write / Filesystem::mount |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-145 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust embedded-fs/FAT 文件系统接线、配置与代码（R07-SW-02-145）

就 Rust embedded-fs/FAT 文件系统 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-145，按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 写入 QSPI_DLR 与 NorFlash::WREN，确认 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与预期一致。R07-SW-02-145 针对 Rust embedded-fs/FAT 文件系统 的 Flash 驱动：JEDEC ID/擦写/校验，按 双分区 模式组织配置与校验步骤，完成后用 WriteError::NotAligned 注入边界测试。

- 可复现步骤（R07-SW-02-145）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-145 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、NorFlash::WREN，调用 NorFlash::write 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-145 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 EraseError::Prog 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-145）。

- 主代码示例（R07-SW-02-145，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-145 | Rust embedded-fs/FAT 文件系统 | Flash 驱动：JEDEC ID/擦写/校验 | 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 256;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=NorFlash::WREN pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / Filesystem::mount；条件 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-145 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-145 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-145，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-145 台架/跟踪检查：Rust embedded-fs/FAT 文件系统 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；QSPI_DLR 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 块 4096 B×64 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-02-145 batch=SW-02 topic=filesystem pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-145：Rust embedded-fs/FAT 文件系统 的 Flash 驱动：JEDEC ID/擦写/校验 出现 EraseError::Prog，复现条件 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；保存 NorFlash::WREN 状态与 PA0/SPI1_NSS 波形后排除外围，确认 NorFlash::write 返回值被忽略，补错误检查后通过。

## 知识点 3：台架复核：Rust embedded-fs/FAT 文件系统的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-145）

Rust embedded-fs/FAT 文件系统 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-145 里，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。对 Rust embedded-fs/FAT 文件系统 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-145，同时记录 PA0/SPI1_NSS 波形与 QSPI_DLR 读回，不把计算值冒充实测波形。

- R07-SW-02-145 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EraseError::Prog | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-145 的数值口径为 calculated，在 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 NorFlash::WREN。

## 知识点 4：Rust embedded-fs/FAT 文件系统跨平台对照与选型（R07-SW-02-145）

在 R07-SW-02-145 中比较 Rust embedded-fs/FAT 文件系统 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。从维护角度，R07-SW-02-145 建议把 Rust embedded-fs/FAT 文件系统 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-SW-02-145 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、DMA1_Channel1_IRQn 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-145 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 NorFlash::write 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-145）：核对 PA0/SPI1_NSS 复用、QSPI_DLR/NorFlash::WREN 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：Rust embedded-fs/FAT 文件系统原理：Flash 驱动：JEDEC ID/擦写/校验与NorFlash::WREN（R07-SW-02-145）

从误差预算看，R07-SW-02-145 将 Rust embedded-fs/FAT 文件系统 的 Flash 驱动：JEDEC ID/擦写/校验 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。从 QSPI_DLR 位域看，R07-SW-02-145 将 Rust embedded-fs/FAT 文件系统 的 Flash 驱动：JEDEC ID/擦写/校验 归因于接口模式、块保护位与 NorFlash::WREN 使能位三项。

- 平台事实（R07-SW-02-145）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-145）：Rust embedded-fs/FAT 文件系统 须同时核对 PA0/SPI1_NSS、QSPI_DLR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-145）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-02-145 的公式口径按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-145 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-145） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust embedded-fs/FAT 文件系统 数据手册为准 |

- R07-SW-02-145 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-145） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：Flash 驱动：JEDEC ID/擦写/校验最终检查：Rust embedded-fs/FAT 文件系统（R07-SW-02-145）

Rust embedded-fs/FAT 文件系统 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-145 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。放行前（R07-SW-02-145）确认 Rust embedded-fs/FAT 文件系统 的 Flash 驱动：JEDEC ID/擦写/校验 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-SW-02-145 交付前逐项勾选：
- [ ] 确认 Rust embedded-fs/FAT 文件系统 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-145 已归档。
- [ ] 核对 R07-SW-02-145 的 PA0/SPI1_NSS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 NorFlash::WREN，确认 NorFlash::write 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-145 的 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 双分区 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-145 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-145）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded-fs/FAT 文件系统 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从DMA1_Channel1_IRQn查Rust embedded-fs/FAT 文件系统的Flash 驱动：JEDEC ID/擦写/校验异常（R07-SW-02-145）

在 R07-SW-02-145 的故障树中，Rust embedded-fs/FAT 文件系统 的 Flash 驱动：JEDEC ID/擦写/校验 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。当 Rust embedded-fs/FAT 文件系统 读数跳动或挂载失败，R07-SW-02-145 优先检查去耦与地回流，再核对 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 是否越界。

- R07-SW-02-145 的故障与错误索引：

| 症状/错误线索（R07-SW-02-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 NorFlash::WREN，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA0/SPI1_NSS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-145 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-145）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 交叉链接（R07-SW-02-145）

> 以下链接把 R07-SW-02-145 中的 Rust embedded-fs/FAT 文件系统 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 OSPI Flash 与 PSRAM：存储接口引脚与供电](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-023)（硬件开发 · HW-02）
- [AI 采集数据落盘：常见卡点与突破（对照）](/docs/course/r07-cr08-edge-ai-storage-roadmap/065-filesystem-07-16-storage-stuck-points)（课程路线 · CR-08）
- [nRF5340 双核 Flash 与 IPC：U-Boot 环境与 rootfs 升级（掉电）](/docs/chips/r07-ch04-nrf-storage/030-ota-06-14-uboot-rootfs-map)（芯片专栏 · CH-04）
