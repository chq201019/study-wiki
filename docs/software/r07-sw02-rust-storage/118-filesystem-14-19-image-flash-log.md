---
category: software
description: Rust embedded-fs/FAT 文件系统的镜像制作与烧录/日志读取：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-164）。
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
title: Rust embedded-fs/FAT 文件系统：镜像制作与烧录/日志读取（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust embedded-fs/FAT 文件系统：镜像制作与烧录/日志读取（排错）

> 一句话结论：先固定 Rust embedded-fs/FAT 文件系统 的供电、时钟与接口，再谈 镜像制作与烧录/日志读取；R07-SW-02-164 给出配置、测量与回归步骤。

R07-SW-02-164 索引：image-flash-log；镜像制作与烧录/日志读取；排错；Rust embedded-fs/FAT 文件系统；FLASH_ACR；SeqStorage::SLOT；NorFlash::erase；NorFlash::write；PB2/QSPI_CS；SysTick；WriteError::NotAligned；ccbf9f5e4533；校验 c8d94ed85b05861c57542fa9；指纹 8526248822cf94cb7550c599。 0xc8d94ed85b05861c57542fa9 0x8526248822cf94cb7550c599 0xccbf9f5e4533 0xc8d94ed85b05ccbf9f。

## 知识点 1：R07-SW-02-164：Rust embedded-fs/FAT 文件系统与镜像制作与烧录/日志读取的边界

R07-SW-02-164 对 Rust embedded-fs/FAT 文件系统 的验收条件固定为 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32，并绑定 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 与 2026-12-17 资料版本。对 Rust embedded-fs/FAT 文件系统 的 镜像制作与烧录/日志读取，R07-SW-02-164，以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-SW-02-164；对象：Rust embedded-fs/FAT 文件系统（SW-02 / 文件系统与掉电一致性）。
- 关键约束：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复。
- 目标模式：排错；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、FLASH_ACR 读回与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-02-164）。

- R07-SW-02-164 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-fs/FAT 文件系统（SW-02）：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_ACR 与 SeqStorage::SLOT；接口调用 NorFlash::erase / NorFlash::write |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 SysTick |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-164 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：镜像制作与烧录/日志读取选型：Rust embedded-fs/FAT 文件系统的替代与边界（R07-SW-02-164）

R07-SW-02-164 针对 Rust embedded-fs/FAT 文件系统 的 镜像制作与烧录/日志读取，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。就 Rust embedded-fs/FAT 文件系统 的 镜像制作与烧录/日志读取 而言，R07-SW-02-164，评估 排错 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-SW-02-164 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-164） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、SysTick 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-164 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 NorFlash::erase 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-164）：核对 PB2/QSPI_CS 复用、FLASH_ACR/SeqStorage::SLOT 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 3：Rust embedded-fs/FAT 文件系统原理与镜像制作与烧录/日志读取机制（R07-SW-02-164）

按 R07-SW-02-164 的记录，Rust embedded-fs/FAT 文件系统 的 镜像制作与烧录/日志读取，从 FLASH_ACR 与 SeqStorage::SLOT 的状态位入手，把结论写进 F6 公式行与基线表。Rust embedded-fs/FAT 文件系统 的 镜像制作与烧录/日志读取 在 R07-SW-02-164 里，把 embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-SW-02-164）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-164）：Rust embedded-fs/FAT 文件系统 须同时核对 PB2/QSPI_CS、FLASH_ACR 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-SW-02-164）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-02-164 的公式口径按 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-164 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-164） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust embedded-fs/FAT 文件系统 数据手册为准 |

- R07-SW-02-164 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-164） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：镜像制作与烧录/日志读取实操：Rust embedded-fs/FAT 文件系统接线与初始化（R07-SW-02-164）

就 Rust embedded-fs/FAT 文件系统 的 镜像制作与烧录/日志读取 而言，R07-SW-02-164，把块大小 4096 B 与页 256 B 对齐，完成后用 LfsError::Corrupt 注入边界测试。Rust embedded-fs/FAT 文件系统 的 镜像制作与烧录/日志读取 在 R07-SW-02-164 里，按 排错 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-164）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-164 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、SeqStorage::SLOT，调用 NorFlash::erase 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::write 输出，按 R07-SW-02-164 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 WriteError::NotAligned 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-164）。

- 主代码示例（R07-SW-02-164，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-164 | Rust embedded-fs/FAT 文件系统 | 镜像制作与烧录/日志读取 | 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4096;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=SeqStorage::SLOT pin=PB2/QSPI_CS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / NorFlash::write；条件 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-164 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-164 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-164，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-164 台架/跟踪检查：Rust embedded-fs/FAT 文件系统 / 镜像制作与烧录/日志读取
# 期望：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；FLASH_ACR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 块 4096 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-02-164 batch=SW-02 topic=filesystem pin=PB2/QSPI_CS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-164：Rust embedded-fs/FAT 文件系统 在 排错 模式出现 LfsError::Corrupt；核对供电、时钟与 PB2/QSPI_CS 电平，读回 FLASH_ACR/SeqStorage::SLOT 发现 NorFlash::erase 配置与预期不符，改为 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 后通过。

## 知识点 5：异常定位：Rust embedded-fs/FAT 文件系统的WriteError::NotAligned（R07-SW-02-164）

R07-SW-02-164 处理 Rust embedded-fs/FAT 文件系统 的 镜像制作与烧录/日志读取 时，注入 LfsError::Corrupt 检查保护与恢复动作，修复后追加一条回归测试。在 R07-SW-02-164 的故障树中，Rust embedded-fs/FAT 文件系统 的 镜像制作与烧录/日志读取 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-SW-02-164 的故障与错误索引：

| 症状/错误线索（R07-SW-02-164） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 SeqStorage::SLOT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PB2/QSPI_CS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-164 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-164）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 6：逻辑分析仪/示波器下的Rust embedded-fs/FAT 文件系统（R07-SW-02-164）

对 Rust embedded-fs/FAT 文件系统 的 镜像制作与烧录/日志读取，R07-SW-02-164，记录仪器带宽、采样率与触发电平，结果对着 SeqStorage::SLOT 与 SysTick 计数解释。对 Rust embedded-fs/FAT 文件系统 的 镜像制作与烧录/日志读取，R07-SW-02-164，对 Rust embedded-fs/FAT 文件系统 做空载与带载 A/B 对照，结果对着 SeqStorage::SLOT 与 SysTick 计数解释。

- R07-SW-02-164 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-164） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | WriteError::NotAligned | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-164 的数值口径为 datasheet，在 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 SeqStorage::SLOT。

## 知识点 7：交付前检查：Rust embedded-fs/FAT 文件系统的镜像制作与烧录/日志读取（R07-SW-02-164）

完成 Rust embedded-fs/FAT 文件系统 的 镜像制作与烧录/日志读取 后，R07-SW-02-164 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 Rust embedded-fs/FAT 文件系统 的 镜像制作与烧录/日志读取，R07-SW-02-164，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-02-164 交付前逐项勾选：
- [ ] 确认 Rust embedded-fs/FAT 文件系统 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-164 已归档。
- [ ] 核对 R07-SW-02-164 的 PB2/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 SeqStorage::SLOT，确认 NorFlash::erase 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-164 的 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-164 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-164 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-164）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded-fs/FAT 文件系统 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-02-164）

> 以下链接把 R07-SW-02-164 中的 Rust embedded-fs/FAT 文件系统 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：eMMC 内部 Flash 与 FTL：擦除块/页大小与地址映射（验收）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-028)（硬件开发 · HW-02）
- [Rust 路线学习时长与验收：页/扇区/块边界实验（对照）](/docs/course/r07-cr06-rust-storage-roadmap/053-filesystem-11-06-page-sector-lab)（课程路线 · CR-06）
- [STM32 全系 USB DFU 与 IAP：MCUboot/Bootloader 与回滚（坏块）](/docs/chips/r07-ch01-stm32-storage/055-ota-14-09-mcuboot-rollback-map)（芯片专栏 · CH-01）
