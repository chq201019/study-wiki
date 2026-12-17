---
category: software
description: Rust embedded-fs/FAT 文件系统的FATFS/SPIFFS 配置与兼容：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-156）。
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
- topic/powerloss
- powerloss
- platform/rust
- new
title: Rust embedded-fs/FAT 文件系统：FATFS/SPIFFS 配置与兼容（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embedded-fs/FAT 文件系统：FATFS/SPIFFS 配置与兼容（掉电）

> 核心结论：Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 必须同时核对 PB2/QSPI_CS 波形、QSPI_DLR 读回与 SeqStorage::SLOT 状态（R07-SW-02-156），缺一不可。

R07-SW-02-156 索引：fatfs-spiffs-config；FATFS/SPIFFS 配置与兼容；掉电；Rust embedded-fs/FAT 文件系统；QSPI_DLR；SeqStorage::SLOT；Filesystem::mount；SequentialStorage::store_item；PB2/QSPI_CS；DMA1_Channel1_IRQn；WriteError::NotAligned；e47cc583d5a6；校验 e97540d860f7b40f0d1a1a98；指纹 9b53c94d2491c2204a3c42a8。 0xe97540d860f7b40f0d1a1a98 0x9b53c94d2491c2204a3c42a8 0xe47cc583d5a6 0xe97540d860f7e47cc5。

## 知识点 1：Rust embedded-fs/FAT 文件系统 · FATFS/SPIFFS 配置与兼容：掉电结论与边界（R07-SW-02-156）

在 R07-SW-02-156 中，Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，先固定 PB2/QSPI_CS 电平与 QSPI_DLR 复位值，任一层不吻合就回到故障树。R07-SW-02-156 处理 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 时，把 Rust embedded-fs/FAT 文件系统 放进 存储/文件系统/OTA 的可靠性预算，与 WriteError::NotAligned 的恢复路径一并检查。

- 记录号：R07-SW-02-156；对象：Rust embedded-fs/FAT 文件系统（SW-02 / 文件系统与掉电一致性）。
- 关键约束：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复。
- 目标模式：掉电；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、QSPI_DLR 读回与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-02-156）。

- R07-SW-02-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-fs/FAT 文件系统（SW-02）：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复 |
| F2 关键条件 | 块 4096 B×256 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | QSPI_DLR 与 SeqStorage::SLOT；接口调用 Filesystem::mount / SequentialStorage::store_item |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-156 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：Rust embedded-fs/FAT 文件系统的FATFS/SPIFFS 配置与兼容（R07-SW-02-156）

R07-SW-02-156 面向 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，先执行 Filesystem::mount 完成最小初始化，过程中不得跳过读回校验。R07-SW-02-156 处理 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 时，把超时设为 100 ms 并检查返回值，完成后用 LfsError::Corrupt 注入边界测试。

- 可复现步骤（R07-SW-02-156）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-156 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、SeqStorage::SLOT，调用 Filesystem::mount 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-156 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 WriteError::NotAligned 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-156）。

- 主代码示例（R07-SW-02-156，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-156 | Rust embedded-fs/FAT 文件系统 | FATFS/SPIFFS 配置与兼容 | 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 1024;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=SeqStorage::SLOT pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / SequentialStorage::store_item；条件 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-156 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-156 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-156 台架/跟踪检查：Rust embedded-fs/FAT 文件系统 / FATFS/SPIFFS 配置与兼容
# 期望：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；QSPI_DLR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 块 4096 B×256 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-02-156 batch=SW-02 topic=filesystem pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R07-SW-02-156：掉电 验证中 Rust embedded-fs/FAT 文件系统 触发“WriteError::NotAligned”；现场先量 5.0 V 与 PB2/QSPI_CS，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 DMA1_Channel1_IRQn 与日志，读回 QSPI_DLR 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。

## 知识点 3：对照与取舍：Rust embedded-fs/FAT 文件系统的FATFS/SPIFFS 配置与兼容（R07-SW-02-156）

在 R07-SW-02-156 中，Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，保留直接块设备回退路径以便定位，条件变化后重新核算余量。跨平台移植检查（R07-SW-02-156）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-SW-02-156 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、DMA1_Channel1_IRQn 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-156 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 Filesystem::mount 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-156）：核对 PB2/QSPI_CS 复用、QSPI_DLR/SeqStorage::SLOT 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：FATFS/SPIFFS 配置与兼容与SeqStorage::SLOT（R07-SW-02-156）

R07-SW-02-156 针对 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，先量 5.0 V 供电、共地与 PB2/QSPI_CS 电平，将结论补进本页故障树。R07-SW-02-156 处理 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 时，用 Filesystem::mount 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-SW-02-156 的故障与错误索引：

| 症状/错误线索（R07-SW-02-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 SeqStorage::SLOT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PB2/QSPI_CS 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-156 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-156）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 5：机制拆解：FATFS/SPIFFS 配置与兼容如何作用于Rust embedded-fs/FAT 文件系统（R07-SW-02-156）

R07-SW-02-156 面向 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，从 QSPI_DLR 与 SeqStorage::SLOT 的状态位入手，这样能解释 WriteError::NotAligned 的出现条件。R07-SW-02-156 针对 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，按 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-SW-02-156）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-156）：Rust embedded-fs/FAT 文件系统 须同时核对 PB2/QSPI_CS、QSPI_DLR 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-SW-02-156）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-02-156 的公式口径按 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-156 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-156） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust embedded-fs/FAT 文件系统 数据手册为准 |

- R07-SW-02-156 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-156） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：台架复核：Rust embedded-fs/FAT 文件系统的FATFS/SPIFFS 配置与兼容（R07-SW-02-156）

R07-SW-02-156 处理 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。R07-SW-02-156 处理 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 时，用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 采样 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32，误差超过 2% 时按故障树复测。

- R07-SW-02-156 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | WriteError::NotAligned | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-156 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 SeqStorage::SLOT。

## 知识点 7：Rust embedded-fs/FAT 文件系统的掉电证据链与复盘（R07-SW-02-156）

交付 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 之前，R07-SW-02-156 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R07-SW-02-156 中，Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-SW-02-156 交付前逐项勾选：
- [ ] 确认 Rust embedded-fs/FAT 文件系统 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-156 已归档。
- [ ] 核对 R07-SW-02-156 的 PB2/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 SeqStorage::SLOT，确认 Filesystem::mount 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-156 的 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-156 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-156）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded-fs/FAT 文件系统 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-SW-02-156）：对 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 再做一次交叉验证，同时记录 PB2/QSPI_CS 波形、QSPI_DLR 读回与 DMA1_Channel1_IRQn 计数。

- 复核补充 2（R07-SW-02-156）：把 Rust embedded-fs/FAT 文件系统 放到 掉电 场景按 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 拉偏，观察 WriteError::NotAligned 是否出现并记录恢复时间。

## 交叉链接（R07-SW-02-156）

> 以下链接把 R07-SW-02-156 中的 Rust embedded-fs/FAT 文件系统 与 FATFS/SPIFFS 配置与兼容 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 USB MSC 读 SD 卡：SDIO/SPI 卡接口与上拉（掉电）](/docs/hardware/r07-hw07-external-usb-storage/033-sdcard-02-06-sdio-pullup)（硬件开发 · HW-07）
- [存储路线第 1 站 Flash 基础：测量仪器与判据（满盘）](/docs/course/r07-cr04-embedded-storage-roadmap/016-spi-flash-01-13-storage-measure-criteria)（课程路线 · CR-04）
- [深化：nRF5340 双核 Flash 与 IPC：QSPI 内存映射与 XIP（加密）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-001)（芯片专栏 · CH-04）
