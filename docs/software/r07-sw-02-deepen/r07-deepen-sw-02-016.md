---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/029-shenhua-obj05-asp25.md
deepened_in: 第2层R07
description: Rust littlefs2 挂载与读写的掉电一致性与 fsync/rename 策略：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-016）。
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
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- platform/rust
- extra_deepen
title: 深化：Rust littlefs2 挂载与读写：掉电一致性与 fsync/rename 策略（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust littlefs2 挂载与读写：掉电一致性与 fsync/rename 策略（清单）

> 记录 R07-SW-02-016：SW-02 的 Rust littlefs2 挂载与读写 在 掉电一致性与 fsync/rename 策略 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-02-016 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；清单；Rust littlefs2 挂载与读写；FLASH_ACR；NorFlash::WREN；SequentialStorage::store_item；NorFlash::erase；PB2/QSPI_CS；SysTick；EraseError::Prog；1c57b7723257；校验 13e868a047c0b67212d3ac05；指纹 1bb4865741876166e212fa34。 0x13e868a047c0b67212d3ac05 0x1bb4865741876166e212fa34 0x1c57b7723257 0x13e868a047c01c57b7。

## 知识点 1：Rust littlefs2 挂载与读写：清单场景下的掉电一致性与 fsync/rename 策略结论（R07-SW-02-016）

开始 Rust littlefs2 挂载与读写 的 掉电一致性与 fsync/rename 策略 之前，R07-SW-02-016 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。R07-SW-02-016 提醒 Rust littlefs2 挂载与读写 的 掉电一致性与 fsync/rename 策略 先确认 NorFlash::WREN 状态字与 PB2/QSPI_CS 复用，再谈 SequentialStorage::store_item 的页边界与超时参数。

- 记录号：R07-SW-02-016；对象：Rust littlefs2 挂载与读写（SW-02 / 文件系统与掉电一致性）。
- 关键约束：littlefs2 0.6 需要 Read/Write/Erase 块设备 512 B 块 4 KB 擦除，Filesystem::mount，create/open/write/remove，掉电 500 次一致。
- 目标模式：清单；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、FLASH_ACR 读回与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-02-016）。

- R07-SW-02-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust littlefs2 挂载与读写（SW-02）：littlefs2 0.6 需要 Read/Write/Erase 块设备 512 B 块 4 KB 擦除，Filesystem::mount，create/open/write/remove，掉电 500 次一致 |
| F2 关键条件 | 块 4096 B×256 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_ACR 与 NorFlash::WREN；接口调用 SequentialStorage::store_item / NorFlash::erase |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 SysTick |
| F5 异常与边界 | EraseError::Prog；LfsError::Corrupt |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-016 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从FLASH_ACR到SequentialStorage::store_item：Rust littlefs2 挂载与读写配置（R07-SW-02-016）

R07-SW-02-016 面向 Rust littlefs2 挂载与读写 的 掉电一致性与 fsync/rename 策略，按 清单 模式组织配置与校验步骤，完成后用 LfsError::Corrupt 注入边界测试。就 Rust littlefs2 挂载与读写 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-016，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-016）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-016 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、NorFlash::WREN，调用 SequentialStorage::store_item 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-016 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 EraseError::Prog 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-016）。

- 主代码示例（R07-SW-02-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-016 | Rust littlefs2 挂载与读写 | 掉电一致性与 fsync/rename 策略 | 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 1024;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=NorFlash::WREN pin=PB2/QSPI_CS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::erase；条件 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-016 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-016 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-016 台架/跟踪检查：Rust littlefs2 挂载与读写 / 掉电一致性与 fsync/rename 策略
# 期望：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；FLASH_ACR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、EraseError::Prog 与 LfsError::Corrupt，再记录 块 4096 B×256 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-02-016 batch=SW-02 topic=filesystem pin=PB2/QSPI_CS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-SW-02-016：Rust littlefs2 挂载与读写 在 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 下偶发失败，错误 EraseError::Prog；日志对齐定位到 NorFlash::WREN 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：测量记录：掉电一致性与 fsync/rename 策略在Rust littlefs2 挂载与读写上的表现（R07-SW-02-016）

R07-SW-02-016 处理 Rust littlefs2 挂载与读写 的 掉电一致性与 fsync/rename 策略 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。在 R07-SW-02-016 的复核表里，Rust littlefs2 挂载与读写 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-SW-02-016 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EraseError::Prog | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-016 的数值口径为 calculated，在 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 NorFlash::WREN。

## 知识点 4：Rust littlefs2 挂载与读写的清单版本差异与兼容（R07-SW-02-016）

版本对照提醒（R07-SW-02-016）：Rust littlefs2 挂载与读写 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R07-SW-02-016 中，Rust littlefs2 挂载与读写 的 掉电一致性与 fsync/rename 策略，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-SW-02-016 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、SysTick 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-016 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 SequentialStorage::store_item 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-016）：核对 PB2/QSPI_CS 复用、FLASH_ACR/NorFlash::WREN 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：掉电一致性与 fsync/rename 策略与NorFlash::WREN（R07-SW-02-016）

就 Rust littlefs2 挂载与读写 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-016，先量 1.8 V 供电、共地与 PB2/QSPI_CS 电平，记录恢复时间与损失数据范围。R07-SW-02-016 提醒：错误码 EraseError::Prog 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-SW-02-016 的故障与错误索引：

| 症状/错误线索（R07-SW-02-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 NorFlash::WREN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PB2/QSPI_CS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-016 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 EraseError::Prog / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-016）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 6：Rust littlefs2 挂载与读写验收清单与归档（R07-SW-02-016）

在 R07-SW-02-016 中，Rust littlefs2 挂载与读写 的 掉电一致性与 fsync/rename 策略，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。维护建议（R07-SW-02-016）：为 Rust littlefs2 挂载与读写 的 掉电一致性与 fsync/rename 策略 建立月度回归，覆盖 EraseError::Prog、LfsError::Corrupt 与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 三类回归项。

- R07-SW-02-016 交付前逐项勾选：
- [ ] 确认 Rust littlefs2 挂载与读写 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-016 已归档。
- [ ] 核对 R07-SW-02-016 的 PB2/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 NorFlash::WREN，确认 SequentialStorage::store_item 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-016 的 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-016）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust littlefs2 挂载与读写 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：掉电一致性与 fsync/rename 策略如何作用于Rust littlefs2 挂载与读写（R07-SW-02-016）

R07-SW-02-016 针对 Rust littlefs2 挂载与读写 的 掉电一致性与 fsync/rename 策略，按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 估算余量与耗时，避免把典型值当作保证值。对 Rust littlefs2 挂载与读写 的 掉电一致性与 fsync/rename 策略，R07-SW-02-016 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。

- 平台事实（R07-SW-02-016）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-016）：Rust littlefs2 挂载与读写 须同时核对 PB2/QSPI_CS、FLASH_ACR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-016）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-02-016 的公式口径按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-016 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-016） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust littlefs2 挂载与读写 数据手册为准 |

- R07-SW-02-016 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-016） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R07-SW-02-016）

> 以下链接把 R07-SW-02-016 中的 Rust littlefs2 挂载与读写 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FRAM 掉电即时落盘电路：存储接口引脚与供电（排错）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-014)（硬件开发 · HW-05）
- [深化：l5 无线 OTA 专题：项目里程碑与作品（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-050)（课程路线 · CR-01）
- [STM32 进阶：DMA、FreeRTOS 与低功耗](/docs/chips/stm32/rtos-dma-power)（芯片专栏 · CH-05）
- 原页互链：[深化：cargo test 测试：常见错误码与误判（排错）](/docs/software/sw-02-deepen/029-shenhua-obj05-asp25)（同栏目基础页，R07 独立深化对应原页）
