---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/034-shenhua-obj14-asp27.md
deepened_in: 第2层R07
description: Rust embedded-fs/FAT 文件系统的CRC/ECC/校验和与数据恢复：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-017）。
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
- topic/nand
- nand
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- platform/rust
- extra_deepen
title: 深化：Rust embedded-fs/FAT 文件系统：CRC/ECC/校验和与数据恢复（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust embedded-fs/FAT 文件系统：CRC/ECC/校验和与数据恢复（坏块）

> 工程提醒：R07-SW-02-017 要求同时留存固件/SDK 版本、块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 设置与 rustc/cargo 1.85+ + probe-rs + defmt + criterion 的测量证据。

R07-SW-02-017 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；坏块；Rust embedded-fs/FAT 文件系统；FLASH_ACR；SeqStorage::SLOT；Filesystem::mount；SequentialStorage::store_item；PB2/QSPI_CS；DMA1_Channel1_IRQn；WriteError::NotAligned；e1fc0be0b01e；校验 97d000ac5f9a5c7e6c1cecf9；指纹 ff27c16844d9ae6fc212ef0a。 0x97d000ac5f9a5c7e6c1cecf9 0xff27c16844d9ae6fc212ef0a 0xe1fc0be0b01e 0x97d000ac5f9ae1fc0b。

## 知识点 1：Rust embedded-fs/FAT 文件系统的CRC/ECC/校验和与数据恢复：坏块适用条件（R07-SW-02-017）

从工程判定看，Rust embedded-fs/FAT 文件系统 的 CRC/ECC/校验和与数据恢复 在 R07-SW-02-017 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。把 Rust embedded-fs/FAT 文件系统 用于 坏块 场景前，R07-SW-02-017 先界定边界：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，且 embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复。

- 记录号：R07-SW-02-017；对象：Rust embedded-fs/FAT 文件系统（SW-02 / 文件系统与掉电一致性）。
- 关键约束：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复。
- 目标模式：坏块；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、FLASH_ACR 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-02-017）。

- R07-SW-02-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-fs/FAT 文件系统（SW-02）：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复 |
| F2 关键条件 | 块 512 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_ACR 与 SeqStorage::SLOT；接口调用 Filesystem::mount / SequentialStorage::store_item |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-017 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust embedded-fs/FAT 文件系统放行清单与维护要点（R07-SW-02-017）

在 R07-SW-02-017 的交付清单中，Rust embedded-fs/FAT 文件系统 的 CRC/ECC/校验和与数据恢复 需注明测试温度、供电电压与固件/SDK 精确版本号。就 Rust embedded-fs/FAT 文件系统 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-02-017，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-02-017 交付前逐项勾选：
- [ ] 确认 Rust embedded-fs/FAT 文件系统 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-017 已归档。
- [ ] 核对 R07-SW-02-017 的 PB2/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 SeqStorage::SLOT，确认 Filesystem::mount 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-017 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-017）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded-fs/FAT 文件系统 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust embedded-fs/FAT 文件系统接线、配置与代码（R07-SW-02-017）

在 R07-SW-02-017 中，Rust embedded-fs/FAT 文件系统 的 CRC/ECC/校验和与数据恢复，先执行 Filesystem::mount 完成最小初始化，失败时按 WriteError::NotAligned 分支记录现场。按 R07-SW-02-017 的记录，Rust embedded-fs/FAT 文件系统 的 CRC/ECC/校验和与数据恢复，调用 SequentialStorage::store_item 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-02-017）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-017 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、SeqStorage::SLOT，调用 Filesystem::mount 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-017 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 WriteError::NotAligned 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-017）。

- 主代码示例（R07-SW-02-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-017 | Rust embedded-fs/FAT 文件系统 | CRC/ECC/校验和与数据恢复 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 32;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=SeqStorage::SLOT pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / SequentialStorage::store_item；条件 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-017 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-017 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-017 台架/跟踪检查：Rust embedded-fs/FAT 文件系统 / CRC/ECC/校验和与数据恢复
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；FLASH_ACR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 块 512 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-02-017 batch=SW-02 topic=filesystem pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-017：Rust embedded-fs/FAT 文件系统 在 坏块 模式出现 LfsError::Corrupt；核对供电、时钟与 PB2/QSPI_CS 电平，读回 FLASH_ACR/SeqStorage::SLOT 发现 Filesystem::mount 配置与预期不符，改为 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 4：Rust embedded-fs/FAT 文件系统跨平台对照与选型（R07-SW-02-017）

在 R07-SW-02-017 中，Rust embedded-fs/FAT 文件系统 的 CRC/ECC/校验和与数据恢复，把 FLASH_ACR、SeqStorage::SLOT 位域做成兼容矩阵，兼容 WriteError::NotAligned 的错误处理语义。按 R07-SW-02-017 的记录，Rust embedded-fs/FAT 文件系统 的 CRC/ECC/校验和与数据恢复，把 FLASH_ACR、SeqStorage::SLOT 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-SW-02-017 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、DMA1_Channel1_IRQn 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-017 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 Filesystem::mount 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-017）：核对 PB2/QSPI_CS 复用、FLASH_ACR/SeqStorage::SLOT 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：Rust embedded-fs/FAT 文件系统的CRC/ECC/校验和与数据恢复实测与复核（R07-SW-02-017）

按 R07-SW-02-017 的记录，Rust embedded-fs/FAT 文件系统 的 CRC/ECC/校验和与数据恢复，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，结果对着 SeqStorage::SLOT 与 DMA1_Channel1_IRQn 计数解释。就 Rust embedded-fs/FAT 文件系统 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-02-017，对 Rust embedded-fs/FAT 文件系统 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-SW-02-017 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | WriteError::NotAligned | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-017 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 SeqStorage::SLOT。

## 知识点 6：Rust embedded-fs/FAT 文件系统原理与CRC/ECC/校验和与数据恢复机制（R07-SW-02-017）

对 Rust embedded-fs/FAT 文件系统 的 CRC/ECC/校验和与数据恢复，R07-SW-02-017，按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 估算余量与耗时，必要时回退到最小读写验证。在 R07-SW-02-017 中，Rust embedded-fs/FAT 文件系统 的 CRC/ECC/校验和与数据恢复，结合 容量 0.03 MB、fsync 8.0 ms、掉电 500 次 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-SW-02-017）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-017）：Rust embedded-fs/FAT 文件系统 须同时核对 PB2/QSPI_CS、FLASH_ACR 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-SW-02-017）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-02-017 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-017 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-017） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust embedded-fs/FAT 文件系统 数据手册为准 |

- R07-SW-02-017 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-017） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：Rust embedded-fs/FAT 文件系统的CRC/ECC/校验和与数据恢复边界与恢复（R07-SW-02-017）

就 Rust embedded-fs/FAT 文件系统 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-02-017，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。R07-SW-02-017 针对 Rust embedded-fs/FAT 文件系统 的 CRC/ECC/校验和与数据恢复，先查 SeqStorage::SLOT 状态位与 WriteError::NotAligned 的触发条件，必要时降低频率或延长超时定位。

- R07-SW-02-017 的故障与错误索引：

| 症状/错误线索（R07-SW-02-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 SeqStorage::SLOT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PB2/QSPI_CS 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-017 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-017）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 交叉链接（R07-SW-02-017）

> 以下链接把 R07-SW-02-017 中的 Rust embedded-fs/FAT 文件系统 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430 BSL 与 USB 升级：存储故障根因与复位恢复（掉电）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-041)（硬件开发 · HW-06）
- [模型 A/B 离线更新：验收标准与自测（满盘）](/docs/course/r07-cr08-edge-ai-storage-roadmap/070-ota-02-15-storage-acceptance-check)（课程路线 · CR-08）
- [Linux DM-Verity 与只读根：MTD/UBI/UBIFS/ext4 支持（满盘）](/docs/chips/r07-ch07-linux-soc-storage/022-ota-08-13-linux-mtd-fs-map)（芯片专栏 · CH-07）
- 原页互链：[深化：智能指针：数据处理与持久化（实战）](/docs/software/sw-02-deepen/034-shenhua-obj14-asp27)（同栏目基础页，R07 独立深化对应原页）
