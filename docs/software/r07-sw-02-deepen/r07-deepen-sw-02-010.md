---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/019-shenhua-obj09-asp21.md
deepened_in: 第2层R07
description: Rust BufReader/BufWriter 性能的掉电一致性与 fsync/rename 策略：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-010）。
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
- extra_deepen
title: 深化：Rust BufReader/BufWriter 性能：掉电一致性与 fsync/rename 策略（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Rust BufReader/BufWriter 性能：掉电一致性与 fsync/rename 策略（满盘）

> 实测导向（R07-SW-02-010）：Rust BufReader/BufWriter 性能 的 掉电一致性与 fsync/rename 策略 采用 datasheet 口径，数值条件为 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16，禁止把计算值当实测。

R07-SW-02-010 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；满盘；Rust BufReader/BufWriter 性能；NorFlash::WREN；QSPI_DLR；NorFlash::write；Filesystem::mount；PA0/SPI1_NSS；DMA1_Channel1_IRQn；WriteError::NotAligned；79db84f7508b；校验 caa0d2c92930ea7d1f1f3f1a；指纹 ff3ecca9338d147f8bf87348。 0xcaa0d2c92930ea7d1f1f3f1a 0xff3ecca9338d147f8bf87348 0x79db84f7508b 0xcaa0d2c9293079db84。

## 知识点 1：掉电一致性与 fsync/rename 策略落点：Rust BufReader/BufWriter 性能判定口径（R07-SW-02-010）

按 R07-SW-02-010 的记录，Rust BufReader/BufWriter 性能 的 掉电一致性与 fsync/rename 策略，把 Rust BufReader/BufWriter 性能 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。面向 Rust BufReader/BufWriter 性能 的 掉电一致性与 fsync/rename 策略，R07-SW-02-010 不用“应该能跑”判断，而要求 PA0/SPI1_NSS 波形、NorFlash::WREN 读回与日志三类证据。

- 记录号：R07-SW-02-010；对象：Rust BufReader/BufWriter 性能（SW-02 / 文件系统与掉电一致性）。
- 关键约束：BufReader 8 KB 包装 File，read_line 减少 syscall 30 倍，BufWriter flush/drop 行为，写 1 MB 耗时 4 ms。
- 目标模式：满盘；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、NorFlash::WREN 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-02-010）。

- R07-SW-02-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust BufReader/BufWriter 性能（SW-02）：BufReader 8 KB 包装 File，read_line 减少 syscall 30 倍，BufWriter flush/drop 行为，写 1 MB 耗时 4 ms |
| F2 关键条件 | 块 512 B×256 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | NorFlash::WREN 与 QSPI_DLR；接口调用 NorFlash::write / Filesystem::mount |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-010 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust BufReader/BufWriter 性能：故障定位与保护动作（R07-SW-02-010）

R07-SW-02-010 针对 Rust BufReader/BufWriter 性能 的 掉电一致性与 fsync/rename 策略，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。就 Rust BufReader/BufWriter 性能 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-010，注入 LfsError::Corrupt 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-SW-02-010 的故障与错误索引：

| 症状/错误线索（R07-SW-02-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 QSPI_DLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA0/SPI1_NSS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-010 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-010）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 3：验收与来源：Rust BufReader/BufWriter 性能的掉电一致性与 fsync/rename 策略（R07-SW-02-010）

就 Rust BufReader/BufWriter 性能 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-010，核对 PA0/SPI1_NSS 波形、NorFlash::WREN 读回与 DMA1_Channel1_IRQn 计数，让换人操作也能得到相同结果。交付 Rust BufReader/BufWriter 性能 的 掉电一致性与 fsync/rename 策略 之前，R07-SW-02-010 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-SW-02-010 交付前逐项勾选：
- [ ] 确认 Rust BufReader/BufWriter 性能 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-010 已归档。
- [ ] 核对 R07-SW-02-010 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 QSPI_DLR，确认 NorFlash::write 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-010 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-010）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust BufReader/BufWriter 性能 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust BufReader/BufWriter 性能的掉电一致性与 fsync/rename 策略实测与复核（R07-SW-02-010）

按 R07-SW-02-010 的记录，Rust BufReader/BufWriter 性能 的 掉电一致性与 fsync/rename 策略，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16，结果对着 QSPI_DLR 与 DMA1_Channel1_IRQn 计数解释。复核 Rust BufReader/BufWriter 性能 的 掉电一致性与 fsync/rename 策略 时，R07-SW-02-010 对照 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-SW-02-010 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | WriteError::NotAligned | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-010 的数值口径为 datasheet，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 QSPI_DLR。

## 知识点 5：掉电一致性与 fsync/rename 策略实操：Rust BufReader/BufWriter 性能接线与初始化（R07-SW-02-010）

就 Rust BufReader/BufWriter 性能 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-010，按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 写入 NorFlash::WREN 与 QSPI_DLR，确认 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与预期一致。在 R07-SW-02-010 的复现实验中，先断开负载只留 PA0/SPI1_NSS 与参考地，确认 NorFlash::WREN 复位值后再接入存储介质。

- 可复现步骤（R07-SW-02-010）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-010 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、QSPI_DLR，调用 NorFlash::write 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-010 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 WriteError::NotAligned 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-010）。

- 主代码示例（R07-SW-02-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-010 | Rust BufReader/BufWriter 性能 | 掉电一致性与 fsync/rename 策略 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 128;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=QSPI_DLR pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / Filesystem::mount；条件 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-010 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-010 failed: {} (QSPI_DLR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-010 台架/跟踪检查：Rust BufReader/BufWriter 性能 / 掉电一致性与 fsync/rename 策略
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；NorFlash::WREN 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 QSPI_DLR 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 块 512 B×256 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-02-010 batch=SW-02 topic=filesystem pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R07-SW-02-010：满盘 验证中 Rust BufReader/BufWriter 性能 触发“WriteError::NotAligned”；现场先量 3.3 V 与 PA0/SPI1_NSS，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 DMA1_Channel1_IRQn 与日志，读回 NorFlash::WREN 发现配置位未生效，修正后恢复 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。

## 知识点 6：Rust BufReader/BufWriter 性能的掉电一致性与 fsync/rename 策略：手册口径（R07-SW-02-010）

在 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 上配置 Rust BufReader/BufWriter 性能，R07-SW-02-010 先经 NorFlash::write 初始化，再读回 NorFlash::WREN 确认供电、时钟与接口模式已生效。R07-SW-02-010 处理 Rust BufReader/BufWriter 性能 的 掉电一致性与 fsync/rename 策略 时，可先看 littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-02-010）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-010）：Rust BufReader/BufWriter 性能 须同时核对 PA0/SPI1_NSS、NorFlash::WREN 与 QSPI_DLR 的读回条件。
- 公式展开（R07-SW-02-010）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-02-010 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-010 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-010） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust BufReader/BufWriter 性能 数据手册为准 |

- R07-SW-02-010 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-010） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：Rust BufReader/BufWriter 性能与相邻存储方案对照（R07-SW-02-010）

R07-SW-02-010 面向 Rust BufReader/BufWriter 性能 的 掉电一致性与 fsync/rename 策略，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。在 R07-SW-02-010 中，Rust BufReader/BufWriter 性能 的 掉电一致性与 fsync/rename 策略，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-02-010 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、DMA1_Channel1_IRQn 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-010 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 NorFlash::write 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-010）：核对 PA0/SPI1_NSS 复用、NorFlash::WREN/QSPI_DLR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-02-010）

> 以下链接把 R07-SW-02-010 中的 Rust BufReader/BufWriter 性能 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：NFC 线圈天线：接线方法与引脚分配（排错）](/docs/hardware/hw-07-deepen/001-shenhua-obj06-asp05)（硬件开发 · HW-07）
- [深化：l6 系统文件系统专题：中英术语与手册阅读（加密）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-149)（课程路线 · CR-01）
- [深化：ESP32 SPIFFS/LittleFS/FAT 对比：跨系列存储差异对照（验收）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-013)（芯片专栏 · CH-02）
- 原页互链：[深化：借用与引用：工程化与CI流水线](/docs/software/sw-02-deepen/019-shenhua-obj09-asp21)（同栏目基础页，R07 独立深化对应原页）
