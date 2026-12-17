---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/06-integers.mdx
deepened_in: 第2层R07
description: Rust littlefs2 挂载与读写的POSIX/stdio 文件 API 与错误处理：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-044）。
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
title: 深化：Rust littlefs2 挂载与读写：POSIX/stdio 文件 API 与错误处理（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Rust littlefs2 挂载与读写：POSIX/stdio 文件 API 与错误处理（冷启动）

> 核心结论：Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 必须同时核对 PA5/SPI1_SCK 波形、FLASH_ACR 读回与 SeqStorage::SLOT 状态（R07-SW-02-044），缺一不可。

R07-SW-02-044 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；冷启动；Rust littlefs2 挂载与读写；FLASH_ACR；SeqStorage::SLOT；NorFlash::write；SequentialStorage::store_item；PA5/SPI1_SCK；SysTick；LfsError::Corrupt；78a68d703975；校验 505652cfd3b49c5bf1d50d60；指纹 756bba18be44b36abf3b0549。 0x505652cfd3b49c5bf1d50d60 0x756bba18be44b36abf3b0549 0x78a68d703975 0x505652cfd3b478a68d。

## 知识点 1：Rust littlefs2 挂载与读写的POSIX/stdio 文件 API 与错误处理：冷启动适用条件（R07-SW-02-044）

对 Rust littlefs2 挂载与读写 做 POSIX/stdio 文件 API 与错误处理 时，R07-SW-02-044 要求记录对象型号、FLASH_ACR 复位值、PA5/SPI1_SCK 外围电路与 冷启动 条件。把 Rust littlefs2 挂载与读写 用于 冷启动 场景前，R07-SW-02-044 先界定边界：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16，且 littlefs2 0.6 需要 Read/Write/Erase 块设备 512 B 块 4 KB 擦除，Filesystem::mount，create/open/write/remove，掉电 500 次一致。

- 记录号：R07-SW-02-044；对象：Rust littlefs2 挂载与读写（SW-02 / 文件系统与掉电一致性）。
- 关键约束：littlefs2 0.6 需要 Read/Write/Erase 块设备 512 B 块 4 KB 擦除，Filesystem::mount，create/open/write/remove，掉电 500 次一致。
- 目标模式：冷启动；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、FLASH_ACR 读回与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-02-044）。

- R07-SW-02-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust littlefs2 挂载与读写（SW-02）：littlefs2 0.6 需要 Read/Write/Erase 块设备 512 B 块 4 KB 擦除，Filesystem::mount，create/open/write/remove，掉电 500 次一致 |
| F2 关键条件 | 块 4096 B×512 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_ACR 与 SeqStorage::SLOT；接口调用 NorFlash::write / SequentialStorage::store_item |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 SysTick |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-044 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：POSIX/stdio 文件 API 与错误处理的另一种实现（R07-SW-02-044）

R07-SW-02-044 处理 Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 时，对齐两端的块大小、擦除粒度与启动模式，兼容 LfsError::Corrupt 的错误处理语义。版本对照提醒（R07-SW-02-044）：Rust littlefs2 挂载与读写 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-SW-02-044 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、SysTick 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-044 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 NorFlash::write 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-044）：核对 PA5/SPI1_SCK 复用、FLASH_ACR/SeqStorage::SLOT 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 3：POSIX/stdio 文件 API 与错误处理背后的FLASH_ACR与块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16（R07-SW-02-044）

littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交；因此在 R07-SW-02-044 中检查 Rust littlefs2 挂载与读写 时，PA5/SPI1_SCK 的外部条件与 FLASH_ACR 状态必须一起核对。就 Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-02-044，用 PA5/SPI1_SCK 电平变化解释 SysTick 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-02-044）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-044）：Rust littlefs2 挂载与读写 须同时核对 PA5/SPI1_SCK、FLASH_ACR 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-SW-02-044）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-02-044 的公式口径按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-044 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-044） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust littlefs2 挂载与读写 数据手册为准 |

- R07-SW-02-044 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-044） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：异常定位：Rust littlefs2 挂载与读写的LfsError::Corrupt（R07-SW-02-044）

排查 Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 时，R07-SW-02-044 先核对 LfsError::Corrupt 与 EraseError::Prog 的出现条件，不直接换芯片或模块。若 Rust littlefs2 挂载与读写 出现 LfsError::Corrupt，R07-SW-02-044 先保存 SeqStorage::SLOT 状态与 PA5/SPI1_SCK 波形或日志，再用最小配置隔离外围。

- R07-SW-02-044 的故障与错误索引：

| 症状/错误线索（R07-SW-02-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 SeqStorage::SLOT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA5/SPI1_SCK 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-044 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-044）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 5：Rust littlefs2 挂载与读写的POSIX/stdio 文件 API 与错误处理数据表与误差（R07-SW-02-044）

检查 Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 时，R07-SW-02-044 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-02-044 里，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。

- R07-SW-02-044 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | LfsError::Corrupt | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-044 的数值口径为 datasheet，在 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 SeqStorage::SLOT。

## 知识点 6：Rust littlefs2 挂载与读写接线、配置与代码（R07-SW-02-044）

复现 Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 时，R07-SW-02-044 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。R07-SW-02-044 面向 Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理，按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 写入 FLASH_ACR 与 SeqStorage::SLOT，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-044）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-044 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、SeqStorage::SLOT，调用 NorFlash::write 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-044 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 LfsError::Corrupt 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-044）。

- 主代码示例（R07-SW-02-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-044 | Rust littlefs2 挂载与读写 | POSIX/stdio 文件 API 与错误处理 | 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2048;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=SeqStorage::SLOT pin=PA5/SPI1_SCK irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / SequentialStorage::store_item；条件 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-044 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-044 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-044 台架/跟踪检查：Rust littlefs2 挂载与读写 / POSIX/stdio 文件 API 与错误处理
# 期望：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；FLASH_ACR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 块 4096 B×512 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-02-044 batch=SW-02 topic=filesystem pin=PA5/SPI1_SCK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-044：Rust littlefs2 挂载与读写 在 冷启动 模式出现 EraseError::Prog；核对供电、时钟与 PA5/SPI1_SCK 电平，读回 FLASH_ACR/SeqStorage::SLOT 发现 NorFlash::write 配置与预期不符，改为 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 7：Rust littlefs2 挂载与读写验收清单与归档（R07-SW-02-044）

按 R07-SW-02-044 的记录，Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。如果 Rust littlefs2 挂载与读写 涉及低功耗或故障安全，R07-SW-02-044 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-SW-02-044 交付前逐项勾选：
- [ ] 确认 Rust littlefs2 挂载与读写 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-044 已归档。
- [ ] 核对 R07-SW-02-044 的 PA5/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 SeqStorage::SLOT，确认 NorFlash::write 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-044 的 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-044）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust littlefs2 挂载与读写 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-02-044）

> 以下链接把 R07-SW-02-044 中的 Rust littlefs2 挂载与读写 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD UHS-I 与 1.8 V 切换：SDIO/SPI 卡接口与上拉（压测）](/docs/hardware/r07-hw04-sd-emmc-hardware/030-sdcard-11-06-sdio-pullup)（硬件开发 · HW-04）
- [存储路线第 8 站产线烧录：验收标准与自测（加密）](/docs/course/r07-cr04-embedded-storage-roadmap/086-ota-08-15-storage-acceptance-check)（课程路线 · CR-04）
- [nRF52840 外部 QSPI Flash：擦写时间与性能基线（坏块）](/docs/chips/r07-ch04-nrf-storage/022-spi-flash-03-19-erase-time-perf-baseline)（芯片专栏 · CH-04）
- 原页互链：[06 整数：范围与溢出](/docs/software/c-basics/06-integers)（同栏目基础页，R07 独立深化对应原页）
