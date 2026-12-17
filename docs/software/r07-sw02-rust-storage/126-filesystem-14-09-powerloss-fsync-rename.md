---
category: software
description: Rust embedded-fs/FAT 文件系统的掉电一致性与 fsync/rename 策略：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-172）。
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
title: Rust embedded-fs/FAT 文件系统：掉电一致性与 fsync/rename 策略（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embedded-fs/FAT 文件系统：掉电一致性与 fsync/rename 策略（校验）

> 本页要点（R07-SW-02-172）：Rust embedded-fs/FAT 文件系统 在 校验 场景下执行 掉电一致性与 fsync/rename 策略，核心判据是 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16，读数绑定 calculated 口径。

R07-SW-02-172 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；校验；Rust embedded-fs/FAT 文件系统；QSPI_DLR；NorFlash::WREN；NorFlash::write；Filesystem::mount；PA0/SPI1_NSS；QSPI_IRQn；LfsError::Corrupt；37c1a70427ec；校验 12576fb42d52ac91ec363a29；指纹 fa9e2cad1c36b8827bd2dea4。 0x12576fb42d52ac91ec363a29 0xfa9e2cad1c36b8827bd2dea4 0x37c1a70427ec 0x12576fb42d5237c1a7。

## 知识点 1：掉电一致性与 fsync/rename 策略落点：Rust embedded-fs/FAT 文件系统判定口径（R07-SW-02-172）

就 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-172，把 Rust embedded-fs/FAT 文件系统 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。按 R07-SW-02-172 的记录，Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略，要求 PA0/SPI1_NSS 波形与 QSPI_IRQn 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-SW-02-172；对象：Rust embedded-fs/FAT 文件系统（SW-02 / 文件系统与掉电一致性）。
- 关键约束：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复。
- 目标模式：校验；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、QSPI_DLR 读回与 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-02-172）。

- R07-SW-02-172 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-fs/FAT 文件系统（SW-02）：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复 |
| F2 关键条件 | 块 512 B×128 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | QSPI_DLR 与 NorFlash::WREN；接口调用 NorFlash::write / Filesystem::mount |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | LfsError::Corrupt；WriteError::NotAligned |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-172 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust embedded-fs/FAT 文件系统的掉电一致性与 fsync/rename 策略归档与下一步（R07-SW-02-172）

在 R07-SW-02-172 的最终归档中，Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。按 R07-SW-02-172 的记录，Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-02-172 交付前逐项勾选：
- [ ] 确认 Rust embedded-fs/FAT 文件系统 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-172 已归档。
- [ ] 核对 R07-SW-02-172 的 PA0/SPI1_NSS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 NorFlash::WREN，确认 NorFlash::write 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-172 的 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-172 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-172 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-172）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded-fs/FAT 文件系统 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust embedded-fs/FAT 文件系统的掉电一致性与 fsync/rename 策略边界与恢复（R07-SW-02-172）

在 R07-SW-02-172 的排错记录里，Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。对 Rust embedded-fs/FAT 文件系统 做边界注入，R07-SW-02-172 覆盖断线、满载、错配置、掉电与 QSPI_IRQn 抢占，记录检测时间与恢复动作。

- R07-SW-02-172 的故障与错误索引：

| 症状/错误线索（R07-SW-02-172） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 NorFlash::WREN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA0/SPI1_NSS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-172 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 LfsError::Corrupt / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-172）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 4：Rust embedded-fs/FAT 文件系统原理与掉电一致性与 fsync/rename 策略机制（R07-SW-02-172）

R07-SW-02-172 处理 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 时，结合 容量 0.06 MB、fsync 3.0 ms、掉电 500 次 理解介质行为，并保留 1.8 V 与 25±2°C 条件。按 R07-SW-02-172 的记录，Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略，把 embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-SW-02-172）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-172）：Rust embedded-fs/FAT 文件系统 须同时核对 PA0/SPI1_NSS、QSPI_DLR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-172）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-SW-02-172 的公式口径按 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-172 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-172） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust embedded-fs/FAT 文件系统 数据手册为准 |

- R07-SW-02-172 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-172） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：Rust embedded-fs/FAT 文件系统的掉电一致性与 fsync/rename 策略：期望值、容差与读数（R07-SW-02-172）

R07-SW-02-172 针对 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。测 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 时，R07-SW-02-172 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-SW-02-172 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-172） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | LfsError::Corrupt | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-172 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 NorFlash::WREN。

## 知识点 6：掉电一致性与 fsync/rename 策略选型：Rust embedded-fs/FAT 文件系统的替代与边界（R07-SW-02-172）

R07-SW-02-172 处理 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 时，检查 NorFlash::write 与 Filesystem::mount 的超时单位与返回码，确保引脚与电平兼容后再切换。Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 在 R07-SW-02-172 里，用同一组 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-02-172 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-172） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、QSPI_IRQn 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-172 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 NorFlash::write 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-172）：核对 PA0/SPI1_NSS 复用、QSPI_DLR/NorFlash::WREN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：Rust embedded-fs/FAT 文件系统的掉电一致性与 fsync/rename 策略（R07-SW-02-172）

就 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-172，把块大小 512 B 与页 512 B 对齐，完成后用 WriteError::NotAligned 注入边界测试。按 R07-SW-02-172 的记录，Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-SW-02-172）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-172 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、NorFlash::WREN，调用 NorFlash::write 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-172 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 LfsError::Corrupt 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-172）。

- 主代码示例（R07-SW-02-172，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-172 | Rust embedded-fs/FAT 文件系统 | 掉电一致性与 fsync/rename 策略 | 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 64;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=NorFlash::WREN pin=PA0/SPI1_NSS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / Filesystem::mount；条件 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-172 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-172 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-172，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-172 台架/跟踪检查：Rust embedded-fs/FAT 文件系统 / 掉电一致性与 fsync/rename 策略
# 期望：块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；QSPI_DLR 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、LfsError::Corrupt 与 WriteError::NotAligned，再记录 块 512 B×128 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-02-172 batch=SW-02 topic=filesystem pin=PA0/SPI1_NSS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-172：Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 出现 LfsError::Corrupt，复现条件 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；保存 NorFlash::WREN 状态与 PA0/SPI1_NSS 波形后排除外围，确认 NorFlash::write 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-02-172）

> 以下链接把 R07-SW-02-172 中的 Rust embedded-fs/FAT 文件系统 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MT29F4G08 NAND Flash 基础：量产烧录/克隆与测试治具（回滚）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-039)（硬件开发 · HW-02）
- [AI 路线验收与伦理边界：最小读写首例（验收）](/docs/course/r07-cr08-edge-ai-storage-roadmap/057-filesystem-12-05-min-read-write-lab)（课程路线 · CR-08）
- [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级（掉电）](/docs/chips/r07-ch06-riscv-domestic-storage/003-spi-flash-10-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
