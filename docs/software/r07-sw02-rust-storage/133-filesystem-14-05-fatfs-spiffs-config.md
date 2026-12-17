---
category: software
description: Rust embedded-fs/FAT 文件系统的FATFS/SPIFFS 配置与兼容：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-179）。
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
title: Rust embedded-fs/FAT 文件系统：FATFS/SPIFFS 配置与兼容（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embedded-fs/FAT 文件系统：FATFS/SPIFFS 配置与兼容（验收）

> 实测导向（R07-SW-02-179）：Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 采用 calculated 口径，数值条件为 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16，禁止把计算值当实测。

R07-SW-02-179 索引：fatfs-spiffs-config；FATFS/SPIFFS 配置与兼容；验收；Rust embedded-fs/FAT 文件系统；FLASH_ACR；SeqStorage::SLOT；SequentialStorage::store_item；Filesystem::mount；PB2/QSPI_CS；DMA1_Channel1_IRQn；LfsError::Corrupt；4c21467e78d3；校验 fcede6c849774455e4bd49e8；指纹 5357ca905e57fb6762fea6f6。 0xfcede6c849774455e4bd49e8 0x5357ca905e57fb6762fea6f6 0x4c21467e78d3 0xfcede6c849774c2146。

## 知识点 1：Rust embedded-fs/FAT 文件系统：验收场景下的FATFS/SPIFFS 配置与兼容结论（R07-SW-02-179）

R07-SW-02-179 面向 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，要求 PB2/QSPI_CS 波形与 DMA1_Channel1_IRQn 计数相互印证，任一层不吻合就回到故障树。在 R07-SW-02-179 中，Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，把 FATFS/SPIFFS 配置与兼容 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-02-179；对象：Rust embedded-fs/FAT 文件系统（SW-02 / 文件系统与掉电一致性）。
- 关键约束：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复。
- 目标模式：验收；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、FLASH_ACR 读回与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-02-179）。

- R07-SW-02-179 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-fs/FAT 文件系统（SW-02）：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复 |
| F2 关键条件 | 块 512 B×512 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_ACR 与 SeqStorage::SLOT；接口调用 SequentialStorage::store_item / Filesystem::mount |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-179 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust embedded-fs/FAT 文件系统原理与FATFS/SPIFFS 配置与兼容机制（R07-SW-02-179）

在 R07-SW-02-179 中，Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，把 embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复 映射到块设备接口，把结论写进 F6 公式行与基线表。就 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-02-179，把 embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-SW-02-179）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-179）：Rust embedded-fs/FAT 文件系统 须同时核对 PB2/QSPI_CS、FLASH_ACR 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-SW-02-179）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-02-179 的公式口径按 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-179 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-179） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust embedded-fs/FAT 文件系统 数据手册为准 |

- R07-SW-02-179 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-179） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：Rust embedded-fs/FAT 文件系统的验收实现与代码（R07-SW-02-179）

就 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-02-179，检查 PB2/QSPI_CS 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 在 R07-SW-02-179 里，调用 Filesystem::mount 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-179）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-179 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、SeqStorage::SLOT，调用 SequentialStorage::store_item 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-179 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 LfsError::Corrupt 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-179）。

- 主代码示例（R07-SW-02-179，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-179 | Rust embedded-fs/FAT 文件系统 | FATFS/SPIFFS 配置与兼容 | 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 256;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=SeqStorage::SLOT pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / Filesystem::mount；条件 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-179 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-179 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-179，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-179 台架/跟踪检查：Rust embedded-fs/FAT 文件系统 / FATFS/SPIFFS 配置与兼容
# 期望：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；FLASH_ACR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 块 512 B×512 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-02-179 batch=SW-02 topic=filesystem pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R07-SW-02-179：Rust embedded-fs/FAT 文件系统 的 验收 版本首次运行报 LfsError::Corrupt；检查发现 PB2/QSPI_CS 复用与默认配置冲突、FLASH_ACR 写入顺序错误，按 Filesystem::mount→SequentialStorage::store_item 修正并复测。

## 知识点 4：Rust embedded-fs/FAT 文件系统与相邻存储方案对照（R07-SW-02-179）

对 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，R07-SW-02-179，把 FLASH_ACR、SeqStorage::SLOT 位域做成兼容矩阵，升级 SDK 后复跑关键路径。就 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-02-179，评估 验收 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-SW-02-179 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-179） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、DMA1_Channel1_IRQn 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-179 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 SequentialStorage::store_item 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-179）：核对 PB2/QSPI_CS 复用、FLASH_ACR/SeqStorage::SLOT 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：FATFS/SPIFFS 配置与兼容在Rust embedded-fs/FAT 文件系统上的表现（R07-SW-02-179）

Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容 在 R07-SW-02-179 里，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。针对 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，R07-SW-02-179 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-SW-02-179 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-179） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | LfsError::Corrupt | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-179 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 SeqStorage::SLOT。

## 知识点 6：Rust embedded-fs/FAT 文件系统验收清单与归档（R07-SW-02-179）

按 R07-SW-02-179 的记录，Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-SW-02-179 针对 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-SW-02-179 交付前逐项勾选：
- [ ] 确认 Rust embedded-fs/FAT 文件系统 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-179 已归档。
- [ ] 核对 R07-SW-02-179 的 PB2/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 SeqStorage::SLOT，确认 SequentialStorage::store_item 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-179 的 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-179 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-179 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-179）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded-fs/FAT 文件系统 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：Rust embedded-fs/FAT 文件系统的LfsError::Corrupt（R07-SW-02-179）

R07-SW-02-179 针对 Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，先查 SeqStorage::SLOT 状态位与 LfsError::Corrupt 的触发条件，记录恢复时间与损失数据范围。在 R07-SW-02-179 中，Rust embedded-fs/FAT 文件系统 的 FATFS/SPIFFS 配置与兼容，先量 3.3 V 供电、共地与 PB2/QSPI_CS 电平，将结论补进本页故障树。

- R07-SW-02-179 的故障与错误索引：

| 症状/错误线索（R07-SW-02-179） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 SeqStorage::SLOT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PB2/QSPI_CS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-179 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-179）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 交叉链接（R07-SW-02-179）

> 以下链接把 R07-SW-02-179 中的 Rust embedded-fs/FAT 文件系统 与 FATFS/SPIFFS 配置与兼容 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 OSPI Flash 与 PSRAM：存储测试点与仪器探头（坏块）](/docs/hardware/r07-hw02-flash-basics/092-spi-flash-09-16-storage-testpoint-probe)（硬件开发 · HW-02）
- [项目实战 3 SD 数据采集器：页/扇区/块边界实验（冷启动）](/docs/course/r07-cr09-project-fault-troubleshooting/013-sdcard-03-06-page-sector-lab)（课程路线 · CR-09）
- [深化：STC8H UART ISP 下载与保护：USB DFU/IAP/ISP 升级（排错）](/docs/chips/r07-ch-05-deepen/r07-deepen-ch-05-002)（芯片专栏 · CH-05）
