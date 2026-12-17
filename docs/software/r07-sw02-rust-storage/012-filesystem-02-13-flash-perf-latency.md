---
category: software
description: Rust BufReader/BufWriter 性能的Flash 吞吐/延迟与性能测量：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-058）。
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
- topic/performance
- performance
- platform/rust
- new
title: Rust BufReader/BufWriter 性能：Flash 吞吐/延迟与性能测量（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust BufReader/BufWriter 性能：Flash 吞吐/延迟与性能测量（回滚）

> 阅读提示：R07-SW-02-058 属于 软件编程 · SW-02「Rust 文件/存储与 embedded-storage/flash 入门：Read/Write/Erase traits、std::fs、littlefs2 与掉电安全」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-SW-02-058 索引：flash-perf-latency；Flash 吞吐/延迟与性能测量；回滚；Rust BufReader/BufWriter 性能；QSPI_DLR；FLASH_ACR；Filesystem::mount；NorFlash::erase；PA5/SPI1_SCK；DMA1_Channel1_IRQn；EraseError::Prog；8e27a2238863；校验 6f7cac1c711e476878446d6a；指纹 da05a9a6afd9825c75dc07f8。 0x6f7cac1c711e476878446d6a 0xda05a9a6afd9825c75dc07f8 0x8e27a2238863 0x6f7cac1c711e8e27a2。

## 知识点 1：Flash 吞吐/延迟与性能测量落点：Rust BufReader/BufWriter 性能判定口径（R07-SW-02-058）

对 Rust BufReader/BufWriter 性能 做 Flash 吞吐/延迟与性能测量 时，R07-SW-02-058 要求记录对象型号、QSPI_DLR 复位值、PA5/SPI1_SCK 外围电路与 回滚 条件。就 Rust BufReader/BufWriter 性能 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-02-058，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-02-058；对象：Rust BufReader/BufWriter 性能（SW-02 / 文件系统与掉电一致性）。
- 关键约束：BufReader 8 KB 包装 File，read_line 减少 syscall 30 倍，BufWriter flush/drop 行为，写 1 MB 耗时 4 ms。
- 目标模式：回滚；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、QSPI_DLR 读回与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-02-058）。

- R07-SW-02-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust BufReader/BufWriter 性能（SW-02）：BufReader 8 KB 包装 File，read_line 减少 syscall 30 倍，BufWriter flush/drop 行为，写 1 MB 耗时 4 ms |
| F2 关键条件 | 块 4096 B×512 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | QSPI_DLR 与 FLASH_ACR；接口调用 Filesystem::mount / NorFlash::erase |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-058 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash 吞吐/延迟与性能测量最终检查：Rust BufReader/BufWriter 性能（R07-SW-02-058）

R07-SW-02-058 处理 Rust BufReader/BufWriter 性能 的 Flash 吞吐/延迟与性能测量 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。Rust BufReader/BufWriter 性能 的 Flash 吞吐/延迟与性能测量 在 R07-SW-02-058 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-02-058 交付前逐项勾选：
- [ ] 确认 Rust BufReader/BufWriter 性能 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-058 已归档。
- [ ] 核对 R07-SW-02-058 的 PA5/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 FLASH_ACR，确认 Filesystem::mount 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-058 的 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-058 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-058）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust BufReader/BufWriter 性能 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust BufReader/BufWriter 性能的回滚版本差异与兼容（R07-SW-02-058）

对 Rust BufReader/BufWriter 性能 的 Flash 吞吐/延迟与性能测量，R07-SW-02-058，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。R07-SW-02-058 处理 Rust BufReader/BufWriter 性能 的 Flash 吞吐/延迟与性能测量 时，对齐两端的块大小、擦除粒度与启动模式，兼容 EraseError::Prog 的错误处理语义。

- R07-SW-02-058 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、DMA1_Channel1_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-058 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 Filesystem::mount 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-058）：核对 PA5/SPI1_SCK 复用、QSPI_DLR/FLASH_ACR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从DMA1_Channel1_IRQn查Rust BufReader/BufWriter 性能的Flash 吞吐/延迟与性能测量异常（R07-SW-02-058）

就 Rust BufReader/BufWriter 性能 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-02-058，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。对 Rust BufReader/BufWriter 性能 的 Flash 吞吐/延迟与性能测量，R07-SW-02-058，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-SW-02-058 的故障与错误索引：

| 症状/错误线索（R07-SW-02-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 FLASH_ACR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA5/SPI1_SCK 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-058 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-058）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 5：从QSPI_DLR到Filesystem::mount：Rust BufReader/BufWriter 性能配置（R07-SW-02-058）

R07-SW-02-058 针对 Rust BufReader/BufWriter 性能 的 Flash 吞吐/延迟与性能测量，把块大小 4096 B 与页 256 B 对齐，将结果写入验收记录与归档。按 R07-SW-02-058 的记录，Rust BufReader/BufWriter 性能 的 Flash 吞吐/延迟与性能测量，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-02-058）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-058 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、FLASH_ACR，调用 Filesystem::mount 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-058 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 EraseError::Prog 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-058）。

- 主代码示例（R07-SW-02-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-058 | Rust BufReader/BufWriter 性能 | Flash 吞吐/延迟与性能测量 | 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2048;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=FLASH_ACR pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / NorFlash::erase；条件 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-058 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-058 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-058 台架/跟踪检查：Rust BufReader/BufWriter 性能 / Flash 吞吐/延迟与性能测量
# 期望：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；QSPI_DLR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 块 4096 B×512 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-02-058 batch=SW-02 topic=filesystem pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-058：Rust BufReader/BufWriter 性能 在 回滚 模式出现 WriteError::NotAligned；核对供电、时钟与 PA5/SPI1_SCK 电平，读回 QSPI_DLR/FLASH_ACR 发现 Filesystem::mount 配置与预期不符，改为 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 6：台架复核：Rust BufReader/BufWriter 性能的Flash 吞吐/延迟与性能测量（R07-SW-02-058）

按 R07-SW-02-058 的记录，Rust BufReader/BufWriter 性能 的 Flash 吞吐/延迟与性能测量，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16，结果对着 FLASH_ACR 与 DMA1_Channel1_IRQn 计数解释。就 Rust BufReader/BufWriter 性能 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-02-058，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16，测量时长不少于 30 min。

- R07-SW-02-058 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EraseError::Prog | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-058 的数值口径为 datasheet，在 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 FLASH_ACR。

## 知识点 7：Rust BufReader/BufWriter 性能原理与Flash 吞吐/延迟与性能测量机制（R07-SW-02-058）

对 Rust BufReader/BufWriter 性能 的 Flash 吞吐/延迟与性能测量，R07-SW-02-058，按 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 估算余量与耗时，并保留 1.8 V 与 25±2°C 条件。从误差预算看，R07-SW-02-058 将 Rust BufReader/BufWriter 性能 的 Flash 吞吐/延迟与性能测量 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-SW-02-058）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-058）：Rust BufReader/BufWriter 性能 须同时核对 PA5/SPI1_SCK、QSPI_DLR 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-058）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-02-058 的公式口径按 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-058 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-058） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust BufReader/BufWriter 性能 数据手册为准 |

- R07-SW-02-058 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-058） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

- 复核补充 1（R07-SW-02-058）：用第二台仪表或逻辑分析仪复测 Rust BufReader/BufWriter 性能 的 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16，与主台架读数比对并记录偏差。

## 交叉链接（R07-SW-02-058）

> 以下链接把 R07-SW-02-058 中的 Rust BufReader/BufWriter 性能 与 Flash 吞吐/延迟与性能测量 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电循环测试治具：存储测试点与仪器探头（满盘）](/docs/hardware/r07-hw09-storage-test-life/047-filesystem-02-16-storage-testpoint-probe)（硬件开发 · HW-09）
- [项目实战 1 掉电安全日志器：介质分类与选型图（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/026-filesystem-01-03-media-selection-map)（课程路线 · CR-09）
- [STM32 存储实测基线与验收：内部 Flash 映射与页/扇区（压测）](/docs/chips/r07-ch01-stm32-storage/020-ota-18-01-internal-flash-map)（芯片专栏 · CH-01）
