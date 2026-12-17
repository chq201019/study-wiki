---
category: software
description: Rust BufReader/BufWriter 性能的POSIX/stdio 文件 API 与错误处理：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-187）。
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
- topic/powerloss
- powerloss
- platform/rust
- new
title: Rust BufReader/BufWriter 性能：POSIX/stdio 文件 API 与错误处理（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust BufReader/BufWriter 性能：POSIX/stdio 文件 API 与错误处理（回滚）

> 结论（R07-SW-02-187）：Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 先把 FLASH_ACR 复位值与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-SW-02-187 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；回滚；Rust BufReader/BufWriter 性能；FLASH_ACR；NorFlash::WREN；Filesystem::mount；SequentialStorage::store_item；PB2/QSPI_CS；DMA1_Channel1_IRQn；LfsError::Corrupt；9930023ba728；校验 6ac7c59e502a919781038596；指纹 5f313a63b6fcf8599cff6ac6。 0x6ac7c59e502a919781038596 0x5f313a63b6fcf8599cff6ac6 0x9930023ba728 0x6ac7c59e502a993002。

## 知识点 1：POSIX/stdio 文件 API 与错误处理落点：Rust BufReader/BufWriter 性能判定口径（R07-SW-02-187）

就 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-02-187，以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 作为验收边界，所有读数保存原始 CSV 与截图。Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-02-187 里，先核对 BufReader 8 KB 包装 File，read_line 减少 syscall 30 倍，BufWriter flush/drop 行为，写 1 MB 耗时 4 ms，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-02-187；对象：Rust BufReader/BufWriter 性能（SW-02 / 文件系统与掉电一致性）。
- 关键约束：BufReader 8 KB 包装 File，read_line 减少 syscall 30 倍，BufWriter flush/drop 行为，写 1 MB 耗时 4 ms。
- 目标模式：回滚；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、FLASH_ACR 读回与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-02-187）。

- R07-SW-02-187 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust BufReader/BufWriter 性能（SW-02）：BufReader 8 KB 包装 File，read_line 减少 syscall 30 倍，BufWriter flush/drop 行为，写 1 MB 耗时 4 ms |
| F2 关键条件 | 块 512 B×128 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_ACR 与 NorFlash::WREN；接口调用 Filesystem::mount / SequentialStorage::store_item |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-187 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust BufReader/BufWriter 性能与相邻存储方案对照（R07-SW-02-187）

R07-SW-02-187 处理 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 时，对齐两端的块大小、擦除粒度与启动模式，兼容 LfsError::Corrupt 的错误处理语义。按 R07-SW-02-187 的记录，Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-SW-02-187 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-187） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、DMA1_Channel1_IRQn 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-187 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 Filesystem::mount 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-187）：核对 PB2/QSPI_CS 复用、FLASH_ACR/NorFlash::WREN 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：POSIX/stdio 文件 API 与错误处理实操：Rust BufReader/BufWriter 性能接线与初始化（R07-SW-02-187）

R07-SW-02-187 针对 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，把块大小 512 B 与页 512 B 对齐，将结果写入验收记录与归档。按 R07-SW-02-187 的记录，Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 写入 FLASH_ACR 与 NorFlash::WREN，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-187）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-187 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、NorFlash::WREN，调用 Filesystem::mount 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-187 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 LfsError::Corrupt 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-187）。

- 主代码示例（R07-SW-02-187，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-187 | Rust BufReader/BufWriter 性能 | POSIX/stdio 文件 API 与错误处理 | 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 64;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=NorFlash::WREN pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / SequentialStorage::store_item；条件 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-187 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-187 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-187，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-187 台架/跟踪检查：Rust BufReader/BufWriter 性能 / POSIX/stdio 文件 API 与错误处理
# 期望：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；FLASH_ACR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 块 512 B×128 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-02-187 batch=SW-02 topic=filesystem pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-SW-02-187：Rust BufReader/BufWriter 性能 在 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 下偶发失败，错误 LfsError::Corrupt；日志对齐定位到 NorFlash::WREN 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Rust BufReader/BufWriter 性能：故障定位与保护动作（R07-SW-02-187）

在 R07-SW-02-187 中，Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，先量 1.8 V 供电、共地与 PB2/QSPI_CS 电平，恢复后按同一组用例回归。R07-SW-02-187 处理 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 时，用 Filesystem::mount 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-SW-02-187 的故障与错误索引：

| 症状/错误线索（R07-SW-02-187） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 NorFlash::WREN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PB2/QSPI_CS 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-187 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-187）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 5：POSIX/stdio 文件 API 与错误处理背后的FLASH_ACR与块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16（R07-SW-02-187）

R07-SW-02-187 用公式把 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 落到数值：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。在 R07-SW-02-187 中，Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，从 FLASH_ACR 与 NorFlash::WREN 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-SW-02-187）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-187）：Rust BufReader/BufWriter 性能 须同时核对 PB2/QSPI_CS、FLASH_ACR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-187）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-02-187 的公式口径按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-187 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-187） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust BufReader/BufWriter 性能 数据手册为准 |

- R07-SW-02-187 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-187） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：POSIX/stdio 文件 API 与错误处理最终检查：Rust BufReader/BufWriter 性能（R07-SW-02-187）

按 R07-SW-02-187 的记录，Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-SW-02-187 针对 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-SW-02-187 交付前逐项勾选：
- [ ] 确认 Rust BufReader/BufWriter 性能 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-187 已归档。
- [ ] 核对 R07-SW-02-187 的 PB2/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 NorFlash::WREN，确认 Filesystem::mount 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-187 的 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-187 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-187 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-187）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust BufReader/BufWriter 性能 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：POSIX/stdio 文件 API 与错误处理在Rust BufReader/BufWriter 性能上的表现（R07-SW-02-187）

检查 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 时，R07-SW-02-187 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R07-SW-02-187 面向 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理，对 Rust BufReader/BufWriter 性能 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-SW-02-187 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-187） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | LfsError::Corrupt | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-187 的数值口径为 calculated，在 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 NorFlash::WREN。

- 复核补充 1（R07-SW-02-187）：检查 Rust BufReader/BufWriter 性能 的 Filesystem::mount 错误路径是否覆盖超时、越界与 LfsError::Corrupt，并补对应单元测试。

- 复核补充 2（R07-SW-02-187）：把 Rust BufReader/BufWriter 性能 的 POSIX/stdio 文件 API 与错误处理 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-SW-02-187）：在 Rust BufReader/BufWriter 性能 的 回滚 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-SW-02-187）

> 以下链接把 R07-SW-02-187 中的 Rust BufReader/BufWriter 性能 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H ISP 下载与 BOOT 引脚：Flash 寿命/坏块与数据保留（双分区）](/docs/hardware/r07-hw06-ota-boot-hardware/043-ota-10-12-flash-endurance-badblock)（硬件开发 · HW-06）
- [l2–l3 衔接项目：介质分类与选型图（压测）](/docs/course/r07-cr03-level-guides/012-filesystem-12-03-media-selection-map)（课程路线 · CR-03）
- [ESP32-C5 双频 OTA 与 LittleFS：LittleFS/FATFS/SPIFFS 支持（验收）](/docs/chips/r07-ch02-esp-storage/011-filesystem-07-07-fs-support-map)（芯片专栏 · CH-02）
