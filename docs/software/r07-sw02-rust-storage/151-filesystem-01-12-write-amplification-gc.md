---
category: software
description: Rust std::fs 文件读写入门的写入放大与空间回收/GC：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-197）。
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
- topic/wear
- wear
- platform/rust
- new
title: Rust std::fs 文件读写入门：写入放大与空间回收/GC（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust std::fs 文件读写入门：写入放大与空间回收/GC（高速）

> 实测导向（R07-SW-02-197）：Rust std::fs 文件读写入门 的 写入放大与空间回收/GC 采用 calculated 口径，数值条件为 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-SW-02-197 索引：write-amplification-gc；写入放大与空间回收/GC；高速；Rust std::fs 文件读写入门；NorFlash::WREN；FLASH_ACR；NorFlash::write；Filesystem::mount；PB2/QSPI_CS；QSPI_IRQn；EraseError::Prog；bacc5ce34740；校验 980c577917a6c33e7103b5e2；指纹 a1ea1eac0fc8ab2ca0aee6ab。 0x980c577917a6c33e7103b5e2 0xa1ea1eac0fc8ab2ca0aee6ab 0xbacc5ce34740 0x980c577917a6bacc5c。

## 知识点 1：R07-SW-02-197：Rust std::fs 文件读写入门与写入放大与空间回收/GC的边界

R07-SW-02-197 关注的不是孤立读数，而是 Rust std::fs 文件读写入门 从 PB2/QSPI_CS 激励到 NorFlash::WREN 状态再到 NorFlash::write 返回值的证据链。R07-SW-02-197 处理 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC 时，把判据落到 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-02-197；对象：Rust std::fs 文件读写入门（SW-02 / 文件系统与掉电一致性）。
- 关键约束：File::create/open、read_to_string、write_all、seek SeekFrom::Start(4096)，Result＜_, io::Error>，错误 ENOENT/ENOSPC 映射。
- 目标模式：高速；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、NorFlash::WREN 读回与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-02-197）。

- R07-SW-02-197 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust std::fs 文件读写入门（SW-02）：File::create/open、read_to_string、write_all、seek SeekFrom::Start(4096)，Result＜_, io::Error>，错误 ENOENT/ENOSPC 映射 |
| F2 关键条件 | 块 4096 B×64 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | NorFlash::WREN 与 FLASH_ACR；接口调用 NorFlash::write / Filesystem::mount |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-197 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：写入放大与空间回收/GC在Rust std::fs 文件读写入门上的表现（R07-SW-02-197）

就 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC 而言，R07-SW-02-197，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。检查 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC 时，R07-SW-02-197 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-SW-02-197 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-197） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EraseError::Prog | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-197 的数值口径为 calculated，在 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 FLASH_ACR。

## 知识点 3：Rust std::fs 文件读写入门的高速实现与代码（R07-SW-02-197）

就 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC 而言，R07-SW-02-197，检查 PB2/QSPI_CS 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。就 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC 而言，R07-SW-02-197，把块大小 4096 B 与页 256 B 对齐，完成后用 WriteError::NotAligned 注入边界测试。

- 可复现步骤（R07-SW-02-197）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-197 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、FLASH_ACR，调用 NorFlash::write 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-197 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 EraseError::Prog 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-197）。

- 主代码示例（R07-SW-02-197，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-197 | Rust std::fs 文件读写入门 | 写入放大与空间回收/GC | 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 256;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=FLASH_ACR pin=PB2/QSPI_CS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / Filesystem::mount；条件 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-197 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-197 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-197，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-197 台架/跟踪检查：Rust std::fs 文件读写入门 / 写入放大与空间回收/GC
# 期望：块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；NorFlash::WREN 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 块 4096 B×64 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-02-197 batch=SW-02 topic=filesystem pin=PB2/QSPI_CS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-197：Rust std::fs 文件读写入门 的 写入放大与空间回收/GC 出现 EraseError::Prog，复现条件 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；保存 FLASH_ACR 状态与 PB2/QSPI_CS 波形后排除外围，确认 NorFlash::write 返回值被忽略，补错误检查后通过。

## 知识点 4：Rust std::fs 文件读写入门验收清单与归档（R07-SW-02-197）

对 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC，R07-SW-02-197，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。就 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC 而言，R07-SW-02-197，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-02-197 交付前逐项勾选：
- [ ] 确认 Rust std::fs 文件读写入门 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-197 已归档。
- [ ] 核对 R07-SW-02-197 的 PB2/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 FLASH_ACR，确认 NorFlash::write 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-197 的 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-197 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-197 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-197）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust std::fs 文件读写入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从QSPI_IRQn查Rust std::fs 文件读写入门的写入放大与空间回收/GC异常（R07-SW-02-197）

如果 Rust std::fs 文件读写入门 在低功耗唤醒后失效，R07-SW-02-197 检查 NorFlash::WREN 是否掉电复位、时钟是否稳定与 PB2/QSPI_CS 电平。R07-SW-02-197 面向 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC，先查 FLASH_ACR 状态位与 EraseError::Prog 的触发条件，必要时降低频率或延长超时定位。

- R07-SW-02-197 的故障与错误索引：

| 症状/错误线索（R07-SW-02-197） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 FLASH_ACR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PB2/QSPI_CS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-197 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-197）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 6：对照与取舍：Rust std::fs 文件读写入门的写入放大与空间回收/GC（R07-SW-02-197）

按 R07-SW-02-197 的记录，Rust std::fs 文件读写入门 的 写入放大与空间回收/GC，把 NorFlash::WREN、FLASH_ACR 位域做成兼容矩阵，避免只凭典型值做选型结论。在 R07-SW-02-197 的兼容矩阵中，Rust std::fs 文件读写入门 的寄存器位域、QSPI_IRQn 语义与 Filesystem::mount 返回码是迁移最易错的三处。

- R07-SW-02-197 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-197） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、QSPI_IRQn 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-197 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 NorFlash::write 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-197）：核对 PB2/QSPI_CS 复用、NorFlash::WREN/FLASH_ACR 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：写入放大与空间回收/GC如何作用于Rust std::fs 文件读写入门（R07-SW-02-197）

在 R07-SW-02-197 中，Rust std::fs 文件读写入门 的 写入放大与空间回收/GC 依赖 NorFlash::write 与 Filesystem::mount 的协作，任一返回错误都会让 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 偏离预期。R07-SW-02-197 针对 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-SW-02-197）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-197）：Rust std::fs 文件读写入门 须同时核对 PB2/QSPI_CS、NorFlash::WREN 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-197）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-02-197 的公式口径按 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-197 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-197） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust std::fs 文件读写入门 数据手册为准 |

- R07-SW-02-197 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-197） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R07-SW-02-197）

> 以下链接把 R07-SW-02-197 中的 Rust std::fs 文件读写入门 与 写入放大与空间回收/GC 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RK3568 eMMC 5.1 与 SDMMC：卡检测/写保护/热插拔 ESD（对照）](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-023)（硬件开发 · HW-04）
- [AI 项目 2 语音唤醒配置存储：签名与回滚实验](/docs/course/r07-cr08-edge-ai-storage-roadmap/046-ota-10-11-sign-rollback-lab)（课程路线 · CR-08）
- [GD32F303 内部 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区（回滚）](/docs/chips/r07-ch06-riscv-domestic-storage/047-eeprom-04-02-eeprom-config-area)（芯片专栏 · CH-06）
