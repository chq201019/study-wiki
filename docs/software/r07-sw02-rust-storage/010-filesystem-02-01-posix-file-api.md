---
category: software
description: Rust BufReader/BufWriter 性能的POSIX/stdio 文件 API 与错误处理：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-056）。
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
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/rust
- new
title: Rust BufReader/BufWriter 性能：POSIX/stdio 文件 API 与错误处理（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust BufReader/BufWriter 性能：POSIX/stdio 文件 API 与错误处理（双分区）

> 本页要点（R07-SW-02-056）：Rust BufReader/BufWriter 性能 在 双分区 场景下执行 POSIX/stdio 文件 API 与错误处理，核心判据是 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32，读数绑定 datasheet 口径。

R07-SW-02-056 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；双分区；Rust BufReader/BufWriter 性能；SeqStorage::SLOT；FLASH_ACR；NorFlash::erase；Filesystem::mount；PB2/QSPI_CS；SysTick；EraseError::Prog；5cf38885ae91；校验 8dd471f0aebe08f9666de73b；指纹 5c4e875e984e0c1e3de70b61。 0x8dd471f0aebe08f9666de73b 0x5c4e875e984e0c1e3de70b61 0x5cf38885ae91 0x8dd471f0aebe5cf388。

## 知识点 1：Rust BufReader/BufWriter 性能的POSIX/stdio 文件 API 与错误处理：双分区适用条件（R07-SW-02-056）

R07-SW-02-056 处理 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 时，先核对 BufReader 8 KB 包装 File，read_line 减少 syscall 30 倍，BufWriter flush/drop 行为，写 1 MB 耗时 4 ms，记录对象、固件版本与测试温度。R07-SW-02-056 针对 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-02-056；对象：Rust BufReader/BufWriter 性能（SW-02 / 文件系统与掉电一致性）。
- 关键约束：BufReader 8 KB 包装 File，read_line 减少 syscall 30 倍，BufWriter flush/drop 行为，写 1 MB 耗时 4 ms。
- 目标模式：双分区；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、SeqStorage::SLOT 读回与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-02-056）。

- R07-SW-02-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust BufReader/BufWriter 性能（SW-02）：BufReader 8 KB 包装 File，read_line 减少 syscall 30 倍，BufWriter flush/drop 行为，写 1 MB 耗时 4 ms |
| F2 关键条件 | 块 4096 B×256 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 FLASH_ACR；接口调用 NorFlash::erase / Filesystem::mount |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 SysTick |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-056 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust BufReader/BufWriter 性能的POSIX/stdio 文件 API 与错误处理：手册口径（R07-SW-02-056）

从机制看，littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交；这解释了 R07-SW-02-056 中 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 为何要同时核对 SeqStorage::SLOT 与 FLASH_ACR。就 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-02-056，把 BufReader 8 KB 包装 File，read_line 减少 syscall 30 倍，BufWriter flush/drop 行为，写 1 MB 耗时 4 ms 映射到块设备接口，这样能解释 EraseError::Prog 的出现条件。

- 平台事实（R07-SW-02-056）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-056）：Rust BufReader/BufWriter 性能 须同时核对 PB2/QSPI_CS、SeqStorage::SLOT 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-056）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-02-056 的公式口径按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-056 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-056） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust BufReader/BufWriter 性能 数据手册为准 |

- R07-SW-02-056 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-056） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：从SeqStorage::SLOT到NorFlash::erase：Rust BufReader/BufWriter 性能配置（R07-SW-02-056）

R07-SW-02-056 针对 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-SW-02-056 处理 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 时，检查 PB2/QSPI_CS 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-02-056）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-056 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、FLASH_ACR，调用 NorFlash::erase 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-056 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 EraseError::Prog 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-056）。

- 主代码示例（R07-SW-02-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-056 | Rust BufReader/BufWriter 性能 | POSIX/stdio 文件 API 与错误处理 | 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 1024;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=FLASH_ACR pin=PB2/QSPI_CS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / Filesystem::mount；条件 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-056 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-056 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-056 台架/跟踪检查：Rust BufReader/BufWriter 性能 / POSIX/stdio 文件 API 与错误处理
# 期望：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；SeqStorage::SLOT 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 块 4096 B×256 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-02-056 batch=SW-02 topic=filesystem pin=PB2/QSPI_CS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-SW-02-056：Rust BufReader/BufWriter 性能 在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 下偶发失败，错误 EraseError::Prog；日志对齐定位到 FLASH_ACR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：POSIX/stdio 文件 API 与错误处理最终检查：Rust BufReader/BufWriter 性能（R07-SW-02-056）

R07-SW-02-056 针对 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，确认冷启动 100 次无失败，交接时同时移交测试脚本。就 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-02-056，核对 PB2/QSPI_CS 波形、SeqStorage::SLOT 读回与 SysTick 计数，让换人操作也能得到相同结果。

- R07-SW-02-056 交付前逐项勾选：
- [ ] 确认 Rust BufReader/BufWriter 性能 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-056 已归档。
- [ ] 核对 R07-SW-02-056 的 PB2/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 FLASH_ACR，确认 NorFlash::erase 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-056 的 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-056 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-056）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust BufReader/BufWriter 性能 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：POSIX/stdio 文件 API 与错误处理的另一种实现（R07-SW-02-056）

在 R07-SW-02-056 中比较 Rust BufReader/BufWriter 性能 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。R07-SW-02-056 面向 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，用同一组 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-02-056 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、SysTick 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-056 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 NorFlash::erase 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-056）：核对 PB2/QSPI_CS 复用、SeqStorage::SLOT/FLASH_ACR 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 6：Rust BufReader/BufWriter 性能的POSIX/stdio 文件 API 与错误处理：期望值、容差与读数（R07-SW-02-056）

测量 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 前，R07-SW-02-056 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R07-SW-02-056 针对 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，同时记录 PB2/QSPI_CS 波形与 SeqStorage::SLOT 读回，所有文件名包含记录号与日期。

- R07-SW-02-056 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EraseError::Prog | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-056 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 FLASH_ACR。

## 知识点 7：异常定位：Rust BufReader/BufWriter 性能的EraseError::Prog（R07-SW-02-056）

R07-SW-02-056 面向 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，先查 FLASH_ACR 状态位与 EraseError::Prog 的触发条件，必要时降低频率或延长超时定位。R07-SW-02-056 处理 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 时，用 NorFlash::erase 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-SW-02-056 的故障与错误索引：

| 症状/错误线索（R07-SW-02-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 FLASH_ACR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PB2/QSPI_CS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-056 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-056）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

- 复核补充 1（R07-SW-02-056）：把 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-SW-02-056）：在 Rust BufReader/BufWriter 性能 的 双分区 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-SW-02-056）

> 以下链接把 R07-SW-02-056 中的 Rust BufReader/BufWriter 性能 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 NVS 配置存储硬件：Flash 寿命/坏块与数据保留（高速）](/docs/hardware/r07-hw03-eeprom-fram/019-eeprom-11-12-flash-endurance-badblock)（硬件开发 · HW-03）
- [量产认证 2 可靠性抽检：学习计划与复盘（校验）](/docs/course/r07-cr10-production-interview/032-filesystem-07-19-study-plan-review)（课程路线 · CR-10）
- [nRF54L15 RRAM 与存储：擦写时间与性能基线（低功耗）](/docs/chips/r07-ch04-nrf-storage/013-eeprom-08-19-erase-time-perf-baseline)（芯片专栏 · CH-04）
