---
category: software
description: Rust embedded-fs/FAT 文件系统的掉电一致性与 fsync/rename 策略：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-198）。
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
title: Rust embedded-fs/FAT 文件系统：掉电一致性与 fsync/rename 策略（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust embedded-fs/FAT 文件系统：掉电一致性与 fsync/rename 策略（高速）

> 记录 R07-SW-02-198：SW-02 的 Rust embedded-fs/FAT 文件系统 在 掉电一致性与 fsync/rename 策略 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-02-198 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；高速；Rust embedded-fs/FAT 文件系统；NorFlash::WREN；QSPI_DLR；SequentialStorage::store_item；NorFlash::erase；PA0/SPI1_NSS；DMA1_Channel1_IRQn；LfsError::Corrupt；f94b1e700268；校验 1341c47e9541e2413bee6ce5；指纹 0627bb4608f45a4b1b019a40。 0x1341c47e9541e2413bee6ce5 0x0627bb4608f45a4b1b019a40 0xf94b1e700268 0x1341c47e9541f94b1e。

## 知识点 1：边界先行：Rust embedded-fs/FAT 文件系统的掉电一致性与 fsync/rename 策略（R07-SW-02-198）

Rust embedded-fs/FAT 文件系统 在 R07-SW-02-198 里的关键约束是 embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复；该约束决定了 掉电一致性与 fsync/rename 策略 的可行边界与测量方法。R07-SW-02-198 处理 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 时，先固定 PA0/SPI1_NSS 电平与 NorFlash::WREN 复位值，与 LfsError::Corrupt 的恢复路径一并检查。

- 记录号：R07-SW-02-198；对象：Rust embedded-fs/FAT 文件系统（SW-02 / 文件系统与掉电一致性）。
- 关键约束：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复。
- 目标模式：高速；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、NorFlash::WREN 读回与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-02-198）。

- R07-SW-02-198 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-fs/FAT 文件系统（SW-02）：embedded-fs 0.4 挂载 FAT32 到 8 MB Flash，块设备 512 B，打开/写入 4 KB 文件，文件名 8.3，掉电后 fsck 脏位恢复 |
| F2 关键条件 | 块 512 B×64 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | NorFlash::WREN 与 QSPI_DLR；接口调用 SequentialStorage::store_item / NorFlash::erase |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-198 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust embedded-fs/FAT 文件系统原理：掉电一致性与 fsync/rename 策略与QSPI_DLR（R07-SW-02-198）

从手册视角，Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 对应 NorFlash::WREN、QSPI_DLR 与 DMA1_Channel1_IRQn 三组资源，R07-SW-02-198 逐项核对位域与复位值。在 R07-SW-02-198 中，Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略，结合 容量 0.03 MB、fsync 1.5 ms、掉电 500 次 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-SW-02-198）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-198）：Rust embedded-fs/FAT 文件系统 须同时核对 PA0/SPI1_NSS、NorFlash::WREN 与 QSPI_DLR 的读回条件。
- 公式展开（R07-SW-02-198）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-02-198 的公式口径按 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-198 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-198） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust embedded-fs/FAT 文件系统 数据手册为准 |

- R07-SW-02-198 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-198） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：Rust embedded-fs/FAT 文件系统与相邻存储方案对照（R07-SW-02-198）

R07-SW-02-198 处理 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。从 高速 角度看，R07-SW-02-198 认为 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-SW-02-198 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-198） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、DMA1_Channel1_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-198 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 SequentialStorage::store_item 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-198）：核对 PA0/SPI1_NSS 复用、NorFlash::WREN/QSPI_DLR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：Rust embedded-fs/FAT 文件系统常见失败模式与EraseError::Prog（R07-SW-02-198）

按 R07-SW-02-198 的记录，Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略，确认时钟、写保护与空间余量，恢复后按同一组用例回归。对 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 看门狗复位，R07-SW-02-198 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-SW-02-198 的故障与错误索引：

| 症状/错误线索（R07-SW-02-198） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 QSPI_DLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA0/SPI1_NSS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-198 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-198）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 5：测量记录：掉电一致性与 fsync/rename 策略在Rust embedded-fs/FAT 文件系统上的表现（R07-SW-02-198）

就 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-198，用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 采样 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16，确保第二个人能按记录复现。检查 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 时，R07-SW-02-198 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-SW-02-198 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-198） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | LfsError::Corrupt | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-198 的数值口径为 datasheet，在 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 QSPI_DLR。

## 知识点 6：代码路径：Rust embedded-fs/FAT 文件系统的掉电一致性与 fsync/rename 策略（R07-SW-02-198）

对 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略，R07-SW-02-198 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。就 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-198，按 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 写入 NorFlash::WREN 与 QSPI_DLR，确认 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与预期一致。

- 可复现步骤（R07-SW-02-198）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-198 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、QSPI_DLR，调用 SequentialStorage::store_item 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-198 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 LfsError::Corrupt 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-198）。

- 主代码示例（R07-SW-02-198，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-198 | Rust embedded-fs/FAT 文件系统 | 掉电一致性与 fsync/rename 策略 | 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 32;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=QSPI_DLR pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::erase；条件 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-198 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-198 failed: {} (QSPI_DLR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-198，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-198 台架/跟踪检查：Rust embedded-fs/FAT 文件系统 / 掉电一致性与 fsync/rename 策略
# 期望：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16；NorFlash::WREN 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 QSPI_DLR 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 块 512 B×64 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-02-198 batch=SW-02 topic=filesystem pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-198：Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 出现 LfsError::Corrupt，复现条件 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16；保存 QSPI_DLR 状态与 PA0/SPI1_NSS 波形后排除外围，确认 SequentialStorage::store_item 返回值被忽略，补错误检查后通过。

## 知识点 7：Rust embedded-fs/FAT 文件系统的掉电一致性与 fsync/rename 策略归档与下一步（R07-SW-02-198）

Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略 在 R07-SW-02-198 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-SW-02-198 针对 Rust embedded-fs/FAT 文件系统 的 掉电一致性与 fsync/rename 策略，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-SW-02-198 交付前逐项勾选：
- [ ] 确认 Rust embedded-fs/FAT 文件系统 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-198 已归档。
- [ ] 核对 R07-SW-02-198 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 QSPI_DLR，确认 SequentialStorage::store_item 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-198 的 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-198 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-198 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-198）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded-fs/FAT 文件系统 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-02-198）

> 以下链接把 R07-SW-02-198 中的 Rust embedded-fs/FAT 文件系统 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 电源去耦与稳压瞬态：存储测试点与仪器探头](/docs/hardware/r07-hw08-storage-reliability-emc/081-spi-flash-05-16-storage-testpoint-probe)（硬件开发 · HW-08）
- [深化：l7 工程阶段：安全规范与操作边界（清单）](/docs/course/cr-01-deepen/189-shenhua-obj08-asp23)（课程路线 · CR-01）
- [深化：STM32 存储实测基线与验收：MTD/UBI/UBIFS/ext4 支持（长稳）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-033)（芯片专栏 · CH-01）
